"""py_engine.py -- runs MandelLab's #PYTHON block (zkPyDraw) in CPython beside the PC harness (round 60, 6 Dec 2026).

The harness does not run Python: its PYTHON() does nothing, as on the device when the Python side fails, and the PPL
fallback runs.  install(Harness, source) makes PYTHON(zkPyDraw) run the block's own text in CPython instead, with a stub
of the module hpprime that does what the block asks of it:
  eval("MB_CX") and the other MB_ names   the harness's EXPORTed values, as text (float() reads text and numbers alike)
  eval("TICKS")                           the harness's clock (one millisecond a reading)
  eval("IFTE(TYPE(MOUSE(1))==0,0,1)")     1 when the next event that the harness holds is a tap sent with anytime=True
                                          and the block has asked STATE['stop_after'] questions already; 0 otherwise
  eval("MB_OUT:=n")                       sets MB_OUT in the harness
  fillrect(0, x, y, w, h, edge, fill)     a RECT_P on the harness's screen G0, and a record in PY_CALLS
  keyboard()                              the same for a key sent with anytime=True: nonzero once the block has asked
                                          STATE['stop_after'] questions; STATE['held'] makes the first answers nonzero
                                          (a key still held from the menu), to try the wait at the start
Any other text that the block asks eval for raises an error, so a block that asks for something new fails here first.
CPython's floats are binary64, as MicroPython's are on the Prime (52 binary digits: diagnostics/PyFloatProbe_beta1.txt);
the stub cannot show the Prime's speed, the device's keyboard() or the bridge's own text, which the Virtual Calculator
tour reads.  STATE['fail'] makes PYTHON() do nothing, as on a calculator whose Python does not answer.  STATE['monkey']
(monkey_run.py) makes each PYTHON() choose, from the harness's own random numbers, to draw whole, to stop after 3 or 10
questions as if a key were pressed, or to do nothing, so that random use meets every way back from Python.

install() also changes how the harness keeps a drawing (the harness keeps every shape ever drawn on a grob, one on top of
the other, and never paints a pixel):
  - a block of the picture (a RECT_P of at most 8 by 8 pixels on G0, inside rows 26 to 217, or a fillrect) goes into
    h.picture (x, y, width, height, colour) and not into the grob, because a picture of 61,440 blocks, copied into G2 and
    G1 and onto every screen the harness keeps, filled the memory by the ninth picture;
  - a filled RECT_P of 2,000 pixels or more covers what was drawn under it: the texts and the shapes that lie wholly
    inside it are taken off the grob (the band's old lines under its new ones, the page under a frame);
  - the 10-argument BLIT_P, which stretches the source's rectangle over the target's, carries only the shapes that lie
    wholly inside the source's rectangle, stretched with it, and no text (a stretched text is no longer a text that
    TEXTOUT_P drew); the harness carried every item of the source, unstretched, so the band's lines of G2 came onto the
    picture.  h.stretched counts the texts left behind;
  - zkCatch, which reads the key or the finger that stopped the Python engine, is handed an event sent with anytime=True
    at its first reading.  The harness hands a queued event only to a reading that has already found nothing on an
    earlier pass of the same loop, and zkCatch reads once, after Python has returned.  On the calculator the key waits
    in GETKEY's buffer and the finger is still on the screen, as far as is known: the Virtual Calculator tour tries both.
"""
import re
import sys
import types

PY_CALLS = []
STATE = {'stop_after': None, 'held': 0, 'calls': 0, 'runs': 0, 'fail': False, 'asked': [], 'monkey': False}


def block(src, name='zkPyDraw'):
    m = re.search(r'#PYTHON ' + name + r'\n(.*?)\n#END', src, re.S)
    return m.group(1)


