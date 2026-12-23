"""test_BayesLab.py -- the four-point standard (verify/standard/README.md) for BayesLab.  Reference: the incomplete beta function by its continued fraction, quantiles by bisection, P(p1 < p2) by Simpson's rule, and the normal curve from math.erfc, all written here."""
from kit_number import *
L = Lab('programs/BayesLab_beta_ver06.txt', 'BAYESLAB'); D = S; DR = [0]; E_ = K(4)
def cnt(f, *a): DR[0] += 1; return f(*a)
L.wrap('byDraw', cnt)
def run(ev, **k): DR[0] = 0; return L.run([K(1)] + ev + [E_], tmax=k.pop('tmax', 40), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
MENU = lambda n: [K(30), P(n)]
def lbeta(a, b): return math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
def cf(a, b, x):
    c = 1.; d = 1 / (1 - (a + b) * x / (a + 1)); h = d
    for m in range(1, 3000):
        for q in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))): d = 1 / (1 + q * d); c = 1 + q / c; h *= c * d
        if abs(c * d - 1) < 1e-15: break
    return h
def cdf(a, b, x):
    if x <= 0: return 0.
    if x >= 1: return 1.
    f = math.exp(a * math.log(x) + b * math.log(1 - x) - lbeta(a, b))
    return f * cf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - f * cf(b, a, 1 - x) / b
def up(a, b, x): return cdf(b, a, 1 - x)
def quant(a, b, q):
    lo, hi = 0., 1.
    for _ in range(80):
        m = (lo + hi) / 2
        if cdf(a, b, m) < q: lo = m
        else: hi = m
    return lo
def less(a, b, c, d, n=4000):
    "P(X < Y), X ~ Beta(a, b), Y ~ Beta(c, d); x = sin(u)^2 keeps the density finite"
    def g(u): s, k = math.sin(u), math.cos(u); return 0. if s <= 0 or k <= 0 else 2 * math.exp((2 * a - 1) * math.log(s) + (2 * b - 1) * math.log(k) - lbeta(a, b)) * up(c, d, s * s)
    h = math.pi / 2 / n; return h / 3 * (g(1e-12 if a <= .5 else 0) + g(math.pi / 2) + 4 * math.fsum(g(h * i) for i in range(1, n, 2)) + 2 * math.fsum(g(h * i) for i in range(2, n, 2)))
