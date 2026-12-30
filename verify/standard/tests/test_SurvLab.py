"""test_SurvLab.py -- the four-point standard (verify/standard/README.md) for SurvLab. Reference: Kaplan-Meier, Greenwood, the log-rank and Gehan-Breslow tests, both hazard ratios, Brookmeyer-Crowley and the actuarial table, each written here from the people one by one."""
import csv
from kit_number import *
L = Lab('programs/SurvLab_beta_ver08.txt', 'SURVLAB'); rng = random.Random(12); CT = [0]; SK = S; Z = 1.9599639845400545
def counted(f, *a): CT[0] += 1; return f(*a)
L.wrap('sv_QDraw', counted)
def run(ev, **k): CT[0] = 0; return L.run([K(1)] + ev, tmax=k.pop('tmax', 60), **k)
def ts(t):
    for d in range(0, 3 if abs(t) >= 1 else 7):
        if abs(t - half(t, d)) < 1e-7: return '{:,.{}f}'.format(half(t, d), d)
    return '{:,.{}f}'.format(half(t, d := 2 if t >= 1 else 3 if t >= .1 else min(6, 2 - math.floor(math.log10(t)))), d)
P2 = lambda x: math.erfc((x / 2) ** .5); pv = lambda p: 'p < 0.0001' if p < .0001 else 'p = ' + fx(p, 4)
def km(D, t):
    "S, Greenwood's sum (None once everybody at risk had the event) and H at time t"
    S = 1.; V = 0.; H = 0.
    for u in sorted({a for a, e in D if e and a <= t + 1e-9}):
        n = sum(a >= u for a, _ in D); d = sum(a == u and e for a, e in D); S *= 1 - d / n; H += d / n; V = None if V is None or n == d else V + d / (n * (n - d))
    return S, V, H
def ci(S, V, lin):
    if V is None or S <= 0: return None
    if S >= 1 or V == 0: return S, S
    if lin: s = S * V ** .5; return max(0, S - Z * s), min(1, S + Z * s)
    q = Z * V ** .5 / abs(math.log(S)); return S ** math.exp(q), S ** math.exp(-q)
def quant(D, p): return next((u for u in sorted({a for a, e in D if e}) if km(D, u)[0] < 1 - p - 1e-10), None)
def bc(D, p, lin):
    U = sorted({a for a, e in D if e}); g = 1 - p; ok = []
    for i, u in enumerate(U):
        S, V, _ = km(D, u)
        if V and 0 < S < 1:
            z = (S - g) / (S * V ** .5) if lin else (math.log(-math.log(S)) - math.log(-math.log(g))) * abs(math.log(S)) / V ** .5
            if abs(z) <= Z: ok.append(i)
    return (U[ok[0]], U[ok[-1] + 1] if ok[-1] + 1 < len(U) else None) if ok else None
def lr(A, B):
    O = E = V = U = W = 0.; N = A + B
    for u in sorted({a for a, e in N if e}):
        n = sum(a >= u for a, _ in N); m = sum(a >= u for a, _ in A); d = sum(a == u and e for a, e in N); o = sum(a == u and e for a, e in A); O += o; E += d * m / n
        if n > 1: v = d * m / n * (1 - m / n) * (n - d) / (n - 1); V += v; U += n * (o - d * m / n); W += n * n * v
    return O, E, V, U, W
def life(D, w):
    last = max(a for a, _ in D); k = max(1, math.ceil(last / w - 1e-9)); out = []; S = 1.; n = len(D)
    for i in range(k):
        inn = [(a, e) for a, e in D if min(k - 1, math.floor(a / w + 1e-9)) == i]; d = sum(e for _, e in inn); c = sum(not e and a < last - 1e-9 for a, e in inn); f = sum(not e and a >= last - 1e-9 for a, e in inn); m = n - c / 2; q = d / m if m > 0 else 0; S *= 1 - q
        out.append((i * w, min((i + 1) * w, last), n, c, m, d, q, S)); n -= d + c + f
    return out
