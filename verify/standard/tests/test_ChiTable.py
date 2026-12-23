"""test_ChiTable.py -- the four-point standard (verify/standard/README.md) for ChiTable. Reference: chi-square tails in closed form, and the exact tests in whole numbers (math.comb), worked out apart from the program."""
from kit_number import *
P = lambda n: ('pick', n); L = Lab('programs/ChiTable_beta_ver04.txt', 'CHITABLE'); GO = [K(1)]; END = [K(4), P(0)]; X2 = 'χ²'
run = lambda ev, **k: L.run(GO + ev, tmax=k.pop('tmax', 40), **k)
num = lambda s: float(s.replace(',', '').replace('\u2212', '-').replace('+', '').replace(' ', ''))
norm = lambda z: math.erfc(-z / 2 ** .5) / 2
tail = lambda df, x: 1. if x <= 0 else math.erfc((x / 2) ** .5) if df == 1 else math.exp(-x / 2)
comb = math.comb
def fisher(a, b, c, d):
    r1, r2, c1 = a + b, c + d, a + c; w = [comb(r1, k) * comb(r2, c1 - k) for k in range(max(0, c1 - r2), min(r1, c1) + 1)]; o = comb(r1, a) * comb(r2, c); return sum(x for x in w if x * 10 ** 7 <= o * (10 ** 7 + 1)) / sum(w)
def fh(T, nr):
    x = T[:3] if nr == 2 else T[::2]; y = T[3:] if nr == 2 else T[1::2]; c = [p + q for p, q in zip(x, y)]; r = sum(x)
    w = [comb(c[0], a) * comb(c[1], b) * comb(c[2], r - a - b) for a in range(min(c[0], r) + 1) for b in range(min(c[1], r - a) + 1) if r - a - b <= c[2]]; o = comb(c[0], x[0]) * comb(c[1], x[1]) * comb(c[2], x[2]); return sum(v for v in w if v * 10 ** 7 <= o * (10 ** 7 + 1)) / sum(w), len(w)
def wils(k, n, s): z = 1.959964; q = z * z / n; p = k / n; return (p + q / 2 + s * z * (p * (1 - p) / n + q / (4 * n)) ** .5) / (1 + q)
def ref(T, nr, nc):
    R = [sum(T[i * nc:(i + 1) * nc]) for i in range(nr)]; Q = [sum(T[j::nc]) for j in range(nc)]; N = sum(T); E = [R[i] * Q[j] / N for i in range(nr) for j in range(nc)]
    d = dict(R=R, Q=Q, N=N, E=E, df=(nr - 1) * (nc - 1)); d['con'] = [(o - e) ** 2 / e for o, e in zip(T, E)]; d['x2'] = sum(d['con']); d['g2'] = sum(2 * o * math.log(o / e) for o, e in zip(T, E) if o)
    d['adj'] = [(T[i * nc + j] - E[i * nc + j]) / (E[i * nc + j] * (1 - R[i] / N) * (1 - Q[j] / N)) ** .5 for i in range(nr) for j in range(nc)]; d['p'] = tail(d['df'], d['x2']); d['pg'] = tail(d['df'], d['g2']); d['V'] = (d['x2'] / N) ** .5; d['C'] = (d['x2'] / (d['x2'] + N)) ** .5
    return d
near = lambda s, x, d: abs(num(s) - x) <= .5001 * 10 ** -d + 1e-9 * abs(x)
def rat(x):
    def f(s):
        if x > 1e6 or x < 1e-6: return s == ('> 1,000,000' if x > 1e6 else '< 0.000001')
        s = s.replace('= ', ''); d = len(s.split('.')[1]) if '.' in s else 0; return s[0] not in '<>' and near(s, x, d) and d == (0 if x >= 1e4 else 6 if x < .001 else 3)
    return f
