"""test_ScatterLab.py -- the four-point standard (verify/standard/README.md) for ScatterLab.

    python3 verify/standard/tests/test_ScatterLab.py            the version in the working tree
    python3 verify/standard/tests/test_ScatterLab.py FILE       another version

Points go in through C1 and C2, the form, taps, drags and arrow keys, on the screens of the runner in verify/round105/test. Every number
beside the plot, in the notes, on the inference page and on the page of the normal equations is read back and compared with exact
fractions (Python's Fraction), t tails from the closed form for whole df, and R 4 (the calls are beside the numbers).
The sets also run with every step rounded to 12 digits, as the calculator does ("12 digits"). The CAS does not run here."""
import os, sys, re, math, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'round105', 'test'))
from sess5 import *
FILE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else new('programs/ScatterLab_beta_ver11.txt')
E, X, PLUS, MINUS, UP, DOWN, LEFT, RIGHT, ZERO = K(30), K(4), K(50), K(45), K(2), K(12), K(7), K(8), K(47)
XB = chr(57344); QU = [E, P('Quit')]; TRIED = [0]
class S(S):
    "a tap is one MOUSE reading; the next readings say that the finger is up, or give the places in s.drag"
    def __init__(s, *a, drag=None, **k): super().__init__(*a, **k); s.dr = list(drag or []); s.inh = None
    def enter(s, n):
        if n == 'slDragPt' or n == 'slDragH': s.inh = list(s.dr.pop(0)) if s.dr else []
        if n == 'slDrain': s.inh = None
        super().enter(n)
    def poll(s, k):
        if s.inh is not None:
            if k == 'key': return None
            return ('tap',) + tuple(s.inh.pop(0)) if s.inh else None
        return super().poll(k)
def go(ev, C=None, leave=True, **k):
    TRIED[0] += 1; p = S(FILE, ev, pre=lambda s: s.H.update({a: list(b) if isinstance(b, list) else b for a, b in (C or {}).items()}), **k).go()
    # beta ver05: the last Esc asks before it drops points of the student's own; this session then answers "Quit"
    if leave and not p.ended and ev[-1] == X and p.menus2 and p.menus2[-1][0] == 'Quit ScatterLab?':
        p = go(list(ev) + [P('Quit: lose')], C, leave=False, **k)
        if p.pages[-1][1] == p.pages[-2][1]: p.pages.pop()          # the page behind the menu is the last one again
    return p
def pts(l): return [z for x, y in l for z in (E, P('Type a point'), F(x, y))]
# ---------------------------------------------------------------- the right answers
def tcdf_(n, t):
    "Student's t for whole df: the finite sums of Abramowitz and Stegun 26.7.3 and 26.7.4 give P(|T| < t)"
    th = math.atan(abs(t) / math.sqrt(n)); c = math.cos(th); s = math.sin(th)
    if n % 2:
        a = th; term = c; tot = 0.0; k = 1
        while k <= n - 2: tot += term; term *= c * c * (k + 1) / (k + 2); k += 2
        a = 2 / math.pi * (th + s * tot)
    else:
        term = 1.0; tot = 0.0; k = 0
        while k <= n - 2: tot += term; term *= c * c * (k + 1) / (k + 2); k += 2
        a = s * tot
    return (1 + a) / 2 if t >= 0 else (1 - a) / 2
def tcrit(n, p):
    lo, hi = 0.0, 1e4
    for _ in range(200):
        m = (lo + hi) / 2
        if tcdf_(n, m) < p: lo = m
        else: hi = m
    return lo
def fup(d1, d2, f):
    "P(F > f), by Simpson's rule on the beta density after x = sin(a)^2 (no series shared with the runner)"
    if f <= 0: return 1.0
    lc = math.lgamma((d1 + d2) / 2) - math.lgamma(d1 / 2) - math.lgamma(d2 / 2) + math.log(2); a0 = math.asin(math.sqrt(d1 * f / (d1 * f + d2))); n = 2000; h = (math.pi / 2 - a0) / n
    g = lambda a: math.exp(lc) * math.sin(a) ** (d1 - 1) * max(0.0, math.cos(a)) ** (d2 - 1)
    return h / 3 * sum(g(a0 + i * h) * (1 if i in (0, n) else 4 if i % 2 else 2) for i in range(n + 1))
class Ref:
    def __init__(s, cols, y):
        F_ = lambda v: Fr(str(v)); y = [F_(v) for v in y]; n = len(y); A = [[Fr(1)] + [c[i] for c in cols] for i in range(n)]; p = len(A[0])
        M = [[sum(A[i][j] * A[i][k] for i in range(n)) for k in range(p)] + [Fr(int(j == k)) for k in range(p)] for j in range(p)]
        for j in range(p):
            q = next((r for r in range(j, p) if M[r][j] != 0), None)
            if q is None: s.sing = True; return
            M[j], M[q] = M[q], M[j]; z = M[j][j]; M[j] = [v / z for v in M[j]]
            for r in range(p):
                if r != j and M[r][j] != 0: z = M[r][j]; M[r] = [a - z * b for a, b in zip(M[r], M[j])]
        s.sing = False; I = [r[p:] for r in M]; Xy = [sum(A[i][j] * y[i] for i in range(n)) for j in range(p)]
        s.b = [sum(I[j][k] * Xy[k] for k in range(p)) for j in range(p)]; s.fit = [sum(a * b for a, b in zip(r, s.b)) for r in A]; s.res = [a - b for a, b in zip(y, s.fit)]
        s.sse = sum(r * r for r in s.res); m = sum(y) / n; s.sst = sum((v - m) ** 2 for v in y); s.ssr = s.sst - s.sse; s.n = n; s.p = p; s.df = n - p; s.I = I; s.y = y; s.A = A
        s.h = [s.lev(r) for r in A]; s.perf = s.sse == 0; s.s = math.sqrt(s.sse / s.df); s.r2 = float(s.ssr / s.sst) if s.sst else 0.0
        s.se = [math.sqrt(s.sse / s.df * I[j][j]) for j in range(p)]; s.t = [float(b) / e if e else 0 for b, e in zip(s.b, s.se)]; s.F = float((s.ssr / (p - 1)) / (s.sse / s.df)) if not s.perf else 0
    def lev(s, r): return sum(r[j] * s.I[j][k] * r[k] for j in range(s.p) for k in range(s.p))
    def cook(s, i): return float(s.res[i] ** 2 * s.h[i] / (s.p * s.sse / s.df * (1 - s.h[i]) ** 2))
    def at(s, r, lv):
        f = float(sum(a * b for a, b in zip(r, s.b))); h = float(s.lev(r)); tc = tcrit(s.df, (.95, .975, .995)[lv - 1]); return f, tc * s.s * math.sqrt(h), tc * s.s * math.sqrt(1 + h)