Phi = lambda z: math.erfc(-z / 2 ** .5) / 2; Z = {1: 1.6448536269514722, 2: 1.959963984540054, 3: 2.5758293035489004}; LV = {1: '90%', 2: '95%', 3: '99%'}
def p4(p): return '= 0.0000' if p == 0 else '< 0.0001' if p < .00005 else '> 0.9999' if p >= .99995 else '= ' + fx(p, 4)
def qd(v): return 4 if v <= 0 or v >= 1 else 6 if v < .01 or v > .99 else 4
def iv(a, b): d = max(qd(a), qd(b)); return '%s to %s' % (fx(a, d), fx(b, d))
def b2(x): return '{:,g}'.format(x)
def wils(k, n, z): p = k / n; c = z * z / n; v = z * (max(0, p * (1 - p) / n + c / (4 * n))) ** .5; return (0 if k == 0 else max(0, (p + c / 2 - v) / (1 + c)), 1 if k == n else min(1, (p + c / 2 + v) / (1 + c)))
# ---- a proportion
for a, b, k, n, lv in ((1, 1, 7, 10, 2), (1, 1, 0, 0, 2), (.5, .5, 0, 20, 3), (30, 30, 7, 10, 1), (1, 1, 339, 870, 2), (1, 1, 12, 12, 3), (2.5, 7, 4999, 10000, 2), (500, .5, 3, 9, 1), (.5, 500, 40, 41, 2), (1, 1, 1, 10000, 2)):
    r = run([D(1), P(3), F(a, b), D(2), F(k, n), D(3), P(lv)] + MENU(5) + [K(1)]); e = [bad(r)] if bad(r) else []; A, B = a + k, b + n - k; q = (1 - float(LV[lv][:-1]) / 100) / 2
    if not e:
        T = page(r, 'Every number: a proportion'); lo, hi = quant(A, B, q), 1 - quant(B, A, q); m = A / (A + B); w = ['Posterior: Beta(%s, %s)' % (b2(A), b2(B)), '%s credible interval (equal tails):  %s' % (LV[lv], iv(lo, hi)), "Data's weight in the posterior mean: %s%%" % fx(100 * n / (a + b + n), 1)]
        if n: w.append('%s Wilson confidence interval:  %s' % (LV[lv], iv(*wils(k, n, Z[lv]))))
        mk = r.G['BYMK']; d = r.G['BYMD']; w.append('P(p < %s) %s     P(p > %s) %s' % (fx(mk, d), p4(cdf(A, B, mk)), fx(mk, d), p4(up(A, B, mk)))); e += [(x, T) for x in w if x not in T]
        G = next(txt(r, i) for i in reversed(pages(r)) if any('A proportion: prior' in t for t in txt(r, i))); s = [t for t in G if t.startswith('from ')]
        if n:
            x = [float(v.replace(',', '')) for v in re.findall(r'[\d.]+\d', s[0])]; e += [] if len(x) == 2 and abs(x[0] - lo) < .006 and abs(x[1] - hi) < .006 and x[0] < x[1] and x[0] > 0 and x[1] < 1 or (lo < 1e-6 or hi > 1 - 1e-6) else [('sentence', s, lo, hi)]
        flat = a == b == 1 and n > 0; e += [] if ('data = posterior' in G) == flat else [('legend', G)]
    C.ok('Beta(%s, %s) with %d of %d, %s: page, sentence and legend' % (a, b, k, n, LV[lv]), not e, e[:2])
# ---- the curves: heights at the 65 points and at the top
def curve(r, s): return r.G['BYCY'][(s - 1) * 65:s * 65]
def bpdf(a, b, x): return math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lbeta(a, b)) if 0 < x < 1 else 0 if (x <= 0 and a > 1) or (x >= 1 and b > 1) else math.exp(-lbeta(a, b)) if (x <= 0 and a == 1) or (x >= 1 and b == 1) else 1e99
def judge(name, r, fs, tops):
    x0, x1 = r.G['BYX0'], r.G['BYX1']; e = []
    for s, f, t in zip((1, 2, 3), fs, tops):
        if f is None: continue
        Y = curve(r, s); X = [x0 + (x1 - x0) * i / 64 for i in range(65)]; W = [f(x) for x in X]; j = round((t - x0) / (x1 - x0) * 64) if t is not None and x0 <= t <= x1 else -1
        if j >= 0: W[j] = max(W[j], f(t))
        q = max(v for v in W if v < 1e98) or 1
        e += [(s, i, y, v) for i, (y, v) in enumerate(zip(Y, W)) if (abs(y - v) > 1e-6 * q if v < 1e98 else y < 1e90)][:1]
    C.ok('curves, ' + name, not bad(r) and not e, bad(r) or e)
mode = lambda a, b: (a - 1) / (a + b - 2) if a > 1 and b > 1 else None
for a, b, k, n, z in ((1, 1, 7, 10, []), (.5, .5, 3, 9, []), (30, 30, 7, 10, []), (2, 2, 5000, 10000, []), (1, 1, 5000, 10000, [D(5)] * 6), (1, 1, 339, 870, [D(4)] * 4), (3, .5, 0, 4, [])):
    r = run([D(1), P(3), F(a, b), D(2), F(k, n)] + z); judge('Beta(%s, %s), %d of %d, %d zooms' % (a, b, k, n, len(z)), r, [lambda x: bpdf(a, b, x), lambda x: bpdf(k + 1, n - k + 1, x), lambda x: bpdf(a + k, b + n - k, x)], [mode(a, b), mode(k + 1, n - k + 1), mode(a + k, b + n - k)])
