"""kit_lab.py -- what the standard tests of CentralLimit, DiceLab, TankLab, BenfordLab, StudRange and the three casino games share.
    L = Lab(path, 'DICELAB', quiet=('dzManyRun',))     one program, read once and run as often as wanted from a clean start
    r = L.run([K(30), S(6), P(4)], seed=3)             a scripted session; r.G globals, r.msgs, r.ret, r.err; txt(r), last(r), find(r, 'x')
    C.ok(name, good, detail)                           one PASS or FAIL line
L.run(..., prec=True) rounds every result to the 12 digits that the calculator keeps.  The runner is a simulation on a PC."""
import os, sys, re, copy, math, signal
from types import SimpleNamespace as NS
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..')) + '/'
sys.path.insert(0, os.path.join(REPO, 'verify', 'round105', 'test'))
import ppl
from ppl2 import Prog, PPLError, visible, overs, Done
from ppl import tw
class C:
    n = bad = 0
    @classmethod
    def ok(c, name, good, detail=''):
        c.n += 1; c.bad += not good; print('%s  %s%s' % ('PASS' if good else 'FAIL', name, '  [%s]' % str(detail)[:300] if detail != '' else ''))
        return good
    @classmethod
    def end(c): print('%d checks, %d failed' % (c.n, c.bad)); sys.exit(1 if c.bad else 0)
K = lambda n: ('key', n); P = lambda n: ('pick', n); F = lambda *a: ('form', list(a)); CANCEL = ('form', None); NOPICK = ('pick', 0)
S = lambda n: ('tap', int((n - 1) * 53.4 + 20), 230); TAP = lambda x, y: ('tap', x, y)
def _late(*a): raise SystemExit("STOP: a scripted session did not end within its time")
signal.signal(signal.SIGALRM, _late)
class LProg(Prog):
    busy = 0; esc = 0
    def nextev(s): return s.q.pop(0) if s.q else None
    def getkey(s):
        if s.busy:
            s.looks += 1
            return 4 if s.esc and s.looks == s.esc else -1
        return super().getkey()
    def mouse(s): return [[], []] if s.busy else super().mouse()
class Lab:
    def __init__(s, path, call, quiet=(), patch=None):
        s.p = LProg(path if path.startswith('/') else REPO + path); s.call = call; s.G0 = copy.deepcopy(s.p.G); s.n = 0; s.lay = {}
        for q in quiet: s.wrap(q, lambda f, *a: s.quietly(f, *a))
    def quietly(s, f, *a):
        s.p.busy += 1; s.p.looks = 0
        try: return f(*a)
        finally: s.p.busy -= 1
    def wrap(s, name, g):
        f = s.p.ns['f_' + name.upper()]; s.p.ns['f_' + name.upper()] = lambda *a: g(f, *a); return f
    def f(s, name, *a): return s.p.ns['f_' + name.upper()](*a)
    def fresh(s, seed=1, init=None):
        p = s.p; p.G = copy.deepcopy(s.G0); p.rng.seed(seed); p.cur = {'G%d' % i: [] for i in range(1, 10)}; p.q = []; p.screens = []; p.msgs = []; p.forms = []; p.prints = []
        p.ln = 0; p.polled = 0; p.stale = []; p.down = False; p.busy = 0; p.esc = 0; p.looks = 0; p.nst = p.fst = 0; p.err = None; p.H = {}; p.prec = False
        if init: s.f(init)
        return p
    def run(s, ev, seed=1, H=None, esc=0, prec=False, tmax=150):
        p = s.fresh(seed); p.esc = esc; p.prec = prec; s.n += 1
        if H: p.H.update(copy.deepcopy(H))
        signal.alarm(tmax); p.run(ev, s.call); signal.alarm(0)
        for _, scr, _ in p.screens:
            for b in overs(scr): s.lay.setdefault(b, str(ev)[:200])
        r = NS(screens=p.screens, msgs=p.msgs, forms=p.forms, G=dict(p.G), H=p.H, ret=getattr(p, 'ret', None) if p.ended else None, err=p.err, ended=p.ended, left=list(p.q)); return r
    def draw(s, name, *a):
        "calls a routine that draws, and gives the texts it left on G0 (or G1)"
        s.f(name, *a); g = s.p.cur.get('G0') or s.p.cur.get('G1'); return [t[1] for t in visible(g)]
mi = lambda t: re.sub('(?<![a-z])-', '\u2212', t)       # a hyphen before a number and a minus sign count as the same sign here
def txt(r, i=-1): return [t[1] for t in visible(r.screens[i][1])]
def pages(r): return [i for i, s in enumerate(r.screens) if not s[0].startswith(('CHOOSE', 'INPUT', 'MSGBOX'))]
def last(r): return txt(r, pages(r)[-1])
def find(r, w, i=None): return [t for j in (pages(r) if i is None else [i]) for t in txt(r, j) if w in t]
def refusals(L, name, open_, base, bad, want, state, back, rback=None, shut=None):
    """each unusual number in one field of a form: refused with a sentence that holds `want` (the allowed numbers), nothing changed.
    bad: {field: (list of numbers, words of the refusal)}"""
    rback = back if rback is None else rback          # the events after a refusal, where they are others than after a result
    s0 = state(L.run(open_ + [CANCEL] + (shut or rback)))      # shut: the events after a form left with Esc, where they are others
    n = 0
    for fld, (vals, words) in bad.items():
        for v in vals:
            q = list(base); q[fld] = v; r = L.run(open_ + [('form', q)] + rback); n += 1
            good = not r.err and not r.left and len(r.msgs) == 1 and all(w in r.msgs[0] for w in words) and state(r) == s0
            C.ok('%s, field %d typed %s: refused, nothing changed' % (name, fld + 1, v), good, (r.msgs or [r.err])[0])
    for fld in range(len(base)):
        q = [None] * len(base); q[fld] = [1, 2]; r = L.run(open_ + [('form', q)] + back); n += 1
        C.ok('%s, field %d: a list is not taken by the number field, and the old number stands' % (name, fld + 1), not r.err and r.msgs[:1] == ['(field refused a list)'], r.err or '')
    return n
def half(x, d):
    "x rounded half up to d decimals, as the screens round"
    q = 10 ** d; return math.floor(abs(x) * q + .5 + 1e-9) / q * (1 if x >= 0 else -1)
def fx(x, d): return '{:,.{}f}'.format(half(x, d), d).replace('-', '\u2212')
