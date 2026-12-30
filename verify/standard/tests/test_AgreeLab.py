"""test_AgreeLab.py -- the four-point standard (verify/standard/README.md) for AgreeLab. References: kappa, weighted kappa and Fleiss' kappa with exact fractions from the published formulas, the ICCs from the two-way ANOVA, F and t by numerical integration of their own densities; a few numbers against R in verify/round114/check.R."""
from fractions import Fraction as Q
import random
from kit_number import *
L = Lab('programs/AgreeLab_beta_ver11.txt', 'AGREELAB'); D = S; E_ = K(4); W_ = K(33); DR = {}
def tick(k): return lambda f, *a: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a)
for k in ('ag_TDraw', 'ag_FDraw', 'ag_CDraw', 'ag_Busy'): L.wrap(k, tick(k))
_txt = txt; _fx = fx
def fx(v, d): s = _fx(v, d).replace('\u2212', '-'); return s if float(s.replace(',', '')) else s.lstrip('-')
def txt(r, i=-1): return [t.replace('\u2212', '-') for t in _txt(r, i)]
def LT(r): return txt(r, pages(r)[-1])
def run(ev, end=(E_, P(9)), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 25), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def I(n): return '{:,}'.format(int(n))
def gn(v): a = abs(v); return fx(v, 4 if a < 1 else 3 if a < 10 else 2 if a < 1000 else 1 if a < 1e5 else 0)
def pe(p): return 'p < 0.0001' if p < 1e-4 else 'p > 0.9999' if p > .99995 else 'p = ' + fx(p, 4)
def pc(v): return '> 99%' if .995 <= v < 1 else '< 1%' if 0 < v < .005 else fx(100 * v, 0) + '%'
def has_(name, r, T, w): q = [x for x in w if x not in T]; return C.ok(name, not q and not bad(r), (bad(r), q, T[-26:]) if q or bad(r) else '')
Ph = lambda z: .5 * math.erfc(z / math.sqrt(2)); Z = 1.95996398454
class Kp:
    "Cohen's kappa and the weighted kappas of a k x k table, by the formulas of Fleiss, Cohen and Everitt (1969), in their weighted form"
    def __init__(s, k, t, w=0):
        s.k, s.N = k, sum(t); N = s.N; R = range(k); p = [[Q(t[i * k + j], N) for j in R] for i in R]; r = [sum(p[i]) for i in R]; c = [sum(p[i][j] for i in R) for j in R]; s.r, s.c = r, c
        W = [[Q(i == j) if w == 0 else 1 - Q(abs(i - j), k - 1) ** w for j in R] for i in R]; s.po = sum(W[i][j] * p[i][j] for i in R for j in R); s.pe = sum(W[i][j] * r[i] * c[j] for i in R for j in R)
        s.pab = (k * s.po - 1) / (k - 1); s.ok = s.pe != 1
        if not s.ok: return
        s.ka = (s.po - s.pe) / (1 - s.pe); s.mx = (sum(min(a, b) for a, b in zip(r, c)) - s.pe) / (1 - s.pe); wr = [sum(c[j] * W[i][j] for j in R) for i in R]; wc = [sum(r[i] * W[i][j] for i in R) for j in R]
        v = sum(p[i][j] * (W[i][j] - (wr[i] + wc[j]) * (1 - s.ka)) ** 2 for i in R for j in R) - (s.ka - s.pe * (1 - s.ka)) ** 2; v0 = sum(r[i] * c[j] * (W[i][j] - wr[i] - wc[j]) ** 2 for i in R for j in R) - s.pe ** 2
        s.se = math.sqrt(max(0, v) / (N * (1 - s.pe) ** 2)); s.s0 = math.sqrt(max(0, v0) / (N * (1 - s.pe) ** 2)); s.z = float(s.ka) / s.s0 if s.s0 else None; s.inf = N >= 10 and min(r) > 0 and min(c) > 0 and s.se > 0