def pval(s, p): return p < .0001001 if s == 'p < 0.0001' else s.startswith('p = ') and near(s[4:], p, 4)
def hold(name, T, nr, nc, al=.05, ev=None):
    m = nr * nc; r = run((ev or [P({(2, 2): 1, (2, 3): 2, (3, 2): 3}[nr, nc]), K(50), F(*T), S(6)]) + [S(2)] * (6 if m == 4 else 5) + END, tmax=60)
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    d = ref(T, nr, nc); e = []; g = lambda w: [x.replace('\u2212', '-') for x in page(r, w)]
    def want(t, pat, *cs):
        q = next((re.fullmatch(pat, x) for x in t if re.fullmatch(pat, x)), None)
        if not q: e.append(('missing', pat, t)); return
        for s, c in zip(q.groups(), cs):
            if c is not None and not (c(s) if callable(c) else near(s, c, len(s.split('.')[1]) if '.' in s else 0)): e.append((pat[:40], s, c))
    t = g('Observed (black)'); a = [x for x in t if re.fullmatch(r'-?[\d,]+\.\d\d', x)]
    if len(a) != m or not all(near(s, x, 2) for s, x in zip(a, d['E'])): e.append(('E', a, d['E']))
    if not all('{:,}'.format(o) in t for o in T) or not any(x == 'N = {:,}'.format(d['N']) for x in t): e.append(('O', t))
    t = g('Row %, column %')
    for k, w in (('row', [100 * T[i] / d['R'][i // nc] for i in range(m)]), ('col', [100 * T[i] / d['Q'][i % nc] for i in range(m)]), ('all', [100 * o / d['N'] for o in T])):
        a = [x[4:-1] for x in t if re.fullmatch(k + r' [\d.]+%', x)]
        if len(a) != m or not all(near(s, x, 1) for s, x in zip(a, w)): e.append((k, a, w))
    t = g('test of independence'); N_ = r'([\d,.]+)'; sg = d['p'] < al
    want(t, X2 + r' = sum of \(O - E\)² / E = ' + N_, d['x2']); want(t, r'p-value (p .*?)   \(right tail, df = (\d)\)', lambda s: pval(s, d['p']), d['df']); want(t, r"Effect size: Cramer's V = ([\d.]+) \((\w+)( in this sample)?\)", d['V'], lambda s: s == ('negligible' if d['V'] < .1 else 'small' if d['V'] < .3 else 'medium' if d['V'] < .5 else 'large'), lambda s: bool(s) == (not sg and d['V'] >= .1))
    want(t, r'Also in software: contingency coefficient C = ([\d.]+)', d['C']); want(t, r'and likelihood-ratio G² = ([\d,.]+),  (p .*)', d['g2'], lambda s: pval(s, d['pg'])); want(t, r'Min expected ([\d,.]+); cells with E < 5: (\d) of (\d)', min(d['E']), sum(x < 5 - 1e-9 for x in d['E']), m)
    if any(x.startswith('REJECT') for x in t) != sg or any(x.startswith('DO NOT REJECT') for x in t) == sg: e.append(('decision', t))
    t = g('Contribution to'); a = [x for x in t if re.fullmatch(r'adj [+-][\d,.]+', x)]
    if len(a) != m or not all(near(s[4:], x, 2) for s, x in zip(a, d['adj'])): e.append(('adj', a, d['adj']))
    if not all(any(near(x, c, 2) for x in t if re.fullmatch(r'[\d,]+\.\d\d', x)) for c in d['con']): e.append(('con', t))
    t = g('What it means'); st = next(x for x in t if x.startswith('Strength: V'))
    if ('too few cases to be sure' in st) != (not sg and d['V'] >= .1) or ('The data show an association between the' in t) != sg: e.append(('words', st, t))
    if m == 4:
        t = g('More for a 2'); a, b, c_, dd = T; R = d['R']; p1, p2 = a / R[0], c_ / R[1]; pb = d['Q'][0] / d['N']; h = .5 * (min(T) == 0); A, B, G, D = a + h, b + h, c_ + h, dd + h; S_ = r'([+-]?[\d,.]+)'; Q_ = r'((?:[=<>] )?[\d,.]+)'
        want(t, r'z, two proportions = (-?[\d.,]+);.*', (p1 - p2) / (pb * (1 - pb) * (1 / R[0] + 1 / R[1])) ** .5); y = sum(max(0, abs(o - x) - .5) ** 2 / x for o, x in zip(T, d['E'])); want(t, 'Yates corrected ' + X2 + r' = ([\d,.]+),  (p .*)', y, lambda s: pval(s, tail(1, y)))
        if min(R[0], d['Q'][0]) - max(0, d['Q'][0] - R[1]) <= 3000:
            f = fisher(*T); i = t.index("Fisher's exact test, two-sided:"); pval(t[i + 1], f) or e.append(('Fisher', t[i + 1], f))
        else: any('table too large here' in x for x in t) or e.append(('Fisher big', t))
        rd = p1 - p2; lo = rd - ((p1 - wils(a, R[0], -1)) ** 2 + (wils(c_, R[1], 1) - p2) ** 2) ** .5; hi = rd + ((wils(a, R[0], 1) - p1) ** 2 + (p2 - wils(c_, R[1], -1)) ** 2) ** .5
        want(t, r'Risk diff\. p₁ - p₂ = ' + S_ + r' \(' + S_ + ', ' + S_ + r'\)', rd, lo, hi)
        rr = (A / (A + B)) / (G / (G + D)); s = 1.959964 * (1 / A - 1 / (A + B) + 1 / G - 1 / (G + D)) ** .5; want(t, r'Relative risk p₁/p₂ ' + Q_ + r' \(' + Q_ + ', ' + Q_ + r'\)', rat(rr), rat(rr * math.exp(-s)), rat(rr * math.exp(s)))
        o = A * D / B / G; s = 1.959964 * (1 / A + 1 / B + 1 / G + 1 / D) ** .5; want(t, r'Odds ratio ad/bc ' + Q_ + r' \(' + Q_ + ', ' + Q_ + r'\)', rat(o), rat(o * math.exp(-s)), rat(o * math.exp(s)))
    elif min(d['E']) < 5 - 1e-9:
        p, k = fh(T, nr); q = next((x for x in t if 'exact test (Freeman-Halton): ' in x), '')
        if k <= 10000 and not pval(q.split('Halton): ')[-1], p) or k > 10000 and 'merge cells' not in ' '.join(t): e.append(('exact', q, p, k))
    if abs(r.G['CS_X2'] - d['x2']) > 1e-8 * max(1, d['x2']) or abs(r.G['CS_P'] - d['p']) > 1e-6 * d['p'] or r.G['CS_N'] != d['N']: e.append('Home')
    return C.ok(name, not e, e[:3])
rng = random.Random(8)
for T in ((53, 430, 15, 176), (64, 451, 4, 155), (3, 1, 1, 3), (5, 0, 0, 5), (10, 10, 10, 10), (1, 1, 1, 1), (0, 7, 5, 3), (1, 0, 0, 1), (50, 40000, 30, 50000), (100000, 100000, 100000, 100000), (1, 100000, 100000, 1), (1500, 1500, 1500, 1400), (99999, 1, 3, 100000), (2, 1000, 0, 12)): hold('2 x 2 %s' % (T,), list(T), 2, 2)
for T, nr in (((762, 327, 468, 484, 239, 477), 2), ((762, 484, 327, 239, 468, 477), 3), ((1, 2, 3, 4, 5, 6), 2), ((1, 0, 0, 0, 1, 1), 2), ((0, 3, 4, 0, 1, 2), 3), ((100000,) * 6, 3), ((4, 150, 140, 5, 140, 150), 2), ((20, 20, 20, 20, 20, 20), 2), ((3, 900, 700, 2, 800, 900), 2)): hold('%d x %d %s' % (nr, 6 // nr, T), list(T), nr, 6 // nr)
for i in range(40):
    nr, nc = rng.choice(((2, 2), (2, 3), (3, 2))); top = rng.choice((6, 25, 300, 9000, 100000)); T = [rng.randint(0, top) for _ in range(nr * nc)]
    if all(sum(T[j * nc:(j + 1) * nc]) for j in range(nr)) and all(sum(T[j::nc]) for j in range(nc)): hold('%d x %d %s' % (nr, nc, T), T, nr, nc)
# ten times the data, a tenth: the words follow from the table
def words(name, T, ev, *w, no=()):
    r = run([P(1), K(50), F(*T), S(6)] + ev + END); t = next((txt(r, i) for i in reversed(pages(r)) if any('Same table,' in x for x in txt(r, i))), []); s = ' '.join(t); C.ok(name, not r.err and not r.left and all(x in s for x in w) and not any(x in s for x in no), (r.err, r.left, s))
UP, DOWN = [S(6), P(2), K(1)], [S(6), P(3), K(1)]
words('x10, tea table: V stays large, and no "tiny effect"', (3, 1, 1, 3), UP, 'The effect is the same size. Only the larger sample is enough evidence to reject H₀.', '0.500', no=('tiny', 'collapses'))
words('x10, four equal counts: p stays 1', (10, 10, 10, 10), UP, 'stays 0.', 'so p stays 1.0000, however large the sample is.', no=('smaller', 'tiny'))
words('x10, death penalty by defendant: significant, and still tiny', (53, 430, 15, 176), UP, 'and still tiny.', '0.047', 'REJECT H₀')
words('x10, still not significant', (50, 50, 50, 51), UP, 'still not below α', no=('tiny',))
words('x10, significant before and after', (64, 451, 40, 155), UP, 'The size of the effect did not change.')
words('a tenth: a small sample can miss an effect', (530, 4300, 150, 1760), DOWN, 'p is no longer below α: a small sample can miss an effect.')
words('a tenth: rounding changed the table', (14, 26, 25, 15), DOWN, 'which changed the % and V a bit')
r = run([P(1), K(50), F(4000, 4300, 1500, 1760), S(6), S(6), P(2), K(4), P(0)]); C.ok('x10 past the limit: the message names the limit that is tested', not r.err and not r.left and 'N would pass 100,000,' in r.msgs[0], r.msgs)
r = run([P(1), K(50), F(4, 26, 25, 15), S(6), S(6), P(3), K(4), P(0)]); C.ok('a tenth of 4 is refused in words', not r.err and 'round to 0' in r.msgs[0], r.msgs)
# unusual numbers in both forms, and tables that cannot be tested
for v, w in ((-1, 'cannot be negative'), (100001, 'at most 100,000'), (1e99, 'at most 100,000'), (2.5, 'whole numbers')):
    r = run([P(1), S(1), F(v), S(5), P(0)]); C.ok('one cell = %s: words say why' % v, not r.err and not r.left and w in r.msgs[0], r.msgs or r.err)
for q, w in (((-1, 5, 5, 5), 'cannot be negative'), ((100001, 5, 5, 5), 'was not changed'), ((0, 0, 5, 5), 'adds to 0'), ((0, 5, 0, 5), 'adds to 0'), ((0, 0, 0, 0), 'empty')):
    r = run([P(1), K(50), F(*q)] + [S(6)] * (max(q) < 1e5) + [S(5), P(0)]); C.ok('the table %s: words say why' % (q,), not r.err and not r.left and any(w in x for x in r.msgs), r.msgs or r.err)
r = run([P(1), K(50), F([1, 2]), S(5), P(0)]); C.ok('a list is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'], r.msgs)
for v in (0, .0009, .21, 1, -3): r = run([P(11), F(v), P(0)]); C.ok('α = %s is refused with the limits' % v, not r.err and 'from 0.001 to 0.2' in r.msgs[0], r.msgs)
hold('α = 0.2: the decision follows', [64, 451, 40, 155 + 200], 2, 2, .2, [P(11), F(.2), P(1), K(50), F(64, 451, 40, 355), S(6)])
r = run([P(5), P(10), P(0)]); C.ok('results without a table: words say what to do', not r.err and all('No table yet' in x for x in r.msgs) and len(r.msgs) == 2, r.msgs)
# every plot of every shape, taps, drags, keys
for T, k, q in (((53, 430, 15, 176), 1, 6), ((762, 327, 468, 484, 239, 477), 2, 5), ((762, 484, 327, 239, 468, 477), 3, 5), ((90000, 100000, 80000, 70000), 1, 6), ((1, 100000, 100000, 1), 1, 6)):
    r = run([P(k), K(50), F(*T), S(6), S(3), ('tap', 60, 150), K(8), K(2), K(12), S(1), S(4), ('tap', 60, 100), K(50), K(1), S(2), K(7), K(8), S(5), S(2), K(8)] + ([S(2), K(7), K(8), ('tap', 150, 100)] if q == 6 and T[1] < 9000 else []) + [K(4), P(0)], tmax=60); C.ok('all plots, keys and taps: %s' % (T,), not r.err and not r.left, (r.err, r.left, r.msgs))
    if T[1] == 100000 and k == 1: C.ok('an axis past 100,000 is whole, in thousands: %s' % (T,), has(r, 'k = 1,000') and any(re.fullmatch(r'\d+k', x) for i in pages(r) for x in txt(r, i)))
r = run([P(1), K(50), F(50, 40000, 30, 50000), S(6), K(4), P(10)] + END); t = last(r); C.ok('Fisher corner table: counts of 40,000 and totals are whole', all(x in t for x in ('40,000', '50,000', '90,000', '40,050', '50,030', '90,080')), t)
n = []
for q in (6, 0): L.run(GO + [P(1), K(50), F(1500, 1500, 1500, 1400), S(6), K(4), P(10)] + [K(7)] * q + END, tmax=60); n.append(L.p.nst)
C.ok('keys on a Fisher plot near 3,000 tables cost under a second each on a G1 (0.17 ms a statement)', (n[0] - n[1]) * .17e-3 / 6 < 1, (n[0] - n[1]) * .17e-3 / 6)
said = []; L.wrap('csBusy', lambda g, m: (said.append(m), g(m))[1]); r = run([P(1), K(50), F(1500, 1500, 1500, 1400), S(6), K(4), P(10)] + END, tmax=60); r2 = run([P(2), K(50), F(3, 90, 70, 2, 80, 90), S(6)] + [S(2)] * 4 + END, tmax=60)
C.ok('long counts say so first', not r.err and not r2.err and len(said) == 3 and all(x.startswith('Working: ') for x in said), said)
# help
r = run([P(13)] + [K(1)] * 8 + [P(13), K(1), K(4), P(12), P(1), S(6), P(5), K(1), K(1), S(6), P(6), K(4)] + END); C.ok('help: eight pages, the words from the results menu, Esc leaves', not r.err and not r.left and has(r, 'help 8/8', 'Adjusted residual (adj): how far O is from E', 'C: an older measure', 'G²: a second way', 'Newcombe 1998', 'Freeman-Halton 1951', 'ChiTable beta ver04', 'Limits: counts to 100,000'), r.err or r.left)
r = run([P(12), P(5), K(1), P(0)]); C.ok("Simpson's page", not r.err and not r.left)
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
for T_, ad, pr, w in (((1, 3, 3, 1), '-8', '256', '= 8 \u00d7 (\u22128)\u00b2 / 256'), ((0, 5, 5, 0), '-25', '625', '= 10 \u00d7 (\u221225)\u00b2 / 625'), ((3, 1, 1, 3), '8', '256', '= 8 \u00d7 8\u00b2 / 256')):
    r = run([P(1), K(50), F(*T_), S(6)] + [S(2)] * 6 + END); L.p.G['CSXAD'] = ad; L.p.G['CSXPR'] = pr      # the CAS gives these two on the calculator
    L.f('csPageExact'); t = [x[1] for x in visible(L.p.cur['G1'])]; C.ok('%s: a negative ad - bc stands in brackets before it is squared' % (T_,), not r.err and any(mi(x).strip() == w for x in t), t)
words('N / 10 with changed percentages: the page does not call them the same', (53, 430, 15, 176), DOWN, 'which changed the % and V a bit', 'the changed %', no=('the same percentages',))
layout(L); C.end()
