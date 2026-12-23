"""test_RegressLab.py -- the four-point standard (verify/standard/README.md) for RegressLab.

    python3 verify/standard/tests/test_RegressLab.py            the version in the working tree
    python3 verify/standard/tests/test_RegressLab.py FILE       another version

Every data set goes in through Data, My lists, on the screens of the runner in verify/round105/test, and every number on every page is
read back and compared. The right answers come from exact fractions (the normal equations solved with Python's Fraction, which the
program never forms), t tails from the closed form for whole df, and F tails and a few whole examples from R 4 (the calls are beside them).
Each data set also runs with every step rounded to 12 digits, as the calculator does ("12 digits")."""
import os, sys, re, math, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'round105', 'test'))
from sess5 import *
FILE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else new('programs/RegressLab_beta_ver05.txt')
W = [K(20)]; PLUS, MINUS, E, X, LEFT, RIGHT = K(50), K(45), K(30), K(4), K(7), K(8)
TRIED = [0]
def go(ev, C={}, **k):
    TRIED[0] += 1
    return S(FILE, W + ev, pre=lambda s: s.H.update({a: list(b) for a, b in C.items()}), **k).go()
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
        s.h = [s.lev(r) for r in A]; s.perf = s.sse == 0; s.s = math.sqrt(s.sse / s.df); s.r2 = float(s.ssr / s.sst); s.ar2 = float(1 - (s.sse / s.df) / (s.sst / (n - 1)))
        s.se = [math.sqrt(s.sse / s.df * I[j][j]) for j in range(p)]; s.t = [float(b) / e if e else 0 for b, e in zip(s.b, s.se)]; s.F = float((s.ssr / (p - 1)) / (s.sse / s.df)) if not s.perf else 0
    def lev(s, r): return sum(r[j] * s.I[j][k] * r[k] for j in range(s.p) for k in range(s.p))
    def cook(s, i): return float(s.res[i] ** 2 * s.h[i] / (s.p * s.sse / s.df * (1 - s.h[i]) ** 2))
    def at(s, r, lv):
        f = float(sum(a * b for a, b in zip(r, s.b))); h = float(s.lev(r)); tc = tcrit(s.df, (.95, .975, .995)[lv - 1]); return f, tc * s.s * math.sqrt(h), tc * s.s * math.sqrt(1 + h)
def powers(x, d): x = [Fr(str(v)) for v in x]; return [[v ** k for v in x] for k in range(1, d + 1)]
# ---------------------------------------------------------------- numbers read from the screen
NUM = r'−?-?\d[\d,]*(?:\.\d+)?(?:E-?\d+)?'
def val(t):
    "a printed number and half a unit of its last digit"
    if t == '0': return 0.0, 0.0      # a bare 0 is exactly 0 on these pages
    t = t.replace(',', '').replace('−', '-'); m, _, e = t.partition('E'); d = len(m.partition('.')[2]); return float(m) * 10.0 ** int(e or 0), .5 * 10.0 ** (int(e or 0) - d)
def near(t, v, slack=1e-7):
    v = float(v); a, u = val(t); return abs(a - v) <= u * (1 + 1e-6) + abs(v) * slack * 1e-3
def prob(t, p):
    if t.startswith('<'): return p < .00005 + 1e-12
    if t.startswith('>'): return p >= .99995 - 1e-12
    if t in ('0.0000', '1.0000'): return p == float(t)
    return near(t, p)
PR = r'([<>] 0\.\d{4}|[01]\.\d{4})'
def r2ok(t, v): return (1 > v >= .99995 - 1e-12) if t.startswith('>') else near(t, v) and not (t == '1.0000' and v < 1)
def rd(rx, page, k=1):
    for t in page:
        m = re.search(rx, t)
        if m: return m.groups() if k == 0 else m.group(k)
    return None
class Bad(list):
    def ck(s, ok, *w): s.n = getattr(s, 'n', 0) + 1; (None if ok else s.append(' '.join(map(str, w))))
def cPage(b, pg_, r, names, lv):
    "the Coefs page"
    tc = tcrit(r.df, (.95, .975, .995)[lv - 1]); i0 = [i for i, t in enumerate(pg_) if t.startswith('b ')]
    b.ck(len(i0) == r.p, 'coefficients shown', len(i0), 'of', r.p); b.ck(any('df = %d' % r.df in t for t in pg_), 'df on Coefs')
    for j, i in enumerate(i0[:r.p]):
        nm, tb, ts, ti = pg_[i - 1:i + 3]; B = float(r.b[j])
        b.ck(nm == names[j], 'name', nm); b.ck(near(tb[2:], B), 'b of', nm, tb, 'is', B); b.ck(near(ts[3:], r.se[j]), 'SE of', nm, ts, 'is', r.se[j])
        m = re.search('CI: b ± (%s)$' % NUM, ti)
        if m: b.ck(near(m[1], tc * r.se[j]) and tc * r.se[j] < .05 * abs(B), 'interval of', nm, ti, 'is', tc * r.se[j]); continue
        m = re.search('CI: (%s) to (%s)' % (NUM, NUM), ti); b.ck(m and near(m[1], B - tc * r.se[j]) and near(m[2], B + tc * r.se[j]), 'interval of', nm, ti, 'is', B - tc * r.se[j], B + tc * r.se[j])
        if m and r.se[j] > 0: b.ck(m[1] != m[2], 'an interval with no width:', ti)
def tPage(b, pg_, r, names):
    "the Tails page"
    if any('no t and no F' in t for t in pg_) and not r.perf: b.append('Tails says that the fit is perfect, and it is not'); return
    if r.perf and any(t.startswith('t = ') for t in pg_): b.append('Tails tests a fit that passes through every point: %s' % [t for t in pg_ if t.startswith('t = ')]); return
    if r.perf: b.ck(any('no t and no F' in t for t in pg_), 'Tails of a perfect fit'); return
    k = 0
    for i, t in enumerate(pg_):
        if t.startswith('t = '):
            T_ = r.t[k]; b.ck(pg_[i - 1] == names[k], 'name', pg_[i - 1]); b.ck(near(t[4:], T_), 't of', names[k], t, 'is', T_); lo = tcdf_(r.df, T_)
            b.ck(prob(pg_[i + 1][6:], lo), 'below', names[k], pg_[i + 1], lo); b.ck(prob(pg_[i + 2][6:], tcdf_(r.df, -T_)), 'above', names[k], pg_[i + 2]); b.ck(prob(pg_[i + 3][12:], 2 * tcdf_(r.df, -abs(T_))) or T_ == 0 and pg_[i + 3][12:] in ('1.0000', '> 0.9999'), 'two-sided', names[k], pg_[i + 3], T_); k += 1
    b.ck(k == r.p, 'tests shown', k); i = [i for i, t in enumerate(pg_) if t.startswith('All the terms')][0]; m = re.search(r'F\((\d+), (\d+)\) = (%s)' % NUM, pg_[i]); u = fup(r.p - 1, r.df, r.F)
    b.ck((int(m[1]), int(m[2])) == (r.p - 1, r.df) and near(m[3], r.F), 'F', pg_[i], 'is', r.F); b.ck(prob(pg_[i + 1][6:], 1 - u), 'below F', pg_[i + 1], 1 - u); b.ck(prob(re.search(PR, pg_[i + 2])[1], u), 'above F', pg_[i + 2], u)