npdf = lambda m, s: lambda x: math.exp(max(-1000, -((x - m) / s) ** 2 / 2)) / s / math.sqrt(2 * math.pi)
for m0, s0, xb, n, sg, z in ((100, 5, 106, 25, 15, []), (100, .5, 150, 100, 15, []), (100, 5, 106, 25, 15, [D(5)] * 6), (0, .0001, 0, 1, .0001, [])):
    r = run(MENU(2) + [D(1), P(2), F(m0, s0), D(2), F(xb, n, sg)] + z); w = 1 / s0 ** 2 + n / sg ** 2; pm = m0 + n / sg ** 2 / w * (xb - m0); ps = w ** -.5; se = sg / n ** .5
    judge('mean %s SD %s, data %s n %d, %d zooms: every curve reaches its top' % (m0, s0, xb, n, len(z)), r, [npdf(m0, s0), npdf(xb, se), npdf(pm, ps)], [m0, xb, pm])
# ---- a mean
def W(v, d): return fx(v, d)
for m0, s0, xb, n, sg, lv in ((100, 5, 106, 25, 15, 2), (0, 1, .5, 4, 2, 1), (-9.25, .5, -8, 16, 2, 3), (-10000, 1000, 10000, 10000, 1000, 3), (None, 0, 72.5, 40, 8, 2), (3, .01, 3.2, 9, .3, 2)):
    r = run(MENU(2) + ([D(1), P(1)] if m0 is None else [D(1), P(2), F(m0, s0)]) + [D(2), F(xb, n, sg), D(3), P(lv)] + MENU(5) + [K(1)]); e = [bad(r)] if bad(r) else []
    if not e:
        se = sg / n ** .5
        if m0 is None: pm, ps, wt = xb, se, 1
        else: t = 1 / s0 ** 2 + n / sg ** 2; wt = n / sg ** 2 / t; pm = m0 + wt * (xb - m0); ps = t ** -.5
        T = page(r, 'Every number: a mean'); d = max(0, min(6, 2 - math.floor(math.log10(ps) + 1e-9))); z = Z[lv]; w = ['mean %s, SD %s' % (W(pm, d), W(ps, min(8, d + 1))), '%s to %s' % (W(pm - z * ps, d), W(pm + z * ps, d)), '%s to %s' % (W(xb - z * se, d), W(xb + z * se, d)), "Data's weight in the posterior mean: %s%%" % fx(100 * wt, 1)]
        mk = r.G['BYMK']; w.append('P(μ < marker) %s     P(μ > marker) %s' % (p4(Phi((mk - pm) / ps)), p4(Phi(-(mk - pm) / ps)))); T = [mi(t) for t in T]; e += [(x, T) for x in w if mi(x) not in T]
        if not has(r, 'With %s probability μ lies from' % LV[lv]): e.append('sentence')
        if has(r, 'data = posterior') != (m0 is None): e.append('legend')
    C.ok('a mean: prior %s, %s; data %s, %d, %s; %s' % (m0, s0, xb, n, sg, LV[lv]), not e, e[:2])