def tiles(name, r, k, t):
    x = Kp(k, t); T = LT(r); w = ['N = ' + I(x.N), 'agree po = ' + fx(float(x.po), 3), 'expected pe = ' + fx(float(x.pe), 3), 'They agreed on %s of the items; coincidence would give %s.' % (pc(x.po), pc(x.pe))]
    if x.ok: w += ['kappa = ' + fx(float(x.ka), 3), 'kappa max = ' + fx(float(x.mx), 3), 'PABAK = ' + fx(float(x.pab), 3)]
    else: w += ['kappa undefined:']
    if x.ok and x.inf: lo, hi = float(x.ka) - Z * x.se, float(x.ka) + Z * x.se; w += [fx(max(-1, lo), 3) + ' to ' + fx(min(1, hi), 3), '95% CI:' if lo >= -1 and hi <= 1 else '95% CI (clipped):', '1-sided z = ' + fx(x.z, 2), pe(Ph(x.z))]
    elif x.ok: w += ['no SE, CI, or p:']
    return has_(name, r, T, w)
def numbers(name, r, k, t):
    x = Kp(k, t); T = LT(r); ka = float(x.ka); lk = '"%s"' % ('poor' if ka < 0 else ['slight', 'fair', 'moderate', 'substantial', 'almost perfect'][min(4, max(0, math.ceil(round(ka * 5, 9)) - 1))])
    w = ['kappa = (po - pe)/(1 - pe) = ' + fx(ka, 3), 'Landis & Koch 1977: %s, a convention, not a test' % lk, 'They agreed on every item: kappa cannot be higher.' if x.ka == 1 else 'They agreed no more often than coincidence alone would give.' if x.ka <= 0 else 'Of the agreement possible beyond coincidence they reached %s.' % pc(x.ka)]
    if k == 2: a, b, c, d = t; w += ['PABAK = 2po - 1 = %s; prevalence index %s' % (fx(float(x.pab), 3), fx((a - d) / x.N, 2)), '(a - d)/N, bias index (b - c)/N = ' + fx((b - c) / x.N, 2)]
    else: w += ['weighted kappa: linear %s, quadratic %s' % tuple(fx(float(Kp(k, t, u).ka), 3) for u in (1, 2))]
    if x.inf: w += ['test of kappa = 0: SE\u2080 = %s, z = %s,' % (fx(x.s0, 3), fx(x.z, 2)), 'one-sided %s (H\u2081: kappa > 0)' % pe(Ph(x.z))]
    return has_(name, r, T, w)
def codes(k, t): a, b = [], []; [(a.append(i + 1), b.append(j + 1)) for i in range(k) for j in range(k) for _ in range(t[i * k + j])]; return {'D1': a, 'D2': b}
print('1. Two raters: every number from exact fractions')
MW = [38, 5, 0, 1, 33, 11, 3, 0, 10, 14, 5, 6, 3, 7, 3, 10]; MN = [5, 3, 0, 0, 3, 11, 4, 0, 2, 13, 3, 4, 1, 2, 4, 14]; P1 = [80, 10, 5, 5]; P2 = [40, 10, 5, 45]
for n, k, t, ev in (('Winnipeg', 4, MW, [P(5), P(1)]), ('New Orleans', 4, MN, [P(5), P(2)]), ('lopsided', 2, P1, [P(5), P(3)]), ('balanced', 2, P2, [P(5), P(4)])): tiles('%s: the tiles' % n, run(ev), k, t); numbers('%s: the numbers' % n, run(ev + [D(2)]), k, t)
rg = random.Random(3); OT = [(2, [6, 0, 0, 6]), (2, [0, 6, 6, 0]), (2, [5, 5, 5, 5]), (2, [3, 1, 1, 2]), (2, [20, 0, 5, 0]), (3, [9, 1, 0, 2, 7, 1, 0, 1, 8]), (6, [rg.choice([0, 1, 2, 3]) + 6 * (i % 7 == 0) for i in range(36)]), (5, [rg.randint(0, 9) for _ in range(25)]), (2, [300, 1, 2, 1])]
for k, t in OT: r = run([P(6), P(1), W_], H=codes(k, t)); tiles('your lists, %d x %d, N = %d' % (k, k, sum(t)), r, k, t); Kp(k, t).ok and numbers('  its numbers', run([P(6), P(1), W_, D(2)], H=codes(k, t)), k, t)
r = run([P(6), P(1), W_], H={'D1': [1] * 12, 'D2': [1] * 12}); C.ok('one category only: kappa undefined, said in words', not bad(r) and 'kappa undefined:' in LT(r), LT(r)[-12:])
def wts(name, ev, k, t, u, H=None):
    r = run(ev, H=H); T = LT(r); w = []
    for v, nm in ((1, 'linear'), (2, 'quadratic')): x = Kp(k, t, v); lo, hi = float(x.ka) - Z * x.se, float(x.ka) + Z * x.se; w += ['%s = %s' % (nm, fx(float(x.ka), 3)), fx(max(-1, lo), 3) + ' to ' + fx(min(1, hi), 3)]
    x = Kp(k, t, u); return has_(name, r, T, w + ['1-sided z = ' + fx(x.z, 2), pe(Ph(x.z))])