def powers(x, d): x = [Fr(str(v)) for v in x]; return [[v ** k for v in x] for k in range(1, d + 1)]
# ---------------------------------------------------------------- numbers read from the screen
NUM = r'-?\d[\d,]*(?:\.\d+)?(?:E[+-]?\d+)?'
def val(t):
    "a printed number and half a unit of its last digit"
    t = t.replace(',', ''); m, _, e = t.partition('E'); d = len(m.partition('.')[2]); return float(m) * 10.0 ** int(e or 0), .5 * 10.0 ** (int(e or 0) - d)
def near(t, v):
    v = float(v); a, u = val(t); return abs(a - v) <= u * (1 + 1e-6) + abs(v) * 1e-10 and not (a == 0 and v != 0) and not (v == 0 and a != 0)
def nearr(t, v):
    "r and r squared: rounding may give 0.000, but 1.000 is for exactly 1"
    v = float(v); a, u = val(t); return abs(a - v) <= u * 1.0001 + 1e-9 and (abs(a) != 1 or abs(v) == 1)
def rd(rx, page):
    for t in page:
        m = re.search(rx, t)
        if m: return m.group(1)
    return None
class Bad(list):
    def ck(s, ok, *w): s.n = getattr(s, 'n', 0) + 1; (None if ok else s.append(' '.join(map(str, w))))
def wd(p): return sorted({'cut or past the edge: %s' % i[1] for s in p.scr for i in visible(s) if str(i[1]).strip() and ((i[6] and tw(i[1], i[4]) > i[6] + 2) or i[2] + tw(i[1], i[4]) > 321)})
widths = wd
def report(name, p, b): T(name, p.err is None and not b and not widths(p), p.err or (b[:3] if b else '') or widths(p) or '%d numbers and sentences read' % getattr(b, 'n', 0))
R_ = lambda r: math.copysign(math.sqrt(r.r2), float(r.b[1])) if r.b[1] else 0.0
def panel(b, q, r, x, y):
    n = len(x); b.ck('n = %d' % n in q, 'n'); g = lambda s: rd('^' + s + ' = (%s)$' % NUM, q)
    b.ck(near(g(XB), sum(x) / n) and near(g('ȳ'), sum(y) / n), 'means', g(XB), g('ȳ'), float(sum(x) / n), float(sum(y) / n))
    if n < 3 or len(set(x)) == 1: b.ck('need at least' in q and g('SSE') is None and g('r') is None, 'too few points', q); return
    if len(set(y)) == 1: b.ck('r undefined:' in q and 'every y equal' in q and g('r') is None, 'r is undefined', q)
    else: b.ck(nearr(g('r'), R_(r)) and nearr(g('r²'), r.r2), 'r', g('r'), g('r²'), 'is', R_(r), r.r2)
    m = [t for t in q if re.match(r'  [+-] ', t) and t.endswith(' x')][0]; s_ = m.strip()[0] + m.strip()[2:-2]; b.ck(near(g('ŷ'), r.b[0]) and near(s_.lstrip('+'), r.b[1]) and not (s_[0] == '-' and r.b[1] >= 0), 'line', g('ŷ'), m, 'is', *map(float, r.b)); b.ck(near(g('SSE'), r.sse), 'SSE', g('SSE'), 'is', float(r.sse))
def plain(v):
    "a point's own number as it should be read"
    return float(v)
def note(b, q, r, x, y, lev=0):
    m = re.search(r'^Pt (\d+) \((%s), (%s)\): resid ([+-])(%s), h = (%s)$' % ((NUM,) * 4), '\n'.join(q), re.M); b.ck(m, 'a note for the point', [t for t in q if t.startswith('Pt')])
    if not m: return
    i = int(m[1]) - 1; e = float(r.res[i]); b.ck(val(m[2])[0] == plain(x[i]) and val(m[3])[0] == plain(y[i]), 'point', i + 1, m[2], m[3], 'is', float(x[i]), float(y[i])); b.ck(near(m[5], abs(e)) and (m[4] == '+') == (e >= 0), 'residual', m[4] + m[5], 'is', e); h = float(r.h[i]); b.ck(near(m[6], h), 'h', m[6], 'is', h)
    if lev:
        t = q[-1]; n = len(x); hh = round(h + 1e-12, 3); nearx = (x[i] - sum(x) / n) ** 2 <= sum((v - sum(x) / n) ** 2 for v in x) / n / 4
        if 'Near' in t: b.ck('by 1/n of its move' in t and 'barely moves' not in t, 'a point near the mean moves the line by 1/n of its own move', t)
        w = 'High leverage' if hh > 4 / n or hh >= .5 else 'Near' if nearx else 'above the average' if hh > 2 / n else 'Low leverage'; b.ck(w in t, 'leverage note', t, 'for h', h, 'of n', n)
