"""test_DrugSampLab.py -- the four-point standard (verify/standard/README.md) for DrugSampLab.  Reference: exact counting with whole numbers for the hypergeometric and binomial sums, the beta-binomial from log-gammas, and t quantiles from Simpson's rule, all written here."""
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/DrugSampLab_beta_ver07.txt', 'DRUGSAMPLAB', quiet=('sz_EscHit',)); SK = S; DR = {}; rng = random.Random(7)
def count(n):
    def g(f, *a): DR[n] = DR.get(n, 0) + 1; return f(*a)
    L.wrap(n, g)
for n in ('sz_HypDraw', 'sz_BinDraw', 'sz_BayDraw', 'sz_OCPic', 'sz_OCDraw', 'sz_WtDraw', 'sz_TabDraw', 'sz_TabPlot'): count(n)
def run(ev, **k): DR.clear(); return L.run([K(1)] + ev + [P(10)], tmax=k.pop('tmax', 40), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
# ---- the reference
def hyp(N, G, n, lo): d = math.comb(N, n); return Q(sum(math.comb(G, k) * math.comb(N - G, n - k) for k in range(max(lo, 0), min(n, G) + 1) if n - k <= N - G), d)
def bnm(n, p, d): return sum(math.comb(n, j) * (1 - p) ** j * p ** (n - j) for j in range(min(d, n) + 1))
def krof(N, p): return math.ceil(p * N)
def least(f, lo, hi):
    "the first n in lo..hi for which f holds (f stays true)"
    if hi < lo or not f(hi): return None
    while lo < hi:
        m = (lo + hi) // 2
        if f(m): hi = m
        else: lo = m + 1
    return lo
def hmin(N, c, p, d): K0 = krof(N, p) - 1; return least(lambda n: hyp(N, K0, n, n - d) <= 1 - c, d + 1, N)
def bmin(c, p, d): return least(lambda n: bnm(n, p, d) <= 1 - c, d + 1, 20000 if p > Q(9, 10) else 2000)
lb = lambda a, b: math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
def post(N, n, x, p, a, b):
    "P(at least p N units are drug | x of n), prior Beta(a, b)"
    m = N - n; t = krof(N, p) - x
    return min(1, math.fsum(math.exp(math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1) + lb(a + x + y, b + n - x + m - y) - lb(a + x, b + n - x)) for y in range(max(t, 0), m + 1)))
def simp(f, a, b, n): h = (b - a) / n; return h / 3 * (f(a) + f(b) + 4 * math.fsum(f(a + h * i) for i in range(1, n, 2)) + 2 * math.fsum(f(a + h * i) for i in range(2, n, 2)))
def tq(v, up):
    "the t-value with probability `up` above it; t = sqrt(v) tan(u) makes the density a power of a cosine"
    k = math.exp(math.lgamma((v + 1) / 2) - math.lgamma(v / 2)) / math.sqrt(math.pi); lo, hi = 0, math.pi / 2
    for _ in range(50):
        m = (lo + hi) / 2
        if .5 - k * simp(lambda u: math.cos(u) ** (v - 1), 0, m, 400) > up: lo = m
        else: hi = m
    return math.sqrt(v) * math.tan(lo)