# ---- two proportions
for a, b, k1, n1, k2, n2 in ((1, 1, 48, 216, 66, 216), (.5, .5, 0, 5, 5, 5), (1, 1, 3, 9, 3, 9), (30, 30, 7, 10, 2, 10), (1, 1, 5000, 10000, 4900, 10000), (1, 1, 9, 12, 2, 11), (1, 1, 0, 0, 3, 9)):
    r = run(MENU(3) + [D(1), P(3), F(a, b), D(2), F(k1, n1, k2, n2)] + MENU(5) + [K(1)]); e = [bad(r)] if bad(r) else []; lt = less(a + k1, b + n1 - k1, a + k2, b + n2 - k2); gt = less(a + k2, b + n2 - k2, a + k1, b + n1 - k1)
    if not e:
        T = page(r, 'Every number: two'); w = ['P(p₁ < p₂) %s     P(p₁ > p₂) %s' % (p4(lt), p4(gt))]
        if n1 and n2:
            ph = (k1 + k2) / (n1 + n2); z = (k1 / n1 - k2 / n2) / (ph * (1 - ph) * (1 / n1 + 1 / n2)) ** .5; w += ['z = %s:  P(Z > z) %s,  P(Z < z) %s' % (fx(z, 3), p4(Phi(-z)), p4(Phi(z))), 'A small P(Z ' + ('< z) also points to p₁ < p₂.' if z < 0 else '> z) also points to p₁ > p₂.')]
        T2 = [mi(t) for t in T]; e += [(x, T) for x in w if mi(x) not in T2]; s = 'p₁ is %s than p₂.' % ('smaller' if lt >= gt - 1e-9 else 'larger'); pp = p4(max(lt, gt)); e += [] if has(r, s) and has(r, 'Probability %s that' % pp.replace('= ', '')) else [(s, pp)]
        if abs(r.G['BY_POST'][5] - lt) > 1e-6: e.append(('Home', r.G['BY_POST'], lt))
    C.ok('two groups, Beta(%s, %s), %d of %d and %d of %d' % (a, b, k1, n1, k2, n2), not e, e[:2])
r = run(MENU(3)); C.ok('two proportions without data: it says to press Data', not bad(r) and has(r, 'No data yet: press Data and', 'type the two groups.'))
r = run([D(2), F(7, 10)] + MENU(3)); C.ok('two proportions with data in group 1 only: said', not bad(r) and has(r, 'No data in 2.'))
# ---- the forms
st = lambda r: tuple(r.G[k] for k in ('BYA0', 'BYB0', 'BYK1', 'BYN1', 'BYK2', 'BYN2', 'BYM0', 'BYS0', 'BYXB', 'BYNM', 'BYSG'))
B1 = [K(1)]
refusals(L, 'my own prior', B1 + [D(1), P(3)], [1, 1], {0: ((0, .4, 501, -1, 1.3, 1e99), ('nothing was changed',)), 1: ((0, 1.25, 1e6), ('nothing was changed',))}, None, st, [E_])
refusals(L, 'data', B1 + [D(2)], [3, 9], {0: ((-1, 10, 2.5), ('from 0 to the number of trials',)), 1: ((-1, 10001, 9.5, 1e99), ('0 to 10,000',))}, None, st, [E_])
refusals(L, 'a normal prior', B1 + MENU(2) + [D(1), P(2)], [100, 5], {0: ((-10001, 10001, 1e99), ('−10,000 to 10,000',)), 1: ((0, -1, .00001, 1001), ('0.0001 to 1,000',))}, None, st, [E_])
refusals(L, 'a sample mean', B1 + MENU(2) + [D(2)], [106, 25, 15], {0: ((-10001, 1e9), ('−10,000 to 10,000',)), 1: ((0, 2.5, 10001), ('1 to 10,000',)), 2: ((0, -3, 1001), ('0.0001 to 1,000',))}, None, st, [E_])
refusals(L, 'two groups', B1 + MENU(3) + [D(2)], [1, 2, 1, 2], {0: ((3, -1, .5), ("that group's trials",)), 1: ((-1, 10001), ('0 to 10,000',)), 2: ((3,), ("that group's trials",)), 3: ((.5, 1e6), ('0 to 10,000',))}, None, st, [E_])
r = run(MENU(2) + [D(1), P(2), F(100, .0001)]); C.ok('an SD too small beside its mean: the smallest one is named', not bad(r) and 'at least 0.001. ' in r.msgs[0], r.msgs)
r = run(MENU(2) + [D(1), P(2), F(100, .001)]); C.ok('and that one is taken', not bad(r) and not r.msgs and r.G['BYS0'] == .001, r.msgs)
r = run(MENU(2) + [D(2), F(-5000, 9, .01)]); C.ok('σ too small beside its mean: the smallest one is named', not bad(r) and 'at least 0.05. ' in r.msgs[0], r.msgs)
r = run(MENU(4) + [F(.25)] + MENU(4) + [F(1.5)]); C.ok('the marker form names the two ends, and refuses the rest', not bad(r) and "the chart's two ends" in str(r.forms) and r.G['BYMK'] == .25 and 'The chart runs from' in r.msgs[0], (r.forms, r.msgs))
# ---- keys
r = run([K(33), K(33), K(1), TAP(160, 20)]); C.ok('a key without a job, and a tap beside the chart, draw nothing', not bad(r) and DR[0] == 1, (bad(r), DR))
r = run([K(2)] * 7 + [K(12)] * 3 + [K(7), K(8), K(50), K(45), TAP(40, 180), TAP(110, 180), TAP(180, 180), TAP(100, 100), TAP(250, 100), F(.4)]); C.ok('seven successes, three failures, every other key, Reset', not bad(r) and r.G['BYN1'] == 0 and has(r, 'Data: 7 successes in 10 trials', 'The data were cleared'), (bad(r), r.G['BYN1']))
L.p.withstale = True; r = run([D(2), F(3, 9)]); C.ok('a key still down after a form opens no menu', not bad(r) and r.G['BYN1'] == 9, bad(r)); L.p.withstale = False
for m, n in ((1, 2), (2, 5), (3, 6)):
    r = run(MENU(m) + MENU(7) + [E_]); C.ok('Help on this screen opens page %d' % n, not bad(r) and has(r, 'BayesLab help %d/11' % n), bad(r))
    r = run(MENU(m) + MENU(5) + [K(30), E_]); C.ok('Enter on Every number opens page %d' % (6 + m), not bad(r) and has(r, 'BayesLab help %d/11' % (6 + m)), bad(r))