wts('Winnipeg: weighted kappa, linear', [P(2)], 4, MW, 1); wts('Winnipeg: weighted kappa, quadratic', [P(2), K(50)], 4, MW, 2); wts('New Orleans: linear', [P(5), P(2), D(4)], 4, MN, 1); wts('3 x 3 of your own: quadratic', [P(6), P(1), W_, D(4), D(4)], 3, OT[5][1], 2, codes(*OT[5]))
print('2. The tiles by hand')
r = run([P(1), K(50), K(50), K(45)]); t = list(MW); t[0] += 1; r = run([P(1), K(50), K(50), K(45), D(2), D(1)]); tiles('+, + and -: one more', r, 4, t); C.ok('  and the title says "edited"', 'MS: 149 Winnipeg patients (edited)' in LT(r))
r = run([P(1), K(12), K(7), D(6), D(1), D(6), D(2), D(1)]); t = list(MW); t[4] -= 1; t[5] += 1; tiles('ToDiag moves one count to the diagonal of its row', r, 4, t)
def big(name, k, vals, w):
    ev = [P(7), F(k), W_, D(6)]
    for i, v in enumerate(vals): ev += [D(3), F(v), K(8), K(12)]
    r = run(ev + [D(6), D(2), D(1)]); T = LT(r); t = [0] * (k * k)
    for i, v in enumerate(vals): t[min(i, k - 1) * (k + 1)] = v
    q = [x for x in w if x not in T]; return C.ok(name, not bad(r) and not q and [int(v) for v in r.G['AGT']] == t, (bad(r), q, T[:60]))