def install(Harness, src):
    code = compile(block(src), 'zkPyDraw', 'exec')
    import ppl_run_v3e as R

    def _python(self, a):
        STATE['runs'] += 1
        self.log.append(('PYTHON', a))
        if STATE['fail']:
            return 0.0
        g = self.globals_
        STATE['calls'] = 0
        mk = None
        if STATE['monkey']:
            mk = self.rng.choice([None, None, None, 3, 10, 'fail'])
            if mk == 'fail':
                return 0.0

        def gkey(n):
            for k in g:
                if k.lower() == n.lower():
                    return k
            raise KeyError(n)

        def head(kind):
            q = self._queue
            return bool(q) and getattr(q[0], 'anytime', False) and isinstance(q[0], kind)

        def asked():
            STATE['calls'] += 1
            return STATE['calls']

        def ev(t):
            t = t.strip()
            STATE['asked'].append(t if not t.startswith('MB_OUT:=') else 'MB_OUT:=')
            if re.fullmatch(r'MB_[A-Z]+', t):
                return repr(float(g[gkey(t)]))
            if t == 'TICKS':
                return repr(self._ticks())
            if t == 'IFTE(TYPE(MOUSE(1))==0,0,1)':
                n = asked()
                sa = STATE['stop_after']
                return '1' if (sa is not None and n > sa and head(R.Tap)) else '0'
            m = re.fullmatch(r'(MB_[A-Z]+):=(\-?\d+)', t)
            if m:
                g[gkey(m.group(1))] = float(m.group(2))
                return m.group(2)
            raise ValueError('the stub does not know: ' + t)

        def fillrect(gr, x, y, w, h, edge, fill):
            assert gr == 0 and edge == fill and all(isinstance(v, int) for v in (x, y, w, h, fill))
            PY_CALLS.append((x, y, w, h, fill))
            self.picture.append((x, y, w, h, fill))
            self._touch(self.grobs['G0'])

        def keyboard():
            n = asked()
            if n <= STATE['held'] or (mk is not None and n > mk):
                return 1
            sa = STATE['stop_after']
            return 1 if (sa is not None and n > sa and head(R.Key)) else 0

        mod = types.ModuleType('hpprime')
        mod.eval, mod.fillrect, mod.keyboard = ev, fillrect, keyboard
        sys.modules['hpprime'] = mod
        exec(code, {'__name__': 'zkPyDraw'})
        return 0.0

    Harness._python = _python
    orig_rect = Harness._rect
    FH = {1: 12, 2: 14, 3: 16}

    def _rect(self, a, cmd):
        if not hasattr(self, 'picture'):
            self.picture = []
        g, rest = self._grob_args(a)
        if cmd == 'RECT_P' and len(rest) >= 5 and all(isinstance(v, float) for v in rest[:4]):
            x1, y1, x2, y2 = rest[:4]
            if g.name == 'G0' and y1 >= 26 and y2 <= 217 and (x2 - x1 + 1) <= 8 and (y2 - y1 + 1) <= 8:
                self.picture.append((x1, y1, x2 - x1 + 1, y2 - y1 + 1, rest[-1]))
                self._touch(g)
                return 0.0
            r = orig_rect(self, a, cmd)
            if (x2 - x1 + 1) * (y2 - y1 + 1) >= 2000:
                def inside(it):
                    if isinstance(it, R.Text):
                        w = PX(it.text, it.font)
                        return x1 <= it.x and it.x + w - 1 <= x2 and y1 <= it.y and it.y + FH.get(int(it.font or 2), 14) - 1 <= y2
                    if isinstance(it, R.Shape) and it.cmd == 'RECT_P' and len(it.args) >= 4:
                        return x1 <= it.args[0] and it.args[2] <= x2 and y1 <= it.args[1] and it.args[3] <= y2
                    return False
                g.items[:-1] = [it for it in g.items[:-1] if not inside(it)]
            return r
        return orig_rect(self, a, cmd)

    Harness._rect = _rect
    orig_init = Harness.__init__

    def __init__(self, *args, **kw):
        orig_init(self, *args, **kw)
        self.picture = []
        self.stretched = 0

    Harness.__init__ = __init__
    orig_blit = Harness._blit

    def _blit(self, a):
        gi = [i for i, v in enumerate(a) if isinstance(v, R.Grob)]
        if len(a) == 10 and gi == [0, 5]:
            trg, src = a[0], a[5]
            tx1, ty1, tx2, ty2 = a[1:5]
            sx1, sy1, sx2, sy2 = a[6:10]
            kx, ky = (tx2 - tx1) / (sx2 - sx1), (ty2 - ty1) / (sy2 - sy1)
            for it in src.items:
                if isinstance(it, R.Shape) and it.cmd == 'RECT_P' and len(it.args) >= 4:
                    x1, y1, x2, y2 = it.args[:4]
                    if sx1 <= x1 and x2 < sx2 and sy1 <= y1 and y2 < sy2:
                        trg.items.append(R.Shape('RECT_P', [tx1 + (x1 - sx1) * kx, ty1 + (y1 - sy1) * ky, tx1 + (x2 + 1 - sx1) * kx - 1,
                                                            ty1 + (y2 + 1 - sy1) * ky - 1] + list(it.args[4:]), trg.name))
                elif isinstance(it, R.Text):
                    self.stretched += 1
            self.log.append(('BLIT_P', a))
            self._draws += 1
            if trg.name == 'G0':
                self._capture('blit')
            return 0.0
        return orig_blit(self, a)

    Harness._blit = _blit
    orig_poll = Harness._poll

    def _poll(self, site, kind, code=None):
        q = self._queue
        if q and getattr(q[0], 'anytime', False) and q[0].accepts(kind, code) and self._where() == 'zkCatch':
            ev = q.popleft()
            self._empty.clear()
            self._deliver(ev, self._loops[-1] if self._loops else None)
            return ev
        return orig_poll(self, site, kind, code)

    Harness._poll = _poll


def PX(text, font):
    import json, os
    global _GW
    try:
        _GW
    except NameError:
        _GW = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round11', 'glyph_widths_vc.json')))
    f = int(font or 2)
    return sum(_GW.get(str(ord(c)), [6.0, 7.0, 8.0])[min(f, 3) - 1] for c in text)
