"""test_RiskLab.py -- the four-point standard (verify/standard/README.md) for RiskLab. Reference: a Newton fit of the likelihood written here, the AUC and DeLong's SE by counting every pair, Hosmer-Lemeshow and the 2 x 2 tables from the people one by one."""
import csv
from kit_number import *
L = Lab('programs/RiskLab_beta_ver09.txt', 'RISKLAB', quiet=('rl_Pass',)); rng = random.Random(8); CT = [0]
def counted(f, *a): CT[0] += 1; return f(*a)
L.wrap('rl_RocCurve', counted); sg = lambda t: t.replace('\u2212', '-')
def run(ev, **k): CT[0] = 0; return L.run([K(1)] + ev, tmax=k.pop('tmax', 60), **k)
def solve(A, b):
    n = len(b); M = [r[:] + [b[i]] + [float(i == j) for j in range(n)] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]; M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i: M[r] = [a - M[r][i] * c for a, c in zip(M[r], M[i])]
    return [r[n] for r in M], [r[n + 1:] for r in M]
def fit(X, y):
    "X centred and scaled for the steps, then b and SE turned back"
    k = len(X[0]); m = [sum(c) / len(y) for c in zip(*X)]; s = [(sum((v - q) ** 2 for v in c) / len(y)) ** .5 for c, q in zip(zip(*X), m)]; Z = [[1] + [(v - q) / t for v, q, t in zip(r, m, s)] for r in X]; b = [0.] * (k + 1)
    for _ in range(60):
        P = [1 / (1 + math.exp(-sum(a * c for a, c in zip(z, b)))) for z in Z]; U = [sum((q - p) * z[j] for q, p, z in zip(y, P, Z)) for j in range(k + 1)]
        I = [[sum(p * (1 - p) * z[i] * z[j] for p, z in zip(P, Z)) for j in range(k + 1)] for i in range(k + 1)]; d, V = solve(I, U); b = [a + c for a, c in zip(b, d)]
        if max(map(abs, d)) < 1e-12: break
    T = [[1.] + [-q / t for q, t in zip(m, s)]] + [[0.] * (j + 1) + [1 / s[j]] + [0.] * (k - 1 - j) for j in range(k)]
    B = [sum(a * c for a, c in zip(r, b)) for r in T]; SE = [sum(r[i] * V[i][j] * r[j] for i in range(k + 1) for j in range(k + 1)) ** .5 for r in T]; ll = sum(math.log(p if q else 1 - p) for q, p in zip(y, P)); g = sum(y) / len(y); return B, SE, ll, len(y) * (g * math.log(g) + (1 - g) * math.log(1 - g)), P
def auc(s, y):
    a = [v for v, q in zip(s, y) if q]; b = [v for v, q in zip(s, y) if not q]; w = lambda p, q: 1. if p > q else .5 if p == q else 0.
    Va = [sum(w(p, q) for q in b) / len(b) for p in a]; Vb = [sum(w(p, q) for p in a) / len(a) for q in b]; A = sum(Va) / len(a); v = lambda z: sum((x - A) ** 2 for x in z) / (len(z) - 1); return A, (v(Va) / len(a) + v(Vb) / len(b)) ** .5