big('6 x 6 with 99,999, 12,345, 1,000 and 999: short counts, whole totals', 6, [99999, 12345, 1000, 999, 99499, 99500], ['.1M', '12k', '1k', '999', '99k', '99,999', '12,345', 'N = 313,342', 'k means thousands, M millions.  Tap a tile to see its full count.']); big('2 x 2 with 9,999: whole', 2, [9999, 7], ['9,999', 'Tap a tile, then press the + or - key.  Drag to move a count.'])
r = run([P(1), K(45), D(6), D(3), F(0), K(45)]); C.ok('a count cannot go below 0', not bad(r) and 'A count cannot go below 0.' in LT(r)); r = run([P(1), D(6), D(3), F(99999), K(50)]); C.ok('nor above 99,999', not bad(r) and 'A tile holds at most 99,999.' in LT(r))
print('3. What stands where: notes, words, titles')
r = run([P(4), TAP(60, 60), W_, E_, P(1)]); T = LT(r); C.ok('an ICC\'s note does not come along to the tiles', not bad(r) and not any('ICC(' in t for t in T) and any(t.startswith('They agreed on 43%') for t in T), T[-6:])
r = run([P(2), TAP(60, 40), D(1)]); T = LT(r); C.ok('nor a weight\'s', not bad(r) and not any('weight' in t for t in T), T[-6:]); C.ok('one step apart is "1 category"', r.msgs == ['A1,B2: weight 0.667, 1 category apart. It earns 67% of the credit of an exact match.'], r.msgs)
r = run([P(2), TAP(30, 40), TAP(90, 40)]); C.ok('the diagonal is agreement; two steps are "2 categories"', len(r.msgs) == 2 and 'the same category: full credit' in r.msgs[0] and '2 categories apart' in r.msgs[1], r.msgs)
r = run([P(1), TAP(220, 120), TAP(220, 135)]); C.ok('PABAK\'s box: 1 and 0, for these 4 categories; p is "this big or bigger"', len(r.msgs) == 2 and '1 = perfect; 0 = what guessing evenly among the 4 categories' in r.msgs[0] and 'this big or bigger' in r.msgs[1] and '-1 to 1' not in r.msgs[0], r.msgs)
r = run([P(1), D(3)]); C.ok('the null curve: in words', has(r, 'this big or bigger', 'Coincidence alone would rarely give a kappa this big.')); r = run([P(6), P(1), W_, D(3)], H=codes(2, [6, 4, 4, 6])); C.ok('  and for p above 0.05', has(r, 'Coincidence alone could well give a kappa this big.'), LT(r)[-5:])
r = run([P(4), D(2)]); C.ok('titles are whole', 'Data: Peak flow: 2 meters, 17 people' in LT(r)); r = run([P(5), P(3), K(50), D(2)]); C.ok('  with "edited" too', 'Paradox: lopsided (made up) (edited)' in LT(r), LT(r)[:1])
print('4. Many raters: Fleiss')
FL = [0,0,0,6,0, 0,3,0,0,3, 0,1,4,0,1, 0,0,0,0,6, 0,3,0,3,0, 2,0,4,0,0, 0,0,4,0,2, 2,0,3,1,0, 2,0,0,4,0, 0,0,0,0,6, 1,0,0,5,0, 1,1,0,4,0, 0,3,3,0,0, 1,0,0,5,0, 0,2,0,3,1, 0,0,5,0,1, 3,0,0,1,2, 5,1,0,0,0, 0,2,0,4,0, 1,0,2,0,3, 0,0,0,0,6, 0,1,0,5,0, 0,2,0,1,3, 2,0,0,4,0, 1,0,0,4,1, 0,5,0,1,0, 4,0,0,0,2, 0,2,0,4,0, 1,0,5,0,0, 0,0,0,0,6]
def fleiss(name, f, q, ev, H=None):
    X = [f[i:i + q] for i in range(0, len(f), q)]; N, m = len(X), sum(X[0]); p = [Q(sum(x[j] for x in X), N * m) for j in range(q)]; Pi = [Q(sum(v * v for v in x) - m, m * (m - 1)) for x in X]; Pb = sum(Pi) / N; Pe = sum(v * v for v in p)
    r = run(ev, H=H); T = LT(r)
    if Pe == 1: return C.ok(name, not bad(r) and any('kappa is undefined' in t for t in T), T)
    ka = (Pb - Pe) / (1 - Pe); s = sum(v * (1 - v) for v in p); s0 = math.sqrt(Q(2, N * m * (m - 1)) * (s * s - sum(v * (1 - v) * (1 - 2 * v) for v in p)) / (s * s)); z_ = float(ka) / s0
    has_(name, r, T, ['%s subjects, %s ratings each, %d categories' % (I(N), I(m), q), 'mean subject agreement = %s (green)' % fx(float(Pb), 3), "Fleiss' kappa = " + fx(float(ka), 3), 'SE under H\u2080: %s (Fleiss, Nee, & Landis 1979)' % fx(s0, 4), 'z = %s, one-sided %s (H\u2081: kappa > 0)' % (fx(z_, 2), pe(Ph(z_)))])
    for j in range(q):
        if not 0 < p[j] < 1: continue
        kj = 1 - Q(sum(x[j] * (m - x[j]) for x in X)) / (N * m * (m - 1) * p[j] * (1 - p[j])); sj = math.sqrt(2 / (N * m * (m - 1))); r = run(ev + [D(2)] + [K(50)] * (j + 1), H=H); has_('  category %d' % (j + 1), r, LT(r), ['kappa = %s, z = %s, one-sided %s' % (fx(float(kj), 3), fx(float(kj) / sj, 2), pe(Ph(float(kj) / sj)))])
    i = N // 2; x = X[i]; r = run(ev + [D(3)] + [K(50)] * (i + 1), H=H); return has_('  subject %d' % (i + 1), r, LT(r), ['subject %d: counts %s' % (i + 1, ', '.join(map(str, x))), '%d of %d rater pairs agree: P = %s' % (sum(v * (v - 1) // 2 for v in x), m * (m - 1) // 2, fx(float(Pi[i]), 3))])