def ePage(b, pg_, r, names):
    "the page Every number"
    i = pg_.index('Model'); b.ck(pg_[i + 1] == str(r.p - 1) and near(pg_[i + 2], r.ssr) and near(pg_[i + 3], r.ssr / (r.p - 1)), 'Model row', pg_[i + 1:i + 4], float(r.ssr))
    i = pg_.index('Error'); b.ck(pg_[i + 1] == str(r.df) and near(pg_[i + 2], r.sse) and near(pg_[i + 3], r.sse / r.df), 'Error row', pg_[i + 1:i + 4], float(r.sse)); i = pg_.index('Total'); b.ck(pg_[i + 1] == str(r.n - 1) and near(pg_[i + 2], r.sst), 'Total row', pg_[i + 1:i + 3], float(r.sst))
    t = [t for t in pg_ if t.startswith('R² ')][0]; m = re.match(r'R² (> 0.9999|%s) +adj R² (> 0.9999|%s) +s (%s)' % (NUM, NUM, NUM), t); b.ck(m and r2ok(m[1], r.r2) and r2ok(m[2], r.ar2) and near(m[3], r.s), 'R2 line', t, r.r2, r.ar2, r.s)
    if r.perf: b.ck(any('No F' in t for t in pg_), 'perfect fit says No F')
    j = pg_.index('The fitted equation:'); eq = ' '.join(pg_[j + 1:]).split(' Work with')[0].split(' Home')[0]; c = [eq.split(' = ')[1].split(' ')[0]] + [a.replace(' ', '') for a in re.findall(r'([+−-] %s) ' % NUM, eq.split(' = ')[1])]
    b.ck(len(c) == r.p and all(near(a.replace('+', ''), v) for a, v in zip(c, r.b)), 'equation', eq, [float(v) for v in r.b])
def right(b, pg_, r):
    "the numbers of the model beside the chart"
    q = [t for t in pg_ if t.startswith('R² ')][0]; a = [t for t in pg_ if t.startswith('adj R² ')][0]; s_ = [t for t in pg_ if re.match('s ' + NUM, t)][0]; b.ck(r2ok(q[3:], r.r2) and r2ok(a[7:], r.ar2) and near(s_[2:], r.s), 'beside the chart', q, a, s_, r.r2, r.ar2, r.s)
def marker(b, pg_, r, lv, mode=1):
    x = [t for t in pg_ if t.startswith('At x = ')][0][7:-1]; xv = Fr(x.replace(',', '').replace('−', '-')) if 'E' not in x else Fr(val(x)[0]); f, c, q = r.at([xv ** k for k in range(r.p)], lv); i = [i for i, t in enumerate(pg_) if t.startswith('ŷ ')][0]
    b.ck(near(pg_[i][2:], f), 'fit at x =', x, pg_[i], 'is', f)
    for k, w in ((2, c), (4, q)):
        if r.perf: b.ck(pg_[i + k] in ('ŷ ± 0', pg_[i][2:] + ' to ' + pg_[i][2:]) or val(pg_[i + k].split(' to ')[0])[0] == val(pg_[i][2:])[0], 'band of a perfect fit', pg_[i + k], pg_[i]); continue
        m = re.match('ŷ ± (%s)$' % NUM, pg_[i + k])
        if m: b.ck(near(m[1], w) and w < .05 * abs(f), 'band at x =', x, pg_[i + k], 'is', w); continue
        m = re.match('(%s) to (%s)$' % (NUM, NUM), pg_[i + k]); b.ck(m and near(m[1], f - w) and near(m[2], f + w), 'band at x =', x, pg_[i + k], 'is', f - w, f + w)
        if m and not r.perf:
            b.ck(m[1] != m[2], 'a band with no width:', pg_[i + k]); b.ck(val(m[1])[0] <= val(pg_[i][2:])[0] <= val(m[2])[0], 'the fit', pg_[i], 'lies outside the band shown', pg_[i + k])
def point(b, pg_, r):
    "the numbers of the point picked, and the arithmetic with them as shown"
    k = int(rd(r'^Point ([\d,]+) of', pg_).replace(',', '')) - 1; g = lambda p: rd('^' + p + ' (%s)$' % NUM, pg_)
    y, f, e, h, d = g('y'), g('ŷ'), g('residual'), g('leverage'), g("Cook's D"); b.ck(near(y, r.y[k]) and near(f, r.fit[k]) and near(e, r.res[k]) and near(h, r.h[k]), 'point', k + 1, y, f, e, h, 'is', *[float(v[k]) for v in (r.y, r.fit, r.res, r.h)])
    if not r.perf and r.h[k] < .999999: b.ck(d is not None and near(d, r.cook(k)), "Cook's D", k + 1, d, r.cook(k))
    else: b.ck(d is None and any('no Cook' in t for t in pg_), 'no reason is given for a missing Cook\'s D at point', k + 1)
    a, ua = val(y); c, uc = val(f); z, uz = val(e); b.ck(abs((a - c) - z) <= (ua + uc + uz) * 1.0001 and (ua + uc <= abs(z) * .5 + uz * 2 or float(r.res[k]) == 0), 'y less the fit, as shown, does not give the residual:', y, f, e)
def axis(b, scr):
    "no two marks of an axis carry the same label"
    L = [(i[1], i[2], i[3]) for i in scr if i[0] == 'T' and i[4] == 1 and re.fullmatch(NUM, str(i[1])) and (i[3] == 169 or i[2] < 40)]
    for w, q in (('across', [t for t, x, y in L if y == 169]), ('up', [t for t, x, y in L if y != 169 and x < 40])): b.ck(len(set(q)) == len(q), 'marks', w, 'with the same label:', q)
def report(name, p, b, note=''):
    T(name, p.err is None and not b and not widths(p), p.err or (b[:3] if b else '') or widths(p) or '%d numbers and sentences read%s' % (getattr(b, 'n', 0), note))