def rng(t): a, u = val(t); return a - u, a + u
def inrange(t, lo, hi): a, u = val(t); return lo - u * 1.001 <= a <= hi + u * 1.001
def infer(b, q, r, x, y):
    al = '\n'.join(q); n = len(x); df = n - 2; m = re.match(r'ŷ = (%s) ([+-]) (%s) x' % (NUM, NUM), q[1]); b.ck(m and near(m[1], r.b[0]) and near(m[3], abs(r.b[1])) and (m[2] == '+') == (r.b[1] >= 0), 'equation', q[1])
    if r.perf: b.ck('Every point is on the line, to 12 digits' in al and 't = ' not in al, 'a perfect line has no test', q[2:]); return
    se = r.se[1]; s = r.s; t = r.t[1]; pv = 2 * tcdf_(df, -abs(t)); tc = tcrit(df, .975); B = float(r.b[1])
    m = re.search(r'^s = (?:.*/%d\) = )?(%s)$' % (df, NUM), al, re.M); b.ck(m and near(m[1], s), 's', m and m[0], s); m = re.search(r'^s = √\(SSE/\(n - 2\)\) = √\((%s)/%d\) = (%s)$' % (NUM, df, NUM), al, re.M)
    if m: l, h = rng(m[1]); b.ck(inrange(m[2], math.sqrt(max(0, l) / df), math.sqrt(h / df)), 'the arithmetic of s', m[0])
    m = re.search(r'^SE\(b₁\) = (?:.* = )?(%s)$' % NUM, al, re.M); b.ck(m and near(m[1], se), 'SE', m and m[0], se); m = re.search(r'√\(Sxx\) = (%s)/√\((%s)\) = (%s)$' % (NUM, NUM, NUM), al, re.M)
    if m: a, c = rng(m[1]), rng(m[2]); b.ck(inrange(m[3], a[0] / math.sqrt(c[1]), a[1] / math.sqrt(max(c[0], 1e-300))), 'the arithmetic of SE', m[0])
    m = re.search(r'^t = (?:.* = )?(%s)$' % NUM, al, re.M); b.ck(m and near(m[1], t), 't', m and m[0], t); m = re.search(r'SE\(b₁\) = (%s)/(%s) = (%s)$' % (NUM, NUM, NUM), al, re.M)
    if m and '^t' and abs(t) > 1e-6: a, c = rng(m[1]), rng(m[2]); z = [i / j for i in a for j in c if j]; b.ck(inrange(m[3], min(z), max(z)), 'the arithmetic of t', m[0])
    m = re.search(r'^p (= [01]\.\d{3}|< 0\.001) \(two-tailed, df = %d\)$' % df, al, re.M); b.ck(m and (pv < .001 if m[1][0] == '<' else abs(float(m[1][2:]) - pv) <= .00051), 'p', m and m[0], pv)
    m = re.search(r'(%s) to (%s)$' % (NUM, NUM), [t_ for t_ in q if ' to ' in t_ and 'ρ' not in t_ and 'tends' not in t_][0]); b.ck(near(m[1], B - tc * se) and near(m[2], B + tc * se), 'interval', m[0], B - tc * se, B + tc * se); b.ck('t crit = %.3f)' % tc in al, 't crit', tc)
    rej = pv < .05; b.ck(('reject H₀.  The interval leaves 0 out.' in al and 'do not reject' not in al) if rej else ('do not reject H₀.  The interval holds 0.' in al), 'decision', pv); b.ck((B - tc * se > 0 or B + tc * se < 0) == rej, 'the interval agrees with the test')
    b.ck(('y tends to %s as x rises.' % ('rise' if B > 0 else 'fall') in al) if rej else ('do not show a clear straight-line relation' in al), 'the sentence', pv); b.ck('clearly not 0' not in al, '"clearly not 0" beside p =', '%.3f' % pv)
    m = re.search(r'^r = (%s)\.  The' % NUM, al, re.M); b.ck(m and nearr(m[1], R_(r)) or not m and 'The test of ρ = 0 gives the same t and p.' in q and abs(R_(r)) > .9999, 'r', m and m[0], R_(r)); m = re.search(r'interval for ρ: (%s) to (%s)' % (NUM, NUM), al)
    if n < 4: b.ck(m is None and 'needs at least 4 points' in al, 'rho with 3 points')
    elif 1 - abs(R_(r)) > 1e-9: z = math.atanh(R_(r)); w = 1.959963984540054 / math.sqrt(n - 3); b.ck(m and nearr(m[1], math.tanh(z - w)) and nearr(m[2], math.tanh(z + w)), 'interval for rho', m and m[0], math.tanh(z - w), math.tanh(z + w))
