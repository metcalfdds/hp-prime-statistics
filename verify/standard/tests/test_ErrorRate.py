"""test_ErrorRate.py -- the four-point standard (verify/standard/README.md) for ErrorRate.  Reference: exact binomial sums with fractions, bounds by bisection on them, the incomplete beta function by its continued fraction, 1 - (1 - RMP)^N from log1p and expm1; the Python block is run here as Python."""
import types
from fractions import Fraction as Q
from kit_number import *
L = Lab('programs/ErrorRate_beta_ver05.txt', 'ERRORRATE'); D = S; DR = {}; E_ = K(4)
def count(n):
    def g(f, *a): DR[n] = DR.get(n, 0) + 1; return f(*a)
    L.wrap(n, g)
for n in ('erlDrawMain', 'erlBayesDraw', 'erlSimDraw', 'erlTrDraw'): count(n)
def run(ev, **k): DR.clear(); return L.run([K(1)] + ev + [E_], tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
MORE = D(6)
def pct(v):
    p = 100 * v
    if p <= 0: return '0 %'
    if p < 1e-4: return '< 0.0001 %'
    if 99.9 < p < 100: d = 1 - math.floor(math.log10(100 - p)); return '> 99.9999 %' if d > 5 else fx(p, d) + ' %'
    return fx(p, 4 if p < .1 else 3 if p < 1 else 2 if p < 10 else 1) + ' %'
eq = lambda s: ' ' + s if s[0] in '<>' else ' = ' + s
def tail(n, p, k):
    if p <= 0 or k >= n: return 1.
    if p >= 1: return 0.
    lp, lq = math.log(p), math.log1p(-p); return max(1e-300, math.fsum(math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lp + (n - j) * lq) for j in range(k + 1)))
def bound(n, k, a):
    if k >= n: return 1.
    lo, hi = 0., 1.
    for _ in range(70):
        m = (lo + hi) / 2
        if tail(n, m, k) > a: lo = m
        else: hi = m
    return lo
def pois(k, a):
    lo, hi = 0., 100. + 3 * k
    for _ in range(80):
        m = (lo + hi) / 2
        if math.fsum(math.exp(-m + j * math.log(m) - math.lgamma(j + 1)) for j in range(k + 1)) > a: lo = m
        else: hi = m
    return lo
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
    f = math.exp(a * math.log(x) + b * math.log1p(-x) - lbeta(a, b)); return f * cf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - f * cf(b, a, 1 - x) / b
def quant(a, b, q):
    lo, hi = 0., 1.
    for _ in range(80):
        m = (lo + hi) / 2
        if cdf(a, b, m) < q: lo = m
        else: hi = m
    return lo
G_ = lambda v: '{:,g}'.format(v) if v == int(v) else '%.1f' % v
def al(a): m = round(a * 1000); return '%.*f' % (2 if m % 10 == 0 else 3, a)
def lv(a): m = round(a * 1000); return '%.*f' % (0 if m % 10 == 0 else 1, 100 - m / 10)
# ---- the main page and the Bayes page
for n, k, a, rate in ((30, 0, .05, 5), (30, 1, .05, 5), (100, 0, .05, 1), (10, 0, .05, 40), (1000, 3, .01, .5), (10000, 2, .05, 20), (10000, 0, .001, .01), (5, 5, .05, 50), (8, 7, .5, 100), (1, 0, .05, 0), (250, 40, .1, 12.5), (72, 0, .123, 99.99)):
    r = run([D(1), F(n, k, a), D(2), F(rate), D(4)] + [E_]); e = [bad(r)] if bad(r) else []; p = rate / 100
    if not e:
        b = bound(n, k, a); t = tail(n, p, k); T = next(txt(r, i) for i in reversed(pages(r)) if any('upper bound on the error rate' in x for x in txt(r, i)))
        w = ['%s in %s tests, one-sided α = %s' % ('1 error' if k == 1 else '%s errors' % k, '{:,}'.format(n), al(a)), '%s %% upper bound on the error rate: %s' % (lv(a), pct(b)), ('0 errors in %s tests ' % '{:,}'.format(n) if k == 0 else 'at most %s error%s in %s: ' % (k, '' if k == 1 else 's', '{:,}'.format(n))) + pct(t) + ' of the time.']
        rl = 3 if k == 0 and a == .05 else pois(k, a); s = '3/n' if rl == 3 else fx(rl, 0 if rl >= 1000 else 1 if rl >= 100 else 2) + '/n'
        if k < n and rl / n < 1: w.append('%s%s, n × bound = %s → %s' % (s, eq(pct(rl / n)), fx(n * b, 2), fx(pois(k, a), 2)))
        e += [(x, T) for x in w if x not in T]
        T = page(r, 'Bayes: prior'); A, B = 1 + k, 1 + n - k; w = ['posterior Beta(%s, %s) after %s of %s wrong' % (G_(A), G_(B), k, '{:,}'.format(n)), 'mean (a+k)/(a+b+n) = ' + pct(A / (A + B)), '%s %% credible bound %s (CP, Clopper-Pearson: %s)' % (lv(a), pct(quant(A, B, 1 - a)), pct(b))]
        e += [(x, T) for x in w if x not in T]; q = [x for x in T if x.startswith('Probability that the true rate is above ')]; e += [] if q and q[0].endswith(': ' + pct(cdf(B, A, 1 - p) if p < 1 else 0)) else [(q, cdf(B, A, 1 - p))]
        if abs(r.G['ER_UPPER'] - b) > 1e-9 or abs(r.G['ER_PASS'] - t) > 1e-9 or abs(r.G['ER_BUPPER'] - quant(A, B, 1 - a)) > 1e-8: e.append(('Home', r.G['ER_UPPER'], r.G['ER_PASS'], r.G['ER_BUPPER']))
    C.ok('n = %s, k = %s, α = %s, rate %s %%: bound, sentence, rule, posterior, Home' % (n, k, a, rate), not e, e[:2])