def judge(name, go, G, nm, ev, unit, w=None, H=None):
    "G: one or two lists of (time, event); nm: long and short names"
    A = sum(G, []); two = len(G) == 2; Un = ' ' + unit if unit else ''; e = []; long_, short = nm; no = 'not yet re-arrested' if unit else 'with no event yet'; T_ = sorted({a for a, q in A if q}); mx = max(a for a, _ in A)
    r = run(go + [P(1), SK(1), SK(4), K(4), P(2), SK(4), SK(5), K(4)] + ([P(3), K(8), K(8), K(4)] if two else []) + [P(4), F(None if w is None else w), K(4), P(8)], H=H)
    if r.err or r.left: return C.ok(name, False, (r.err, r.left, r.msgs))
    # the Kaplan-Meier page at the event time nearest the middle
    t = min(T_, key=lambda u: (abs(u - mx / 2), u)) if T_ else 0; pg = [txt(r, i) for i in pages(r) if any(x.startswith('Kaplan-Meier: ') for x in txt(r, i))]
    for T, lin in ((pg[0], 0), (pg[1], 1)):
        say = []
        for D, n1, n2 in zip(G, long_, short):
            S, V, h = km(D, t); q = ci(S, V, lin); m = sum(a >= t for a, _ in D)
            if t > max(a for a, _ in D) + 1e-7: want = '%s: past its last follow-up (%s)' % (n1, ts(max(a for a, _ in D)))
            else: want = '%s: S = %s%s, n = %d' % (n1, fx(S, 4), ', CI undefined' if q is None else ', CI %s to %s' % (fx(q[0], 3), fx(q[1], 3)) if q[1] > q[0] else '', m); say.append('%s%%%s' % (fx(100 * S, 0 if two else 1), ' (%s)' % n2 if two else ''))
            if want not in T: e.append((want, T))
        if 'S is the proportion %s: %s.' % (no, ', '.join(say)) not in T: e.append(('sentence', say, T))
    T = page(r, 'H(t) = sum of d/n (Nelson-Aalen)')
    for D, n1 in zip(G, long_):
        if t <= max(a for a, _ in D): h = km(D, t)[2]; w_ = '%s: H = %s, exp(-H) = %s, n = %d' % (n1, fx(h, 4).replace('\u2212', '-'), fx(math.exp(-h), 4), sum(a >= t for a, _ in D)); (w_ in T) or e.append((w_, T))
    # quantiles: median log-log, 10% log-log, 10% linear
    pg = [txt(r, i) for i in pages(r) if any('and the red line at S' in x for x in txt(r, i))]
    for T, (p, lin) in zip(pg, ((.5, 1), (.1, 1), (.1, 0))):
        for D, n1 in zip(G + [A] if two else G, long_ + ['all'] if two else long_):
            q = quant(D, p); b = bc(D, p, lin); want = '%s: %s%s' % (n1, 'n.r.' if q is None else ts(q) + Un, ';  no CI (too few events)' if b is None else ';  95%% CI %s to %s' % (ts(b[0]), 'n.r.' if b[1] is None else ts(b[1])))
            if want not in T: e.append(('quantile %s' % p, want, T))
    if two:
        O, E_, V, U, W = lr(*G); d = sum(q for _, q in A); T = ' | '.join(page(r, 'Log-rank: ')).replace('\u2212', '-'); O2, E2 = d - O, d - E_
        if V > 0:
            c = (O - E_) ** 2 / V; g = U * U / W; w_ = ['= ' + fx(c, 2), 'df = 1, ' + pv(P2(c)), 'Gehan-Breslow (Wilcoxon): χ² = %s, %s' % (fx(g, 2), pv(P2(g))), 'V = ' + fx(V, 2)]; x = (O - E_) / V; w_.append('= %s, CI %s to %s' % tuple(fx(math.exp(x + k * Z / V ** .5), 3) for k in (0, -1, 1)))
            if O and O2 and E_ and E2: h = O / E_ / (O2 / E2); s = Z * (1 / E_ + 1 / E2) ** .5; w_ += ['= %s, CI %s to %s' % tuple(fx(h * math.exp(k * s), 3) for k in (0, -1, 1)), "hazard = %s%% of" % fx(100 * h, 0)]
            w_.append('evidence that the two curves differ' if P2(c) < .05 else 'no convincing evidence')
            e += [('test', x, T) for x in w_ if x not in T]
            if abs(r.G['SV_CHI'] - c) > 1e-7 * max(1, c) or abs(r.G['SV_P'] - P2(c)) > 1e-8: e.append(('Home', r.G['SV_CHI'], c))
        elif 'V = 0: no test possible' not in T: e.append(('no test', T))
    # the life table
    D = G[0]; T = page(r, 'Life table: '); W_ = w if w else r.G['SVLW']; tb = life(D, W_)[:12]
    for a, b, n, c, m, d, q, S in tb:
        row = [str(n), str(c), ts(m), str(d), fx(q, 4), fx(S, 4)]; i = [j for j in range(len(T)) if T[j:j + 6] == row]
        if not i: e.append(('life table', a, b, row, T))
    w_ = 'By %s, %s%s%% %s%s (%s).' % (ts(tb[-1][1]) + Un, 'about ' if any(z[3] for z in tb) and tb[-1][7] < 1 else '', fx(100 * (1 - tb[-1][7]), 1), 'were ' if unit else '', ev, long_[0])
    if w_ not in T: e.append((w_, T))
    return C.ok(name, not e, e[:2])