# ---------------------------------------------------------------- point 1 and 2: a curve through every unusual list
def curve(name, x, y, degs=(1,), lv=2, prec=False, pts=(1,), eq=True):
    ev = ([E, P('Level'), P(lv)] if lv != 2 else []) + [SK(1), P(1), P('C2'), P('C1')]; at = 0; plan = []; d = 1
    for g in degs:
        while d < g: ev += [PLUS]; d += 1
        ev += [XY(60, 100), LEFT, RIGHT, SK(3), K(20), SK(4), K(20), E, P('Show'), K(20), SK(5)]; plan.append(g)
        for q in pts: ev += [XY(250, 100), F(q)]
        ev += [SK(5)]
    p = go(ev + [X], {'C1': x, 'C2': y}, prec=prec); b = Bad(); nm = ['const', 'x', 'x^2', 'x^3', 'x^4', 'x^5']
    if p.err or p.said: b.append('%s %s' % (p.err, p.said)); return report(name, p, b)
    # the pages in order, told apart by their titles; the degree is read from the title or the note
    d = 0; ref = {}
    for (e_, q, _), sc in zip(p.pages, p.scr):
        if not q: continue
        m = re.match(r'A curve: degree (\d)', q[0])
        if m:
            d = int(m[1]); r = ref.setdefault(d, Ref(powers(x, d), y))
            if 'C1' not in q[1]: continue
            right(b, q, r); axis(b, sc)
            if any(t.startswith('At x') for t in q): marker(b, q, r, lv)
            if any(t.startswith('Point ') for t in q): point(b, q, r)
            m = rd(r'(?:Adding|Top term) x\S*: F\(1, (\d+)\) = (%s),' % NUM, q, 0)
            if m: u = fup(1, r.df, r.t[-1] ** 2); z = rd('below %s, above %s' % (PR, PR), q, 0); b.ck(int(m[0]) == r.df and near(m[1], r.t[-1] ** 2) and prob(z[0], 1 - u) and prob(z[1], u), 'the note', m, z, r.t[-1] ** 2, u)
        elif q[0].startswith('Coefficients'): b.ck(q[0] == 'Coefficients, %s intervals' % ('90%', '95%', '99%')[lv - 1], q[0]); cPage(b, q, r, nm, lv)
        elif q[0].startswith('Both tails'): tPage(b, q, r, nm)
        elif q[0].startswith('Every number'): ePage(b, q, r, nm)
    g = p.H.get('RG_B', p.G.get('RG_B')); r = ref[max(degs)]; b.ck(all(abs(a - float(c)) <= 1e-6 * max(abs(float(c)), 1e-9 * max(abs(float(v)) for v in r.b)) + (1e-9 * abs(float(c)) if not prec else 1e-5 * abs(float(c))) for a, c in zip(g, r.b)), 'RG_B', g, [float(c) for c in r.b])
    report(name + (', 12 digits' if prec else ''), p, b)
R = random.Random(5); seq = lambda n: list(range(1, n + 1))
SETS = [('3 points, the fewest', [1, 2, 4], [2, 3, 7], (1,)), ('4 points, up to degree 2', [1, 2, 3, 5], [1, 5, 2, 9], (1, 2)), ('a straight line with no scatter', seq(6), [2 * v + 1 for v in seq(6)], (1, 2)), ('a line through 0 with no scatter', seq(5), [round(.1 * v, 1) for v in seq(5)], (1,)),
  ('no scatter, values of 1,000,000', [1000000 + v for v in seq(5)], [1000000 + 3 * v for v in seq(5)], (1,)), ('a slope of exactly 0', seq(5), [2, 1, 3, 1, 2], (1, 2)), ('a slope of 0, degree 3 exactly 0 too', [-2, -1, 0, 1, 2], [1, 5, 2, 5, 1], (1, 2, 3)), ('a constant of exactly 0', [1, 2, 3], [1, 1, 4], (1,)),
  ('ties in x', [1, 1, 2, 2, 3, 3], [2, 4, 3, 8, 7, 9], (1, 2)), ('ties in y', seq(6), [3, 3, 3, 8, 8, 8], (1, 2, 3)), ('one far-out x', [1, 2, 3, 4, 5, 100], [2, 4, 3, 6, 5, 90], (1, 2)), ('one far-out y', seq(7), [1, 2, 3, 4, 5, 6, 1000], (1, 5)),
  ('values of 1,000,000', [1000000, 1200000, 1500000, 1700000, 2000000], [1100000, 1300000, 1250000, 1900000, 1800000], (1, 2)), ('values of 1,000,000 a step apart', [1000000 + v for v in seq(6)], [1000000 + v for v in (3, 1, 4, 1, 5, 9)], (1,)), ('values of 0.0001', [.0001, .0002, .0004, .0005, .0007], [.0003, .0002, .0006, .0004, .0009], (1, 2)),
  ('an SD much smaller than the mean', seq(6), [100.01, 100.03, 100.02, 100.05, 100.04, 100.06], (1, 2)), ('negative numbers', [-5, -3, -2, 0, 4, 6], [-2.5, 3, -1, .5, -7, -9], (1, 3)), ('a point with leverage 1', [0, 0, 0, 0, 5], [1, 2, 4, 3, 9], (1,)), ('near-perfect fit', seq(6), [2.00001, 3.99999, 6.00002, 8, 10.00001, 11.99997], (1,)),
  ('0 and 1 only in y', seq(8), [0, 0, 1, 0, 1, 0, 1, 1], (1, 5)), ('percentages near 0 and 1', seq(6), [.0004, .0001, .0009, .9995, .9999, .9996], (1, 4))]
print('point 1 and 2. a curve: every number on the chart, Coefs, Tails, Every number and the residuals, for unusual lists')
for nm_, x, y, dg in SETS:
    pts = tuple(range(1, len(x) + 1)) if len(x) <= 8 else (1, len(x)); curve(nm_, x, y, dg, pts=pts)