for a, b, n, k in ((.5, .5, 30, 0), (12, .5, 30, 0), (100, 100, 10, 3)):
    r = run([D(1), F(n, k, .05), D(4), D(3), F(a, b), E_]); T = [txt(r, i) for i in pages(r) if any('Bayes: prior' in x for x in txt(r, i))][-1]; A, B = a + k, b + n - k; C.ok('prior Beta(%s, %s), %d of %d: mean and bound' % (a, b, k, n), not bad(r) and 'mean (a+k)/(a+b+n) = ' + pct(A / (A + B)) in T and any('credible bound ' + pct(quant(A, B, .95)) in x for x in T), T)
# ---- the rate that you typed stays
r = run([D(2), F(15)] + [K(50)] * 6 + [K(45)] * 3); C.ok('a typed rate of 15 % is still 15 % after n went up and down', not bad(r) and abs(r.G['ERLP0'] - .15) < 1e-12 and has(r, 'your rate 15.00 % →'), (bad(r), r.G['ERLP0']))
r = run([D(2), F(1)]); C.ok('1 in the rate form is 1 %, not 100 %', not bad(r) and r.G['ERLP0'] == .01 and has(r, 'An examiner whose true rate is 1.0 % has'), r.G['ERLP0'])
r = run([K(8)] * 60); C.ok('Right past the edge widens the plot', not bad(r) and .2 < r.G['ERLP0'] <= r.G['ERLPMAX'], (r.G['ERLP0'], r.G['ERLPMAX']))
# ---- the simulation
for n, rate, k in ((30, 5, 0), (30, 0, 0), (30, 100, 0), (75, 15, 2), (40, 85, 3), (10000, 20, 0), (10000, 50, 5000), (10000, 99.5, 0), (1, 50, 0)):
    r = run([D(1), F(n, k, .05), D(2), F(rate), D(5), E_]); B = r.G['ERLSMB']; M = r.G['ERLSMM']; tot = r.G['ERLSMTOT']; m = tot / M; sd = (n * rate / 100 * (1 - rate / 100) / M) ** .5
    C.ok('Sim, n = %s at %s %%, no Python: %s examiners, average %.2f errors, expected %.2f' % (n, rate, M, m, n * rate / 100), not bad(r) and sum(B) == M and abs(m - n * rate / 100) <= 5 * sd + 1e-9 and r.G['ERLSMMS'] < 26000 and (M == 1000 or has(r, 'fewer examiners')), (bad(r), r.G['ERLSMMS']))
how = lambda n, p: 10000 if n * min(p, 1 - p) + 1 <= 21 else max(100, 100 * math.floor(2100 / (n * min(p, 1 - p) + 1) + .5))
src = open(REPO + 'programs/ErrorRate_beta_ver05.txt', encoding='utf-8').read(); py = re.search(r'(?ms)^#PYTHON erlPySim\n(.*?)^#END', src)[1]
def python(n, p, m, k, w, cut=0.):
    "the Python block, with the calculator's eval replaced; cut = a real that came through a hair too low"
    V = {'ER_PYN': n, 'ER_PYP': p, 'ER_PYM': m, 'ER_PYK': k, 'ER_PYW': w}; O = [None] * 45; st = [0]
    def ev(s):
        if ':=' not in s: return repr(float(V[s]) * (1 - (cut if s != 'ER_PYP' else 0)))
        a, b = s.split(':='); O.__setitem__(int(a[7:-1]), int(b)) if a.startswith('ER_PYO') else None
    q = random.Random(5); hp = types.ModuleType('hpprime'); hp.eval = ev; ur = types.ModuleType('urandom'); ur.random = q.random; old = {m: sys.modules.get(m) for m in ('hpprime', 'urandom')}; sys.modules.update(hpprime=hp, urandom=ur)
    exec(compile(py, 'erlPySim', 'exec'), {'__name__': 'x'}); return O[1:]