# Rossi: the repository's file, two of its groupings
R = [(int(q['week']), int(q['arrest']), int(q['fin']), int(q['age']), int(q['prio'])) for q in csv.DictReader(open(REPO + 'data-loader/examples/rossi.csv'))]; sp = lambda f: [[x[:2] for x in R if f(x)], [x[:2] for x in R if not f(x)]]
judge('Rossi: aid and no aid', [], sp(lambda x: x[2]), (['aid', 'no aid'], ['aid', 'no aid']), 're-arrested', 'weeks')
judge('Rossi: prior convictions, width 13', [P(5), P(3), K(1)], sp(lambda x: x[4] <= 2), (['0-2 priors', '3+ priors'], ['0-2', '3+']), 're-arrested', 'weeks', 13)
judge('Rossi: age, width 52', [P(5), P(4), K(1)], sp(lambda x: x[3] < 23), (['under 23', '23 and over'], ['< 23', '≥ 23']), 're-arrested', 'weeks', 52)
judge('Rossi: all, width 0.52', [P(5), P(2), K(1)], [[x[:2] for x in R]], (['all'], ['all']), 're-arrested', 'weeks', .52)
r = run([P(8)]); C.ok('Home gets the summary', r.ret == 'SurvLab: Rossi, aid vs no aid, log-rank χ²(1) = 3.84, p = 0.0501, HR = 0.69', r.ret)
# your own data
MY = [P(6), K(1)]
def own(name, G, w=None): D = [(a, e, i + 1) for i, g in enumerate(G) for a, e in g]; rng.shuffle(D); H = {'C1': [x[0] for x in D], 'C2': [x[1] for x in D]}; H.update({'C3': [x[2] for x in D]} if len(G) == 2 else {}); return judge(name, MY, G, ((['group 1', 'group 2'], ['grp 1', 'grp 2']) if len(G) == 2 else (['all'], ['all'])), 'had the event', '', w, H=H)
def some(n, f, p): return [(f(), int(rng.random() < p)) for _ in range(n)]
for i, (n, m, f, p, two) in enumerate(((12, 9, lambda: rng.randint(1, 30), .7, 1), (40, 40, lambda: rng.randint(1, 100), .5, 1), (60, 0, lambda: round(rng.uniform(0, 5), 1), .6, 0), (30, 25, lambda: rng.randint(1, 40) / 1000, .8, 1), (100, 100, lambda: rng.randint(1, 999999), .7, 1), (250, 250, lambda: rng.randint(1, 60), .4, 1), (25, 25, lambda: rng.randint(0, 3), .9, 1), (2, 2, lambda: rng.randint(1, 9), 1, 1), (2, 0, lambda: rng.randint(1, 9), 1, 0), (80, 20, lambda: round(rng.expovariate(.1), 2), .5, 1))):
    own('own data %d: %d and %d rows' % (i + 1, n, m), [some(n, f, p)] + ([some(m, f, p)] if two else []))