def axes(b, scr, G):
    "each mark's label, with the unit at the axis, is the value where the mark stands; no two marks share a label"
    TT = [i for i in scr if i[0] == 'T']; nt = {}
    for i in TT:
        m = re.match(r'^(?:([xy]) = (%s) \+ label ?)?(?:×1.?(-?\d+))?$' % NUM, str(i[1]))
        if m and str(i[1]) and ('×1' in str(i[1]) or 'label' in str(i[1])): nt['y' if i[3] < 100 else 'x'] = (val(m[2])[0] if m[2] else 0, int(re.search(r'×1\D?(-?\d+)$', i[1])[1]) if '×1' in i[1] else 0)
    for ax in 'xy':
        o, e = nt.get(ax, (0, 0)); L = []
        for i in TT:
            if not re.fullmatch(NUM, str(i[1])) or i[4] != 1: continue
            if ax == 'x' and i[3] == 179: L.append((i[1], (i[2] + 3 * len(i[1]) - 30) / 192 * (G['SLXHI'] - G['SLXLO']) + G['SLXLO'], (G['SLXHI'] - G['SLXLO']) / 192))
            if ax == 'y' and i[2] < 30 and i[3] < 176: L.append((i[1], (176 - i[3] - 5) / 156 * (G['SLYHI'] - G['SLYLO']) + G['SLYLO'], (G['SLYHI'] - G['SLYLO']) / 156))
        b.ck(len(L) >= 2 and len({t for t, _, _ in L}) == len(L), 'marks of', ax, [t for t, _, _ in L]); b.ck(all(abs(val(t)[0] * 10.0 ** e + o - v) <= 1.01 * u for t, v, u in L), 'a label of', ax, 'is not the value at its mark', [(t, v) for t, v, _ in L][:3], nt.get(ax))
def bands(b, scr, r, G):
    col = {}
    for i in scr:
        if i[0] == 'P': col.setdefault(i[3], []).append((i[1], i[2]))
    X0, X1, Y0, Y1 = G['SLXLO'], G['SLXHI'], G['SLYLO'], G['SLYHI']; tc = tcrit(r.df, .975); n = 0; xb = sum(v[1] for v in r.A) / r.n; sxx = sum((v[1] - xb) ** 2 for v in r.A)
    for c, one in ((G['SLBLUE'], 0), (G['SLORNG'], 1)):
        for px, py in col.get(c, []):
            x = X0 + (px - 30) / 192 * (X1 - X0); f = float(r.b[0]) + float(r.b[1]) * x; w = tc * r.s * math.sqrt(one + 1 / r.n + (x - float(xb)) ** 2 / float(sxx)); n += 1; b.ck(min(abs(176 - (v - Y0) / (Y1 - Y0) * 156 - py) for v in (f - w, f + w)) <= .51, 'band', one, px, py)
    return n
def decimal(b, q, x, y, r):
    "the page of the normal equations"
    al = '\n'.join(q); eq = [t for t in q if re.match(r'  %s a \+ ' % NUM, t)]; n = len(x); S1 = [(n, sum(x), sum(y)), (sum(x), sum(v * v for v in x), sum(a * c for a, c in zip(x, y)))]
    for t, w in zip(eq, S1): m = re.match(r'  (%s) a \+ (%s) b = (%s)$' % ((NUM,) * 3), t); b.ck(m and all(near(a, v) or val(a)[0] == float('%.12g' % float(v)) for a, v in zip(m.groups(), w)), 'normal equations', t, [float(v) for v in w])
    m = re.search(r'  b = (%s),  a = (%s)$' % (NUM, NUM), al, re.M); b.ck(len(eq) == 2 and m and near(m[1], r.b[1]) and near(m[2], r.b[0]), 'solution', m and m[0], *map(float, r.b))
LOAD = [SK(5), P('Load')]
def full(name, x, y, prec=False, bd=True):
    n = len(x); xf = [Fr(str(v)) for v in x]; yf = [Fr(str(v)) for v in y]; ok = n >= 3 and len(set(xf)) > 1
    r = Ref([xf], yf) if ok else None; ev = LOAD + [PLUS] * n + ([E, P('Bands'), K(20), E, P('Inference'), K(20), E, P('Least squares'), K(20)] if ok else []) + QU
    p = go(ev, {'C1': x, 'C2': y}, prec=prec); b = Bad()
    if p.err or p.said: b.append('%s %s' % (p.err, p.said)); return report(name, p, b)
    for (e_, q, _), sc in list(zip(p.pages, p.scr))[2:]:
        if not q: continue
        if q[0].startswith('From Statistics 2Var'): panel(b, q, r, xf, yf); axes(b, sc, p.G); (note(b, q, r, xf, yf) if any(t.startswith('Pt ') for t in q) else None); (bands(b, sc, r, p.G) if bd and ok and not r.perf else None)
        elif q[0].startswith('Inference'): infer(b, q, r, xf, yf)
        elif q[0].startswith('Least squares'): decimal(b, q, xf, yf, r)
    g = p.G; hv = lambda k: p.H.get(k, g.get(k))
    if ok: b.ck(all(abs(hv(k) - float(v)) <= 1e-6 * abs(float(v)) + 1e-12 * max(map(abs, yf)) for k, v in (('SL_B0', r.b[0]), ('SL_B1', r.b[1]), ('SL_SSE', r.sse), ('SL_SEB', r.se[1]))) and hv('SL_N') == n, 'the numbers left in Home')
    m = p.ret or ''; b.ck((('r undefined' in m) == (len(set(yf)) == 1) and near(re.search('SSE = (%s)$' % NUM, m)[1], r.sse) and ('r = ' not in m or nearr(re.search('r = (%s),' % NUM, m)[1], R_(r)))) if ok else 'no line' in m, 'the returned text', m); report(name + (', 12 digits' if prec else ''), p, b)