for nm_, x, y, dg in SETS: curve(nm_, x, y, dg, prec=True, pts=(1, len(x)))
for lv in (1, 3): curve('level %s' % ('90%', '', '99%')[lv - 1], [1, 2, 3, 5, 8], [2, 1, 5, 4, 9], (1, 2, 3), lv=lv, pts=(1, 5)); curve('level %s, df 1' % ('90%', '', '99%')[lv - 1], [1, 2, 4], [2, 3, 7], (1,), lv=lv)
x = [round(R.uniform(0, 50), 1) for _ in range(500)]; y = [round(3 + .4 * v + R.gauss(0, 5), 1) for v in x]; curve('500 points, the most', x, y, (1, 2), pts=(1, 500), tmax=50) if 0 else curve('500 points, the most', x, y, (1, 2), pts=(1, 500))
print('the right answers themselves, against R 4: pt, qt, pf, lm(stack.loss ~ ., stackloss) and lm(y ~ poly(x, k)) on Galileo')
SL = [[80, 80, 75, 62, 62, 62, 62, 62, 58, 58, 58, 58, 58, 58, 50, 50, 50, 50, 50, 56, 70], [27, 27, 25, 24, 22, 23, 24, 24, 23, 18, 18, 17, 18, 19, 18, 18, 19, 19, 20, 20, 20], [89, 88, 90, 87, 87, 87, 93, 93, 87, 80, 89, 88, 82, 93, 89, 86, 72, 79, 80, 82, 91]]
SY = [42, 37, 37, 28, 18, 18, 19, 20, 15, 14, 14, 13, 11, 12, 8, 7, 8, 8, 9, 15, 15]; GX = [1000, 800, 600, 450, 300, 200, 100]; GY = [573, 534, 495, 451, 395, 337, 253]
EQ = lambda a, b, e=1e-6: abs(a - b) <= e * abs(b)
r = Ref([[Fr(v) for v in c] for c in SL], SY)
T('exact fractions give R\'s numbers', EQ(tcdf_(5, -2.2), 0.03954694895) and EQ(tcrit(7, .975), 2.364624252) and EQ(fup(2, 9, 3.7), 0.06718835006) and all(EQ(float(a), b) for a, b in zip(r.b, (-39.9196744201, 0.7156402005, 1.2952861244, -0.1521225191))) and all(EQ(a, b) for a, b in zip(r.se, (11.8959968506, 0.1348581854, 0.3680242653, 0.1562940432))) and EQ(r.F, 59.9022258997) and EQ(r.r2, 0.9135769045) and EQ(r.s, 3.2433639182) and all(EQ(Ref(powers(GX, k), GY).t[-1] ** 2, f) for k, f in zip(range(1, 6), (62.90618731, 26.487156101275, 43.260398640856, 5.5799074926, 3.3598441720))))
# ---------------------------------------------------------------- several predictors
def mPage(b, q, r, names, on):
    "the page Which predictors? : every one that is in, with its numbers"
    t = [t for t in q if t.startswith('In the model')][0]; m = re.match(r'In the model: R² (> 0.9999|%s) +adj R² (> 0.9999|%s) +s (%s)' % (NUM, NUM, NUM), t); b.ck(m and r2ok(m[1], r.r2) and r2ok(m[2], r.ar2) and near(m[3], r.s), t, r.r2, r.ar2, r.s); k = 0
    for nm, o in zip(names, on):
        i = q.index(nm)
        if not o: b.ck('out of the model' in q[i + 1], nm, q[i + 1]); continue
        k += 1; m = re.match('b (%s) +SE (%s)$' % (NUM, NUM), q[i + 1]); b.ck(m and near(m[1], r.b[k]) and near(m[2], r.se[k]), nm, q[i + 1], float(r.b[k]), r.se[k])
        if r.perf: continue
        m = re.match(r't\((\d+)\) = (%s)$' % NUM, q[i + 2]); b.ck(m and int(m[1]) == r.df and near(m[2], r.t[k]) and prob(q[i + 3][6:], tcdf_(r.df, r.t[k])) and prob(q[i + 4][6:], tcdf_(r.df, -r.t[k])), nm, q[i + 2:i + 5], r.t[k])
def several(name, cols, y, taps=(), lv=2, prec=False):
    C = {'C%d' % (i + 1): c for i, c in enumerate(cols)}; C['D0'] = y; k = len(cols); on = [1] * k; nm = ['C%d' % (i + 1) for i in range(k)]
    ev = ([E, P('Level'), P(lv)] if lv != 2 else []) + [SK(1), P(2), P('D0')] + [P('C%d' % (i + 1)) for i in range(k)]
    look = [SK(3), K(20), SK(4), K(20), E, P('Show'), K(20)] + [XY(250, 100), F(1), XY(250, 100), F(len(y)), SK(5), SK(5)]; ev += look
    for j in taps: ev += [SK(2), XY(60, 46 + 32 * (j - 1) + 5), K(20)] + look
    p = go(ev + [X], C, prec=prec); b = Bad()
    if p.err or p.said: b.append('%s %s' % (p.err, p.said)); return report(name, p, b)
    seqs = [list(on)]
    for j in taps: z = list(seqs[-1]); z[j - 1] = 1 - z[j - 1] if sum(z) > 1 or not z[j - 1] else 1; seqs.append(z)
    st = 0; ref = {}; asked = 0
    def R_(z): z = tuple(z); return ref.setdefault(z, Ref([[Fr(str(v)) for v in c] for c, o in zip(cols, z) if o], y))
    for (e_, q, _), sc in zip(p.pages, p.scr):
        if not q: continue
        z = seqs[st]; r = R_(z); names = ['const'] + [a for a, o in zip(nm, z) if o]
        if q[0].startswith('Several predictors'):
            b.ck(q[0] == 'Several predictors: %d in the model' % sum(z) and ('%d predictor%s' % (sum(z), '' if sum(z) == 1 else 's')) in q, q[0]); right(b, q, r); axis(b, sc)
            if any(t.startswith('Point ') for t in q): point(b, q, r)
        elif q[0].startswith('Which predictors'):
            if asked: st += 1; z = seqs[st]; r = R_(z)
            mPage(b, q, r, nm, z); asked = 1 - asked
        elif q[0].startswith('Coefficients'): cPage(b, q, r, names, lv)
        elif q[0].startswith('Both tails'): tPage(b, q, r, names)
        elif q[0].startswith('Every number'): ePage(b, q, r, names)
    b.ck(st == len(taps), 'model page steps', st); report(name + (', 12 digits' if prec else ''), p, b)
print('several predictors: every number on the pages, each one put in and taken out')
q = random.Random(3); ri = lambda n, a, z: [q.randint(a, z) for _ in range(n)]
MS = [('stack loss from the lists', SL, SY, (1, 2, 1, 3)), ('5 predictors and 7 points, the fewest', [ri(7, -9, 9) for _ in range(5)], ri(7, 0, 50), (5, 4)), ('one predictor in the several-predictors page', [seq(5)], [2, 1, 3, 1, 2], (1,)), ('no scatter: y = C1 + 2 C2', [[1, 2, 3, 4, 5, 7], [2, 1, 4, 3, 6, 2]], [5, 4, 11, 10, 17, 11], (2, 2)),
  ('a coefficient of exactly 0', [[-1, -1, 1, 1], [-1, 1, -1, 1]], [1, 2, 3, 4.5], (1, 1)), ('a coefficient of 0 beside one that is not', [[-1, -1, 1, 1, 0, 0], [-1, 1, -1, 1, 0, 0]], [1, 1, 5, 5, 2, 4], (1, 1)), ('values of 1,000,000 and of 0.0001', [[1000000 + v for v in (1, 5, 2, 8, 3, 9)], [.0001, .0003, .0002, .0009, .0004, .0001]], [1000003, 1000001, 1000007, 1000002, 1000009, 1000004], (2, 2)),
  ('one far-out case', [[1, 2, 3, 4, 5, 500], [2, 1, 4, 3, 6, 5]], [3, 2, 5, 4, 8, 7], (1, 1)), ('ties, 0 and 1 only', [[0, 0, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 0, 0]], [2, 3, 5, 9, 4, 4, 1], (1, 1)), ('almost a combination of the others', [[1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10, 12.01]], [1, 3, 2, 5, 4, 6], (2, 2))]
