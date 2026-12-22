"""kit_sess.py -- the standard's tests of TTestLab, TTestLabG, ResampLab and RankLab: the scripted sessions of
verify/round105/test/sess5.py with the program loaded once and run many times, arithmetic of 12 digits as on the calculator, and
reference distributions worked out here by numerical integration (numpy), apart from those of the runner."""
import os, sys, glob, math, re, copy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round105', 'test'))
import sess5, numpy as np
from sess5 import S as _S, K, P, F, XY, SK, ROOT, pg, visible, overs, tw
ESC, ENT, LF, RT, UP, DN, PLUS, MINUS = K(4), K(30), K(7), K(8), K(2), K(12), K(50), K(45)
NO = F(None)                                             # a form left by Cancel; P(0) is a menu left by Cancel
def latest(name): return sorted(glob.glob(os.path.join(ROOT, 'programs', name + '_beta_ver*.txt')))[-1]
class _T(_S):
    loose = None
    def d_input(s, vs, title, *r):
        if s.loose is not None and any(not v[2] for v in vs): s.loose.add(title)
        return super().d_input(vs, title, *r)
class Lab:
    "one program, loaded once; run(events) plays a session from the Program Catalog and gives the session with its pages, boxes and forms"
    def __init__(s, name, **k):
        s.p = _T(latest(name), [], prec=True, **k); s.loose = s.p.loose = set(); s.p.cur = {}; s.p.q = []; s.G0 = {a: s.p.cp(b) for a, b in s.p.G.items()}; s.n = 0; s.bad = []
    def run(s, ev, H=None, keep=False, pre=None, tmax=20, seed=1):
        p = s.p; s.n += 1
        if not keep: p.G.update({a: p.cp(b) for a, b in s.G0.items()}); p.H.clear()
        for a, b in (H or {}).items(): p.H[a] = p.cp(b)
        p.q2 = list(ev); p.pages = []; p.said = []; p.menus2 = []; p.forms2 = []; p.scr = []; p.busy = []; p.prints = []; p.nst = p.ticks = p.pol = p.mark = 0; p.pend = None
        p.tmax = tmax; p.ret = None; p.rng.seed(seed); p.w.seed(seed)
        if pre: pre(p)
        p.go()
        if p.err: s.bad.append(('stop', p.err, ev))
        for z in p.scr:
            for b in overs(z): s.bad.append(('edge', b, ev))
        for t, r, _ in p.forms2:
            if any(w > 299.5 for w in [tw(str(h), 1) for h in (r[1] if len(r) > 1 and isinstance(r[1], list) else [])]): s.bad.append(('help line', t))
        q = copy.copy(p); q.G = dict(p.G); return q        # a copy: the next run does not change it
class Tally:
    "PASS and FAIL lines; n = the entries that a line stands for"
    ok_ = bad = tried = 0
    def ok(s, name, c, note='', n=1):
        s.tried += n; s.ok_ += bool(c); s.bad += not c; print(('PASS  ' if c else 'FAIL  ') + name + (('  [' + str(note)[:int(os.environ.get('LONG', 400))] + ']') if note != '' else ''))
    def end(s): print('%d passed, %d failed, %d entries tried' % (s.ok_, s.bad, s.tried)); sys.exit(1 if s.bad else 0)
# ---- reference distributions: Gauss-Legendre over panels
_x, _w = np.polynomial.legendre.leggauss(40)
def integ(f, a, b, m=40):
    e = np.linspace(a, b, m + 1); h = (e[1:] - e[:-1]) / 2; c = (e[1:] + e[:-1]) / 2
    return float(np.sum(f((c[:, None] + h[:, None] * _x[None, :])) * _w[None, :] * h[:, None]))
def ttail(df, t):
    "P(T > t); T = sqrt(df) tan(a), the density in a is cos(a)^(df-1).  R: pt(2.1, 18, lower=FALSE) = 0.025045203 (checked below)"
    if t < 0: return 1 - ttail(df, -t)
    a = math.atan(t / math.sqrt(df)); b = min(math.pi / 2, a + 45 / math.sqrt(df)) if df > 30 else math.pi / 2
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(math.pi)
    return c * integ(lambda u: np.exp((df - 1) * np.log(np.maximum(np.cos(u), 1e-300))), a, b)
def ztail(z): return 0.5 * math.erfc(z / math.sqrt(2))
def inv(tail, p, lo=0.0, hi=1.0):
    while tail(hi) > p: hi *= 2
    for _ in range(80):
        m = (lo + hi) / 2
        if tail(m) > p: lo = m
        else: hi = m
    return (lo + hi) / 2
assert abs(ttail(18, 2.1) - 0.025045203) < 1e-8 and abs(ttail(1, 1) - .25) < 1e-12 and abs(ttail(19998, 1.96) - 0.025004828) < 1e-8      # from R: pt(2.1,18,lower=FALSE), pt(1.96,19998,lower=FALSE)
# ---- the arithmetic on a page, done again with the numbers shown
def val(t):
    "the value of a piece of a worked line, None when it holds letters"
    q = t.replace(',', '').replace('−', '-').replace('×', '*').replace('²', '**2').replace('[', '(').replace(']', ')').strip().rstrip('.')
    q = re.sub(r'√(\d[\d.]*(?:E-?\d+)?)', r'math.sqrt(\1)', q).replace('√', 'math.sqrt'); q = re.sub(r'(\))\s*(\d|math)', r'\1*\2', q)
    if not q or re.search(r'[^\d.+\-*/() Eahmqrst]', q) or re.search(r'(?<!m)a(?!th)', q): return None
    try: return float(eval(q, {'math': math}))
    except ZeroDivisionError: return float('nan')
    except Exception: return None
def unit(t):
    "one unit of the last digit of a number as it is written"
    m = re.fullmatch(r'\(?-?([\d]+)(?:\.(\d+))?(?:E(-?\d+))?\)?', t.replace(',', '').replace('−', '-').strip().rstrip('.')); return 10.0 ** (int(m.group(3) or 0) - len(m.group(2) or '')) if m else None
def chains(lines):
    "worked lines joined: a line that starts with '=', '×' or '/' goes on with the one before"
    out = []
    for t in lines:
        if re.match(r'\s*[=×/]', t) and out: out[-1] += ' ' + t.strip()
        else: out.append(t)
    return out
def wrong(lines):
    "each 'A = B' of the lines whose A, worked out from the numbers shown, is not B to the digits shown"
    bad = []; n = 0
    for c in chains(lines):
        ps = re.split(r'(?<![<>≠])=', c.replace(',  ', ' ; ').split(' ; ')[0] if ' ; ' in c.replace(',  ', ' ; ') else c)
        v = [(val(z), z) for z in ps]
        for (a, x), (b, y) in zip(v, v[1:]):
            if a is None or b is None: continue
            u = unit(y); n += 1
            if u is None: u = max(abs(b) * 1e-3, 1e-12)
            if not abs(a - b) <= 0.5000001 * u + 1e-9 * abs(a): bad.append((x.strip(), y.strip(), a))
    wrong.n += n
    return bad
wrong.n = 0
def num(t): return float(t.replace(',', '').replace('−', '-').replace('±', ''))