own('everyone has the event', [[(t, 1) for t in range(1, 11)], [(t, 1) for t in range(3, 13)]]); own('group 1 has no event', [[(t, 0) for t in range(1, 11)], [(t, 1) for t in range(3, 13)]]); own('all events at one time', [[(5, 1)] * 6 + [(9, 0)] * 4, [(5, 1)] * 2 + [(9, 0)] * 8])
own('two far groups', [[(t, 1) for t in range(1, 21)], [(t, 1) for t in range(101, 121)]])
for nme, H in (('nobody has the event', {'C1': list(range(1, 21)), 'C2': [0] * 20, 'C3': [1, 2] * 10}), ('every time is 0', {'C1': [0] * 20, 'C2': [1, 0] * 10, 'C3': [1, 1, 2, 2] * 5})):
    r = run(MY + [P(1), K(8), S(4), K(4), P(2), S(2), K(4), P(3), K(8), K(8), K(4), P(4), F(), S(2), K(4), P(8)], H=H); C.ok(nme + ': every page opens', not r.err and not r.left and (nme[0] == 'e' or has(r, 'no events, so no quantile can be', 'V = 0: no test possible')), (r.err, r.left, r.msgs))
# what is refused, in words
X = list(range(1, 21)); E = [1, 0] * 10; GR = [1, 2] * 10
for w, H, words in (('nothing in C1', {}, 'C1 holds no data yet'), ('one row', {'C1': [3], 'C2': [1]}, 'at least 2 rows'), ('C2 shorter', {'C1': X, 'C2': E[:9]}, 'C2 must hold'), ('C3 shorter', {'C1': X, 'C2': E, 'C3': GR[:5]}, 'Give every row a group'), ('501 rows', {'C1': [1] * 501, 'C2': [1] * 501}, 'At most 500 rows'), ('a time of -1', {'C1': [-1] + X[1:], 'C2': E}, 'between 0 and 999,999'), ('a time of 1,000,000', {'C1': X[1:] + [1e6], 'C2': E}, 'between 0 and 999,999'), ('an event of 2', {'C1': X, 'C2': E[:19] + [2]}, 'use 1 for the event'), ('an event of 0.5', {'C1': X, 'C2': [.5] + E[1:]}, 'use 1 for the event'), ('group 3', {'C1': X, 'C2': E, 'C3': GR[:19] + [3]}, 'code must be 1 or 2')):
    r = run([P(6), P(8)], H=H); C.ok('%s: refused in words, Rossi stays' % w, not r.err and not r.left and len(r.msgs) == 1 and words in r.msgs[0].replace('\n', ' ') and abs(r.G['SV_CHI'] - 3.8376) < 1e-3, (r.err, r.msgs))
r = run([P(6), K(1), P(3), P(8)], H={'C1': X, 'C2': E, 'C3': [1] * 20}); C.ok('one group code only: said, and no test', not r.err and not r.left and has(r, 'C3 holds one group code only: one group') and 'One group only' in r.msgs[0], (r.err, r.left, r.msgs))
for v in (0, -4, .5, .51, 52.01, 1e6, 1e99):
    r = run([P(4), F(v), P(8)]); C.ok('width %s: refused with both limits' % v, not r.err and not r.left and len(r.msgs) == 1 and 'from 0.52\nto 52 weeks' in r.msgs[0], (r.err, r.left, r.msgs))
r = run([P(4), F([4, 6]), K(4), P(8)]); C.ok('a list is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'], (r.err, r.msgs)); C.ok('the form names the limits', 'From 0.52 to 52 weeks; at most 100 intervals' in str(r.forms), str(r.forms)[:200])
for mx in (.02, .37, 7, 999999, 12345):
    lo = mx / 100; H = {'C1': [mx, mx / 2, mx / 4, mx / 3] * 5, 'C2': E}; r = run(MY + [P(4), F(None), K(4), P(4), F(lo * 1.02 + (1e-6 if mx < 1 else 0)), K(4), P(8)], H=H); C.ok('last time %s: the width offered and one just above a hundredth are both taken' % mx, not r.err and not r.left and not r.msgs and r.G['SVLK'] <= 100, (r.err, r.msgs, r.G['SVLK']))