def pst(p): p = float(p); return '= 0' if p <= 0 else '= 1' if p >= 1 else '< 0.0001' if p < .0001 else '> 0.9999' if p > .9999 else '= ' + fx(p, 4)
def pref(p, r): return '= ' + fx(p, 7) if 1e-7 < abs(float(p - r)) < .00005 else pst(p)
g = lambda v, m=0: next('{:,.{}f}'.format(v, d) for d in range(m, 5) if abs(v - round(v, d)) < 1e-9)
I = lambda n: 'none' if n is None else '{:,}'.format(n)
def setup(N, c, p, d=0, a=1, b=1): return [P(1), F(N, float(c), float(p), d, a, b)]
# ---- the plans
CASES = [(100, '.95', '.9', 0), (100, '.95', '.9', 2), (1000, '.95', '.9', 1), (10, '.95', '.9', 0), (10, '.9', '.9', 0), (1, '.95', '.9', 0), (2, '.5', '.5', 1), (50, '.99', '.7', 5), (400, '.999', '.95', 3), (37, '.8', '.333', 2), (10000, '.95', '.9', 0), (2500, '.9999', '.99', 1), (15, '.95', '.001', 0), (500, '.9', '.999', 0), (20, '.95', '.9', 20)]
for N, c, p, d in CASES:
    qc, qp = Q(c), Q(p); K0 = krof(N, qp) - 1; e = []; r = run(setup(N, qc, qp, d) + [P(2), K(4), P(3), K(4)])
    if bad(r): C.ok('N %d c %s p %s d %d' % (N, c, p, d), False, bad(r)); continue
    H = [hmin(N, qc, qp, j) for j in range(3)]; B = [bmin(qc, qp, j) for j in range(3)]; n = r.G['SZNT']; j = r.G['SZJ']; x = n - j; hd = hmin(N, qc, qp, d); bd = bmin(qc, qp, d)
    T = page(r, 'Hypergeometric: claim'); w = [('Least n (0, 1, 2 negatives): ' + ', '.join(map(I, H)))]; op = hyp(N, K0, n, x); w.append('If K = K₀ = %s: P(X ≥ %s) %s' % (I(K0), I(x), pref(op, 1 - qc)))
    w.append(('≤ 1 - c = %s: the claim is SUPPORTED' if op <= 1 - qc else '> 1 - c = %s: the claim is NOT supported') % g(float(1 - qc), 2)); kl = 0 if x == 0 else least(lambda k: hyp(N, k, n, x) > 1 - qc, x, N - j)
    w.append('Lower %s%% confidence bound: K ≥ %s (%s%%)' % (g(float(qc * 100)), I(kl), fx(100 * kl / N, 2 if N > 1000 else 1))); w = [y.replace('confidence', 'conf.') if len(y) > 46 and y.startswith('Lower') else y for y in w]
    if hd is not None and n != hd: e.append(('the plan', n, hd))
    e += [(y, T) for y in w if y not in T]
    T = page(r, 'Binomial approximation'); w = ['Hypergeometric (N = %s): %s' % (I(N), ', '.join(map(I, H))), 'Binomial (N → ∞): ' + ', '.join(map(I, B)), 'Your n, x: hyper P %s, binom P %s' % (pref(op, 1 - qc), pref(bnm(n, 1 - qp, n - x) if 0 else sum(math.comb(n, k) * qp ** k * (1 - qp) ** (n - k) for k in range(x, n + 1)), 1 - qc))]
    if hd is not None: w.append('Same least n (%d neg): N hardly matters' % d if bd == hd else 'Binomial: %s more (%d neg), the safe side' % (I(bd - hd), d))
    e += [(y, T) for y in w if y not in T]
    M = r.G['SZBNM']
    for i in range(1, M + 1):
        h = float(hyp(N, K0, i, i - d)) if i <= N else -1; b = float(bnm(i, qp, d))
        if abs(r.G['SZBNH'][i - 1] - h) > 1e-9 or abs(r.G['SZBNB'][i - 1] - b) > 1e-9: e.append(('curve', i, r.G['SZBNH'][i - 1], h, r.G['SZBNB'][i - 1], b)); break
    C.ok('N = %s, c = %s, p0 = %s, %d negatives: least n, P, verdict, bound and both curves' % (I(N), c, p, d), not e, e[:2])