seq = lambda n: list(range(1, n + 1)); q_ = random.Random(4)
SETS = [('3 points, the fewest', [1, 2, 4], [2, 3, 7]), ('4 points', [1, 2, 3, 5], [1, 5, 2, 9]), ('a line with no scatter', seq(6), [2 * v + 1 for v in seq(6)]), ('a falling line through 0 with no scatter', seq(5), [round(-.3 * v, 1) for v in seq(5)]), ('no scatter, values of 1,000,000', [1000000 + v for v in seq(5)], [1000000 + 3 * v for v in seq(5)]),
  ('a slope of exactly 0', seq(5), [2, 1, 3, 1, 2]), ('every y equal', seq(5), [3.3] * 5), ('every y 0', seq(5), [0] * 5), ('every x equal', [2.5] * 4, [1, 2, 3, 4]), ('all points in one place', [2, 2, 2], [3, 3, 3]), ('1 point', [4], [5]), ('2 points', [1, 2], [3, 5]), ('a constant of exactly 0', [1, 2, 3], [1, 1, 4]), ('means of exactly 0', [-.3, .1, .2], [-.7, .3, .4]), ('ties in x', [1, 1, 2, 2, 3, 3], [2, 4, 3, 8, 7, 9]), ('two values of x, 3 points', [1, 1, 2], [2, 4, 3]), ('ties in y', seq(6), [3, 3, 3, 8, 8, 8]),
  ('one far-out x', [1, 2, 3, 4, 5, 1000], [2, 4, 3, 6, 5, 9]), ('one far-out y', seq(7), [1, 2, 3, 4, 5, 6, 1000]), ('values of 1,000,000', [1000000, 1200000, 1500000, 1700000, 2000000], [1100000, 1300000, 1250000, 1900000, 1800000]), ('values of 1,000,000 a step apart', [1000000 + v for v in seq(6)], [1000000 + v for v in (3, 1, 4, 1, 5, 9)]), ('values of 0.0001', [.0001, .0002, .0004, .0005, .0007], [.0003, .0002, .0006, .0004, .0009]), ('an SD much smaller than the mean', seq(6), [100.01, 100.03, 100.02, 100.05, 100.04, 100.06]),
  ('almost on a line: r is not 1.000', seq(6), [2.0001, 3.9999, 6.0002, 8, 10.0001, 11.9997]), ('negative numbers', [-5, -3, -2, 0, 4, 6], [-2.5, 3, -1, .5, -7, -9]), ('0 and 1 only in y', seq(8), [0, 0, 1, 0, 1, 0, 1, 1]), ('decimals of many digits', [1.23456, 2.34567, 3.45678, 7.6543], [3.14159, 2.71828, 1.41421, 1.73205]), ('large and small together', [.001, 10, 20000], [5, 5.0001, 90000]), ('the ends of the form', [-10000, 0, 10000, 5000], [10000, -10000, 0, 1])]
print('the right answers themselves, against R 4: pt(-2.2, 5), qt(.975, 7), lm(y1 ~ x1, anscombe)')
A1 = Ref([[Fr(v) for v in (10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5)]], [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]); EQ = lambda a, c: abs(a - c) <= 1e-6 * abs(c)
T('exact fractions give R\'s numbers', EQ(tcdf_(5, -2.2), .03954694895) and EQ(tcrit(7, .975), 2.364624252) and EQ(float(A1.b[1]), .5000909091) and EQ(A1.se[1], .1179055006) and EQ(A1.t[1], 4.241455289) and EQ(A1.r2, .6665424595) and EQ(2 * tcdf_(9, -A1.t[1]), .002169628873))
print('point 1 and 2. every unusual list, through C1 and C2: the panel, each point\'s note, the axes, the bands, the inference page, the normal equations, the returned text')
for prec in (False, True):
    for nm, x, y in SETS: full(nm, x, y, prec)
x = [round(q_.uniform(0, 50), 1) for _ in range(40)]; y = [round(3 + .4 * v + q_.gauss(0, 5), 1) for v in x]; full('40 points, the most', x, y)
print('point 1. C1 and C2 that cannot be used, or not all of them')
EX = [SK(5), P(1)]; same = lambda p: 'n = 16' in p.lastp() and 'SSE = 422.7' in p.lastp() and p.lastp()[0].startswith('SYNTHETIC')
for nm, C, w in [('no C1 and C2', {}, 'hold no data yet'), ('C2 empty', {'C1': [1, 2, 3]}, 'hold no data yet'), ('a word in C1', {'C1': [1, 'a', 3], 'C2': [1, 2, 3]}, 'is not a number'), ('a word first in C2', {'C1': [1, 2, 3], 'C2': ['a', 2, 3]}, 'is not a number'), ('a list in C2', {'C1': [1, 2, 3], 'C2': [1, [2, 3], 3]}, 'is not a number'), ('1E50', {'C1': [1, 2, 1e50], 'C2': [1, 2, 3]}, '50 digits or more'),
    ('x too close together', {'C1': [1, 1 + 1e-10, 1], 'C2': [1, 2, 3]}, 'too close together'), ('y too close together', {'C1': [1, 2, 3], 'C2': [10000, 10000.00001, 10000]}, 'too close together')]:
    p = go(EX + LOAD + [K(20), X], C); T(nm + ': said, and nothing is loaded', p.err is None and len(p.said) == 1 and w in p.said[0] and same(p), p.err or p.said)