r = run(MENU(8) + [K(1)] * 11); C.ok('eleven help pages: words, limits, sources, version, HP\'s books', not bad(r) and has(r, 'BayesLab help 10/11', "BayesLab help 11/11: HP's examples", 'One surprising case can make it wider', 'Standard error = σ/√n', 'is the p-value for', '430 U.S. 482', 'BayesLab beta ver06', 'HP-55 Statistics Programs (1974), pages 95 and 117.'), bad(r))
for i in range(1, 6): r = run(MENU(6) + [P(i), K(33), K(8)]); C.ok('example %d opens' % i, not bad(r), bad(r))
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
r = run([K(2)] * 3 + [K(12)]); q = [[t for t in txt(r, i) if t.startswith('+1 ') or '(shaded)' in t] for i in pages(r)]; q = [x for x in q if len(x) == 2]
C.ok('after each case: the case, and where p lies', not bad(r) and [x[0].split(':')[0] for x in q] == ['+1 success'] * 3 + ['+1 failure'] and all(x[0].endswith(': with 95% probability') and re.fullmatch(r'p is \S+ to \S+ \(shaded\)\.', x[1]) for x in q) and has(r, 'Data: 3 successes in 4 trials'), (bad(r), q))
# ---- round 129: Hewlett-Packard's published examples
print("Round 129: HP's published examples")
z1 = (80 / 250 - 120 / 250) ** 2 / (.4 * .6 * 2 / 250); q3 = 429 / 800; z2 = (232 / 400 - 197 / 400) ** 2 / (q3 * (1 - q3) * 2 / 400); lt1, gt1 = less(81, 171, 121, 131), less(121, 131, 81, 171); lt2, gt2 = less(233, 169, 198, 204), less(198, 204, 233, 169); z3 = 13 / (15 / 5 ** .5); z4 = -.14125 * 4
IQ = [109, 115, 125, 113, 103]; sIQ = (sum((x - 113) ** 2 for x in IQ) / 4) ** .5; X16 = [2.73, .45, 2.52, 1.19, 3.51, 2.75, 1.79, 1.83, 1, .87, 1.9, 1.62, 1.74, 1.92, 1.24, 2.68]; m16 = sum(X16) / 16; s16 = (sum((x - m16) ** 2 for x in X16) / 15) ** .5
C.ok("HP's own numbers: 13.33; 1.9379, 3.5781, 113 and 8.124; -.69 and -.57", (fx(z1, 2), fx(z3, 4), fx(13 / sIQ * 5 ** .5, 4), sum(IQ) / 5, fx(sIQ, 3), round((m16 - 2) / s16 * 4, 2), round(m16, 9)) == ('13.33', '1.9379', '3.5781', 113, '8.124', -.69, 1.85875) and abs(z4 + .565) < 1e-12, (z1, z3, sIQ, m16, s16))
HPT = (((80, 250, 120, 250), ('pages 17-04 and 17-05: 80 of 250 men and 120 of 250', 'χ² = 13.33, more than 6.63 (99%, 1 df)', 'z² = %s for the same two proportions' % fx(z1, 2), 'P(p₁ < p₂) %s, P(p₁ > p₂) %s' % (p4(lt1), p4(gt1)))),
       ((232, 400, 197, 400), ('page 117: 232 of 400, 260 of 500 and 197 of 400.', 'χ² = 6.47 for the three samples together', 'samples 1 and 3: P(p₁ > p₂) %s, P(p₁ < p₂) %s' % (p4(gt2), p4(lt2)), 'z² for these two = %s' % fx(z2, 2))),
       ((113, 5, 15, 100), ('part no. 00075-90076, page 2 (George and Richard Rankin).', 'The scores: 109, 115, 125, 113, 103.', 'z = 1.9379, T = 3.5781, mean = 113, st. dev. = 8.124', 'z = %s for μ = 100 and σ = 15' % fx(z3, 4), 'P(μ < 100) %s, P(μ > 100) %s' % (p4(Phi(-z3)), p4(Phi(z3))))),
       ((1.85875, 16, 1, 2), ('page 95: 16 values with a mean of 1.85875.', 't = -.69, and z = -.57 if σ = 1', 'z = %s for μ = 2 and σ = 1' % fx(z4, 3), 'P(μ < 2) %s, P(μ > 2) %s' % (p4(Phi(-z4)), p4(Phi(z4))))))