# results typed in
for N, c, p, n, x in ((100, '.95', '.9', 24, 23), (100, '.95', '.9', 36, 35), (100, '.95', '.9', 100, 90), (100, '.95', '.9', 5, 0), (3000, '.95', '.5', 40, 27), (60, '.99', '.75', 30, 29), (7, '.8', '.6', 4, 4)):
    qc, qp = Q(c), Q(p); K0 = krof(N, qp) - 1; r = run(setup(N, qc, qp) + [P(8), F(n, x), K(4), P(4), K(4)]); e = [bad(r)] if bad(r) else []
    if not e:
        T = page(r, 'Hypergeometric: claim'); op = hyp(N, K0, n, x); w = ['If K = K₀ = %s: P(X ≥ %s) %s' % (I(K0), I(x), pref(op, 1 - qc)), ('≤ 1 - c = %s: the claim is SUPPORTED' if op <= 1 - qc else '> 1 - c = %s: the claim is NOT supported') % g(float(1 - qc), 2)]; e += [(y, T) for y in w if y not in T]
        T = page(r, 'Bayes: prior'); pp = post(N, n, x, qp, 1, 1); w = 'P(at least %s of %s drug | data) %s' % (I(K0 + 1), I(N), pref(pp, float(qc))); e += [] if w in T else [(w, T)]
        C.ok('Home, N = %d, %d of %d: EX_P, EX_LB, EX_PB' % (N, x, n), abs(r.G['EX_P'] - float(op)) < 1e-9 and abs(r.G['EX_PB'] - pp) < 1e-9 and abs(r.G['EX_LB'] * N - (0 if x == 0 else least(lambda k: hyp(N, k, n, x) > 1 - qc, x, N - n + x))) < 1e-6, (r.G['EX_P'], r.G['EX_PB'], r.G['EX_LB']))
    C.ok('N = %d, %d of %d tested hold the drug: both answers' % (N, x, n), not e, e[:2])
# a number that looks like its limit
hit = 0
for N in range(60, 1500):
    for n in range(20, 31):
        K0 = krof(N, Q(9, 10)) - 1; q = hyp(N, K0, n, n)
        if 0 < q - Q(5, 100) < Q(4, 100000):
            r = run(setup(N, .95, .9) + [P(8), F(n, n), K(4)]); hit += 1; T = page(r, 'Hypergeometric: claim'); C.ok('N = %d, n = %d: P = %.7f is not shown as the limit 0.0500' % (N, n, q), not bad(r) and any(fx(q, 7) in t for t in T) and '> 1 - c = 0.05: the claim is NOT supported' in T, T)
    if hit >= 2: break
C.ok('such a case was found', hit > 0, hit)
# Bayes: least n and priors
for N, c, p, a, b in ((100, .95, '.9', 1, 1), (100, .95, '.9', .5, .5), (50, .99, '.8', 2, 3), (300, .9, '.5', 1, 1), (100, .95, '.9', 100, .1), (30, .95, '.9', .1, 100)):
    r = run(setup(N, c, Q(p), 0, a, b) + [P(4), K(4)]); y = next(n for n in range(N + 1) if post(N, n, n, Q(p), a, b) >= c - 1e-9); T = page(r, 'Bayes: prior'); C.ok('prior Beta(%s, %s), N = %d: least n %d' % (a, b, N, y), not bad(r) and any('this N %d;' % y in t for t in T) and ('Least n 0: the prior alone reaches c, before any test.' in T) == (y == 0), T)
# ---- the OC curve
for N, d, n in ((100, 0, 23), (100, 2, 50), (1000, 1, 45), (37, 0, 12), (10000, 3, 90)):
    r = run(setup(N, .95, .9, d) + [P(5), K(33), K(8), K(8), K(4)]); e = [bad(r)] if bad(r) else []; n = r.G['SZNT']; W = 282
    if not e:
        for i in range(1, W + 1, 7):
            th = Q(2 * i - 1, 2 * W); k = math.floor(th * N); h = float(hyp(N, k, n, n - d)); b = float(bnm(n, th, d))
            if abs(r.G['SZOCH'][i - 1] - h) > 1e-8 or abs(r.G['SZOCB'][i - 1] - b) > 1e-8: e.append((i, r.G['SZOCH'][i - 1], h, r.G['SZOCB'][i - 1], b))
        for th in (Q(80, 100), Q(82, 100)): k = math.floor(th * N); w = 'θ = %.3f, K = %s: the claim is false; supported with P %s' % (th, I(k), pst(hyp(N, k, n, n - d))); e += [] if has(r, w) else [(w, last(r))]
        if r.G['SZOCFL'] != 1: e.append('no full curve')
    C.ok('OC curve, N = %s, n = %d, %d negatives: both curves and the sentence' % (I(N), n, d), not e, e[:2])