P2 = lambda z: math.erfc(abs(z) / 2 ** .5)
def chi(d, x):
    if d % 2 == 0: return math.exp(-x / 2) * sum((x / 2) ** j / math.factorial(j) for j in range(d // 2))
    t = 1.; s = 0.
    for j in range(1, (d - 1) // 2 + 1): s += t; t *= x / (2 * j + 1)
    return P2(x ** .5) + (2 * x / math.pi) ** .5 * math.exp(-x / 2) * s
pv = lambda p: 'p < 0.0001' if p < .0001 else 'p = ' + fx(p, 4)
near = lambda a, b, t=1e-6: abs(a - b) <= t * max(1e-3, abs(b))
def groups(s, y, P, g):
    lv = sorted(set(s)); n = len(s); out = []; c = 0; q = 1; cur = []
    for v in lv:
        i = [j for j in range(n) if s[j] == v]; cur += i; c += len(i)
        if g == 0 or v == lv[-1] or c >= q * n / g - 1e-6:
            out.append(cur); cur = []
            while g and q * n / g <= c + 1e-6: q += 1
    return [(len(i), sum(y[j] for j in i), sum(P[j] for j in i)) for i in out]
EV = {'re-arrested': ('re-arrest', 'Those re-arrested'), 'arrested': ('arrest', 'Those arrested'), 'Y = 1': ('Y = 1', 'Those with Y = 1')}
def judge(name, go, X, y, names, ev='Y = 1', score=None, H=None):
    "table, ROC and calibration page of one data set; score: the levels of a score, else the fitted P"
    r = run(go + [P(1), S(2), S(3), K(4), P(8)], H=H)
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    B, SE, ll, l0, F_ = fit(X, y); G = r.G; e = []; n = len(y); n1 = sum(y); k = len(names)
    if not (all(near(a, b) for a, b in zip(G['RL_B'], B)) and all(near(a, b) for a, b in zip(G['RL_SE'], SE)) and all(near(a, math.exp(b)) for a, b in zip(G['RL_OR'], B[1:]))): e.append(('b, SE, OR', G['RL_B'], B, G['RL_SE'], SE))
    T = [sg(x) for x in page(r, 'p (Wald)')]; J = ' | '.join(T); lr = 2 * (ll - l0); z = [b / s for b, s in zip(B, SE)]
    for w in ('n = {:,}, {} = {:,} ({}%)'.format(n, ev, n1, fx(100 * n1 / n, 1)), 'LR χ² = %s, df %d, %s (vs none)' % (fx(lr, 2), k, pv(chi(k, lr))), 'McFadden R² = ' + fx(1 - ll / l0, 3), '-2 lnL = ' + fx(-2 * ll, 2)):
        if w not in J: e.append((w, J))
    for j in range(1, k + 1):
        o = [math.exp(B[j] + q * SE[j] * 1.95996398454) for q in (0, -1, 1)]
        if max(o) < 1e6 and 'OR = %s, 95%% CI %s to %s' % tuple(fx(v, 3) for v in o) not in J: e.append(('OR', o, J))
    j = max(range(1, k + 1), key=lambda i: abs(z[i])); s = next((x for x in T if 'multiplies' in x or 'No predictor' in x or ' step in ' in x), '')
    if P2(z[j]) >= .05: ok = s == 'No predictor here has a p-value below 0.05: no clear effect.'
    elif abs(B[j]) < .0005: ok = 'tiny step in ' + names[j - 1] in s
    elif abs(B[j]) > 13.8: ok = 'huge step in ' + names[j - 1] in s
    else: ok = s == ('Clearest: ' if k > 1 else '') + ('%s = 1, not 0, multiplies' if score is None and set(q[j - 1] for q in X) <= {0, 1} else '+1 in %s multiplies') % names[j - 1] + ' the odds of %s by %s.' % (EV[ev][0], fx(math.exp(B[j]), 3))
    if not ok: e.append(('sentence', s, z))
    sc = score or [float('%.10g' % p) for p in F_]; A, sd = auc(sc, y)
    if not (near(G['RL_AUC'][0], A, 1e-9) and near(G['RL_AUC'][1], sd, 1e-7)): e.append(('AUC', G['RL_AUC'], A, sd))
    if 'AUC = ' + fx(A, 3) not in ' '.join(page(r, 'sensitivity')): e.append(('AUC on the page', page(r, 'sensitivity')))
    if score and min(n1, n - n1) >= 20 and A + 1.96 * sd < .9999 and '%s outscore the others %s%% of the time.' % (EV[ev][1], fx(100 * A, 0)) not in page(r, 'sensitivity'): e.append(('AUC in words', page(r, 'sensitivity')))
    g = groups(sc, y, F_, 0 if score and len(set(score)) <= 12 else 10); T = page(r, 'grp')
    if len(g) > 2:
        h = sum((o - x) ** 2 / (x * (1 - x / m)) for m, o, x in g); p = chi(len(g) - 2, h); w = 'Hosmer-Lemeshow χ² = %s, df %d, %s' % (fx(h, 2), len(g) - 2, pv(p))
        if w not in T or ('No clear misfit: the dots stay about as near the line as luck allows.' if p >= .05 else 'Misfit: the dots lie farther from the line than luck explains.') not in T: e.append((w, T))
    return C.ok(name, not e, e[:2])
# the two presets
ros = list(csv.DictReader(open(REPO + 'data-loader/examples/rossi.csv'))); num = lambda v: {'yes': 1, 'no': 0}[v] if v in ('yes', 'no') else int(float(v))
yR = [num(q['arrest']) for q in ros]; G = run([P(5), P(3), K(1), P(8)]).G; XR = [[num(q[c]) for c in ('age', 'prio', 'fin')] + [w] for q, w in zip(ros, G['RLRWX'])]     # work experience is not in that file: the program's own list
C.ok('Rossi: arrest, age, prior convictions and aid as in the repository\'s file', [G['RLRAR'], G['RLRAGE'], G['RLRPRI'], G['RLRFIN']] == [yR] + [[x[j] for x in XR] for j in range(3)])
C.ok('Rossi: 432 men, 114 arrested, half with aid, median age 23, 2 prior convictions', (len(yR), sum(yR), sum(x[2] for x in XR), sorted(x[0] for x in XR)[216], sorted(x[1] for x in XR)[216]) == (432, 114, 216, 23, 2))
GO3 = [P(5), P(2), K(1)]; GO4 = [P(5), P(3), K(1)]
judge('Rossi, 3 predictors', GO3, [x[:3] for x in XR], yR, ['age', 'prio', 'fin'], 'arrested'); judge('Rossi, 4 predictors', GO4, XR, yR, ['age', 'prio', 'fin', 'wexp'], 'arrested')
N = ([365, 346, 298, 337, 323, 318, 343, 301, 317, 227], [605, 321, 238, 243, 200, 160, 113, 96, 77, 50]); E = ([85, 105, 125, 158, 158, 187, 209, 215, 229, 190], [128, 100, 82, 98, 91, 93, 68, 72, 55, 35])
C.ok('COMPAS counts: 3,175 and 2,103 people, 2,483 re-arrested', (sum(N[0]), sum(N[1]), sum(E[0] + E[1])) == (3175, 2103, 2483))
def fit_counts():
    "the COMPAS fit from counts: weights instead of 5,278 rows"
    b = [0., 0.]; n = [a + c for a, c in zip(*N)]; o = [a + c for a, c in zip(*E)]
    for _ in range(50):
        p = [1 / (1 + math.exp(-b[0] - b[1] * x)) for x in range(1, 11)]; U = [sum((o[i] - n[i] * p[i]) * (i + 1) ** j for i in range(10)) for j in (0, 1)]; I = [[sum(n[i] * p[i] * (1 - p[i]) * (i + 1) ** (j + k) for i in range(10)) for k in (0, 1)] for j in (0, 1)]; d, V = solve(I, U); b = [b[0] + d[0], b[1] + d[1]]
    return b, [V[0][0] ** .5, V[1][1] ** .5]
b, se = fit_counts(); r = run([P(1), S(2), S(3), K(4), P(8)]); C.ok('COMPAS: b, SE', all(near(a, c, 1e-7) for a, c in zip(r.G['RL_B'] + r.G['RL_SE'], b + se)), (r.G['RL_B'], b))
C.ok('COMPAS: the sentences of three pages', has(r, '+1 in decile multiplies the odds of re-arrest by %s.' % fx(math.exp(b[1]), 3), 'Those re-arrested outscore the others 71% of the time.', 'No clear misfit: the dots stay about as near the line as luck allows.'))
# fairness: every cut-off, from the counts
def rates(g, t): n, e_ = N[g], E[g]; tp = sum(e_[t - 1:]); fp = sum(n[t - 1:]) - tp; a = sum(e_); m = sum(n); q = lambda x, y: x / y if y else None; return [m, a / m, None, (tp + fp) / m, fp / (m - a), 1 - tp / a, q(tp, tp + fp), q(m - a - fp, m - tp - fp)]
for t in range(1, 12):
    ev = [K(8)] * (t - 5) if t >= 5 else [K(7)] * (5 - t); r = run([P(4)] + ev + [K(4), P(8)]); T = txt(r, pages(r)[-1]); R = [rates(g, t) for g in (0, 1)]; bad = []
    for i, lab in enumerate(['people', 'base rate (Y = 1)', 'AUC of the score', 'flagged high risk', 'FPR: Y = 0 flagged', 'FNR: Y = 1 not flagged', 'PPV: flagged with Y = 1', 'NPV: others with Y = 0']):
        j = T.index(lab); want = ['{:,}'.format(R[g][i]) if i == 0 else ('0.704', '0.693')[g] if i == 2 else 'n/a' if R[g][i] is None else fx(R[g][i], 3) for g in (0, 1)]
        if T[j + 1:j + 3] != want: bad.append((lab, T[j + 1:j + 3], want))
    C.ok('fairness at cut-off %d: 8 rows, 2 groups; Right raises it, Left lowers it' % t, not r.err and not r.left and not bad and ('decile score ≥ %d' % t in ' '.join(T) if t < 11 else 'nobody flagged' in ' '.join(T)), bad or r.err)
r = run([P(4), K(50), K(45), K(4), P(8)]); C.ok('fairness: + and − do nothing with ten levels, and are not named', r.G['RL_CUT'][0] == 5 and not has(r, 'ten steps'))
pl = [(a + c) / (m + n) for a, c, m, n in zip(*E, *N)]; v = [sum(p * n for p, n in zip(pl[4:], g[4:])) / sum(g[4:]) for g in N]; C.ok('the point of help 7: the same risk at every decile still gives a PPV of 0.645 and 0.608', [fx(x, 3) for x in v] == ['0.645', '0.608'], v)
r = run([P(4), S(6), K(4), K(4), P(8)]); T = ' '.join(page(r, 'help 7/10')); C.ok('fairness Help opens page 7, which keeps parity and calibration apart', 'equal PPV' in T and 'It does not make the PPV equal' in T and 'so PPV is equal' not in T)
r = run([P(4), S(2), S(3), S(4), K(8), K(4), P(8)]); C.ok('fairness: Calib, Errors and Why pages', not r.err and not r.left and has(r, 'African-Am.: 158 of 323 had Y = 1 = 0.489', 'Caucasian: 91 of 200 had Y = 1 = 0.455', 'FPR = p/(1-p)'))
# the ROC page: cut-off keys, the picture kept, both curves
r = run([P(2), K(8), K(7), K(7), S(3), S(2), S(1), S(1), K(4), P(8)]); C.ok('ROC: Right lowers, Left raises; the picture is drawn once and kept', not r.err and not r.left and r.G['RL_CUT'][0] == 6 and CT[0] == 5, (r.G['RL_CUT'], CT[0]))
C.ok('ROC with both groups: their AUCs', has(r, 'AUC: African-Am. 0.704, Caucasian 0.693') and has(r, 'unflagged', 'sensitivity'))
r = run([P(2), TAP(26, 166), K(4), P(8)]); C.ok('a tap at the lower left: nobody flagged', has(r, 'cut-off above every score: nobody flagged', 'n/a')); r = run([P(2), TAP(166, 30), K(4), P(8)]); C.ok('a tap at the upper right: everybody flagged', r.G['RL_CUT'][0] == 1 and r.G['RL_CUT'][1] == 1 and r.G['RL_CUT'][2] == 0)
r = run(GO4 + [P(2), K(50), K(50), K(45), K(4), P(8)]); C.ok('Rossi, 271 levels: + and − move ten steps', not r.err and not r.left and has(r, 'ten steps'))
# a page that cannot be shown goes back to where it was asked
for w, k, h in (('table', [P(1), S(4)], 'p (Wald)'), ('ROC', [P(2), S(4)], 'sensitivity'), ('calibration', [P(3), S(4)], 'Hosmer')):
    r = run(GO3 + k + [K(4), P(8)]); C.ok('one group: Fair from the %s says why and comes back there' % w, not r.err and not r.left and 'two groups' in r.msgs[0] and any(h in x for x in txt(r, pages(r)[-1])), (r.err, r.left))
r = run(GO3 + [P(4), P(8)]); C.ok('one group: Fair from the menu comes back to the menu', not r.err and not r.left)
# your own data: rows
def rows(X, y): return dict([('D1', y)] + [('D%d' % (j + 2), [x[j] for x in X]) for j in range(len(X[0]))])
MY = [P(6), P(1), K(1)]; MS = [P(6), P(2), K(1)]
for i in range(10):
    k = rng.choice((1, 1, 2, 3, 4)); n = rng.choice((30, 60, 150, 500)); sc = [10 ** rng.choice((-2, 0, 0, 3, 5)) for _ in range(k)]; X = [[round(rng.gauss(0, 1) * s, 4) if j % 2 == 0 else rng.randint(0, 1) for j, s in enumerate(sc)] for _ in range(n)]
    y = [int(rng.random() < 1 / (1 + math.exp(-.3 - .8 * x[0] / sc[0]))) for x in X]; judge('own rows %d: n %d, %d predictors, sizes %s' % (i + 1, n, k, sc), MY, X, y, ['D%d' % (j + 2) for j in range(k)], H=rows(X, y))
for i, (n, f) in enumerate(((10, lambda: rng.randint(1, 3)), (40, lambda: rng.randint(-5, 5)), (300, lambda: round(rng.random(), 2)), (120, lambda: rng.choice((-1e6, 0, 1e6))), (2000, lambda: rng.randint(1, 30)))):
    s = [f() for _ in range(n)]; m = sorted(s)[n // 2]; q = (max(s) - min(s)) or 1; y = [int(rng.random() < 1 / (1 + math.exp(-3 * (v - m) / q))) for v in s]; y[0], y[1], y[2], y[3] = 0, 1, 1, 0; judge('own scores %d: n %d' % (i + 1, n), MS, [[v] for v in s], y, ['score'], score=s, H={'D1': y, 'D2': s})
# what cannot be fitted, and what is refused
y = [0] * 10 + [1] * 10; x = list(range(20))
for w, X, q, has_ in (('separation', [[v] for v in x], y, 'SEPARATION suspected'), ('a constant x', [[3]] * 20, [0, 1] * 10, 'an x is constant or a mix of others'), ('x and its double', [[v % 7, 2 * (v % 7)] for v in x], [0, 1] * 10, 'an x is constant or a mix of others')):
    r = run(MY + [P(1), S(1), K(4), P(8)], H=rows(X, q)); C.ok('%s: said on the table, no sentence about an effect' % w, not r.err and not r.left and has(r, has_) and not has(r, 'multiplies the odds'), (r.err, r.left, r.msgs))
for q in ([0] * 20, [1] * 20):
    r = run(MY + [P(1), S(2), S(3), K(4), P(8)], H=rows([[v] for v in x], q)); C.ok('outcome all %d: "No model", ROC and Calib say why and come back' % q[0], not r.err and has(r, 'No model: the outcome is all 0 or all 1') and len(r.msgs) == 2, (r.err, r.left, r.msgs))
    r = run(MS + [P(2), P(4), P(8)], H={'D1': q, 'D2': x}); C.ok('scores, outcome all %d: ROC and Fair refuse in words' % q[0], not r.err and not r.left and len(r.msgs) == 2, (r.err, r.left, r.msgs))
g = [1, 2] * 10
for w, m, H, words in (('nothing in D1', 1, {}, 'at least 10 rows'), ('9 rows', 1, rows([[v] for v in range(9)], [0, 1] * 4 + [0]), 'at least 10 rows'), ('501 rows', 1, rows([[v] for v in range(501)], ([0, 1] * 251)[:501]), 'At most 500 rows'), ('D2 shorter', 1, {'D1': y, 'D2': x[:19]}, 'one value per row'), ('D3 shorter', 1, {'D1': y, 'D2': x, 'D3': x[:5]}, 'Give every row a value'), ('outcome 2', 1, {'D1': y[:19] + [2], 'D2': x}, 'must be 0 or 1'), ('outcome .5', 2, {'D1': [.5] + y[1:], 'D2': x}, 'must be 0 or 1'), ('value 2,000,000', 1, {'D1': y, 'D2': x[:19] + [2e6]}, 'within'), ('no score', 2, {'D1': y}, 'one score per'), ('group 3', 2, {'D1': y, 'D2': x, 'D3': g[:19] + [3]}, 'must be 1 or 2'), ('groups missing', 2, {'D1': y, 'D2': x, 'D3': g[:19]}, 'Give every row a group'), ('2,001 rows', 2, {'D1': ([0, 1] * 1001)[:2001], 'D2': list(range(2001))}, 'At most 2,000')):
    r = run([P(6), P(m), P(8)], H=H); C.ok('%s: refused in words, COMPAS stays' % w, not r.err and not r.left and len(r.msgs) == 1 and words in r.msgs[0].replace('\n', ' ') and r.G['RL_AUC'][0] > .71, (r.err, r.msgs))
# Home, help, opening page
r = run([P(1), K(4), P(8)]); C.ok('Home gets the summary', r.ret == 'RiskLab: COMPAS, AUC = 0.711, ≥ 5: sens 0.645, spec 0.670', r.ret)
for w, ev, n in (('table', [P(1)], 1), ('fitted curve', [P(1), S(1)], 1), ('ROC', [P(2)], 4), ('calibration', [P(3)], 6)): r = run(ev + [S(6), K(4), K(4), P(8)]); C.ok('Help on the %s page opens page %d' % (w, n), not r.err and not r.left and has(r, 'help %d/10' % n))
r = run([P(7)] + [K(1)] * 10 + [P(8)]); C.ok('help: ten pages, the version, the sources', not r.err and not r.left and has(r, 'help 10/10', 'RiskLab beta ver09', 'DeLong et al., Biometrics 44 (1988)', 'OR, the odds ratio') and has(r, "How well do the model's estimated probabilities"), (r.err, r.left))
r = run([P(1), S(1), K(7), K(7), K(4), P(8)]); C.ok('fitted curve in a sentence', has(r, 'decile = 5: model expects 49.5% to be re-arrested', 'at decile = 5: 249 of 523 were re-arrested, 47.6%'))
print('Round 127: the small faults of the Virtual Calculator check')
X3 = [x[:3] for x in XR]; B3 = fit(X3, yR); B3 = [float(v) for v in (B3[0] if isinstance(B3[0], (list, tuple)) or hasattr(B3[0], '__len__') else B3)]; M3 = [sum(x[j] for x in X3) / len(X3) for j in range(2)]
EX = {f: 100 / (1 + math.exp(-(B3[0] + B3[1] * M3[0] + B3[2] * M3[1] + B3[3] * f))) for f in (0, 1)}; print('expected at 0 and 1:', EX)
for k in ((), (8,), (8, 8), (8, 7), (7,), (7, 7), (7, 8)):
    r = run(GO3 + [P(1), S(1), S(2), S(2)] + [K(x) for x in k] + [K(4), P(8)], tmax=120); i = [i for i in pages(r) if any('fin = ' in t and 'model expects' in t for t in txt(r, i))]; t = ' '.join(txt(r, i[-1])) if i else ''; m = re.search(r'fin = (\S+): model expects ([\d.]+)%', t)
    C.ok('Rossi, aid 0 or 1, keys %s: the red line stands at 0 or 1' % (k,), not r.err and m and m[1] in ('0', '1', '0.00', '1.00') and abs(float(m[2]) - EX[float(m[1])]) < .0501, (r.err, r.left, m and m[0], t[-200:]))
PS = []; L.wrap('rl_Prog', lambda f, *a: PS.append(int(a[0])) or f(*a)); SR = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'programs', 'RiskLab_beta_ver09.txt'), encoding='utf-8').read()
for go in (GO3, GO4):
    PS.clear(); r = run(go + [P(1), K(4), P(8)], tmax=120); A = [x for i in range(len(r.screens)) for x in txt(r, i)]
    C.ok("Rossi's fit: seven passes, which are the 6 steps and the last look that the page names, and the table says 6 steps", not r.err and PS == list(range(1, 8)) and int(r.G['RLIT']) == 6 and "Rossi\'s fit takes 6 steps and a last look.  Press Esc to stop." in SR and 'Newton-Raphson converged in 6 steps' in A, (r.err, r.left, PS, r.G['RLIT']))
layout(L); C.end()