p = go(LOAD + [X], {'C1': seq(6), 'C2': [1, 3, 2, 5, 4]}); T('6 numbers in C1 and 5 in C2: the pairs, and a word about the rest', p.err is None and 'n = 5' in p.lastp() and 'Loaded 5 pairs from C1 and C2.' in p.lastp() and 'C1 has 6 numbers, C2 has 5: check the pairs.' in p.lastp() and not widths(p), p.lastp()[-2:])
p = go(LOAD + [X], {'C1': seq(60), 'C2': [v * v for v in seq(60)]}); T('60 pairs: the first 40, and it is said', 'n = 40' in p.lastp() and 'Only the first 40 of 60 pairs fit here.' in p.lastp()); p = go(LOAD + [X], {'C1': seq(60), 'C2': [v * v for v in seq(45)]}); T('60 and 45: both are said', any('First 40 of 60 in C1 and 45 in C2' in t for t in p.lastp()) and not widths(p), p.lastp()[-1])
p = go(EX + [SK(5), P('Save'), SK(5), P('Clear'), SK(5), P('Load'), X]); T('saved to C1 and C2, cleared, loaded again: the same line', 'SSE = 422.7' in p.lastp() and 'n = 16' in p.lastp()); p = go([SK(5), P('Save'), X]); T('nothing to save: said', p.said == ['No points to save yet.'])
print('point 1. Type a point')
W3 = [(1, 1), (2, 3), (4, 2)]; f0 = [Fr(1), Fr(2), Fr(4)], [Fr(1), Fr(3), Fr(2)]
for x, y in [(10000, -10000), (-10000, 10000), (0, 0), (3.14159, 2.71828), (-7, .0001), (9999.9999, 5), (1, 1), (2, 2.5)]:
    p = go(pts(W3 + [(x, y)]) + [PLUS] * 4 + [X]); b = Bad(); xs, ys = f0[0] + [Fr(str(x))], f0[1] + [Fr(str(y))]; r = Ref([xs], ys); b.ck(not p.said, p.said)
    for (_, q, _), sc in list(zip(p.pages, p.scr))[-5:]: panel(b, q, r, xs, ys); note(b, q, r, xs, ys) if any(t.startswith('Pt') for t in q) else None; axes(b, sc, p.G)
    report('(%s, %s) is taken as typed' % (x, y), p, b)
for x, y in [(10000.001, 0), (-10001, 0), (0, 1e6), (0, -1e300), (1e300, 1e300)]: p = go(pts(W3) + [E, P('Type a point'), F(x, y), X]); T('(%s, %s) is refused' % (x, y), len(p.said) == 1 and 'from -10,000 to 10,000' in p.said[0] and 'not added' in p.said[0] and 'n = 3' in p.lastp(), p.said)
p = go(pts([(1, 1), (1 + 1e-10, 5)]) + [X]); T('a point too close to the others for 12 digits is refused', len(p.said) == 1 and "12 digits" in p.said[0] and 'n = 1' in p.lastp(), p.said)
src = re.sub(r'//.*', '', open(FILE, encoding='utf-8').read()); T('the form takes two real numbers, so no list gets in', re.findall(r'INPUT\((.*?), "', src) == ['{{tpX,[0]}, {tpY,[0]}}'])
x40 = [(i % 20, (i * 7) % 11) for i in range(40)]; C40 = {'C1': [a for a, _ in x40], 'C2': [c for _, c in x40]}
for nm, ev in (('Type a point', [E, P('Type a point')]), ('a tap', [XY(100, 24)]), ('Add a far-out point', [E, P(1)])): p = go(LOAD + ev + [X], C40); T('the 41st point by ' + nm + ' is refused', p.err is None and 'n = 40' in p.lastp() and any('40 points is the limit' in t for t in p.lastp() + p.said), p.said or [t for t in p.lastp() if 'limit' in t])
print('point 1. Cancel at every form and menu')
for nm, ev in [('the menu', [E, P(0)]), ('Data', [SK(5), P(0)]), ('Data from the menu', [E, P('Data'), P(0)]), ('Type a point', [E, P('Type a point'), F(None)])]: p = go(EX + [K(20)] + ev + [X]); T('Cancel at ' + nm + ': the plot is as it was', p.err is None and not p.said and p.lastp() == p.pages[2][1] or same(p) and 'r = 0.751' in p.lastp(), p.err)
print('point 1. no points, one, two: every key and menu item'); B0 = [E, P('Bands')]
for nm, l in (('no points', []), ('1 point', [(2, 3)]), ('2 points', [(2, 3), (4, 5)]), ('3 points at one x', [(2, 3), (2, 5), (2, 4)])):
    ev = pts(l) + [UP, DOWN] + ([LEFT, RIGHT] if len(l) < 3 else []) + [PLUS, MINUS, SK(3), SK(4), SK(4), ZERO, E, P('Inference'), E, P('Least squares'), E, P('Bands'), E, P('Guess'), E, P('Delete'), SK(2), XY(30, 25), K(4), E, P('Fit window'), E, P('Residuals'), X]; p = go(ev); T(nm + ': no stop, no line, and the reason', p.err is None and p.ended and 'no line (need at least 3 points with different x)' in p.ret and not widths(p) and not any(t.startswith(('r = ', 'SSE = ')) for q in p.pages for t in q[1]), p.err or p.ret)
print('point 1. Esc asks before it drops points of the student\'s own (beta ver05)')
q_ = 'Quit ScatterLab?'; T3 = pts([(1, 2), (3, 4), (6, 5)]); asked = lambda p: [m for m in p.menus2 if m[0] == q_]; V = {'C1': [1, 2, 3, 4], 'C2': [2, 1, 4, 3]}
for nm, ev, C, w in (('no points', [], None, 0), ('three typed points', T3, None, 1), ('a tapped point', [XY(100, 100)], None, 1), ('an example', [SK(5), P(1)], None, 0), ('an example with one point moved', [SK(5), P(1), PLUS, UP], None, 1), ('an example with a far-out point', [SK(5), P(2), E, P(1)], None, 1),
                     ('C1 and C2 loaded', LOAD, V, 0), ('C1 and C2 loaded, one point deleted', LOAD + [PLUS, E, P('Delete')], V, 1), ('typed points that were saved', T3 + [SK(5), P('Save')], {'C1': [], 'C2': []}, 0), ('saved, and then moved', T3 + [SK(5), P('Save'), PLUS, UP], {'C1': [], 'C2': []}, 1), ('typed and then cleared', T3 + [SK(5), P('Clear')], None, 0)):
    p = go(ev + [X], C, leave=False); T('Esc with ' + nm + (': asks' if w else ': quits at once'), p.err is None and len(asked(p)) == w and p.ended == (not w), p.err or p.menus2[-1:])