r = run([P(5)] + [K(8)] * 15 + [K(4)]); C.ok('OC: right of p0 the sentence says that the claim is true', has(r, 'θ = 0.950, K = 95: the claim is true; supported with P %s' % pst(hyp(100, 95, 23, 23))), last(r))
C.ok('OC: moving the red line draws no curve again', DR['sz_OCPic'] == 2 and DR['sz_OCDraw'] == 17, dict(DR))
r = run([P(5), K(33), K(33), K(33), K(4)]); C.ok('OC: keys without a job draw nothing', not bad(r) and DR == {'sz_OCPic': 2, 'sz_OCDraw': 2}, dict(DR))
r = run([P(5), K(50), K(4)]); C.ok('OC: a new n shows a quick curve, then the full one', not bad(r) and DR['sz_OCPic'] == 4 and r.G['SZNT'] == 24, dict(DR))
for p, z in ((.9, 'Zoom'), (.31, 'Zoom'), (.3, 'Zoom'), (.29, ''), (.05, '')):
    r = run(setup(100, .95, p) + [P(5), K(30), P(3), K(4)]); zm = L.p.menu if 0 else r.G['SZOCL']; C.ok('OC, p0 = %s: zoom %s' % (p, 'works' if z else 'says why not'), not bad(r) and (zm > 0) == bool(z) and (z or 'too near 0 to zoom' in r.msgs[0]), (zm, r.msgs))
r = run(setup(100, .95, .95) + [P(5), SK(5), K(4)] + setup(100, .95, .4) + [P(5), K(4)]); C.ok('OC: a zoom does not outlive a p0 that it would hide', not bad(r) and r.G['SZOCL'] < .4, r.G['SZOCL'])
r = run([P(5), TAP(200, 28), TAP(280, 28), TAP(170, 100), K(30), P(2), K(4)]); C.ok('OC: taps on the slider and the curve, then least n', not bad(r) and r.G['SZNT'] == 23, (bad(r), r.G['SZNT']))
# ---- the weights
EXW = [.512, .498, .505, .521, .487, .509, .515, .493, .502, .511]
def wt(name, go, n, m, s, N=100, c=.95, H=None):
    r = run(setup(N, c, .9) + [P(6)] + go + [K(33), K(4)], H=H); T = page(r, 'Total net weight'); t = N * m; se = N * s / n ** .5 * ((N - n) / N) ** .5; t2 = tq(n - 1, (1 - c) / 2); t1 = tq(n - 1, 1 - c); lo, hi, bd = t - t2 * se, t + t2 * se, t - t1 * se
    def W(v): return fx(v, max(0, 2 - math.floor(math.log10(v)))) if 0 < v < .01 else fx(v, 4 if v < 1 else 3 if v < 10 else 2 if v < 1000 else 1 if v < 1e5 else 0)
    cc = g(c * 100); e = [bad(r)] if bad(r) else []; see = n * m * (1 - 1e-9)
    if bd < see: w = ['These weights vary too much for this method: weigh more units.', 'All you can say: at least the %s g that you weighed.' % W(n * m)]; x = n * m
    else: w = ['%s%% CI: %s g (all that was weighed) to %s g' % (cc, W(n * m), W(hi)) if lo < see else '%s%% CI: %s to %s g' % (cc, W(lo), W(hi)), 'At %s%% confidence the total is at least %s g.' % (cc, W(bd))]; x = bd
    e += [(y, T) for y in w if not any(u.startswith(y) for u in T)]; e += [] if abs(r.G['EX_TLB'] - x) < 1e-7 * max(1, x) and abs(r.G['EX_TOT'] - t) < 1e-9 * max(1, t) else [(r.G['EX_TLB'], x)]
    if any('−' in u and 'CI' in u for u in T): e.append(('a total below 0', T))
    return C.ok('weights, %s' % name, not e, e[:2])