for a, c, y, t in MS: several(a, c, y, t); several(a, c, y, t[:1], prec=True)
several('level 90%', SL, SY, (), 1); several('level 99%', SL, SY, (), 3)
several('500 points, 5 predictors, the most', [[q.randint(0, 99) for _ in range(500)] for _ in range(5)], [q.randint(0, 99) for _ in range(500)], ())
# ---------------------------------------------------------------- point 1: what is refused, and in which words
print('point 1. lists that cannot be used: a sentence, and nothing changes')
def same(p): "Galileo's straight line is still there"; q = p.lastp() if p.lastp() else p.pages[-2][1]; return q[0].startswith('A curve: degree 1') and any("Galileo's ramp" in t for t in q) and 'R² 0.9264' in q
g10 = seq(10); L_ = [SK(1), P(1)]; M_ = [SK(1), P(2)]
for nm_, C, ev, word in [('no lists at all', {}, L_, 'two lists of 3 or more numbers'), ('lists of 1 and 2 values', {'C1': [1], 'C2': [1, 2], 'D1': [4, 5]}, L_, 'two lists of 3 or more numbers'), ('one good list only', {'C1': g10}, L_, 'two lists of 3 or more numbers'), ('two lists of different lengths', {'C1': g10, 'C2': seq(9)}, L_ + [P('C1')], 'No other list holds 10 numbers'),
    ('501 points', {'C1': seq(501), 'C2': seq(501)}, L_ + [P('C2')], 'takes up to 500 points'), ('all y equal', {'C1': g10, 'C2': [7] * 10}, L_ + [P('C2'), P('C1')], 'C2 is the same number in every row'), ('all y 0', {'C1': g10, 'C2': [0] * 10}, L_ + [P('C2'), P('C1')], 'C2 is the same number in every row'), ('all y 0.1', {'C1': g10, 'C2': [.1] * 10}, L_ + [P('C2'), P('C1')], 'C2 is the same number in every row'),
    ('all x equal', {'C1': [3.3] * 10, 'C2': g10}, L_ + [P('C2'), P('C1')], 'C1 is the same number in every row'), ('several: a list that is twice another', {'C1': [1, 5, 2, 8], 'C2': [2, 10, 4, 16], 'C3': [1, 2, 3, 5]}, M_ + [P('C3'), P('C1'), P('C2')], 'combination of the predictors before it'),
    ('several: more terms than points', {'C1': [1, 5, 2], 'C2': [2, 10, 5], 'C3': [1, 2, 4]}, M_ + [P('C3'), P('C1'), P('C2')], 'A model with 3 terms needs at least 4 points, and there are 3.'), ('several: a predictor all equal', {'C1': [1, 5, 2, 9], 'C2': [2, 2, 2, 2], 'C3': [1, 2, 4, 3]}, M_ + [P('C3'), P('C1'), P('C2')], 'C2 is the same number'),
    ('a list with a word in it', {'C1': [1, 2, 'a'], 'C2': [1, 2, 3], 'C3': [1, 2, 4]}, L_ + [P('C2'), P(0)], 'holds something that is not a number'), ('a list with a list in it', {'C1': [1, 2, [3, 4]], 'C2': [1, 2, 3], 'C3': [1, 2, 4]}, L_ + [P('C2'), P(0)], 'holds something that is not a number'), ('a number of 1E50', {'C1': [1, 2, 1e50], 'C2': [1, 2, 3], 'C3': [1, 2, 4]}, L_ + [P('C2'), P(0)], '1E50 or more')]:
    for prec in (False, True): p = go(ev, C, prec=prec); T(nm_ + (', 12 digits' if prec else ''), p.err is None and len(p.said) == 1 and word in p.said[0] and same(p), p.err or p.said)
D3 = {'C1': [1, 2, 3, 5], 'C2': [2, 1, 4, 3], 'C3': [1, 0, 1, 1]}
for nm_, ev in [('Data', [SK(1), P(0)]), ('Data, y', L_ + [P(0)]), ('Data, x', L_ + [P('C1'), P(0)]), ('several, y', M_ + [P(0)]), ('several, predictor 1', M_ + [P('C1'), P(0)]), ('several, predictor 2', M_ + [P('C1'), P('C2'), P(0)]), ('An example', [SK(1), P(3), P(0)]), ('the menu', [E, P(0)]), ('Level', [E, P('Level'), P(0)]), ('Load an example', [E, P('Load'), P(0)]), ('the marker\'s form', [XY(250, 100), F(None)]), ('the point\'s form', [SK(5), XY(250, 100), F(None), SK(5)])]:
    p = go(ev + [SK(3), K(20), X], D3); q0 = [q for _, q, _ in p.pages if q and q[0].startswith('Coef')][0]; T('Cancel at ' + nm_ + ': the old model and numbers stay', p.err is None and not p.said and q0[0] == 'Coefficients, 95% intervals' and any(t == 'b 269.7' for t in q0) and p.ret and 'degree 1, R² 0.9264, n = 7' in p.ret, p.err or p.ret)
print('point 1. the marker\'s x and the point\'s number')
g1 = Ref(powers(GX, 1), GY)
for v in (10, 1090, 550, 550.5, 123.456, 1000, 100, 10.0001, 1089.999):
    p = go([XY(250, 100), F(v), X]); q0 = p.lastp(); b = Bad(); b.ck(not p.said, p.said); b.ck([t for t in q0 if t.startswith('At x')][0] == 'At x = ' + (('%.10f' % v).rstrip('0').rstrip('.') if v != 1090 and v != 1000 else '1,090' if v == 1090 else '1,000').replace('1089', '1,089') + ':', [t for t in q0 if t.startswith('At')]); marker(b, q0, g1, 2); report('x = %s is taken as typed' % v, p, b)