# keys, taps, views that cannot be shown
r = run([P(2)] + [K(33)] * 5 + [K(4), P(8)]); C.ok('median page: a key without a job works nothing out again', not r.err and not r.left and CT[0] == 1, CT[0])
r = run([P(1), S(4), S(1), S(2), S(3), K(4), P(8)]); C.ok('H(t) view: CI, Band and Zoom each say that they belong to S(t)', has(r, 'The CI belongs to the S(t) view', 'The band belongs to the S(t) view', 'Zoom belongs to the S(t) view') and has(r, 'H(t) adds up the risks so far: 0.11 (aid), 0.16 (no aid).'))
r = run([P(1), S(3), S(2), S(6), S(1), K(8), K(7), TAP(300, 80), TAP(100, 160), TAP(100, 22), K(4), P(8)]); C.ok('Zoom, Band, Pool, keys and taps', not r.err and not r.left and has(r, 'At risk = not yet re-arrested and still followed then', 'zoomed'), (r.err, r.left))
r = run([P(5), P(2), K(1), P(4), F(), K(30), P(3), K(4), P(8)]); C.ok('one group: the test asked from the life table says why, and the life table comes back', not r.err and not r.left and 'One group only' in r.msgs[0] and any('Life table: all' in x for x in txt(r, pages(r)[-1])), (r.err, r.left))
r = run([P(4), F(1), K(12), S(5), S(4), K(8), S(2), K(8), TAP(200, 150), S(4), K(4), S(1), S(1), K(4), P(8)]); C.ok('life table: scroll, tap, plot, its Help key, the groups', not r.err and not r.left and has(r, 'help 5/7', 'Life table vs Kaplan-Meier'), (r.err, r.left))
r = run([P(3), TAP(195, 60), K(8), TAP(100, 60), K(8), TAP(100, 60), TAP(100, 130), K(4), P(8)]); C.ok('test pages: taps say what a bar or line is', not r.err and not r.left and has(r, 'expected if one curve') or has(r, '(observed)'), (r.err, r.left))
for w, ev, n in (('Kaplan-Meier', [P(1), S(6), S(5)], 2), ('Kaplan-Meier menu', [P(1), K(30), P(9)], 2), ('median', [P(2), K(30), P(5)], 3), ('test', [P(3), S(5)], 4), ('life table', [P(4), F(), K(30), P(5)], 5)): r = run(ev + [K(4), K(4), P(8)]); C.ok('Help from the %s page opens page %d' % (w, n), not r.err and not r.left and has(r, 'help %d/7' % n), (r.err, r.left))
r = run([P(7)] + [K(1)] * 7 + [P(8)]); C.ok('help: seven pages, the version, the sources', not r.err and not r.left and has(r, 'help 7/7', 'SurvLab beta ver08', 'S(t): the proportion still without the event at time t.', 'J Am Stat Assoc 53 (1958)'), (r.err, r.left)); C.ok('the opening page says what to do first', has(r, 'What fraction of participants have gone this long without', 'Press any key or tap the screen for the menu.'))
print('Round 127: the small faults of the Virtual Calculator check')
w = 0; q = []
for go in ([P(5), P(1), K(1)], [P(5), P(2), K(1)]):
    r = run(go + [P(4), F(), S(2), K(8), K(4), P(8)], tmax=120)
    for i in pages(r):
        V = r.screens[i][1]; T = [z for z in V if z[0] == 'T' and z[1].startswith('q = P(event')]
        if T: w += 1; top = min(min(z[2], z[4]) for z in V if z[0] == 'R' and max(z[2], z[4]) == 171 and min(z[2], z[4]) > 100); q += [] if top >= T[-1][3] + 11 else [(top, T[-1][3])]
C.ok('the bars of the life table leave the line above them free (%d pictures)' % w, w > 0 and not q, (w, q[:2], r.err, r.left))
a, b = (run([P(2)] + k + [TAP(150, 60), K(4), P(8)]) for k in ([], [S(4)])); C.ok('median page, a tap on the plot: the bars are named only when there are bars', has(a, 'Red dots: S = 0.50.', 'no CI') and not has(a, 'Bars: each group') and has(b, "Red dots: S = 0.90. Bars: each group's 95% CI"), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