def ms(L_): m = math.fsum(L_) / len(L_); return len(L_), m, (math.fsum((x - m) ** 2 for x in L_) / (len(L_) - 1)) ** .5
wt('the demo', [P(3)], *ms(EXW)); wt('ENFSI section 7', [P(2), F(23, .265, .023)], 23, .265, .023); wt('5 units, mean 25 g, SD 200 g', [P(2), F(5, 25, 200)], 5, 25, 200); wt('the interval alone starts too low', [P(2), F(5, 25, 24)], 5, 25, 24)
wt('every unit weighed', [P(2), F(100, .5, .02)], 100, .5, .02); wt('SD 0', [P(2), F(10, 1, 0)], 10, 1, 0); wt('a millionth of a gram', [P(2), F(10, 1e-6, 1e-7)], 10, 1e-6, 1e-7); wt('the largest numbers', [P(2), F(50, 10000, 1000)], 50, 10000, 1000, 10000); wt('two units, c = 0.9999', [P(2), F(2, 1, .001)], 2, 1, .001, 100, .9999)
D1 = [round(rng.gauss(.4, .03), 3) for _ in range(40)]; wt('40 weights in D1', [P(1)], *ms(D1), 500, .9, H={'D1': D1})
C.ok('ENFSI prints 26.500 ± 0.873 g: the half-width agrees', abs(tq(22, .025) * 100 * .023 / 23 ** .5 * .77 ** .5 - .873) < 5e-4)
for w, ev, H, words in (('one weight', [P(1)], {'D1': [.5]}, 'at least two values'), ('a weight of 0', [P(1)], {'D1': [.5, 0, .4]}, 'must be positive'), ('a huge number', [P(1)], {'D1': [.5, 1e99]}, 'too large'), ('101 weights of 100 units', [P(1)], {'D1': [.5] * 101}, 'raise N in Set up'), ('n = 1', [P(2), F(1, .5, .1)], None, 'whole number from 2'), ('n = 5.5', [P(2), F(5.5, .5, .1)], None, 'whole number from 2'), ('n = 101', [P(2), F(101, .5, .1)], None, 'whole number from 2'), ('mean 0', [P(2), F(5, 0, .1)], None, '0.000001 to 10,000 g'), ('SD -1', [P(2), F(5, 1, -1)], None, 'from 0 to 1,000 g'), ('SD 1,001', [P(2), F(5, 1, 1001)], None, 'from 0 to 1,000 g')):
    r = run([P(6)] + ev, H=H); C.ok('weights, %s: refused in words' % w, not bad(r) and len(r.msgs) == 1 and words in r.msgs[0], (bad(r), r.msgs))
r = run([P(6), P(3), K(4)] + setup(5, .95, .9) + [P(6)]); C.ok('weights of 10 units, then N = 5: said', not bad(r) and 'load them again' in r.msgs[-1], (bad(r), r.msgs))
# ---- the forms
st = lambda r: tuple(r.G[k] for k in ('SZN', 'SZC', 'SZP0', 'SZD', 'SZA', 'SZB', 'SZNT', 'SZJ'))
BAD = {0: ((0, -5, 10001, 1e99, .5, 99.5), ('1 to 10,000',)), 1: ((0, 1, 1.2, .3, .49, .99995, 95, -1), ('0.5 to 0.9999',)), 2: ((0, 1, .0005, .9995, 90, -1), ('0.001 to 0.999',)), 3: ((-1, 21, 1.5, 1e9), ('0 to 20',)), 4: ((0, .05, 101, -1), ('0.1 to 100',)), 5: ((0, .05, 101, -1), ('0.1 to 100',))}
refusals(L, 'set up', [K(1), P(1)], [100, .95, .9, 0, 1, 1], BAD, None, st, [P(10)])
BAD = {0: ((0, 101, 22.5, -1, 1e99), ('1 to N = 100',)), 1: ((24, -1, 1.5, 1e99), ('0 to n = 23',))}
refusals(L, 'a result', [K(1), P(8)], [23, 23], BAD, None, st, [K(4), P(10)], [P(10)])
r = run([P(1), F(None, None, None, None, 1.234, None)]); C.ok('a prior of 1.234 is rounded, and it says so', not bad(r) and 'rounded to 2 decimals' in r.msgs[0] and r.G['SZA'] == 1.23, r.msgs)
# ---- keys
for w, go, n, dead in (('hypergeometric', [P(2)], 'sz_HypDraw', []), ('binomial', [P(3)], 'sz_BinDraw', [K(45)]), ('Bayesian', [P(4)], 'sz_BayDraw', [K(2)]), ('weight', [P(6), P(3)], 'sz_WtDraw', [SK(4), K(7)]), ('tables', [P(7)], 'sz_TabDraw', [SK(3), K(2)])):
    r = run(go + [K(33), K(33), TAP(160, 24)] + dead + [K(4)]); C.ok('%s page: a key without a job draws nothing' % w, not bad(r) and DR[n] == 1, (bad(r), dict(DR)))