p = go(T3 + [X, P(0), X, P('Stay'), X, P('Quit: lose them')], leave=False); T('Esc or Stay in that menu keeps the points and says how to save them; Quit leaves', p.err is None and p.ended and len(asked(p)) == 3 and 'n = 3' in p.ret and 'Stay: keep my 3 points' in asked(p)[0][1] and any('Tap Data and choose Save to keep your points in C1 and C2.' in t for _, q, _ in p.pages for t in q), p.err or p.ret)
p = go(pts([(1, 2)]) + [X, P('Quit: lose it')], leave=False); T('one point is "my point"', p.ended and 'Stay: keep my point' in asked(p)[0][1])
p = go(T3 + [E, P('Quit')], leave=False); T('Quit in the menu leaves without asking', p.ended and not asked(p))
print('point 1. arrows, taps, drags')
p = go([SK(5), P(2), PLUS] + [RIGHT] * 8 + [LEFT] * 12 + [UP] * 7 + [DOWN] * 9 + [X]); b = Bad(); X1 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]; Y1 = [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]; cx, cy = 10.0, 8.04
for (e_, q, _) in p.pages[3:]:
    m = re.search(r'^Pt 1 \((%s), (%s)\)' % (NUM, NUM), '\n'.join(q), re.M); b.ck(m, 'note'); xs = [Fr(m[1])] + [Fr(v) for v in X1[1:]]; ys = [Fr(m[2])] + [Fr(str(v)) for v in Y1[1:]]; r = Ref([xs], ys); panel(b, q, r, xs, ys); note(b, q, r, xs, ys); b.ck(2 <= xs[0] <= 20 and 2 <= ys[0] <= 14, 'inside the plot', m[0])
report('point 1 of Anscombe\'s set 1 walked to every edge', p, b)
b = Bad(); p = go([XY(30, 176), XY(222, 20), XY(126, 98), XY(60, 60), X], drag=[[], [], [(127, 98), (150, 120), (221, 21)], [(60, 200), (60, 230)]])
b.ck([(p.G['SLX'][i], p.G['SLY'][i]) for i in range(p.G['SLN'])][:2] == [(0, 0), (10, 10)], 'taps in two corners', p.G['SLX'][:4], p.G['SLY'][:4]); b.ck(p.G['SLN'] == 4 and all(0 <= v <= 10 for v in p.G['SLX'][:4] + p.G['SLY'][:4]) and all(abs(v * 10 - round(v * 10)) < 1e-9 for v in p.G['SLX'][:4] + p.G['SLY'][:4]), 'rounded to one digit more than the ticks', p.G['SLX'][:4], p.G['SLY'][:4]); report('taps in the corners, drags past the edges', p, b)
print('point 2. the far-out point: what the note says about leverage')
q_ = random.Random(8)
for k in range(24):
    n = 3 + k % 10; xs = [Fr(str(round(q_.uniform(0, 10), 1))) for _ in range(n)]; ys = [Fr(str(round(q_.uniform(0, 10), 1))) for _ in range(n)]
    if len(set(xs)) < 3: continue
    p = go(LOAD + [E, P(1)] + [PLUS] * (n + 1) + [UP, X], {'C1': [float(v) for v in xs], 'C2': [float(v) for v in ys]}); b = Bad()
    for _, q, _ in p.pages[4:]:
        m = re.search(r'^Pt %d \((%s), (%s)\)' % (n + 1, NUM, NUM), '\n'.join(q), re.M); fx, fy = (Fr(str(p.G['SLX'][n])), Fr(str(p.G['SLY'][n]))) if not m else (Fr(m[1].replace(',', '')), Fr(m[2].replace(',', '')))
        if m: last = (fx, fy)
        if q is p.lastp(): xx, yy = xs + [fx], ys + [fy]; r = Ref([xx], yy); note(b, q, r, xx, yy, 1); panel(b, q, r, xx, yy)
        elif any(t.startswith('Pt ') for t in q): fy2 = [re.search(r'^Pt %d \((%s), (%s)\)' % (n + 1, NUM, NUM), '\n'.join(z), re.M) for _, z, _ in p.pages[4:-1]]; fy2 = [z for z in fy2 if z][0]; xx, yy = xs + [Fr(fy2[1].replace(',', ''))], ys + [Fr(fy2[2].replace(',', ''))]; note(b, q, Ref([xx], yy), xx, yy, 1)
    report('%d points and the far-out one' % n, p, b)
r0 = Ref([[Fr(1), Fr(2), Fr(3), Fr(4)]], [1, 2, 3, 4]); r1 = Ref([[Fr(1), Fr(2), Fr(3), Fr(4)]], [1, 6, 3, 4]); T('4 points: a point moved by 4 lifts the line at the mean by 1/n of that, 1', (r1.b[0] + r1.b[1] * Fr(5, 2)) - (r0.b[0] + r0.b[1] * Fr(5, 2)) == 1)
print('point 2. Guess')
for nm, x, y in [z for z in SETS if len(z[1]) >= 3 and len(set(z[1])) > 1]:
    p = go(LOAD + [SK(4), K(20), E, E, RIGHT, UP, E, X, X], {'C1': x, 'C2': y}); b = Bad(); r = Ref([[Fr(str(v)) for v in x]], [Fr(str(v)) for v in y]); st = [q for _, q, _ in p.pages if any('your SSE = total SS' in t for t in q)][0]; i = st.index('your SSE ='); b.ck(near(st[i + 1].strip(), r.sst), 'the flat line: your SSE', st[i + 1], 'is SST', float(r.sst)); b.ck(near(st[i + 3].strip(), r.sse), 'least squares', st[i + 3], float(r.sse))
    G = p.G; ga = G['SLGA']; gb = G['SLGB']; g = sum((float(c) - ga - gb * float(a)) ** 2 for a, c in zip(x, y)); q = p.pages[-2][1]; y_ = rd('^yours = (%s)$' % NUM, q); b.ck(y_ and abs(val(y_)[0] - g) <= val(y_)[1] * 1.01 + 1e-6 * g and val(y_)[0] >= val(q[q.index('least-sq SSE') + 1].strip())[0] * (1 - 1e-9), 'your SSE', y_, g); report(nm, p, b)