fleiss('Fleiss\'s 30 patients', FL, 5, [P(3)]); c = [rg.randint(0, 5) for _ in range(40)]; f = [v for a in c for v in (a, 5 - a)]; fleiss('your lists: 40 subjects, 2 categories', f, 2, [P(6), P(2), W_], {'D1': f[::2], 'D2': f[1::2]}); fleiss('3 raters who agree always', [3, 0, 0, 3, 3, 0], 2, [P(6), P(2), W_], {'D1': [3, 0, 3], 'D2': [0, 3, 0]}); fleiss('one category only: undefined, in words', [4, 0, 4, 0], 2, [P(6), P(2), W_], {'D1': [4, 4], 'D2': [0, 0]})
c = [rg.randint(0, 5) for _ in range(200)]; r = run([P(6), P(2), W_], H={'D1': c, 'D2': [5 - v for v in c]}); C.ok('200 subjects: "Working" shows first', not bad(r) and DR.get('ag_Busy') == 1, DR)
print('5. Measured values: ICC and Bland-Altman')
def betai(a, b, x):
    "the regularized incomplete beta by Simpson's rule after x = sin(u)^2, for a, b >= 1/2"
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    g = lambda u: math.sin(u) ** (2 * a - 1) * math.cos(u) ** (2 * b - 1) if u > 0 else (0.0 if a > .5 else 1.0); n = 2000; h = math.asin(math.sqrt(x)) / n; s = g(0) + g(n * h) + sum((4 if i % 2 else 2) * g(i * h) for i in range(1, n)); return s * h / 3 * 2 * math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b))
def fup(f, a, b): return betai(b / 2, a / 2, b / (b + a * f))
def fq(p, a, b):
    lo, hi = 0.0, 1.0
    while fup(hi, a, b) > p: hi *= 2
    for _ in range(45): mi_ = (lo + hi) / 2; lo, hi = (mi_, hi) if fup(mi_, a, b) > p else (lo, mi_)
    return (lo + hi) / 2
def tq(p, v): return math.sqrt(fq(2 * p, 1, v))
PF = [494,512, 395,430, 516,520, 434,428, 476,500, 557,600, 413,364, 442,380, 650,658, 433,445, 417,432, 656,626, 267,260, 478,477, 178,259, 423,350, 427,451]; SF = [9,2,5,8, 6,1,3,2, 8,4,6,8, 7,1,2,6, 10,5,6,9, 6,2,4,7]
def icc(name, y, k, ev, H=None):
    n = len(y) // k; X = [y[i * k:i * k + k] for i in range(n)]; g = sum(y) / len(y); a = [sum(x) / k for x in X]; b = [sum(x[j] for x in X) / n for j in range(k)]; sr = k * sum((v - g) ** 2 for v in a); sc = n * sum((v - g) ** 2 for v in b); se = sum((v - g) ** 2 for v in y) - sr - sc
    R, Co, E, Wi = sr / (n - 1), sc / (k - 1), se / ((n - 1) * (k - 1)), (sc + se) / (n * (k - 1)); v = [(R - Wi) / (R + (k - 1) * Wi), (R - E) / (R + (k - 1) * E + k * (Co - E) / n), (R - E) / (R + (k - 1) * E), (R - Wi) / R, (R - E) / (R + (Co - E) / n), (R - E) / R]
    F1, F3 = R / Wi, R / E; l1, u1 = F1 / fq(.025, n - 1, n * (k - 1)), F1 * fq(.025, n * (k - 1), n - 1); l3, u3 = F3 / fq(.025, n - 1, (n - 1) * (k - 1)), F3 * fq(.025, (n - 1) * (k - 1), n - 1); r2 = v[1]; A = k * r2 / (n * (1 - r2)); B = 1 + k * r2 * (n - 1) / (n * (1 - r2)); nu = (A * Co + B * E) ** 2 / ((A * Co) ** 2 / (k - 1) + (B * E) ** 2 / ((n - 1) * (k - 1))); fs, ft = fq(.025, n - 1, nu), fq(.025, nu, n - 1)
    l2 = n * (R - fs * E) / (fs * (k * Co + (k * n - k - n) * E) + n * R); u2 = n * (ft * R - E) / (k * Co + (k * n - k - n) * E + n * ft * R); ci = [((l1 - 1) / (l1 + k - 1), (u1 - 1) / (u1 + k - 1)), (l2, u2), ((l3 - 1) / (l3 + k - 1), (u3 - 1) / (u3 + k - 1)), (1 - 1 / l1, 1 - 1 / u1), (l2 * k / (1 + (k - 1) * l2), u2 * k / (1 + (k - 1) * u2)), (1 - 1 / l3, 1 - 1 / u3)]
    for i in range(6):
        r = run(ev + [K(12)] * (i + 1), H=H); nm = 'ICC(%d,%s)' % (i % 3 + 1, '1' if i < 3 else 'k'); s = '%s = %s, 95%% CI %s to %s' % (nm, fx(v[i], 3), fx(ci[i][0], 3), fx(ci[i][1], 3)); has_('%s: %s' % (name, s), r, LT(r), [s] + (['raters %s, error %s (two-way analysis of variance)' % (gn(Co), gn(E))] if i == 0 else []))
    r = run(ev + [TAP(60, 60)], H=H); C.ok('  the F-test in its box', not bad(r) and len(r.msgs) == 2 and 'F = %s on %d and %d df, %s.' % (fx(F3, 2), n - 1, (n - 1) * (k - 1), pe(fup(F3, n - 1, (n - 1) * (k - 1)))) in r.msgs[1], r.msgs)
