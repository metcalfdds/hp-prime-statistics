"""test_MetaLab.py -- the four-point standard (verify/standard/README.md) for MetaLab. Reference: the inverse-variance and DerSimonian-Laird formulas, Egger's line and the effect sizes, written here apart from the program (compared with R in verify/round115/check.R)."""
from kit_number import *
from kit_dist import *
P = lambda n: ('pick', n); L = Lab('programs/MetaLab_beta_ver07.txt', 'METALAB'); D = S; DR = {}; Z = 1.95996398454005; ENT = K(30)
for k in ('mqDraw', 'mqHlpPg'): L.wrap(k, (lambda k: lambda f, *a: DR.setdefault(k, []).append(a) or f(*a))(k))
def run(ev, end=(K(4),), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
bad = lambda r: (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cl = lambda T: [s.replace('\u2212', '-') for s in T]
def E(x, d): e = math.floor(math.log10(abs(x))); m = round(x / 10 ** e, d); m, e = (m / 10, e + 1) if abs(m) >= 10 else (m, e); return ('%.*fE%d' % (d, m, e))
dec = lambda a: 0 if a >= 99.95 else 1 if a >= 9.995 else 2 if a >= .9995 else 3 if a >= .09995 else 4 if a >= .009995 else 5 if a >= .0009995 else 6
fs = lambda x, d: fx(0 if abs(x) < .5 * 10 ** -d else x, d).replace('\u2212', '-')
num = lambda x: '0' if x == 0 else E(x, 2) if abs(x) >= 1e6 or abs(x) < 1e-6 else fs(x, dec(abs(x)))
st = lambda x: fs(x, 2) if abs(x) < 1e6 else num(x)
pv_ = lambda p: 'p < 0.0001' if p < .0001 else 'p = ' + fs(p, 4)
pct = lambda x: '< 0.1%' if 0 < x < .05 else '> 99.9%' if 99.95 <= x < 100 else fs(x, 1) + '%'
def duo(rt, e, l, h):
    if rt: return num(math.exp(l)) + ' to ' + num(math.exp(h))
    m = max(abs(e), abs(l), abs(h)); return num(l) + ' to ' + num(h) if m >= 1e6 or m < 1e-6 else fs(l, dec(m)) + ' to ' + fs(h, dec(m))
def one(rt, e, l, h): m = max(abs(e), abs(l), abs(h)); return num(math.exp(e)) if rt else num(e) if m >= 1e6 or m < 1e-6 else fs(e, dec(m))
def eff(M, row):
    "effect and variance on the scale of the analysis; None when there is none"
    if M == 6: return row[0], row[1] ** 2
    if M >= 4:
        n, m, s, N, u, t = row
        if M == 5: return m - u, s * s / n + t * t / N
        g = (1 - 3 / (4 * (n + N) - 9)) * (m - u) / (((n - 1) * s * s + (N - 1) * t * t) / (n + N - 2)) ** .5; return g, (n + N) / (n * N) + g * g / (2 * (n + N))
    a, n, c, N = row; b, d = n - a, N - c
    if M <= 2 and ((a == 0 and c == 0) or (b == 0 and d == 0)): return None
    if 0 in (a, b, c, d): a, b, c, d = (x + .5 for x in (a, b, c, d))
    n, N = a + b, c + d
    return (math.log(a / n / (c / N)), 1 / a - 1 / n + 1 / c - 1 / N) if M == 1 else (math.log(a * d / b / c), 1 / a + 1 / b + 1 / c + 1 / d) if M == 2 else (a / n - c / N, a * b / n ** 3 + c * d / N ** 3)
def pool(M, rows, out=()):
    e = [eff(M, r) for r in rows]; u = [x if x and i not in out else None for i, x in enumerate(e)]; V = [x for x in u if x]; k = len(V)
    if k < 2: return dict(e=e, k=k)
    w = [1 / v for _, v in V]; W = math.fsum(w); f = math.fsum(a * y for a, (y, _) in zip(w, V)) / W; Q = math.fsum(a * (y - f) ** 2 for a, (y, _) in zip(w, V)); df = k - 1; t2 = max(0, (Q - df) * W / 2 / math.fsum(w[i] * w[j] for i in range(k) for j in range(i))); w2 = [1 / (v + t2) for _, v in V]; W2 = math.fsum(w2); m = math.fsum(a * y for a, (y, _) in zip(w2, V)) / W2
    d = dict(e=e, k=k, f=f, sf=W ** -.5, m=m, sm=W2 ** -.5, Q=Q, df=df, p=gq(df, Q), i2=max(0, 100 * (Q - df) / Q) if Q > 0 else 0, t2=t2, wf=[100 / x[1] / W if x else None for x in u], wr=[100 / (x[1] + t2) / W2 if x else None for x in u])
    if k >= 3: h = crit(1, .025, k - 2) * (t2 + 1 / W2) ** .5; d['pi'] = (m - h, m + h); d['eg'] = egger([(y, v) for y, v in V])
    return d
def egger(V):
    x = [v ** -.5 for _, v in V]; z = [y * a for (y, _), a in zip(V, x)]; n = len(V); mx, mz = math.fsum(x) / n, math.fsum(z) / n; xx = math.fsum((a - mx) ** 2 for a in x)
    if xx <= 1e-10 * n * mx * mx: return None
    b = math.fsum((a - mx) * (c - mz) for a, c in zip(x, z)) / xx; a0 = mz - b * mx; s2 = math.fsum((c - a0 - b * a) ** 2 for a, c in zip(x, z)) / (n - 2); se = (s2 * (1 / n + mx * mx / xx)) ** .5; t = a0 / se if se else 1e99
    return a0, t, n - 2, 2 * up(1, abs(t), n - 2) if se > 1e-9 * abs(a0) else -1
BCG = list(zip([4, 6, 3, 62, 33, 180, 8, 505, 29, 17, 186, 5, 27], [123, 306, 231, 13598, 5069, 1541, 2545, 88391, 7499, 1716, 50634, 2498, 16913], [11, 29, 11, 248, 47, 372, 10, 499, 45, 65, 141, 3, 29], [139, 303, 220, 12867, 5808, 1451, 629, 88391, 7277, 1665, 27338, 2341, 17854]))
CBT = list(zip([10, 3, 5, 7, 5, 18, 2, 2], [29, 20, 33, 20, 13, 110, 25, 22], [23, 15, 14, 6, 9, 20, 6, 4], [52, 37, 32, 20, 15, 91, 24, 25]))
NM = {1: 'RR', 2: 'OR', 3: 'RD', 4: 'g', 5: 'MD', 6: 'Effect'}
def say(M, e, s, g='group 1'):
    n = '1' if M <= 2 else '0'
    if abs(e) <= Z * s: return 'The 95%% CI holds %s (no effect): the direction is not settled.' % n
    w = (' below ' if e < 0 else ' above ') + n
    if M == 6: return 'The whole 95% CI is' + w + ', the value for no effect.'
    if M >= 4: return ('g (a difference in SDs)' if M == 4 else 'Mean difference') + w + (': smaller' if e < 0 else ': larger') + ' values in group 1.'
    return {1: 'Risk ratio', 2: 'Odds ratio', 3: 'Risk difference'}[M] + w + (': fewer' if e < 0 else ': more') + ' events in %s.' % g
def forest(name, r, M, rows, mod=1, out=(), g='group 1', i=None):
    "the lines of the forest plot, the two pages of the table and the results"
    T = cl(txt(r, i if i is not None else -1)); d = pool(M, rows, out); e = []; t = ' | '.join(T)
    if d['k'] < 2: return C.ok(name, 'so nothing is combined' in t, T[-4:])
    y, s = (d['f'], d['sf']) if mod == 1 else (d['m'], d['sm']); rt = M <= 2; a, b = y - Z * s, y + Z * s; p = 2 * up(4, abs(y / s)); h = '%s (%d): %s = ' % ('Fixed' if mod == 1 else 'Random', d['k'], NM[M])
    if not any(x in T for x in (h + one(rt, y, a, b) + ', 95% CI ' + duo(rt, y, a, b) + ', ' + pv_(p), h + one(rt, y, a, b) + ' (' + duo(rt, y, a, b) + '), ' + pv_(p))): e.append((h, one(rt, y, a, b), duo(rt, y, a, b), pv_(p)))
    if say(M, y, s, g) not in T: e.append(say(M, y, s, g))
    q = 'Q = %s with %d df, %s; I\u00b2 = %s; \u03c4\u00b2 = %s' % (st(d['Q']), d['df'], pv_(d['p']), pct(d['i2']), num(d['t2']))
    if q not in T: e.append(q)
    G = r.G['ML_VALS']; R = [d['k'], M] + [math.exp(x) if rt else x for x in (d['f'], d['f'] - Z * d['sf'], d['f'] + Z * d['sf'], d['m'], d['m'] - Z * d['sm'], d['m'] + Z * d['sm'])] + [d['Q'], d['df'], d['p'], d['i2'], d['t2']]
    if len(G) != 13 or any(abs(u - v) > 1e-7 * max(1e-3, abs(v)) for u, v in zip(G, R)): e.append(('ML_VALS', G, R))
    return C.ok(name, not e, (e, T[-12:]) if e else '')
def table(name, ev, M, rows, mod=1, out=(), H=None, **k):
    n = -(-len(rows) // 12); r = run(ev + [D(5)] + [K(1)] * (n + 1), H=H)
    if bad(r): return C.ok(name, False, bad(r))
    d = pool(M, rows, out); pg = [cl(txt(r, i)) for i in pages(r)]; pg = [x for x in pg if any(s.startswith('Every study: ') or s.startswith('The results: ') for s in x)]; e = []; rt = M <= 2; ALL = [x for p in pg[:-1] for x in p]
    nt = lambda x: '0' if x == 0 else E(x, 2) if abs(x) >= 1e5 or abs(x) < 1e-3 else num(x)
    for i, x in enumerate(d['e']):
        if not x: w = ['none']
        else:
            y, s = x[0], x[1] ** .5; l, h = y - Z * s, y + Z * s; m = max(abs(y), abs(l), abs(h)); w = [nt(math.exp(v)) for v in (y, l, h)] if rt else [nt(v) for v in (y, l, h)] if m >= 1e5 or m < 1e-3 else [fs(v, dec(m)) for v in (y, l, h)]
            q = (d['wf'] if mod == 1 else d['wr'])[i] if d['k'] >= 2 else None; w.append('out' if q is None else pct(q))
        j = next((j for j, s in enumerate(ALL) if s == str(i + 1) and ALL[j + 2:j + 2 + len(w)] == w), None)
        if j is None: e.append((i + 1, w))
    T = pg[-1]
    if d['k'] >= 2:
        for nm, y, s in (('Fixed effect: ', d['f'], d['sf']), ('Random effects: ', d['m'], d['sm'])):
            q = nm + NM[M] + ' = ' + one(rt, y, y - Z * s, y + Z * s) + ' (' + duo(rt, y, y - Z * s, y + Z * s) + ')'
            if q not in T: e.append(q)
            if '    z = %s, %s' % (st(y / s), pv_(2 * up(4, abs(y / s)))) not in T and 'z = %s, %s' % (st(y / s), pv_(2 * up(4, abs(y / s)))) not in [x.strip() for x in T]: e.append(('z', y / s))
        q = '95% prediction interval: ' + ' to '.join(num(math.exp(v) if rt else v) for v in d['pi']) if d['k'] >= 3 else 'The prediction interval needs at least three studies.'
        if q not in T: e.append(q)
    return C.ok(name, not e, (e[:3], ALL[:30], T) if e else '')
def funnel(name, ev, M, rows, out=(), H=None):
    r = run(ev + [D(4), K(1)], H=H)
    if bad(r): return C.ok(name, False, bad(r))
    T = cl(page(r, 'Funnel plot: ')); g = pool(M, rows, out); x = g['eg']; w = []; 
    if x and x[3] >= 0: w.append("Egger's test: intercept = %s, t = %s with %d df, %s" % (num(x[0]), st(x[1]), x[2], pv_(x[3]))); w += (['The test finds the funnel uneven.' if x[3] < .05 else 'The test does not find the funnel uneven.'] if g['k'] >= 10 else ['Fewer than 10 studies: Sterne et al. (2011) advise against the test.'])
    q = [s for s in w if s not in T]; return C.ok(name, not q and w and (g['k'] >= 10 or not any('the funnel uneven' in s for s in T)), (q, T[-6:]))
print('1. The two sets of trials, every measure and model')
for nm, ev, rows, g, m0 in (('BCG', [], BCG, 'group 1 (vaccine)', 1), ('CBT', [D(6), P(2)], CBT, 'group 1 (CBT)', 2)):
    for j in range(3):
        M = (m0 - 1 + j) % 3 + 1
        for mod in (1, 2):
            v = ev + [D(3)] * j + [D(2)] * (mod - 1); r = run(v); C.ok('%s %s: nothing goes wrong' % (nm, NM[M]), not bad(r), bad(r)); forest('%s %s, model %d: every line' % (nm, NM[M], mod), r, M, rows, mod, g=g)
            table('%s %s, model %d: the table' % (nm, NM[M], mod), v, M, rows, mod)
        funnel('%s %s: the funnel' % (nm, NM[M]), ev + [D(3)] * j, M, rows)
r = run([K(12)] * 7 + [D(1)]); forest('BCG without TPT Madras', r, 1, BCG, out=(7,), g='group 1 (vaccine)'); table('BCG without TPT Madras: the table', [K(12)] * 7 + [K(45)], 1, BCG, out=(7,)); r = run([K(12)] * 7 + [K(45), K(50)]); forest('and put back', r, 1, BCG, g='group 1 (vaccine)')
r = run([D(6), P(2)] + [D(1), K(12)] * 5); forest('CBT with 5 dropped: the CI holds 1', r, 2, CBT, out=range(5), g='group 1 (CBT)')
print('2. The student\'s own studies')
R = random.Random(1150); LST = lambda rows: {'D%d' % (i + 1): list(c) for i, c in enumerate(zip(*rows))}
def mk(kind, k):
    if kind == 1: return [(lambda n, N: (R.randint(0, n) if R.random() < .7 else 0, n, R.randint(0, N), N))(R.randint(1, 400), R.randint(1, 400)) for _ in range(k)]
    if kind == 2: return [(R.randint(2, 90), round(R.gauss(50, 9), 1), round(R.uniform(1, 20), 2), R.randint(2, 90), round(R.gauss(47, 9), 1), round(R.uniform(1, 20), 2)) for _ in range(k)]
    return [(round(R.gauss(.3, .5), 3), round(R.uniform(.05, .9), 3)) for _ in range(k)]
SETS = [(kd, mk(kd, k)) for kd in (1, 2, 3) for k in (2, 3, 7, 11, 15)] + [(1, [(0, 10, 0, 100), (1, 20, 3, 22), (5, 50, 9, 48), (0, 30, 5, 31)]), (1, [(3, 9999999, 5, 9999999), (40, 9999999, 2, 9999999), (9999999, 9999999, 9999998, 9999999)]), (3, [(1e8, 1e-9), (-1e8, 1e8), (3, 2)]), (3, [(5, 1), (5, 1), (5, 1)]), (2, [(2, 1e8, 1e-9, 2, -1e8, 1e-9), (2, 1, 1, 2, 1, 1)])]
for n, (kd, rows) in enumerate(SETS):
    for j, M in enumerate({1: (1, 2, 3), 2: (4, 5), 3: (6,)}[kd]):
        ev = [D(6), P(2 + kd)] + [D(3)] * j; r = run(ev, H=LST(rows)); mod = 1 + (n + j) % 2
        if mod == 2: ev += [D(2)]; r = run(ev, H=LST(rows))
        C.ok('own set %d (%d studies), %s: nothing goes wrong' % (n + 1, len(rows), NM[M]), not bad(r), bad(r))
        if n != 19: forest('own set %d, %s, model %d' % (n + 1, NM[M], mod), r, M, rows, mod); table('own set %d, %s: the table' % (n + 1, NM[M]), ev, M, rows, mod, H=LST(rows))
        if n < 16 and pool(M, rows)['k'] >= 3: funnel('own set %d, %s: the funnel' % (n + 1, NM[M]), ev, M, rows, H=LST(rows))
print('3. A line that runs off the plot')
r = run([D(6), P(2)] + [D(1), K(12)] * 5); d = pool(2, CBT, out=range(5)); G = r.G; C.ok('CBT with 5 dropped: the prediction interval 0.011 to 32 is wider than the plot', not bad(r) and d['pi'][0] < G['MQLO'] and d['pi'][1] > G['MQHI'], (d['pi'], G['MQLO'], G['MQHI']))
C.ok('help 6 says what an arrowhead means', has(run([D(6), P(7)] + [K(8)] * 4 + [K(4)]), 'An arrowhead: it runs on, off the plot.', 'fall 95 times in 100 if the model holds'))
print('4. One study')
def onep(name, k, vals, *w, no=()): r = run([D(6), P(6), P(k), F(*vals), K(1)]); T = cl(page(r, 'One study: ')); t = ' | '.join(T); q = [x for x in w if x not in t]; return C.ok(name, not bad(r) and not q and not any(x in t for x in no), (bad(r), q, T[-12:]))
def gp(name, k, vals, n, N, d, *w):
    g = (1 - 3 / (4 * (n + N) - 9)) * d; s = ((n + N) / (n * N) + g * g / (2 * (n + N))) ** .5; u = 1 - up(4, g); q = 'more than 99.9%' if u >= .9995 else 'less than 0.1%' if u < .0005 else fs(100 * u, 1) + '%'
    return onep(name, k, vals, "d = %s; with Hedges' correction, g = %s" % (num(d), num(g)), '95%% CI of g: %s; SE of g: %s' % (duo(0, g, g - Z * s, g + Z * s), num(s)), q + ' of group 2, if both are normal with one SD.', *w)
def two(name, *v): n, m, s, N, u, t = v; sp = (((n - 1) * s * s + (N - 1) * t * t) / (n + N - 2)) ** .5; se = (s * s / n + t * t / N) ** .5; x = m - u; return gp(name, 1, v, n, N, x / sp, 'MD = %s (%s), in the data\'s units' % (one(0, x, x - Z * se, x + Z * se), duo(0, x, x - Z * se, x + Z * se)))
two('ages at arrest', 44, 15.89, 1.45, 31, 16.57, 1.11); two('means 20 and 10, SD 2: more than 99.9%', 20, 20, 2, 20, 10, 2); two('means 10 and 20: less than 0.1%', 20, 10, 2, 20, 20, 2); two('equal means', 5, 3, 1, 5, 3, 1); two('too far apart to draw', 5, 100, 1, 5, 3, 1)
for t, a, b in ((-2.2, 44, 31), (0, 2, 2), (3.5, 9999999, 2)): gp('t = %s, sizes %d and %d' % (t, a, b), 2, (t, a, b), a, b, t * ((a + b) / a / b) ** .5)
for p, a, b in ((.031, 44, 31), (.9, 10, 12), (1e-6, 30, 30)): t = crit(1, p / 2, a + b - 2); gp('p = %s' % p, 3, (p, a, b), a, b, t * ((a + b) / a / b) ** .5, "From t = %s; if group 1's mean is smaller, d is negative." % num(t))
def tab(name, a, n, c, N, *more, no=()):
    w = ['had the event (%s)' % pct(100 * a / n), 'had the event (%s)' % pct(100 * c / N)]
    for M in (1, 2, 3):
        x = eff(M, (a, n, c, N))
        if x: y, s = x[0], x[1] ** .5; w.append('%s = %s (%s)' % (NM[M], one(M < 3, y, y - Z * s, y + Z * s), duo(M < 3, y, y - Z * s, y + Z * s)))
        else: w.append('RR and OR: none')
    return onep(name, 4, (a, n, c, N), *w, *more, no=no)
W5 = 'is not exactly the difference of the two percentages.'
tab('48 of 216 and 66 of 216', 48, 216, 66, 216, no=(W5,)); tab('0 of 10 and 0 of 100: the page says why RD is not 0', 0, 10, 0, 100, W5); tab('all and all', 10, 10, 7, 7, W5); tab('0 of 30 and 5 of 31', 0, 30, 5, 31, W5); tab('3 of 9,999,999 is not 0.0%', 3, 9999999, 9999998, 9999999)
def cor(name, x, n):
    z = math.atanh(x); s = (n - 3) ** -.5; r3 = lambda v: fs(v, 3) if abs(v) < .9995 else fs(v, 6) if abs(v) < .9999995 else ('> ' if v > 0 else '< -') + '0.999999'
    return onep(name, 5, (x, n), 'r = %s, 95%% CI %s to %s' % (r3(x), r3(math.tanh(z - Z * s)), r3(math.tanh(z + Z * s))), 'from n = %s pairs' % '{:,}'.format(n), "Fisher's z = %s, SE = " % num(z), 'r\u00b2 = %s' % r3(x * x))
cor('r = 0.5, n = 50', .5, 50); cor('r = 0', 0, 4); cor('r = 0.9999 does not read 1.000', .9999, 10); cor('r = -0.999999', -.999999, 9999999); cor('r = 0.999999, n = 4', .999999, 4)
def ci(name, rt, e, l, h):
    y, a, b = (math.log(v) for v in (e, l, h)) if rt else (e, l, h); s = (b - a) / 2 / Z; return onep(name, 7 if rt else 6, (e, l, h), 'Estimate = %s (%s)' % (one(rt, y, a, b), duo(rt, y, a, b)), '= %s' % num(s) + (', for the logarithms' if rt else ''), ('z = ln(estimate)/SE = ' if rt else 'z = estimate/SE = ') + '%s, and the two-sided %s' % (st(y / s), pv_(2 * up(4, abs(y / s)))), no=('z = estimate/SE',) if rt else ('ln(estimate)',))
ci('a ratio: z is of the logarithm', 1, .81, .7, .94); ci('a difference', 0, 1.9, -.6, 4.3); ci('a ratio near 1E9', 1, 1e8, 1, 9e8); ci('a CI not centered', 0, 1, .9, 4)
print('5. Unusual entries')
def ref(name, k, bad_, good, word): r = run([D(6), P(6), P(k), F(*bad_), F(*good), K(1)]); x = run([D(6), P(6), P(k), F(*bad_), CANCEL]); C.ok(name + ': refused in words, and the form comes back', not r.err and not r.left and len(r.msgs) == 1 and word in r.msgs[0] and 'nothing was changed' in r.msgs[0] and not x.err and not x.left and len(x.msgs) == 1, (r.err, r.left, r.msgs))
G1 = (44, 15.89, 1.45, 31, 16.57, 1.11)
for nm, i, v, w in (('size 1', 0, 1, 'from 2'), ('size 2.5', 3, 2.5, 'from 2'), ('size 1E99', 0, 1e99, 'from 2'), ('SD 0', 2, 0, 'at least 1E-9'), ('SD -2', 5, -2, 'at least 1E-9'), ('SD 1E-200', 2, 1e-200, 'at least 1E-9'), ('mean 1E9', 1, 1e9, 'one billion')): b = list(G1); b[i] = v; ref(nm, 1, b, G1, w)
ref('t = 1,000,000', 2, (1e6, 5, 5), (2, 5, 5), 'smaller than 1,000,000'); ref('t with size 0', 2, (2, 0, 5), (2, 5, 5), 'from 2'); ref('p = 0', 3, (0, 5, 5), (.1, 5, 5), '1E-99'); ref('p = 1', 3, (1, 5, 5), (.1, 5, 5), 'below 1'); ref('p = -0.1', 3, (-.1, 5, 5), (.1, 5, 5), 'below 1'); ref('p with size 1.5', 3, (.1, 1.5, 5), (.1, 5, 5), 'from 2')
ref('count over its size', 4, (11, 10, 2, 9), (1, 10, 2, 9), "group's size"); ref('count -1', 4, (-1, 10, 2, 9), (1, 10, 2, 9), "group's size"); ref('size 0', 4, (0, 0, 2, 9), (1, 10, 2, 9), "group's size"); ref('r = 1', 5, (1, 9), (.5, 9), '0.999999'); ref('r = -1.2', 5, (-1.2, 9), (.5, 9), '0.999999'); ref('n = 3', 5, (.5, 3), (.5, 9), 'from 4'); ref('CI upside down', 6, (1, 3, 2), (1, 0, 2), 'must be below the estimate'); ref('a ratio of 0', 7, (.5, 0, 2), (.5, .2, 2), 'above 0'); ref('CI at 1E9', 6, (1, 0, 1e9), (1, 0, 2), 'one billion')
for k in range(1, 8): r = run([D(6), P(6), P(k), CANCEL]); C.ok('Cancel on form %d' % k, not bad(r), bad(r))
def lst(name, k, H, word): r = run([D(6), P(k)], H=H); C.ok(name + ' is refused in words', not r.err and not r.left and len(r.msgs) == 1 and word in r.msgs[0] and 'nothing was changed' in r.msgs[0] and r.G['ML_VALS'][0] == 13, (r.err, r.msgs))
lst('no lists', 3, {}, 'D1'); lst('lists of two lengths', 5, {'D1': [1, 2, 3], 'D2': [1, 2]}, 'same number'); lst('one study', 5, {'D1': [1], 'D2': [1]}, 'from 2 to 15'); lst('sixteen studies', 5, {'D1': [1] * 16, 'D2': [1] * 16}, 'from 2 to 15'); lst('an SE of 0', 5, {'D1': [1, 2], 'D2': [1, 0]}, 'Study 2 cannot be used'); lst('an SE of 1E-125', 5, {'D1': [1, 2], 'D2': [1e-125, 1]}, 'at least 1E-9'); lst('an SD of 0', 4, {'D%d' % (i + 1): [5, 5] if i != 2 else [1, 0] for i in range(6)}, 'at least 1E-9'); lst('a count over its size', 3, {'D1': [1, 9], 'D2': [5, 5], 'D3': [1, 1], 'D4': [5, 5]}, 'from 0 up to the size'); lst('a size of 2.5', 3, {'D1': [1, 1], 'D2': [5, 2.5], 'D3': [1, 1], 'D4': [5, 5]}, 'whole number'); lst('text in a list', 5, {'D1': [1, 'a'], 'D2': [1, 1]}, 'not a number')
r = run([D(6), P(2)] + [D(1), K(12)] * 7, tmax=60); C.ok('at least two trials stay in use', not r.err and not r.left and len(r.msgs) >= 1 and all('At least two studies must stay in use' in m for m in r.msgs), r.msgs)
H = {'D1': [0, 0], 'D2': [10, 20], 'D3': [0, 0], 'D4': [10, 20]}; r = run([D(6), P(3), D(4)], H=H); C.ok('no events anywhere: nothing is combined, and the funnel says why', not r.err and not r.left and len(r.msgs) == 1 and 'at least three studies' in r.msgs[0] and 'so nothing is combined' in ' '.join(last(r)), (r.err, r.msgs)); r = run([D(6), P(3), D(5), K(1), K(1)], H=H); C.ok('and the table', not bad(r) and has(r, 'so nothing is combined'), bad(r))
r = run([D(6), P(5), D(3), K(7)], H={'D1': [1, 2], 'D2': [1, 1]}); C.ok('typed effects have one measure, in words', not r.err and len(r.msgs) == 2 and 'no other measure' in r.msgs[0], r.msgs)
print('6. Help, keys and taps')
def hp(name, ev, p, n=0): r = run(ev + [K(4)] * (1 + n)); C.ok(name, not bad(r) and [a[0] for a in DR['mqHlpPg']] == [p], (bad(r), DR.get('mqHlpPg')))
hp('Help from the menu opens at the forest plot', [D(6), P(7)], 2); hp('a tap on RR opens the page on counts', [TAP(100, 185)], 3); hp('a tap on Q opens the page on Q', [TAP(100, 203)], 7); hp('a tap on the last line opens the page on the plot', [TAP(100, 212)], 2); hp('Enter on the funnel opens its page', [D(4), ENT], 8, 1); hp('Enter on the table', [D(5), ENT], 5, 1); hp('Enter on the results', [D(5), K(1), K(1), ENT], 7, 1)
for k, v, p in ((1, G1, 4), (2, (2, 5, 5), 4), (3, (.1, 5, 5), 4), (4, (1, 9, 2, 9), 3), (5, (.5, 9), 12), (6, (1, 0, 2), 12), (7, (1, .5, 2), 12)): hp('Enter on page %d of One study' % k, [D(6), P(6), P(k), F(*v), ENT], p, 1)
r = run([D(4), ENT, K(4), K(1)]); C.ok('after its help the funnel comes back whole', not bad(r) and len([1 for i in pages(r) if any('Funnel plot: ' in t for t in txt(r, i))]) >= 1, bad(r))
r = run([D(6), P(7), K(7)] + [K(8)] * 13); C.ok('thirteen pages, and left goes back', not bad(r) and [a[0] for a in DR['mqHlpPg']] == [2] + list(range(1, 14)), (bad(r), DR['mqHlpPg'])); C.ok('help explains df, SE, Fisher\'s z and the 0.5', has(r, 'degrees of freedom (df)', 'SE, the standard error', "Fisher's z: r on a scale", 'its RD changes a little'))
r = run([K(33), TAP(200, 174), K(33), TAP(200, 10)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and len(DR['mqDraw']) == 1, (bad(r), len(DR['mqDraw']))); r = run([TAP(100, 159), TAP(100, 30)]); C.ok('a tap on Random picks the model, one on a row the study', not bad(r) and len(DR['mqDraw']) == 3 and cl(last(r))[-7 if 0 else 0] != '' and any(t.startswith('Random (13)') for t in last(r)), bad(r))
r = run([D(6), P(8)], end=()); C.ok('Quit ends with the result in words', not bad(r) and r.ret.replace('\u2212', '-') == 'MetaLab: fixed effect, RR 0.650 (0.601 to 0.704), 13 trials; see ML_VALS', r.ret); T = txt(run([]), 0); C.ok('the opening page: the version, the first step and the limit', 'beta ver07' in T and 'Tap a study in the forest plot, and then tap the Drop' in T and 'Teaching aid only. Not validated for clinical, forensic, or legal use.' in T, T)
L.p.withstale = True; r = run([D(6), P(6), P(5), F(.5, 9), K(1), D(2)]); C.ok('keys still down after a form do no harm', not r.err and not r.left, (r.err, r.left)); L.p.withstale = False
layout(L); C.end()