p = go(LOAD + [SK(4), XY(110, 176), SK(6), P('Delete'), E, X, X], {'C1': [0, 5, 10], 'C2': [9, 0, 4]}); q = p.pages[-2][1]; T('a point deleted in Guess until no line is left: no least-squares number is shown', p.err is None and 'n = 2' in q and not any(t.startswith('Least squares') for t in q) and 'Need at least 3 points with different x.' in q, p.err or q[-3:])
print('point 2. nothing old stays on the screen')
p = go([SK(5), P(5), PLUS, SK(3), E, P('Bands'), E, P(1), LOAD[0], LOAD[1], X], {'C1': [1, 2, 3], 'C2': [2, 1, 3]}); q = p.lastp(); T('own lists after Anscombe with a far-out point, residuals and bands', p.err is None and q[0] == 'From Statistics 2Var: x = C1, y = C2' and 'n = 3' in q and not any('Ansc' in t or t.startswith('Pt') or 'everage' in t for t in q) and p.G['SLLEV'] == 0)
p = go(EX + [E, P('Inference'), K(20), SK(5), P('Clear'), X]); q = p.lastp(); T('Clear: no numbers are left', 'n = 0' in q and not any(t.startswith(('r = ', 'SSE', 'ŷ', XB)) for t in q) and p.G['SL_SSE'] == 0 and p.G['SL_T'] == 0)
print('point 2 and 3. what the program says')
for k in (1, 2, 3, 4):
    p = go([SK(5), P(k + 1), X]); r = Ref([[Fr(str(v)) for v in p.G['SLX'][:11]]], p.G['SLY'][:11]); T('Anscombe %d: r = 0.82 and 3.00 + 0.50 x' % k, round(R_(r), 2) == .82 and round(float(r.b[0]), 2) == 3 and round(float(r.b[1]), 2) == .5)
p = go([E, P('Help')] + [RIGHT] * 7 + [X]); H = {int(q[0][16]): ' '.join(q) for _, q, _ in p.pages if q and q[0].startswith('ScatterLab help')}
for w, k in (("Fisher's z; close when x and y vary normally", 1), ('above 4/n (twice the average)', 4), ('0.5 up, where a point makes half its own fit', 4), ('3 SDs right of', 4), ('within half an SD', 4), ('40 at most', 6), ('rounded to one digit more than the ticks', 6), ('two 95% bands', 7), ('two-tailed', 7)): T('help %d says "%s"' % (k, w), w in H[k])
T('every help page fits', len(H) == 7 and not widths(p), widths(p)); ys = [sorted(i[3] for i in s if i[0] == 'T') for s in p.scr if any('ScatterLab help' in str(i[1]) for i in s)]; T('no line of help on another', all(c - a >= 10 for z in ys for a, c in zip(z[1:], z[2:])), min(c - a for z in ys for a, c in zip(z[1:], z[2:])))
print('point 1. a sweep: 1,500 random sets, the fit called directly')
pr = S(FILE, [X]); pr.go(); per = []; q = random.Random(12); cnt = 0
for i in range(1500):
    pr.prec = bool(i % 2); n = q.randint(3, 8); sc = q.choice([1, .1, .001, 1000]); of = q.choice([0, 0, 1000, -50]); xs = [round(q.randint(-6, 6) * sc, 6) for _ in range(n)]; ys = [round((of + q.randint(-6, 6)) * sc, 6) for _ in range(n)]
    if len(set(xs)) < 2: continue
    G = pr.G; G['SLX'][:n] = xs; G['SLY'][:n] = ys; G['SLN'] = n; G['SLMODE'] = 1; pr.ns['f_SLFIT'](); r = Ref([[Fr(str(v)) for v in xs]], ys) if len(set(ys)) > 1 else None; cnt += 1
    if r is None: (per.append((i, xs, ys)) if G['SLRDEF'] != 0 or G['SLB1'] != 0 or G['SLSSE'] != 0 or G['SLIOK'] != 0 else None); continue
    w = [(G['SLB0'], r.b[0]), (G['SLB1'], r.b[1]), (G['SLSSE'], r.sse), (G['SLSEB'], r.se[1]), (G['SLR'], R_(r))] + ([] if r.perf else [(G['SLTV'], r.t[1]), (G['SLPV'], 2 * tcdf_(n - 2, -abs(r.t[1])))])
    if any((a == 0) != (c == 0) or abs(a - float(c)) > 1e-6 * abs(float(c)) for a, c in w): per.append((i, xs, ys, [(a, float(c)) for a, c in w if (a == 0) != (c == 0) or abs(a - float(c)) > 1e-6 * abs(float(c))]))
T('%d fits: line, r, SSE, SE, t and p within 1E-6, and a 0 is 0' % cnt, not per, per[:2])
print('entries tried: %d sessions on the screens and %d direct fits' % (TRIED[0], cnt)); end()