icc('peak flow', PF, 2, [P(4)]); icc('Shrout and Fleiss', SF, 4, [P(5), P(7), W_]); y = [round(50 + 10 * rg.gauss(0, 1) + 3 * rg.gauss(0, 1), 1) for _ in range(12) for _ in range(3)]; icc('your lists: 12 targets, 3 raters', y, 3, [P(6), P(3), W_], {'D1': y[::3], 'D2': y[1::3], 'D3': y[2::3]})
def ba(name, a, b, ev, u='', H=None):
    n = len(a); d = [p - q for p, q in zip(a, b)]; m = [(p + q) / 2 for p, q in zip(a, b)]; db = sum(d) / n; s = math.sqrt(sum((v - db) ** 2 for v in d) / (n - 1)); t = tq(.025, n - 1); sl = s * math.sqrt(1 / n + 1.96 ** 2 / (2 * (n - 1))); lo, hi = db - 1.96 * s, db + 1.96 * s; r = run(ev, H=H); T = LT(r); mb = sum(m) / n; xx = sum((v - mb) ** 2 for v in m)
    w = ['95%% CI for the bias: %s to %s (t = %s)' % (gn(db - t * s / n ** .5), gn(db + t * s / n ** .5), fx(t, 3)), 'limits = bias \u00b1 1.96 s: %s to %s%s' % (gn(lo), gn(hi), u), 'approx. SE of a limit (B & A 1999) = ' + gn(sl), 'approx. 95%% CI, lower limit: %s to %s' % (gn(lo - t * sl), gn(lo + t * sl))]
    if max(m) > min(m):
        b1 = sum((p - mb) * (q - db) for p, q in zip(m, d)) / xx; rs = sum((q - db - b1 * (p - mb)) ** 2 for p, q in zip(m, d)); se = math.sqrt(rs / (n - 2) / xx); w += ['Trend? d on the mean: slope %s (SE %s)' % (fx(b1, 4), fx(se, 4)), 't = %s on %d df, two-sided %s' % (fx(b1 / se, 2), n - 2, pe(fup((b1 / se) ** 2, 1, n - 2)))]
    else: w += ['No trend test: every mean is the same.']
    return has_(name, r, T, w)
