"""test_SampleLab.py -- the four-point standard (verify/standard/README.md) for SampleLab. References: every sample checked against its own rule, counts of possible samples with whole numbers, the models from their formulas, the town and the Rossi men from the lists in the program (the Rossi rows also against RiskLab's copy)."""
from fractions import Fraction as Q
import statistics as st
from kit_number import *
L = Lab('programs/SampleLab_beta_ver08.txt', 'SAMPLELAB'); D = S; E_ = K(4); DR = {}
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('smpPage1', 'smpPage2', 'smpPage3', 'smpPage4', 'smpWork'): L.wrap(k, tick(k))
_txt = txt; _fx = fx
def fx(v, d): return _fx(v, d).replace('\u2212', '-')
def txt(r, i=-1): return [t.replace('\u2212', '-') for t in _txt(r, i)]
def run(lab, ev, end=(E_, P(7)), **k): DR.clear(); r = L.run([K(1)] + ([P(lab)] if lab else []) + ev + list(end), tmax=k.pop('tmax', 45), **k); r.sec = L.p.nst * .00017; return r
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def LT(r): return txt(r, pages(r)[-1])
def g4(v):
    if v == 0: return '0'
    e = math.floor(math.log10(abs(v)) + 1e-9); a = abs(v)
    if .001 <= a < 1e7: return fx(v, max(0, min(10, 3 - e)))
    return fx(v / 10 ** e, 3) + 'E%d' % e
def strip(s): return s.rstrip('0').rstrip('.') if '.' in s else s
def I(n): return '{:,}'.format(int(n))
def plu(n, w): return '1 ' + w if n == 1 else I(n) + ' ' + w + 's'
def z(x, n, p): return abs(x - n * p) / math.sqrt(n * p * (1 - p))
print('1. A simple random sample')
def lab1(name, N, n, r, last100=0):
    if bad(r): return C.ok(name, False, bad(r))
    T, s, so = LT(r), [int(v) for v in r.G['SMPS']], [int(v) for v in r.G['SMPSO']]; c = math.comb(N, n)
    ok = len(s) == n == len(set(s)) and min(s) >= 1 and max(s) <= N and so == sorted(s) and r.G['SMP_S'] == r.G['SMPS']
    if c < 10 ** 11: w = I(c)
    else: e = len(str(c)) - 1; w = 'about %sE%d' % (fx(c / 10 ** e, 3), e)
    pr = ''.join(T[-20:]); w2 = "Each unit's probability of being in it: %s/%s = " % (I(n), I(N))
    d = int(r.G['SMPDR']); w3 = 'The last of the %s samples counted so far.  \u00d7100 goes on.' % I(last100) if last100 else '%s of RANDINT(1, %d): %s skipped.' % (plu(d, 'draw'), N, plu(d - n, 'repeat'))
    p = [t for t in T if t.startswith(w2)]; q = [] if p and abs(float(p[0][len(w2):-1].replace(',', '')) / (n / N) - 1) < 6e-4 else ['probability']
    q += [x for x in (w3,) if x not in T] + ([] if any(t.startswith(w) for t in T) else [w]) + ([] if last100 or d >= n else ['draws'])
    return C.ok(name, ok and not q, (q, T[-10:]) if q or not ok else '')
lab1('the start: 10 of 100', 100, 10, run(1, []))
for N, n in ((2, 1), (2, 2), (5, 4), (52, 5), (100, 100), (150, 90), (400, 40), (401, 40), (1750, 10), (5000, 100), (10 ** 6, 100), (10 ** 6, 1)): lab1('%s of %s' % (n, I(N)), N, n, run(1, [D(2), F(N, n)]))
k = {}
for s in range(300): u = tuple(sorted(map(int, run(1, [D(2), F(5, 2)], seed=s + 5).G['SMPS']))); k[u] = k.get(u, 0) + 1
C.ok('300 samples of 2 from 5: all ten sets come, none much more often', len(k) == 10 and max(z(v, 300, .1) for v in k.values()) < 4, k)
def tally(name, N, n, h, sd=1):
    r = run(1, [D(2), F(N, n)] + [D(4)] * h, seed=sd)
    if bad(r): return C.ok(name, False, bad(r))
    H = [int(v) for v in r.G['SMPHIT']]; T = LT(r); m = len(H); e = 100 * h * n / m; w = ['fewest: ' + I(min(H)), 'most: ' + I(max(H)), 'on average %s %s' % (g4(e), 'times' if N <= 400 else 'each')]
    p = n / N; v = 100 * h * p * (1 - p) if N <= 400 else None; far = max(abs(x - e) for x in H) / math.sqrt(v) if v else 0
    q = [x for x in w if x not in T]; return C.ok(name, not q and sum(H) == 100 * h * n and far < 5, (q, sum(H), round(far, 1)))