for v in (9, 1091, 0, -5, 1e9, -1e-9): p = go([XY(250, 100), F(v), X]); T('x = %s is refused' % v, p.said == ['The chart runs from 10 to 1,090, so the marker was not moved.'] and 'At x = 550:' in p.lastp(), p.said)
x = [8.3, 22.0, 12.1, 15.5, 9.9]; p = go([SK(1), P(1), P('C2'), P('C1'), XY(250, 100), F(8.3777), RIGHT, LEFT, X], {'C1': x, 'C2': [1, 4, 2, 2, 3]}); xs = [t for _, q, _ in p.pages for t in q if t.startswith('At x')]; T('x = 8.3777 is not rounded without a word', 'At x = 8.3777:' in xs, xs)
r = Ref(powers(x, 1), [1, 4, 2, 2, 3]); b = Bad(); p = go([SK(1), P(1), P('C2'), P('C1')] + [LEFT] * 25 + [RIGHT] * 50 + [X], {'C1': x, 'C2': [1, 4, 2, 2, 3]})
for _, q, _ in p.pages[3:]:
    if q and q[1].startswith('y = C2') and any(t.startswith('At x') for t in q): marker(b, q, r, 2)
report('the marker walked to both edges by the arrows', p, b); T('the form\'s words name both ends', go([XY(250, 100), F(None), X]).forms2[0][1][1] == ['A value of x from 10 to 1,090'])
for v, ok in [(1, 1), (7, 1), (4, 1), (0, 0), (-1, 0), (8, 0), (2.5, 0), (1e9, 0), (.0001, 0)]:
    p = go([SK(5), XY(250, 100), F(v), X]); q0 = p.lastp(); T('point %s is %s' % (v, 'picked' if ok else 'refused'), (not p.said and 'Point %d of 7' % v in q0) if ok else (p.said == ["A point's number is a whole number from 1 to 7, so no point was picked."] and not any(t.startswith('Point ') for t in q0)), p.said)
T('both forms take one real number only, so no list gets in', all(v == ('TMV', 1) or v[1] == 1 for v in [(n.upper(), t) for n, t in re.findall(r'INPUT\(\{\{(\w+),\[(0)\]\}\}', open(FILE, encoding='utf-8').read()) and [('TMV', 1)]]) and len(re.findall(r'INPUT\(', re.sub(r'//.*', '', open(FILE, encoding='utf-8').read()))) == len(re.findall(r'INPUT\(\{\{\w+,\[0\]\}\}', open(FILE, encoding='utf-8').read())))
print('point 1. the keys + and -, View, the arrows, taps and drags')
p = go([MINUS, X]); T('- at degree 1', 'Degree 1, a straight line, is' in p.lastp() and 'R² 0.9264' in p.lastp()); p = go([PLUS] * 5 + [X]); T('+ at degree 5', 'RegressLab goes up to degree 5,' in p.lastp() and p.lastp()[0].startswith('A curve: degree 5'))
D = {'C1': [1, 2, 4], 'C2': [2, 3, 7]}; p = go([SK(1), P(1), P('C2'), P('C1'), PLUS, X], D); T('+ with 3 points', 'Degree 2 needs at least 4 points,' in p.lastp() and 'and there are 3.' in p.lastp() and p.lastp()[0].startswith('A curve: degree 1'))
for nm_, x, dg in (('two values of x', [1, 1, 1, 2, 2, 2], 1), ('x = 1, 2, 3, 4, 5, 1000', [1, 2, 3, 4, 5, 1000], 3)):
    p = go([SK(1), P(1), P('C2'), P('C1')] + [PLUS] * dg + [SK(2), K(20), X], {'C1': x, 'C2': [3, 1, 4, 1, 5, 9]}); q1 = [q for _, q, _ in p.pages if any('close together' in t for t in q)]; al = ' '.join(t for q in q1 for t in q)
    T(nm_ + ': degree %d is refused in words that are true' % (dg + 1), p.err is None and len(q1) >= 2 and 'too few different values' not in al and 'Too few different x values, or too' in al and p.lastp()[0].startswith('A curve: degree %d' % dg) and not widths(p), p.err or [t for t in q1[0] if 'close' in t or 'few' in t] if q1 else p.err)
p = go([PLUS, SK(5), LEFT, LEFT, RIGHT, RIGHT, RIGHT, X]); T('the arrows go round the points', [t[6:7] for _, q, _ in p.pages for t in q if t.startswith('Point ')] == ['1', '7', '1', '2', '3'])
b = Bad(); r = Ref(powers(GX, 2), GY); p = go([PLUS, SK(5)] + [XY(x, y) for x in (36, 60, 121, 199, 203) for y in (40, 100, 168)] + [X])
for _, q, _ in p.pages[3:]: point(b, q, r) if any(t.startswith('Point ') for t in q) else None
report('taps all over the residuals', p, b); b = Bad(); p = go([PLUS] + [XY(x, 100) for x in (36, 42, 60, 121, 199, 203)] + [X])
for _, q, _ in p.pages[2:]: marker(b, q, r, 2)
report('taps all over the fit', p, b)
print('point 2. the Model page: every degree, for lists of 3 to 7 points')
for nm_, x, y in [('Galileo', GX, GY)] + [(a, b_, c) for a, b_, c, _ in SETS if a not in ('one far-out x', 'values of 1,000,000 a step apart')] + [('x = 1, 2, 3, 4, 5, 1000', [1, 2, 3, 4, 5, 1000], [3, 1, 4, 1, 5, 9])] * 2:
    dn = globals().get('dn', 0) + 1; prec = dn > len(SETS)
    p = go([SK(1), P(1), P('C2'), P('C1'), SK(2), XY(100, 63), X], {'C1': x, 'C2': y}, prec=prec); b = Bad(); q = [q for _, q, _ in p.pages if q and q[0].startswith('Which degree')][0]; mx = min(5, len(x) - 2); w = ['a straight line', 'quadratic', 'cubic', 'quartic', 'quintic']
    for d in range(1, mx + 1):
        i = [i for i, t in enumerate(q) if t.startswith('%d, %s:' % (d, w[d - 1]))][0]; r = Ref(powers(x, d), y)
        if 'cannot' in q[i]: b.ck(r.sing or len(set(x)) > 5 and max(x) == 1000, 'refused', d); continue
        m = re.search(r'R² (> 0.9999|%s) +adj R² (> 0.9999|%s) +s (%s)' % (NUM, NUM, NUM), q[i]); b.ck(not r.sing and r2ok(m[1], r.r2) and r2ok(m[2], r.ar2) and near(m[3], r.s), q[i])
        if r.perf: b.ck('nothing to test' in q[i + 1], q[i + 1]); continue
        f = r.t[-1] ** 2; u = fup(1, r.df, f); m = re.match(r'x\S*: F\(1, (\d+)\) = (%s)' % NUM, q[i + 1]); b.ck(m and int(m[1]) == r.df and near(m[2], f) and prob(q[i + 2][6:], 1 - u) and prob(q[i + 3][6:], u), q[i + 1:i + 4], f, u)
    q = p.lastp(); d = int(q[0][16]); b.ck(d == 2 or mx < 2 or Ref(powers(x, 2), y).sing or max(x) == 1000, 'degree after the tap', d); right(b, q, Ref(powers(x, d), y)); report(nm_ + (', 12 digits' if prec else ''), p, b)