ba('peak flow: the numbers', PF[::2], PF[1::2], [P(4), D(4)], ' l/min'); ba('judges 1 and 2', SF[::4], SF[1::4], [P(5), P(7), W_, D(4)]); ba('judges 3 and 4, by the - key', SF[2::4], SF[3::4], [P(5), P(7), W_, D(4), K(45)]); c = [rg.randint(0, 5) for _ in range(60)]; ba('every mean the same: no slope is made up', c, [5 - v for v in c], [P(6), P(3), W_, D(4)], H={'D1': c, 'D2': [5 - v for v in c]}); c = [v / 10 for v in c]; ba('  with tenths too', c, [.7 - v for v in c], [P(6), P(3), W_, D(4)], H={'D1': c, 'D2': [.7 - v for v in c]})
c = [rg.gauss(0, 1) for _ in range(750)]; r = run([P(6), P(3), W_, D(2), D(3), D(2), D(3)], H={'D1': c, 'D2': [v + rg.gauss(0, 1) for v in c]}); C.ok('1,500 values: "Working" shows while reading, for the ICCs, and once for each plot', not bad(r) and DR.get('ag_Busy') == 4, (bad(r), DR))
r = run([P(6), P(3), W_], H={'D1': [3, 3, 3], 'D2': [3, 3, 3]}); C.ok('every rating the same: said in words', not bad(r) and any('every rating is the same' in t for t in LT(r)), LT(r))
print('6. Forms and lists: refused in words, and the forms come back')
r = run([P(1), D(6), D(3), F(1.5), F(-1), F(100000), ('form', [None]), CANCEL]); C.ok('a count of 1.5, -1 or 100,000: refused, comes back, nothing changed', not bad(r) and len(r.msgs) == 4 and all('0 to 99,999' in m for m in r.msgs) and [int(v) for v in r.G['AGT']] == MW, (bad(r), r.msgs)); r = run([P(1), D(6), D(3), F(2.5), F(40), D(6), D(2), D(1)]); tiles('  then a good one is taken', r, 4, [40] + MW[1:])
r = run([P(7), F(1), F(7), F(2.5), CANCEL], end=(P(9),)); C.ok('k of 1, 7 or 2.5: refused, comes back', not bad(r) and len(r.msgs) == 3 and all('2 to 6' in m for m in r.msgs), (bad(r), r.msgs)); r = run([P(1), D(6), D(3), ('form', [[1, 2]])]); C.ok('a list is not taken by a number field', not r.err and [int(v) for v in r.G['AGT']] == MW, r.err)
for n, pk, H, w in (('no lists', 1, {}, 'the same length'), ('unequal lists', 1, {'D1': [1, 2], 'D2': [1]}, 'the same length'), ('code 7', 1, {'D1': [1, 7], 'D2': [1, 2]}, 'D1(2) is not a whole code 1 to 6'), ('code 1.5', 1, {'D1': [1, 2], 'D2': [1.5, 2]}, 'D2(1)'), ('one list', 2, {'D1': [1, 2]}, 'at least 2 lists'), ('rows that add up differently', 2, {'D1': [1, 2], 'D2': [1, 1]}, 'Row 2 adds to 3, row 1 to 2'), ('a count below 0', 2, {'D1': [3, 3], 'D2': [-1, -1]}, 'not a whole count'), ('1 rating each', 2, {'D1': [1, 0], 'D2': [0, 1]}, '2 or more ratings'), ('201 subjects', 2, {'D1': [1] * 201, 'D2': [1] * 201}, 'More than 200 subjects'), ('two targets', 3, {'D1': [1, 2], 'D2': [1, 2]}, '3 or more'), ('1,502 values', 3, {'D1': [1] * 751, 'D2': [1] * 751}, 'More than 1,500 values'), ('1E60', 3, {'D1': [1, 2, 1e60], 'D2': [1, 2, 3]}, 'too large')): r = run([P(6), P(pk)], H=H, end=(P(9),)); C.ok('%s: refused in words' % n, not bad(r) and w in r.msgs[0], (bad(r), r.msgs))
print('7. Keys, help and layout')
r = run([P(1), K(33), K(47), TAP(300, 20), TAP(150, 200)]); C.ok('the tiles: keys and taps without a job draw nothing', not bad(r) and DR['ag_TDraw'] == 1, DR); r = run([P(1), D(2), K(33), K(50), TAP(100, 100)]); C.ok('the numbers too', not bad(r) and DR['ag_TDraw'] == 2, DR); r = run([P(3), K(33), K(50), TAP(100, 150), D(2), TAP(10, 100)]); C.ok('many raters too', not bad(r) and DR['ag_FDraw'] == 2, DR); r = run([P(4), K(33), TAP(100, 160), D(4), TAP(100, 100), D(3), TAP(45, 40)]); C.ok('measured values too', not bad(r) and DR['ag_CDraw'] == 3, DR)
for ev, dr in (([P(3)], 'ag_FDraw'), ([P(4)], 'ag_CDraw')): r = run(ev + [D(6), P(0)]); ch = [s for s in r.screens if s[0].startswith('CHOOSE')]; C.ok('the last soft key opens the menu', not bad(r) and len(ch) >= 3, bad(r))
L.p.withstale = True; r = run([P(1), D(6), D(3), F(12)]); C.ok('a key still down after a form does nothing', not bad(r) and r.G['AGT'][0] == 12, bad(r)); L.p.withstale = False
def helps(r): return [txt(r, i) for i in pages(r) if any(' help ' in t for t in txt(r, i)[:3])]
for ev, p in (([P(1)], 1), ([P(1), D(2)], 2), ([P(1), D(3)], 2), ([P(2)], 4), ([P(4)], 6), ([P(4), D(3)], 7)): r = run(ev + [D(5), E_, W_]); h = helps(r); C.ok('Help opens page %d' % p, not bad(r) and len(h) == 1 and 'help %d/9' % p in h[0][0], bad(r))
r = run([P(3), D(4), E_, W_]); C.ok('Help opens page 5', 'help 5/9' in helps(r)[0][0]); r = run([P(8)] + [K(1)] * 9, end=(P(9),)); h = helps(r); A = ' '.join(t for x in h for t in x); C.ok('nine help pages, in order', [x[0].split(':')[0] for x in h] == ['AgreeLab help %d/9' % i for i in range(1, 10)] and not r.err, (r.err, len(h)))
for w in ('SE = standard error', 'this big or bigger', 'the prevalence index is how uneven', '(Bland & Altman 1999)', 'beta ver11', 'Limits: 2 to 6 categories', 'not validated for forensic'): C.ok('help says: ' + w, w in A)
x, y_ = Kp(2, P1), Kp(2, P2); C.ok('help 3: both po 0.85, kappa 0.32 and 0.70', [fx(float(v), 2) for v in (x.po, y_.po, x.ka, y_.ka)] == ['0.85', '0.85', '0.32', '0.70'] and 'kappa is 0.32 and 0.70' in A)
r = L.run([K(1), P(9)]); T = txt(r, 0); C.ok('the opening page: what to do, the version, the limit', 'When two people classify the same items, how often do they' in T and 'AgreeLab - beta ver11' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
r = run([P(1)]); C.ok('Home gets the numbers', abs(r.G['AG_K'] - float(Kp(4, MW).ka)) < 1e-9 and r.ret == "AgreeLab: Cohen's kappa = 0.208 (MS: 149 Winnipeg patients)", r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
V_ = lambda r, i=-1: visible(r.screens[pages(r)[i]][1])
for po, pe_ in ((.99, .98), (.985, .99), (1, 1), (.5, .5), (.02, .01), (.97, .9)):
    L.fresh(init='ag_Init'); L.f('ag_Bar', po, pe_, 100, 'po', 'pe'); g = {t[1]: t[2] for t in visible(L.p.cur['G1']) if t[1] in ('po', 'pe')}
    C.ok('po %s, pe %s: the two labels stand 16 pixels apart and on the screen' % (po, pe_), len(g) == 2 and abs(g['po'] - g['pe']) >= 16 and min(g.values()) >= 0 and max(g.values()) <= 296, g)
r = run([P(1), K(30), P(9)]); C.ok('Clear takes the names of the example away', not bad(r) and r.G['AGCN'] == ['category %d' % i for i in range(1, 5)] and (r.G['AGRA'], r.G['AGRB']) == ('Rater A', 'Rater B') and sum(r.G['AGT']) == 0, (bad(r), r.G['AGCN'], r.G['AGRA']))
layout(L); C.end()
