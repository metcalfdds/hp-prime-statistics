"""kit_once.py -- the standard's tests of DataLoad, FitCheck and StatDist: the scripted sessions of verify/round105/test/fin5.py with a
program loaded once and run many times (each run starts as from the Program Catalog), 12-digit arithmetic, and every page checked
for text past an edge."""
import os, sys, math, re, copy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round105', 'test'))
import fin5
from fin5 import K, P, F, XY, T_, new, ROOT, visible, overs, tw, Mat, T, NF, G1
def _string(s, x, *a):
    """STRING as the calculator writes it (docs/lessons-learned, section 3): in mode 2 a number of 1E12 or more, or one that is not 0
    and below 10^-d, comes out as 1.50\u1d0720, and no number has more than 12 figures; mode 3 is always in that form."""
    if isinstance(x, (str, list)) or len(a) < 2 or a[0] not in (2, 3): return fin5.ppl2.fmt(x, *a[:2])
    d = int(a[1])
    if d > 12 or d < 0: raise fin5.PPLError('line %d: STRING with %d decimals' % (s.ln, d))
    if a[0] == 3 or x and (abs(x) >= 1e12 or abs(x) < 10.0 ** -d * (1 - 1e-9)):
        m, e = ('%.*e' % (d, x)).split('e'); return m + '\u1d07' + str(int(e))
    n = len(str(int(abs(x)))) if abs(x) >= 1 else 0; k = min(d, 12 - n) if n else d
    return '%.*f' % (max(0, k), x)
fin5.Prog.b_STRING = _string
ESC, ENT, NO = K(4), K(30), F(None)              # NO: a form left by Cancel; P(0): a menu left by Cancel
class Sess(fin5.S):
    "events are counted again after every menu, form and box, so that none is read by the emptying of the keys"
    def d_choose(s, *a): r = super().d_choose(*a); s.pol = 0; return r
    def d_input(s, *a): r = super().d_input(*a); s.pol = 0; return r
    def b_MSGBOX(s, *a): s.pol = 0; return super().b_MSGBOX(*a)
class Once:
    def __init__(s, path):
        s.p = Sess(path, [], prec=True); s.p.cur = {}; s.p.q = []; s.G0 = {a: s.p.cp(b) for a, b in s.p.G.items()}; s.n = 0; s.bad = []
    def run(s, ev, H=None, call=None, args=(), keep=False, seed=1, tmax=400, pre=None):
        p = s.p; s.n += 1
        if not keep: p.G.update({a: p.cp(b) for a, b in s.G0.items()}); p.H.clear()
        for a, b in (H or {}).items(): p.H[a] = p.cp(b)
        p.q2 = list(ev); p.pages = []; p.said = []; p.menus2 = []; p.forms2 = []; p.scr = []; p.prints = []; p.nst = p.ticks = p.pol = p.mark = 0; p.pend = None
        p.tmax = tmax; p.ret = None; p.call = call; p.args = args; p.rng.seed(seed); p.w.seed(seed)
        if pre: pre(p)
        try: p.go()
        except Exception as x: p.err = 'the runner stopped: %s: %s at line %d' % (type(x).__name__, x, p.ln)
        q = copy.copy(p); q.G = dict(p.G); q.H = dict(p.H)
        q.edge = sorted({b for z in p.scr for b in overs(z)}); q.ok = not p.err and not q.edge
        q.why = p.err or q.edge[:2] or ''
        if not q.ok: s.bad.append((q.why, ev))
        return q
def end(n): print('entries tried: %d' % n); fin5.end()