L.p.withstale = True
r = run([P(2), K(30), P(3), F(30, 29), K(4)]); C.ok('a key still down after a form does not open the menu behind it', not bad(r) and r.G['SZNT'] == 30, bad(r)); L.p.withstale = False
r = run([P(2), K(50), K(50), K(45), K(7), K(8), K(2), K(12), SK(1), SK(2), SK(3), SK(4), SK(5), TAP(200, 150), K(30), P(2), K(4)]); C.ok('hypergeometric page: every key and tap', not bad(r) and r.G['SZNT'] == 23 and has(r, 'P(X = k)', 'P(X ≥ k)') or has(r, ': P(X = k) = '), (bad(r), r.G['SZNT']))
r = run([P(3), K(2), K(2), K(2), K(12), K(8), K(7), SK(1), SK(2), SK(3), SK(4), TAP(200, 150), K(4), P(7), K(8), K(7), SK(1), K(30), P(2), K(4), P(4), K(50), K(7), SK(5), SK(5), TAP(200, 150), K(4)]); C.ok('binomial, tables and Bayesian pages: every key and tap', not bad(r) and r.G['SZN'] == 100, bad(r))
r = run([P(2), K(45)] + [K(12)] * 4 + [K(7), K(4)] + setup(20, .95, .9, 20) + [P(2), K(7), K(7), K(7), SK(5), K(4)]); C.ok('least n when none exists: said', not bad(r) and 'No n works' in str(r.msgs), (bad(r), r.msgs))
for w, ev, n in (('hypergeometric', [P(2), K(30), P(4)], 1), ('binomial menu', [P(3), K(30), P(4)], 4), ('binomial key', [P(3), SK(5)], 4), ('Bayesian', [P(4), K(30), P(3)], 3), ('OC', [P(5), K(30), P(4)], 5), ('weight menu', [P(6), P(3), K(30), P(5)], 7), ('weight key', [P(6), P(3), SK(5)], 7), ('tables menu', [P(7), K(30), P(3)], 4), ('tables key', [P(7), SK(5)], 4)):
    r = run(ev + [K(4), K(4)]); C.ok('Help from the %s opens help page %d, and Esc comes back' % (w, n), not bad(r) and has(r, 'Help %d of 10' % n), bad(r))
r = run([P(9)] + [K(1)] * 10); C.ok('help: ten pages with the words, the limits, the sources and the version', not bad(r) and has(r, 'Help 10 of 10', 'OC = operating characteristic', 'SE: standard error', 'the European network', 'N 1 to 10,000, c 0.5 to 0.9999', 'DrugSampLab beta ver07', 'Named for the methods, but not read'), bad(r))
T = ' '.join(txt(r, 0)); C.ok('the opening page says what the picture shows and what to do first', all(w in T for w in ('test 23, picked at random (red)', 'Choose Set up to type the number of items (N) and the fraction (p₀)', 'Not validated', 'beta ver07')), T)
C.ok('Home gets the summary', r.ret == 'DrugSampLab: N = 100, p₀ = 0.90, c = 0.95: test 23 (all positive; Bayes 22)', r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
r = run(setup(10000, Q('.95'), Q('.9')) + [P(8), F(6754, 6752), K(4), P(4), K(4)]); C.ok('Beta numbers above 999 are parted by a word', not bad(r) and any('Beta(6,753 and 3)' in t for i in pages(r) for t in txt(r, i)), (bad(r), page(r, 'Bayes: prior')[:4]))
C.ok('bars far out in the tail: the plot says so', has(r, 'Every bar in view is below 0.003, far out in the tail.'))
r = run(setup(100, Q('.95'), Q('.9')) + [P(6), P(2), F(5, 25, 200), K(33), K(4)]); t = page(r, 'Total net weight'); C.ok('weights that vary too much: the foot names no bar and no line', not bad(r) and 'Tap Type to type your own weights.' in t and not any('orange' in x for x in t), t[-4:])
r = run([P(7), K(4)]); C.ok('the tables: both numbers have their verb', not bad(r) and any(re.search(r'N = 10 needs \d+ of 10, N = 1,000 needs \d+:', t) for i in pages(r) for t in txt(r, i)), (bad(r), last(r)[-6:]))
layout(L); C.end()