print('point 2. nothing old stays on the screen')
D = {'C1': [1, 2, 3, 5, 6], 'C2': [2, 1, 4, 3, 9], 'C3': [1, 0, 1, 1, 0]}
p = go([PLUS, PLUS, SK(5), RIGHT, SK(1), P(1), P('C2'), P('C1'), SK(5), SK(3), K(20), E, P('Show'), K(20), X], D); q = [q for e, q, _ in p.pages if q and any(t.startswith('y = C2, x = C1') for t in q)]; al = [t for z in q for t in z]
T('own lists after Galileo\'s cubic with a point picked: degree 1, no point, no old name', p.err is None and q[0][0].startswith('A curve: degree 1') and 'Tap a point to' in q[0] and not any(w in t for t in al for w in ('height', 'distance', 'Galileo', 'Point', 'x^2')))
p = go([E, P('Load'), P(3), XY(250, 100), F(9), SK(2), XY(60, 83), K(20), XY(250, 100), F(9), E, P('A curve'), XY(60, 100), SK(3), K(20), E, P('Several'), SK(3), K(20), X]); S9 = [q for _, q, _ in p.pages if any('District of Columbia' in t for t in q)]; h = [rd('^leverage (.*)$', q) for q in S9]; T('help page 5: the District of Columbia has leverage 0.06, and 0.49 once single is in', h and h[0].startswith('0.06') and h[-1].startswith('0.49'), h)
q = [q for _, q, _ in p.pages if q and q[0].startswith('Coef')]; T('a curve after several predictors names its x, and going back names the predictors', any('x = poverty' in t for t in q[0]) and 'single' in q[1] and not any('x = ' in t for t in q[1]))
for lv, n_ in ((1, '90%'), (3, '99%')):
    p = go([SK(5), E, P('Level'), P(lv), SK(5), SK(3), K(20), X]); al = [t for _, q, _ in p.pages[5:] for t in q]; T('level %s everywhere, no 95%% left' % n_, not any('95%' in t for t in al) and any('Shaded: ' + n_ in t for t in al) and any(n_ + ' for one y:' in t for t in al))
p = go([PLUS, PLUS, X]); r = Ref(powers(GX, 3), GY); gb = p.H.get('RG_B', p.G.get('RG_B')); gr = p.H.get('RG_RES', p.G.get('RG_RES')); T('RG_B and RG_RES hold the model on the screen, every digit', all(EQ(a, float(b_), 1e-9) for a, b_ in zip(gb, r.b)) and all(abs(a - float(b_)) < 1e-9 for a, b_ in zip(gr, r.res)) and 'degree 3' in p.ret)
print('point 2 and 3. what help says')
p = go([E, P('Help')] + [K(20)] * 6 + [X]); H = {int(q[0][16]): ' '.join(q) for _, q, _ in p.pages if q and q[0].startswith('RegressLab help')}
f = [fup(1, 7 - k - 1, Ref(powers(GX, k), GY).t[-1] ** 2) for k in (3, 4)]; T('help 3: the cubic earns its place (above %.4f), the quartic does not (above %.4f)' % tuple(f), f[0] < .05 < f[1] and 'cubic earns its place, and the quartic does not' in H[3])
T('help 3: R² never falls (a slope of 0 leaves it where it was)', 'always raises' not in H[3] and 'never lowers' in H[3])
for w, k in (('2p/n', 5), ('twice the mean', 5), ('±2s', 5), ('95 in 100 residuals', 5), ('rules of thumb', 5), ('4/n', 5), ('within 1E-6 of 1', 5), ('1E-10', 6), ('1 part in 1,000,000', 6), ('smaller of the two', 4), ('at the level chosen', 4)): T('help %d names "%s"' % (k, w), w in H[k])
T('every help page fits', not widths(p), widths(p)); T('the mean leverage is p/n', all(sum(Ref(powers(GX, k), GY).h) == k + 1 for k in (1, 3)))
print('point 1. a sweep: 400 random models of small whole numbers, the fit called directly')
pr = S(FILE, W + [X]); pr.go(); q = random.Random(11); worst = 0; n_ = 0; per = []
for i in range(400):
    pr.prec = bool(i % 2); n = q.randint(3, 9); m = q.choice([1, 2]); k = q.randint(1, min(n - 2, 5 if m == 2 else 4)); big = q.choice([0, 0, 1000]); y = [big + q.randint(-5, 20) for _ in range(n)]; cols = [[q.randint(-6, 6) for _ in range(n)] for _ in range(k if m == 2 else 1)]
    r = Ref(cols if m == 2 else powers(cols[0], k), y) if len(set(y)) > 1 else None; G = pr.G; G['RGMODE'] = m; G['RGN'] = n; G['RGK'] = len(cols); G['RGY'] = y; G['RGXM'] = Mat([[c[j] for c in cols] for j in range(n)]); G['RGNM'] = ['C%d' % j for j in range(len(cols))]; G['RGYN'] = 'y'; G['RGIN'] = [1] * len(cols); G['RGDEG'] = k
    ok = pr.ns['f_RGFIT'](); bad = r is None or r.sing
    if ok != (0 if bad else 1): per.append((i, 'made' if ok else 'refused', cols, y)); continue
    if bad: continue
    n_ += 1; e = max([abs(a - float(b_)) / max(1e-3, abs(float(b_))) for a, b_ in zip(G['RGBC'], r.b)] + [abs(a - b_) / max(1e-3, b_) for a, b_ in zip(G['RGSE'], r.se)] + [abs(a - float(b_)) for a, b_ in zip(G['RGLEV'], r.h)]); worst = max(worst, e)
    if e > 1e-6 or (G['RGPERF'] == 1) != r.perf or any((a == 0) != (b_ == 0) for a, b_ in zip(G['RGBC'], r.b)): per.append((i, e, cols, y))