tally('100 samples counted: 10 of 100', 100, 10, 1); tally('1,000 samples: 10 of 100', 100, 10, 10); tally('60 of 100, shuffled: 500 samples', 100, 60, 5); tally('100 of 100: every unit every time', 100, 100, 1); tally('3 of 4, shuffled: 1,000 samples', 4, 3, 10); tally('30 of 5,000, by twentieths', 5000, 30, 2); tally('100 of 1,000,000', 10 ** 6, 100, 1)
r = run(1, [D(4)] * 11); C.ok('an eleventh hundred is refused in words', not bad(r) and any('1,000 samples is the most' in t for t in LT(r)) and r.G['SMPRUNS'] == 1000, LT(r)[-3:])
r = run(1, [D(4), D(3)]); lab1('Order after the counts shows the last sample', 100, 10, r, 100); C.ok('  and keeps the counts', r.G['SMPRUNS'] == 100 and sum(r.G['SMPHIT']) == 1000)
r = run(1, [D(4), D(3), D(3), D(4)]); C.ok('  then x100 goes on to 200', not bad(r) and r.G['SMPRUNS'] == 200 and 'chosen in 200 samples:' in LT(r) and sum(r.G['SMPHIT']) == 2000)
r = run(1, [D(3), D(4), D(1)]); C.ok('Draw starts the counts again', r.G['SMPRUNS'] == 0 and 'Sorted:' in LT(r))
r = run(1, [D(2), F(100, 100), D(4)]); C.ok('100 samples of 100 of 100 take seconds, not minutes (%.0f s by the count of steps; it was 316)' % r.sec, r.sec < 45, r.sec)
r = run(1, [TAP(10, 42)]); u = int(r.G['SMPPK']); s = [int(v) for v in r.G['SMPS']]; C.ok('a tap on a unit says whether it is in the sample', u == 1 and any(t.startswith('Unit 1 is ' + ('in the sample' if 1 in s else 'not in this sample')) for t in LT(r)), LT(r)[-2:])
r = run(1, [D(2), F(5000, 30), TAP(50, 40)]); c = sum(1 <= v <= 250 for v in r.G['SMPS']); C.ok('a tap on a row counts its units', any(t.startswith('Units 1 to 250: ') and (str(c) if c else 'none') in t for t in LT(r)), LT(r)[-1])
print('2. Random assignment')
for n, k in ((20, 2), (2, 2), (3, 2), (4, 4), (200, 4), (199, 3)):
    r = run(2, [D(2), F(n, k)]); g = [int(v) for v in r.G['SMPAG']]; w = [n // k + (i < n % k) for i in range(k)]; C.ok('%d subjects in %d groups: sizes %s' % (n, k, w), not bad(r) and [g.count(i + 1) for i in range(k)] == w and len(g) == n and r.G['SMP_G'] == r.G['SMPAG'] and any('%d subjects in %d groups: %s.' % (n, k, ', '.join('%s %d' % (c, v) for c, v in zip('ABCD', w))) in t for t in LT(r)), (bad(r), LT(r)[:6]))
a = [0] * 6
for s in range(240): g = run(2, [D(2), F(6, 2)], seed=s + 3).G['SMPAG']; a = [x + (y == 1) for x, y in zip(a, g)]
C.ok('240 assignments of 6: each subject is in group A about half the time', max(z(v, 240, .5) for v in a) < 4, a)
r = run(2, [D(3)]); A, PR, FA = ([int(v) for v in r.G[k]] for k in ('SMPRA', 'SMPRP', 'SMPRF')); T = LT(r); mean = lambda v, f: fx(Q(sum(x for x, y in zip(v, FA) if y == f), 216), 2)
src = open(REPO + 'programs/' + next(f for f in os.listdir(REPO + 'programs') if f.startswith('RiskLab_beta'))).read(); C.ok('the Rossi rows: 432 men, 216 with aid', len(A) == len(PR) == len(FA) == 432 and sum(FA) == 216)
i = T.index('The real study:'); C.ok('the real study: ages 24.97 and 24.22, priors 2.98 and 2.99', T[i:i + 7] == ['The real study:', 'age', mean(A, 1), mean(A, 0), 'priors', mean(PR, 1), mean(PR, 0)] and [mean(A, 1), mean(A, 0), mean(PR, 1), mean(PR, 0)] == ['24.97', '24.22', '2.98', '2.99'], T[i:i + 7])
g = [int(v) for v in r.G['SMPAG']]; m = lambda v, f: fx(Q(sum(x for x, y in zip(v, g) if y == f), 216), 2); i = T.index('This draw:'); C.ok('this draw\'s four means', T[i:i + 7] == ['This draw:', 'age', m(A, 1), m(A, 2), 'priors', m(PR, 1), m(PR, 2)] and g.count(1) == 216, T[i:i + 7])
r = run(2, [D(3), D(3), D(3)]); T = LT(r); d = list(r.G['SMPRD']); real = Q(sum(x for x, y in zip(A, FA) if y), 216) - Q(sum(x for x, y in zip(A, FA) if not y), 216); lo, hi = sum(v <= -float(real) for v in d), sum(v >= float(real) for v in d); sd = math.sqrt(st.pvariance(A) * 432 / 431 * 4 / 432)
C.ok('200 re-runs: 0.75, both tails, and a spread as the theory gives (%.2f)' % sd, not bad(r) and len(d) == 200 and 'The real study: 0.75' in T and '-0.75 or below: %d' % lo in T and '0.75 or above: %d' % hi in T and abs(st.pstdev(d) / sd - 1) < .2 and abs(st.mean(d)) < 4 * sd / 200 ** .5, (T[-16:], round(st.pstdev(d), 3)))
r = run(2, [D(3)] + [D(3)] * 11, tmax=90); C.ok('an eleventh hundred of re-runs is refused in words', len(r.G['SMPRD']) == 1000 and any('1,000 re-runs is the most' in t for t in LT(r)))
r = run(2, [D(3), D(4)]); C.ok('View before any re-run says what to press', any('Press \u00d7100 first' in t for t in LT(r))); r = run(2, [D(3), TAP(8, 40)]); C.ok('a tap on a man reads his row', any(t.startswith('Man 1, age %d, %s: aid here' % (A[0], plu(PR[0], 'prior'))) for t in LT(r)), LT(r)[-1])
print('3. The town')
r = run(3, []); HV = [int(v) for v in r.G['SMPHV']]; TM = Q(sum(HV), 400); C.ok('400 homes, mean 4.355; Downtown 6.71', len(HV) == 400 and TM == Q('4.355') and fx(Q(sum(HV[:100]), 100), 2) == '6.71' and '4.36' in LT(r), TM)
def rule(m, n, s):
    s = [int(v) for v in s]; u = set(s); k = 400 // n
    if len(u) != n or min(s) < 1 or max(s) > 400: return False
    if m == 2: return s == [s[0] + i * k for i in range(n)] and s[0] <= k
    if m == 3: return all(sum(100 * i < v <= 100 * i + 100 for v in s) == n // 4 for i in range(4))
    if m == 4: return all(sum((v - 1) // 20 == i for v in s) in (0, 20) for i in range(20))
    return max(s) <= 100 if m == 5 else True
MN = ['Simple random', 'Systematic', 'Stratified', 'Cluster', 'Convenience', 'Self-selected']
EX = {20: (.504, .347, .358, 1.793), 40: (.347, .203, .246, 1.234), 80: (.231, .181, .164, .823), 100: (.200, .119, .142, .712)}      # the exact SDs of the four fair ways
for j, n in enumerate((20, 40, 80, 100)):
    for m in range(1, 7):
        r = run(3, [D(4), P(j + 1), D(2), P(m)] if n != 20 else [D(2), P(m)], prec=True); s = r.G['SMPHS']; v = Q(sum(HV[int(x) - 1] for x in s), n); d = fx(v, 2)
        ok = not bad(r) and rule(m, n, s) and (d in LT(r) or fx(float(v) - 1e-9, 2) in LT(r)) and MN[m - 1] in LT(r)
        r = run(3, [D(4), P(j + 1), D(2), P(m), D(3), D(3)], prec=True); M = [float(x) for x in r.G['SMPHMS'][m - 1]]; T = LT(r); mu, sd = st.mean(M), st.stdev(M); near = lambda x: any(t.lstrip('+') in (fx(x - 1e-9, 2).lstrip('+'), fx(x + 1e-9, 2).lstrip('+')) for t in T)
        want = float(sum(HV[:100])) / 100 - 4.355 if m == 5 else None; good = len(M) == 200 and rule(m, n, r.G['SMPHS']) and near(mu - 4.355) and near(sd) and r.sec < 80
        if m <= 4: e = EX[n][m - 1]; good = good and abs(mu - 4.355) < 4.5 * e / 200 ** .5 and abs(sd / e - 1) < .3
        if m == 5: good = good and abs(mu - 4.355 - want) < .15
        if m == 6: good = good and mu - 4.355 > .6
        C.ok('%s, n = %d: the sample keeps its rule; 200 means: off by %.2f, SD %.2f (%.0f s)' % (MN[m - 1], n, mu - 4.355, sd, r.sec), ok and good, '' if ok and good else (T[-12:], d))
r = run(3, [D(3), D(4), P(2)]); C.ok('a new n clears the means', all(not x for x in r.G['SMPHMS'])); r = run(3, [D(3), TAP(100, 80)]); C.ok('a tap on a row without samples says so', any('Systematic: no samples yet' in t for t in LT(r)), LT(r)[-1]); r = run(3, [TAP(18, 40)]); C.ok('a tap on a home reads it', any(t.startswith('Street 1, home 1 (Downtown): fear %d' % HV[0]) for t in LT(r)), LT(r)[-1])
print('4. Synthetic data')
Phi = lambda x: .5 * math.erfc(-x / math.sqrt(2))
def cdf(m, a, b, x):
    if m == 1: return Phi((x - a) / b)
    if m == 2: return min(1, max(0, (x - a) / (b - a)))
    return 0 if x <= 0 else 1 - math.exp(-x / a)
def pmf(m, a, b):
    if m == 4: return {k: math.comb(a, k) * Q(str(b)) ** k * (1 - Q(str(b))) ** (a - k) for k in range(a + 1)}
    return {k: math.exp(k * math.log(a) - a - math.lgamma(k + 1)) for k in range(int(a + 12 * a ** .5 + 30))}
def dashes(r):
    "the red dashes of the last page, as {bar: y}"
    return [e for e in r.screens[pages(r)[-1]][1]]
def model(name, m, a, b, n=None, H=None, tab=None, sd=1):
    ev = [D(2), P(m)] + ([F(a, b)] if m in (1, 2, 4) else [F(a)] if m != 6 else []) + ([D(3), F(n)] if n else []); r = run(4, ev, H=H, seed=sd)
    if bad(r): return C.ok(name, False, bad(r))
    n = n or 50; X = [float(v) for v in r.G['SMPX']]; lo, w, B, E, CN = (r.G[k] for k in ('SMPDLO', 'SMPDW', 'SMPDB', 'SMPDE', 'SMPDC')); B = int(B); T = LT(r)
    P_ = tab or (pmf(m, a, b) if m >= 4 else None); e = [n * (cdf(m, a, b, lo + (i + 1) * w) - cdf(m, a, b, lo + i * w)) if m <= 3 else n * float(sum(p for v, p in P_.items() if lo + i * w - 1e-9 <= v < lo + (i + 1) * w - 1e-9)) for i in range(B)]
    cn = [0] * B
    for x in X: cn[min(B - 1, max(0, int((x - lo) / w + 1e-9)))] += 1
    mu, sg = {1: (a, b), 2: ((a + b) / 2, (b - a) / 12 ** .5) if m == 2 else 0, 3: (a, a)}[m] if m <= 3 else (lambda u: (u, math.sqrt(sum(float(p) * (v - u) ** 2 for v, p in P_.items()))))(sum(float(p) * v for v, p in P_.items()))
    q = [] if len(X) == n and [int(c) for c in CN] == cn else ['bars']; q += [] if all(abs(x - y) < 1e-6 * max(1, n) for x, y in zip(e, E)) else ['model']; q += [] if abs(st.mean(X) - mu) < 5 * sg / n ** .5 + 1e-9 else ['mean of the data']
    q += [] if abs(r.G['SMPDMU'] - mu) < 1e-7 * max(1, abs(mu)) and abs(r.G['SMPDSG'] - sg) < 1e-6 * max(1, sg) else ['mu, sigma']
    xb = [t for t in T if ' = ' + g4(st.mean(X)) in t]; ss = 's: none, n = 1' if n == 1 else 's = ' + g4(st.stdev(X)); q += [] if xb and ss in T else ['x-bar, s']
    q += [] if m >= 4 and all(x in P_ for x in X) or m == 1 or m == 2 and a <= min(X) and max(X) <= b or m == 3 and min(X) >= 0 else ['a value outside the model']
    return C.ok(name, not q, (q, T[-20:]) if q else '%d bars, mean %.4g for %.4g' % (B, st.mean(X), mu))
for a, b, n in ((100, 15, None), (100, 15, 2000), (0, 1, 1000), (-10000, 1000, 500), (5, .001, 300), (100, 15, 1), (10000, .01, 100)): model('Normal(%g, %g), n = %s' % (a, b, n or 50), 1, a, b, n)
for a, b, n in ((0, 1, None), (-10000, 10000, 1000), (5, 5.001, 200), (0, 10, 2000)): model('Uniform(%g, %g), n = %s' % (a, b, n or 50), 2, a, b, n)
for a, n in ((10, None), (.001, 500), (1000, 2000)): model('Exponential, mean %g, n = %s' % (a, n or 50), 3, a, 0, n)
for a, b, n in ((10, .5, None), (1, 0, 100), (7, 1, 100), (1000, .001, 1000), (1000, .5, 1000), (40, .97, 2000)): model('Binomial(%d, %g), n = %s' % (a, b, n or 50), 4, a, b, n)
for a, n in ((4, None), (.1, 500), (1000, 1000), (37.5, 2000)): model('Poisson(%g), n = %s' % (a, n or 50), 5, a, 0, n)
die = {'C1': [1, 2, 3, 4, 5, 6], 'C2': [1] * 6}; model('a die, n = 600', 6, 0, 0, 600, H=die, tab={i: Q(1, 6) for i in range(1, 7)}); model('a table with a weight of 0 and halves', 6, 0, 0, 400, H={'C1': [.5, 2, 7.5, 9], 'C2': [2, 0, 5, 3]}, tab={.5: Q(2, 10), 2: Q(0), 7.5: Q(5, 10), 9: Q(3, 10)}); model('a table of one value', 6, 0, 0, 30, H={'C1': [3], 'C2': [.2]}, tab={3: Q(1)})
r = run(4, [TAP(130, 100)]); C.ok('Normal(100, 15): the bar from 80 to 100 or 100 to 120 reads 20.4, as its red dash', any('the model gives 20.4' in t for t in LT(r)), LT(r)[-1])
r = run(4, []); T = LT(r); C.ok('the page says what the marks and the letters are', any(t.startswith('Bars: this sample.  Red dashes: what the model gives') for t in T) and any("this sample's mean and SD" in t for t in T), T[-8:])
r = run(4, [D(4), P(1)], H={'D1': []}); C.ok('Store puts the data in D1', not bad(r) and r.H['D1'] == r.G['SMPX']); r = run(4, [D(4), P(1), P(2)], H={'D1': [4, 5]}); C.ok('a list with data is kept when the student says so', not bad(r) and r.H['D1'] == [4, 5] and any('D1 was kept' in t for t in LT(r))); r = run(4, [D(4), P(1), P(1)], H={'D1': [4]}); C.ok('  and replaced when not', r.H['D1'] == r.G['SMPX'])
print('5. The seed')
def s1(ev, sd=1): return list(run(0, ev, seed=sd).G['SMP_S'])
a, b = s1([P(5), F(42), P(1), D(1)], 1), s1([P(5), F(42), P(1), D(1)], 77); C.ok('seed 42: two calculators, the same sample', a == b and len(a) == 10)
a, b = s1([P(5), F(42), P(5), F(0), P(1)], 1), s1([P(5), F(42), P(1), E_, P(5), F(0), P(1)], 1); c = s1([P(5), F(42), P(1), E_, P(1)], 1); C.ok('seed 0 after 42: the numbers do not go on from the seed', a != c and b != c and a != b, (a, b, c))
print('6. Forms: refused with the limits, and they come back')
def refuse(name, lab, ev, fv, w, G, end=(E_, P(7))):
    r0 = run(lab, ev[:-1] if False else [], end=end); r = run(lab, ev + [F(*fv), ('form', [None] * len(fv)), CANCEL], end=end); return C.ok('%s: %s refused, comes back, nothing changed' % (name, fv), not bad(r) and len(r.msgs) == 2 and all(w in m for m in r.msgs) and all(r.G[g] == r0.G[g] for g in G), (bad(r), r.msgs))
for fv, w in (((1, 1), '2 to 1,000,000'), ((1000001, 5), '2 to 1,000,000'), ((10.5, 5), '2 to 1,000,000'), ((100, 0), '1 to 100'), ((500, 101), '1 to 100'), ((100, 2.5), '1 to 100'), ((5, 9), 'cannot be larger')): refuse('N and n', 1, [D(2)], fv, w, ('SMPN', 'SMPNS'))
for fv, w in (((1, 2), '2 to 200'), ((201, 2), '2 to 200'), ((9.5, 2), '2 to 200'), ((20, 1), '2 to 4'), ((20, 5), '2 to 4'), ((2, 3), 'at least one subject')): refuse('subjects', 2, [D(2)], fv, w, ('SMPAN', 'SMPAK'))
for v in (0, 2001, 1.5, -4): refuse('n', 4, [D(3)], (v,), '1 to 2,000', ('SMPDN',))
for m, fv, w in ((1, (10001, 5), '-10,000 to 10,000'), (1, (5, 0), '0.001 to 1,000'), (1, (10000, .005), 'a millionth'), (2, (5, 5), 'above a'), (2, (0, 10001), '-10,000 to 10,000'), (3, (0,), '0.001 to 1,000'), (3, (1001,), '0.001 to 1,000'), (4, (1.5, .5), '1 to 1,000'), (4, (10, 1.1), 'from 0 to 1'), (4, (10, -.1), 'from 0 to 1'), (5, (0,), 'above 0'), (5, (1001,), 'at most 1,000')): refuse('model %d' % m, 4, [D(2), P(m)], fv, w, ('SMPDM', 'SMPPA', 'SMPPB'))
for v in (-1, 10000, 2.5): r = run(0, [P(5), F(v), ('form', [None]), CANCEL], end=(P(7),)); C.ok('seed %s refused, comes back' % v, not bad(r) and len(r.msgs) == 2 and '1 to 9,999' in r.msgs[0] and r.G['SMPSEED'] == 0, (bad(r), r.msgs))
for H, w in (({'C1': [], 'C2': []}, 'same number of entries'), ({'C1': [1, 2], 'C2': [1]}, 'C1 has 2 and C2 1'), ({'C1': [1, 2], 'C2': [0, 0]}, 'not all 0'), ({'C1': [1, 2], 'C2': [1, -1]}, '0 or more'), ({'C1': [1e9, 2], 'C2': [1, 1]}, 'too large')): r = run(4, [D(2), P(6)], H=H); C.ok('table %s: refused in words, the model kept' % H, not bad(r) and len(r.msgs) == 1 and w in r.msgs[0] and r.G['SMPDM'] == 1, (bad(r), r.msgs))
r = run(1, [D(2), ('form', [[1, 2], None])]); C.ok('a list is not taken by a number field', not r.err and r.G['SMPN'] == 100, r.err)
print('7. Keys, help and layout')
for lab, tp in ((1, TAP(250, 100)), (2, TAP(250, 160)), (3, TAP(250, 100)), (4, TAP(280, 100))): r = run(lab, [K(33), K(47), K(2), tp, TAP(100, 205)]); C.ok('lab %d: keys and taps without a job draw nothing' % lab, not bad(r) and DR['smpPage%d' % lab] == 1, DR)
r = run(2, [D(4)]); C.ok('lab 2: the soft key without a name does nothing', not bad(r) and DR['smpPage2'] == 1, DR)
r = run(4, [D(3), F(2000)]); C.ok('"Drawing 2,000 values ..." shows; a small sample has no box', DR.get('smpWork') == 1); r = run(4, []); C.ok('  (50 values)', 'smpWork' not in DR); r = run(1, [D(2), F(100, 100)]); C.ok('"Drawing ..." shows for 100 of 100', DR.get('smpWork') == 1)
for lab in range(1, 5): r = run(lab, [K(30), D(6)], end=(P(7),)); C.ok('lab %d: Enter draws again, and Menu goes back to the menu' % lab, not bad(r) and DR['smpPage%d' % lab] == 2, (bad(r), DR))
L.p.withstale = True; r = run(1, [D(2), F(50, 5)]); C.ok('a key still down after a form does nothing', not bad(r) and r.G['SMPN'] == 50 and DR['smpPage1'] == 2, (bad(r), DR)); L.p.withstale = False
def helps(r): return [txt(r, i) for i in pages(r) if any(' help ' in t for t in txt(r, i)[:3])]
for lab, ev, p in ((1, [], 2), (2, [], 3), (2, [D(3)], 4), (3, [], 5), (3, [D(3)], 6), (4, [], 7)): r = run(lab, ev + [D(5), K(1)]); h = helps(r); C.ok('lab %d: Help opens page %d, and one key goes back' % (lab, p), not bad(r) and len(h) == 1 and 'help %d/9' % p in h[0][0] and 'Page %d of 9.  Press any key or tap the screen to go back.' % p in h[0], bad(r))
r = run(0, [P(6)] + [K(1)] * 9, end=(P(7),)); h = helps(r); A_ = ' '.join(t for x in h for t in x); C.ok('nine help pages, in order', not bad(r) and [x[0].split(':')[0] for x in h] == ['SampleLab help %d/9' % i for i in range(1, 10)], bad(r))
for w in ('A red dash is the count', 'mean and standard deviation (SD)', 'made up', 'just as fair', 'Seed 0 starts from the clock', 'beta ver08', 'not validated for forensic'): C.ok('help says: ' + w, w in A_)
r = L.run([K(1), P(7)]); T = txt(r, 0); C.ok('the opening page: what to do, the version, the limit', 'Do some households get selected more often than' in T and 'beta ver08' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
C.ok('Home gets a line', r.ret == 'SampleLab: nothing was drawn', r.ret); r = run(1, []); C.ok('  with what was drawn', r.ret == 'SampleLab: a sample of 10 in SMP_S', r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
q = []; n = 0
for m in range(1, 7):
    for s in range(1, 7):
        r = run(3, [D(2), P(m)], seed=s); t = LT(r)
        if "This sample's mean:" not in t: continue
        a, b = (float(t[t.index(w) + 1]) for w in ("This sample's mean:", "The town's mean:")); o = next(x for x in t if x.startswith('Off by')); n += 1
        d = L.f('smpTownMean', r.G['SMPHS']) - r.G['SMPHY']; v = float(o[7:].replace('\u2212', '-'))          # round 141: the two means as the program holds them
        if abs(v - d) > 0.005 + 1e-9 or abs(v - (a - b)) > 0.01 + 1e-9: q.append((a, b, o, d))
C.ok('%d pages: "Off by" is the difference of the two means, taken first and rounded after (so at most 0.01 from the difference of the two shown)' % n, not q and n > 5, (n, q[:3]))
layout(L); C.end()
