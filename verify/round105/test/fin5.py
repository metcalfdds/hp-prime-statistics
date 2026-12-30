"""fin5.py -- round 105: what the tests of FinanceLab, DataLoad, FitCheck, Norm3 and StatDist share.
   S(path, events) runs a program with scripted keys, taps, menu picks and forms in the runner ppl2.py; old(path) gives the
   version before round 105, read from git; T(name, condition, detail) prints PASS or FAIL."""
import sys, os, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppl2, new_words
from ppl2 import *
BASE = 'c0c778f'
G1 = 0.00017     # seconds a statement takes on a G1, as the review of round 105 counted it
def old(path):
    d = os.path.join(__import__('tempfile').gettempdir(), 'fix_old'); os.makedirs(d, exist_ok=True); f = os.path.join(d, os.path.basename(path))
    t = new_words.source(path, subprocess.run(['git', 'show', BASE + ':' + path], cwd=ROOT, capture_output=True, check=True).stdout)
    # the older versions took 42, the number of the 1 key, for the 0 key; with 47 here too, the pictures can be compared
    open(f, 'wb').write(re.sub(rb'(K(?:ey)? ?== ?)42 THEN', rb'\g<1>47 THEN', t)); return f
def new(path):
    """The file of today: the one named, or, when a later round has replaced it, the newest beta version of the same program."""
    import glob, re
    q = os.path.join(ROOT, path)
    return q if os.path.exists(q) else (sorted(glob.glob(re.sub(r'_beta_ver\d+\.txt$', '_beta_ver[0-9][0-9].txt', q))) or [q])[-1]
K = lambda n: ('key', n)
T_ = lambda i: ('tap', int((i-1)*53.3+26), 230)     # soft key 1 to 6
XY = lambda x, y: ('tap', x, y)
P = lambda n: ('pick', n)
F = lambda *a: ('form', list(a))
class S(Walker):
    """one scripted session; s.pages[i] = (event about to come, texts on the screen, statements since the last event)"""
    def __init__(s, path, ev, call=None, args=(), tmax=50, pre=None, maxst=60000000, **k):
        super().__init__(path, seed=1, maxst=maxst, events=10**6, **k)
        s.tmax = tmax; s.q2 = list(ev); s.pages = []; s.said = []; s.call = call; s.args = args; s.ret = None; s.mark = 0; s.menus2 = []; s.forms2 = []; s.busy = []; s.scr = []
        if pre: pre(s)
    def page(s, ev):
        scr = list(s.cur.get('G0', [])); s.scr.append(scr); s.pages.append((ev, [i[1] for i in visible(scr)], s.nst - s.mark)); s.mark = s.nst
    def nextev(s):
        e = s.q2[0] if s.q2 else None; s.page(e)
        if e is None: raise Done()
        if e[0] not in ('key', 'tap'): raise PPLError('script: a key or a tap is wanted at line %d, the next event is %s' % (s.ln, e))
        return s.q2.pop(0)
    def b_MSGBOX(s, t, *a): s.said.append(str(t)); return 1
    def d_choose(s, title, *it):
        it = it[0] if len(it) == 1 and isinstance(it[0], list) else list(it); s.menus2.append((title, it))
        e = s.q2[0] if s.q2 else None; s.page(('menu', title))
        if e is None: raise Done()
        if e[0] != 'pick': raise PPLError('script: menu %s at line %d, the next event is %s' % (title, s.ln, e))
        s.q2.pop(0)
        if isinstance(e[1], str): return [i for i, z in enumerate(it) if e[1] in z][0] + 1
        return e[1]
    def d_input(s, vs, title, *r):
        s.forms2.append((title, r, [v[1] for v in vs])); e = s.q2[0] if s.q2 else None; s.page(('form', title)); cur = [v[1] for v in vs]
        if e is None: raise Done()
        if e[0] != 'form': raise PPLError('script: form %s at line %d, the next event is %s' % (title, s.ln, e))
        s.q2.pop(0)
        if e[1] == [None]: return 0, cur
        for i, v in enumerate(e[1]):
            if v is not None: cur[i] = v
        return 1, cur
    def go(s):
        import signal
        s.cur = {}; s.q = []; s.err = None; s.ln = 0; s.pend = None; s.pol = 0
        call = s.call or [u for u, f in s.p.funcs.items() if f[4] is True][-1]
        def al(*a): raise TimeoutError('stuck near line %d' % s.ln)
        signal.signal(signal.SIGALRM, al); signal.alarm(s.tmax)
        try: s.ret = s.ns['f_' + call.upper()](*s.args); s.ended = True
        except Done: s.ended = False
        except PPLError as x: s.err = str(x); s.ended = False
        except TimeoutError as x: s.err = str(x); s.ended = False
        finally: signal.alarm(0)
        return s
    def all(s): return [t for _, p, _ in s.pages for t in p]
    def has(s, t): return any(t in z for z in s.all())
    def lastp(s): return s.pages[-1][1]
NF = [0, 0]
def T(name, ok, detail=''):
    NF[0 if ok else 1] += 1; print(('PASS  ' if ok else 'FAIL  ') + name + (('  [' + str(detail) + ']') if detail != '' else ''))
def O(name, detail): print('      before: ' + name + '  [' + str(detail) + ']')
def end(): print('%d passed, %d failed' % tuple(NF)); sys.exit(1 if NF[1] else 0)
def widths(p, name=''):
    "the texts of a session that pass the right edge at the calculator's glyph widths"
    out = set()
    for scr in p.scr:
        for b in overs(scr): out.add(b)
    return sorted(out)