T('%d fits: coefficients, SEs and leverages within 1E-6, a 0 is 0, a perfect fit is found, a model that cannot be made is refused' % n_, not per and n_ > 200, per[:2] or 'worst %.1e' % worst)
print("HP's published examples (round 129): the page of each names the book, its part number and page, and shows HP's answer beside this program's")
def poly_(x, k): return [[Fr(str(v)) ** j for v in x] for j in range(1, k + 1)]
def many_(*c): return [[Fr(str(v)) for v in z] for z in c]
EX_ = [i / 4 for i in range(4, 13)]
HP = [(poly_([3, 0, 5, 2, 1.5, 4, 1], 2), [29, 2, 67, 16, 11, 46, 7], ('part no. 09100-70800', 'program IV-8, page 31', 'y = 2 + 3x + 2x^2'), 'HP 9100A/B Stat-Pac, Vol. I, IV-8, page 31:  n = 7', None),
      (poly_([0, 1, 1.5, 3, 5], 2), [2.1, 2, -5, -24.5, -80], ('part no. 00065-90212, page 63', 'y = 2.28 + 1.85x − 3.66x^2', '−48.83'), 'HP-65 Stat Pac 1 (1974), page 63:  n = 5', ((4, 16), 'At x = 4, ŷ = ', -48.83)),
      (poly_(range(1, 8), 2), [5, 12, 34, 50, 75, 84, 128], ('part no. 00041-90030, page 49', 'y = −4.00 + 6.64x + 1.64x^2', 'R² = 0.98'), 'HP-41 Stat Pac (1984), page 49:  n = 7', None),
      (poly_([.8, 1, 1.2, 1.4, 1.6], 3), [24, 20, 10, 13, 12], ('part no. 00041-90030, page 47', 'y = 47.94 − 9.76x − 41.07x^2 + 20.83x^3', 'R² = 0.87'), 'HP-41 Stat Pac (1984), page 47:  n = 5', None),
      (poly_(EX_, 3), [2.72, 3.49, 4.48, 5.75, 7.39, 9.49, 12.18, 15.64, 20.09], ('HP-65 Stat Pac 2 (1975), page 39', 'part no. 00097-90021, page 14-04', 'y = −1.79 + 7.03x − 3.85x^2 + 1.31x^3'), 'HP-65 Stat Pac 2 (1975), page 39:  n = 9', ((0, 0, 0), 'At x = 0, ŷ = ', -1.79)),
      (many_([1.5, .45, 1.8, 2.8], [.7, 2.3, 1.6, 4.5]), [2.1, 4, 4.1, 9.4], ('part no. 00065-90212, page 61', 'y = −0.10 + 0.79 x1 + 1.63 x2', 'R² = 0.998411259', 'y = 6.37'), 'HP-65 Stat Pac 1 (1974), page 61:  n = 4', ((2, 3), 'At x1 = 2 and x2 = 3, ŷ = ', 6.37)),
      (many_([7, 1, 11, 11, 7], [25, 29, 56, 31, 52], [6, 15, 8, 8, 6]), [60, 52, 20, 47, 33], ('part no. 00041-90030, page 41', 'y = 103.4473 − 1.2841 x1 − 1.0369 x2 − 1.3395 x3', 'R² = 0.9989'), 'HP-41 Stat Pac (1984), page 41:  n = 5', None),
      (many_([70, 90, 85, 40, 100], [70.8, 60, 90, 70, 60]), [101000, 82190, 170000, 100000, 90000], ('part no. 00041-90094, pages 14 and 15', 'value = −118,499.03 + 314.71 depth + 2,892.02 frontage', '$99,678.08'), 'HP-41 Business Stat, Marketing, Sales, page 14:  n = 5', ((50, 70), 'A lot 50 feet deep, 70 feet wide: $', 99678.08))]
# HP's coefficients, as printed: constant first
HPB = ['2 3 2', '2.28 1.85 -3.66', '-4.00 6.64 1.64', '47.94 -9.76 -41.07 20.83', '-1.79 7.03 -3.85 1.31', '-0.10 0.79 1.63', '103.4473 -1.2841 -1.0369 -1.3395', '-118499.03 314.71 2892.02']
for i, (cols, y, says, src, at) in enumerate(HP, 1):
    r = Ref(cols, y); p = go([E, P('Load an example'), P("HP's published examples"), P(i), K(20), X]); pg_ = [q for _, q, _ in p.pages if q and q[0].startswith("HP's example: ")]; q = ' | '.join(pg_[0]) if pg_ else ''; b = p.G['RGBC']
    ok = p.err is None and len(pg_) == 1 and all(w in q for w in says) and "The data and the printed answer are Hewlett-Packard's." in q and p.scr and src in p.lastp() and not widths(p)
    e = max(abs(a - float(c)) / max(1, abs(float(c))) for a, c in zip(b, r.b)); hp = HPB[i - 1].split(); near = len(hp) == r.p and all(abs(float(h) - float(c)) <= .5000001 * 10 ** -len(h.partition('.')[2]) for h, c in zip(hp, r.b))
    line = [w for w in says if w.startswith('y = ' if i < 8 else 'value = ')][0].replace('− ', '-').replace('−', '-').replace('+ ', '').replace(',', ''); near = near and all(h in line for h in hp)       # and the page prints them so
    T("HP's example %d: credit and HP's answer on its page; the program's coefficients are the exact ones (largest relative difference %.0e); HP's are these, rounded" % (i, e), ok and e < 1e-9 and near, '' if ok and near else (p.err, widths(p), hp, [float(c) for c in r.b], q))
    if at: v = float(r.b[0] + sum(Fr(str(a)) * c for a, c in zip(at[0], r.b[1:]))); got = [z for z in pg_[0] if z.startswith(at[1])]; T("  and its prediction, %s, is the exact one, and HP's" % got, len(got) == 1 and got[0] == at[1] + (format(v, ',.2f')) and abs(v - at[2]) <= .00500001)
# R 4.6.1: x <- 1:7; y <- c(5,12,34,50,75,84,128); summary(lm(y ~ x + I(x^2))): x^2 p = 0.0977 on 4 df, F p = 0.0003; the remarks on the pages use these p values
R_ = rr('{f=function(m)summary(m)$coefficients[-1,4];y=c(2.1,2,-5,-24.5,-80);x=c(0,1,1.5,3,5);a=f(lm(y~x+I(x^2)))[2];y=c(5,12,34,50,75,84,128);x=1:7;b=f(lm(y~x+I(x^2)))[2];y=c(101000,82190,170000,100000,90000);d=c(70,90,85,40,100);w=c(70.8,60,90,70,60);c(a,b,f(lm(y~d+w)),summary(lm(c(29,2,67,16,11,46,7)~c(3,0,5,2,1.5,4,1)))$r.squared,summary(lm(c(5,12,34,50,75,84,128)~x))$r.squared)}')
T("R: the p-values and the two straight lines' R² in the remarks", ['%.4f' % v for v in R_] == ['0.0068', '0.0977', '0.1510', '0.0082', '0.9518', '0.9629'], R_)
print('entries tried: %d sessions on the screens and 400 direct fits' % TRIED[0]); end()