for n, p, k in ((30, .05, 0), (75, .15, 2), (40, .85, 3), (2000, .3, 600), (30, 1., 0), (30, 0., 0), (10, .5, 5)):
    M = how(n, p); w = max(1, math.ceil((min(n, max(k + 2, 5, math.ceil(n * p + 4 * (n * p * (1 - p)) ** .5 + 1))) + 1) / 40)); O = python(n, p, M, k, w, 1e-13); sd = (n * p * (1 - p) / M) ** .5; t = tail(n, p, k)
    C.ok('the Python block, n = %d, rate %s: %d examiners, all counted, average and record right' % (n, p, M), None not in O and sum(O[:41]) == M and abs(O[43] / M - n * p) <= 5 * sd + 1e-9 and abs(O[42] / M - t) <= 5 * (t * (1 - t) / M) ** .5 + 1e-9 and O[41] <= O[42] or n * p > 1e9, (O[41:], M))
import kit_python as KP
PV = {'ER_PYN': 30, 'ER_PYP': .05, 'ER_PYM': 1000, 'ER_PYK': 0, 'ER_PYW': 1}; O_ = [KP.run(py, PV, t)[0]['ER_PYO'] for t in (70001, 70002, 950000, 70001)]
C.ok('since beta ver05 the Python block starts from the clock: after switching on, another time gives other examiners (found on the Virtual Calculator)', O_[0] != O_[1] != O_[2] != O_[0] and O_[0] == O_[3] and all(sum(o[i] for i in range(1, 42)) == 1000 for o in O_))
r = run([D(5), D(2), D(3), D(1), D(4), E_, K(33), E_]); C.ok('Sim: rate down, up, again, its Help, a key without a job', not bad(r) and has(r, 'help 6/11') and DR['erlSimDraw'] == 5, (bad(r), DR))
# ---- the trawl
def sig(v): return '0' if v <= 0 else fx(v, 3) if v >= .1 else '%.*f' % (min(11, 1 - math.floor(math.log10(v))), v)
for m, N in ((6, 1000000), (6, 100), (3, 100000000), (9, 1), (9, 100000000), (4, 5000), (8, 12345678)):
    r = run([MORE, D(1), D(1), P(m - 2), D(2), F(N), D(3), K(1), E_]); R_ = 10. ** -m; t = -math.expm1(N * math.log1p(-R_)); mu = N * R_; ap = -math.expm1(-mu); df = math.exp(-mu) * -math.expm1(N * (math.log1p(-R_) + R_)); T = [txt(r, i) for i in pages(r) if any('Database trawl:' in x for x in txt(r, i))][-1]
    e = [bad(r)] if bad(r) else [(x, T) for x in ('Searching %s profile%s that are not the source gives at' % ('{:,}'.format(N), '' if N == 1 else 's'), 'least one random match with probability %s.' % pct(t), 'Expected number of random matches: N × RMP = %s' % sig(mu)) if x not in T]
    T = [mi(x) for x in page(r, 'Exact and approximate')]; q = [x for x in T if 'is lower, by a probability of' in x]; val = q[0].rstrip('.').split()[-1] if q else ''
    e += [] if q and (('under' in q[0]) == (df < 1e-10)) and (df < 1e-10 or abs(float(val) - df) <= .06 * df + 1e-11) else [(q, df)]; e += [] if any('At N = %s' % '{:,}'.format(N) in x and x.endswith('P%s.' % eq(pct(t))) for x in T) else [(T, t)]
    C.ok('trawl, 1 in %s, N = %s: P, expected number, and how far the approximation is off' % ('{:,}'.format(10 ** m), '{:,}'.format(N)), not e and abs(r.G['ER_TRAWL'] - t) < 1e-9, e[:2])