own = "The data and the printed answer are Hewlett-Packard's."
HPM = lambda i: MENU(6) + [P(6), P(i)]
for i, (v, says) in enumerate(HPT, 1):
    r = run(HPM(i) + [K(1)]); q = [txt(r, j) for j in pages(r)]; c = [x for x in q if any(t.startswith("HP's example: ") for t in x)]; G = r.G
    C.ok("HP's example %d: the book, HP's answer and BayesLab's stand on its page" % i, not bad(r) and len(c) == 1 and all(mi(w) in [mi(t) for t in c[0]] for w in says + (own,)), (bad(r), [w for w in says if not c or mi(w) not in [mi(t) for t in c[0]]], c))
    C.ok('  and the chart holds its numbers', (G['BYMODE'] == 3 and (G['BYK1'], G['BYN1'], G['BYK2'], G['BYN2']) == v and G['BYA0'] == G['BYB0'] == 1) if i < 3 else (G['BYMODE'] == 2 and G['BYFLAT'] == 1 and (G['BYXB'], G['BYNM'], G['BYSG'], G['BYMK']) == v), str([G[k] for k in ('BYMODE', 'BYK1', 'BYN1', 'BYXB', 'BYNM', 'BYSG', 'BYMK')]))
    r = run(HPM(i) + [K(1), D(1), P(0), D(3), P(3), D(4), D(5), K(7), K(8)] + MENU(5) + [K(1)]); C.ok('  the keys and Every number after it', not bad(r), bad(r))
r = run(MENU(6) + [P(4)] + MENU(6) + [P(6), P(0)]); C.ok("Cancel in the menu of HP's examples: the chart stays", not bad(r) and (r.G['BYK1'], r.G['BYN1'], r.G['BYK2']) == (48, 216, 66)); r = run(HPM(3) + [K(1)] + MENU(6) + [P(5)]); C.ok('an older example after it has its own prior again', not bad(r) and (r.G['BYFLAT'], r.G['BYXB'], r.G['BYNM']) == (0, 106, 25))
layout(L); C.end()