r = run([MORE, D(1), K(33), D(4), E_, K(8), K(7), TAP(150, 100), E_]); C.ok('trawl: its Help, keys, a tap; a key without a job draws nothing', not bad(r) and has(r, 'help 7/11') and DR['erlTrDraw'] == 5, (bad(r), DR))
# ---- the forms
st = lambda r: tuple(r.G[k] for k in ('ERLN', 'ERLK', 'ERLAM', 'ERLP0', 'ERLTN', 'ERLBA2', 'ERLBB2'))
refusals(L, 'the test record', [K(1), D(1)], [30, 0, .05], {0: ((0, -3, 10001, 2.5, 1e99), ('1 to 10,000',)), 1: ((-1, 31, .5), ('0 to n',)), 2: ((0, .0005, .0015, .0124, .51, .99, 51, 1.25, -1), ('0.001 to 0.5, in steps of 0.001',))}, None, st, [E_], [CANCEL, E_], [E_])
for v, w in ((5, .05), (1, .01), (50, .5), (2.5, .025)): r = run([D(1), F(30, 0, v)]); C.ok('α typed as a percent, %s: %s' % (v, w), not bad(r) and not r.msgs and abs(r.G['ERLAM'] / 1000 - w) < 1e-12, (r.G['ERLAM'], r.msgs))
refusals(L, 'the rate', [K(1), D(2)], [5], {0: ((-1, 100.5, 1e99), ('0 to 100 percent',))}, None, st, [E_])
refusals(L, 'the prior', [K(1), D(4), D(3)], [1, 1], {0: ((0, .4, 100.5, -1), ('0.5 to 100',)), 1: ((.7, 1.25), ('multiples of 0.5',))}, None, st, [E_, E_], [CANCEL, E_, E_], [E_, E_])
refusals(L, 'the database', [K(1), MORE, D(1), D(2)], [1000], {0: ((0, 1.5, -1, 1e9), ('1 to 100,000,000',))}, None, st, [E_, E_])
# ---- keys and pages
r = run([K(33), K(33), TAP(100, 5)]); C.ok('main page: keys without a job draw nothing', not bad(r) and DR == {'erlDrawMain': 1}, DR)
r = run([D(4), K(33), K(33), D(4), E_, K(7), K(8), D(1), D(2), TAP(150, 100), E_]); C.ok('Bayes: Help opens page 5, keys, both priors, a tap', not bad(r) and has(r, 'help 5/11', 'uniform', 'Jeffreys') and DR['erlBayesDraw'] == 7, (bad(r), DR))
L.p.withstale = True; r = run([D(1), F(40, 1, .05)]); C.ok('a key still down after the form opens no menu', not bad(r) and r.G['ERLN'] == 40, bad(r)); L.p.withstale = False
r = run([MORE, D(4), P(9), K(1), D(2), D(2), D(3)] + [K(1)] * 11 + [D(1), E_]); C.ok('Menu key, Engines, log scale, eleven help pages', not bad(r) and has(r, 'help 11/11', 'Biometrika 26 (1934)', 'ErrorRate beta ver05', 'CP: Clopper-Pearson', 'Something did not answer.'), bad(r))
r = run([D(3), K(2), K(12), K(50), K(45), K(1), D(1), F(30, 2, .05), D(3), K(1), D(1), F(6, 6, .05), D(3), K(1), TAP(315, 60), TAP(150, 100), K(30), P(5), E_]); C.ok('Why 3 for k = 0, 2 and n; the slider; the menu', not bad(r) and has(r, 'Where the 3 comes from', 'The equation for k > 0', 'The bound when k = n'), bad(r))
r = run([D(4), E_, D(1), F(50, 0, .05)]); C.ok('Home: a new record clears the numbers of the pages that belong to the old one', not bad(r) and r.G['ER_BUPPER'] == 0 and r.G['ER_N'] == 50, r.G['ER_BUPPER'])
C.ok('Home gets the summary', r.ret == 'ErrorRate: 0 errors in 50 tests -> 95 % upper bound 5.82 % (3/n = 6.00 %); see ER_UPPER', r.ret)
from kit_touch import touching
r = run([D(1), F(1, 0, .05), D(4), D(3), F(1, 99), E_]); C.ok('Bayes with the bound far to the left: "density" does not lie under "95 %" (beta ver05; found in random use)', not bad(r) and not [x for i in pages(r) for x in touching(r.screens[i][1])] and has(r, 'prior Beta(1, 99)'), [x for i in pages(r) for x in touching(r.screens[i][1])])
r = run([D(1), F(30, 0, .05), D(4), E_]); C.ok('Bayes on other days: "density" is there', not bad(r) and 'density' in page(r, 'Bayes: prior'), page(r, 'Bayes: prior')[:6])
layout(L); C.end()
