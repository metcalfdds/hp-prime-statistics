"""test_CorrLab.py -- the four-point standard (verify/standard/README.md) for CorrLab. References: every r and every line of best fit with NumPy from the points in the lists; Fisher's limits with math.atanh; the words from the r."""
import numpy as np
from kit_number import *
L = Lab('programs/CorrLab_beta_ver08.txt', 'CORRLAB'); D = S; E_ = K(4); DR = {}
for k in ('gqDraw', 'gqManyDraw', 'gqManyRun', 'gqNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
SET = lambda i=2, n=30, s=0: [D(6), P(4), P(i), F(n, s)]
W8 = [K(33)] * 12
arr = lambda r, *k: [np.array([float(v) for v in r.G[x]]) for x in k]
cor = lambda x, y: float(np.corrcoef(x, y)[0, 1])
def pg(r, w): return next(([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
def keys(g): "from a guess of 0 to g hundredths"; s = 8 if g > 0 else 7; t = 50 if g > 0 else 45; return [K(s)] * (abs(g) // 5) + [K(t)] * (abs(g) % 5)
def words(h):
    a = abs(h)
    if a < 20: return 'The points follow hardly any line.'
    return ('Uphill, ' if h > 0 else 'Downhill, ') + ('but only a weak trend.' if a < 40 else 'loosely along a line.' if a < 70 else 'fairly close to a line.' if a < 90 else 'very close to a line.')
def way(g, h, up):
    if abs(h) < 10 or up: return ''
    if g == 0: return '  You guessed no direction.'
    if g * h < 0: return '  You guessed uphill.' if g > 0 else '  You guessed downhill.'
    return '  You had the direction right.' if abs(g - h) >= 50 else ''
print('1. A plot and its answer')
def answer(name, i, n, s, g):
    r = run(SET(i, n, s) + keys(g) + [D(1)]); q = []
    if bad(r): return C.ok(name, False, bad(r))
    x, y = arr(r, 'GQPX', 'GQPY'); c = cor(x, y); h = int(r.G['GQRH']); T = [mi(t) for t in last(r)]; p = max(0, 100 - 2 * abs(g - h)); b = np.polyfit(x, y, 1)
    if len(x) != n or abs(h - 100 * c) > .5 + 1e-7: q.append(('r', c, h))
    if abs(b[0] - float(r.G['GQB1'])) + abs(b[1] - float(r.G['GQB0'])) > 1e-8: q.append('line')
    if i == 1 and h < 0: q.append('downhill')
    for w in ("The plot's r = " + fx(h / 100, 2), 'Points: %d of 100' % p, 'Your guess was exactly right.' if g == h else 'Your guess missed by %s.' % fx(abs(g - h) / 100, 2), words(h) + way(g, h, i == 1), 'The line of best fit is magenta.  r squared = %s:' % fx(h * h / 1e4, 2), 'it accounts for %s%% of the spread in y (in squares: Help).' % fx(h * h / 100, 0), 'After 1 plot: %d points, and an average miss of %s.' % (p, fx(abs(g - h) / 100, 2))):
        if w not in T: q.append(w)
    v = [float(z) for z in r.G['CR_VALS']]
    if any(abs(a - b) > 1e-9 for a, b in zip(v, (1, p, abs(g - h) / 100, abs(g - h) <= 5, abs(g - h) <= 10))): q.append(v)
    return C.ok('%s: r = %s, guess %s' % (name, fx(h / 100, 2), fx(g / 100, 2)), not q, (q, T) if q else '')
for s, g, n in ((1, 0, 30), (2, 60, 30), (3, -60, 30), (4, 33, 10), (5, -7, 100), (6, 100, 30), (7, -100, 30), (8, 12, 57), (9, 95, 10), (10, -95, 10), (11, 0, 100), (12, 41, 30)): answer('from \u22121 to 1, seed %d, %d points' % (s, n), 2, n, s, g)
for s, g in ((1, 0), (2, 50), (3, 100), (4, 4), (5, 88)): answer('uphill only, seed %d' % s, 1, 30, s, g)
L.fresh(init='gqInit'); q = []
for h in range(-100, 101):
    if mi(L.f('gqWords', h)) != words(h): q.append(h)
    for g in (-100, -50, -1, 0, 1, 50, 100):
        L.p.G.update(GQRH=h, GQGS=g, GQLO=-100)
        if L.f('gqWay') != way(g, h, False): q.append((h, g))
C.ok('the words for every r from \u22121 to 1, and for a guess on either side', not q, q)
def fixed(x, y): L.fresh(init='gqInit'); L.p.G.update(GQSX=list(x), GQSY=list(y)); L.f('gqCorr'); return float(L.p.G['GQCR'])
C.ok('r = 1, \u22121, and 0 for a U; help 3', (fixed([1, 2, 3, 4], [2, 4, 6, 8]), fixed([1, 2, 3], [3, 2, 1]), fixed(range(-3, 4), [i * i for i in range(-3, 4)])) == (1, -1, 0)); C.ok('all points at one height: r is 0, and nothing stops', fixed([1, 2, 3], [5, 5, 5]) == 0 == fixed([5, 5, 5], [1, 2, 3]))
random.seed(3); q = []
for _ in range(60):
    n = random.choice((5, 10, 30, 100)); x = [random.gauss(0, 1) for _ in range(n)]; y = [random.random() * a + random.gauss(0, 1) for a in x]
    if abs(fixed(x, y) - cor(x, y)) > 1e-9: q.append(n)
C.ok('r of 60 random plots against NumPy', not q, q)
L.fresh(seed=4, init='gqInit'); v = []
for _ in range(400): L.f('gqSample', .6, 30); v += list(zip(map(float, L.p.G['GQSX']), map(float, L.p.G['GQSY'])))
x, y = np.array(v).T; C.ok('12,000 points drawn at 0.60: means near 0, spreads near 1, r near 0.60', abs(x.mean()) < .03 and abs(y.mean()) < .03 and abs(x.std() - 1) < .03 and abs(y.std() - 1) < .03 and abs(cor(x, y) - .6) < .02, (x.mean(), y.std(), cor(x, y)))
print('2. The slider and the record')
for lo, i in ((0, 1), (-100, 2)):
    q = []
    for g in (lo, lo + 25, 0, 50, 100):
        X = 152 + 1.5 * g if lo == 0 else 227 + .75 * g; r = run(SET(i, 30, 3) + [TAP(round(X), 90)])
        if bad(r) or abs(int(r.G['GQGS']) - g) > 1: q.append((g, r.G['GQGS'], bad(r)))
    C.ok('a tap on the slider sets the guess, from %s to 1' % ('0' if lo == 0 else '\u22121'), not q, q)
r = run(SET(1, 30, 3) + [K(7), K(45)]); C.ok('uphill only: the guess stops at 0', r.G['GQGS'] == 0); r = run(keys(100) + [K(8), K(50)]); C.ok('and at 1', r.G['GQGS'] == 100)
r = run([TAP(145, 90)]); C.ok('a tap left of the slider gives its end', r.G['GQGS'] == -100)
r = run(SET(2, 30, 5) + [D(1), D(1)] + keys(40) + [D(1), D(1)] + keys(-20) + [D(1), D(3), K(1)]); T = pg(r, 'your record'); v = [float(x) for x in r.G['CR_VALS']]
C.ok('the record of 3 plots', not bad(r) and 'Plots guessed: 3' in T and '%d, %s a plot' % (v[1], fx(v[1] / 3, 1)) in T and fx(v[2] / 3, 2) in T and '%d of 3 (%s%%)' % (v[3], fx(100 * v[3] / 3, 1)) in T and '%d of 3 (%s%%)' % (v[4], fx(100 * v[4] / 3, 1)) in T, (T, v))
r = run([D(3)]); C.ok('Record before the first plot: a sentence', 'No plot has been guessed yet' in r.msgs[0] and not r.err)
print('3. The seed')
def plot(ev, s=5): r = run(SET(2, 30, s) + ev); return None if bad(r) else [round(float(z), 9) for z in r.G['GQPX']]
a = plot([D(1), D(1)]); C.ok('the second plot of seed 5 is the same with and without a look at Many', a is not None and plot([D(4)] + W8 + [E_, D(1), D(1)]) == a); C.ok('and with Again on Many', plot([D(4)] + W8 + [D(1)] + W8 + [E_, D(1), D(1)]) == a)
C.ok('Next in the menu gives that plot too', plot([D(6), P(1)]) == a); C.ok('the plots of one seed differ, and those of two seeds', plot([]) != a and plot([], 6) != plot([]))
x = run(SET(2, 30, 5) + [D(4)] + W8); y = run(SET(2, 30, 5) + [D(4)] + W8 + [D(1)] + W8); C.ok('Again with a seed draws new plots', float(x.G['GQKS']) != float(y.G['GQKS']) and y.G['GQKD'] == 100)
r = run(SET(2, 30, 5) + SET(2, 30, 0)); C.ok('seed 0 after a seed: another plot', [round(float(z), 9) for z in r.G['GQPX']] not in (a, plot([])))
print('4. Many plots')
q = []
for R, n, k in ((.6, 30, 100), (.6, 10, 40), (0, 5, 60), (-.95, 5, 20), (.95, 100, 60), (-.3, 50, 40), (.6, 60, 100)):
    r = run([D(4)] + W8 + [D(2), F(R, n, k)] + W8); T = pg(r, 'CorrLab: %d plots of %d points each' % (k, n)); z = math.atanh(R); h = 1.95996398454 / (n - 3) ** .5; lo, hi = math.tanh(z - h), math.tanh(z + h); G = r.G
    if bad(r) or not T: q.append((R, n, bad(r))); continue
    for w in ('The r of the plots ran from %s to %s, and averaged %s.' % (fx(float(G['GQKMIN']), 2), fx(float(G['GQKMAX']), 2), fx(float(G['GQKS']) / k, 2)), 'Within 0.10 of %s: %d of %d (%s%%).' % (fx(R, 2), G['GQKW'], k, fx(100 * G['GQKW'] / k, 1)), "Fisher's z: about 95%% should fall from %s to %s." % (fx(lo, 2), fx(hi, 2)), 'Between the magenta lines here: %d of %d (%s%%).' % (G['GQKF'], k, fx(100 * G['GQKF'] / k, 1))):
        if w not in T and w.replace('\u22120.00', '0.00') not in T: q.append((R, n, w, T))
    if sum(map(int, G['GQKH'])) != k: q.append('bars')
C.ok("seven settings: the r's, Fisher's limits, both counts and the bars", not q, q)
KEEP = []; f0 = L.p.ns['f_GQCORR']; L.wrap('gqCorr', lambda f: f() if KEEP is None else (f(), KEEP.append((cor(*[np.array([float(v) for v in L.p.G[k]]) for k in ('GQSX', 'GQSY')]), float(L.p.G['GQCR']))))[0])
KEEP.clear(); r = run([D(4)] + W8); v = KEEP[-100:]; w = [a for a, b in v]; C.ok("the 100 plots of the first page: r, the smallest, the largest, the mean and the counts again with NumPy", max(abs(a - b) for a, b in v) < 1e-9 and abs(min(w) - float(r.G['GQKMIN'])) + abs(max(w) - float(r.G['GQKMAX'])) + abs(sum(w) - float(r.G['GQKS'])) < 1e-7 and r.G['GQKW'] == sum(abs(a - .6) <= .1 for a in w) and r.G['GQKF'] == sum(math.tanh(math.atanh(.6) - 1.95996398454 / 27 ** .5) <= a <= math.tanh(math.atanh(.6) + 1.95996398454 / 27 ** .5) for a in w))
for v, w in (((.96, 30, 100), 'from \u22120.95 to 0.95'), ((-1, 30, 100), 'from \u22120.95 to 0.95'), ((.605, 30, 100), 'two decimals'), ((.6, 4, 100), 'from 5 to 100'), ((.6, 101, 20), 'from 5 to 100'), ((.6, 10.5, 100), 'from 5 to 100'), ((.6, 30, 19), 'from 20 to 200'), ((.6, 30, 201), 'from 20 to 200'), ((.6, 30, 1E99), 'from 20 to 200'), ((.6, 100, 61), 'at most 6,000'), ((.6, 31, 200), 'at most 6,000')):
    r = run([D(4)] + W8 + [D(2), F(*v), CANCEL]); C.ok('Many, %s, %s, %s: refused in words, the form comes back, nothing changed' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in mi(r.msgs[0]) and (float(r.G['GQKR']), r.G['GQKN'], r.G['GQKP']) == (.6, 30, 100) and DR['gqManyRun'] == 1, r.msgs or r.err)
r = run([D(4)] + W8 + [D(2), F(.6, 30, 200)] + W8); C.ok('30 points and 200 plots, exactly 6,000: taken', not bad(r) and r.G['GQKD'] == 200)
print('5. The settings, the keys, help and the words')
for v, w in (((9, 0), 'from 10 to 100'), ((101, 0), 'from 10 to 100'), ((30.5, 0), 'from 10 to 100'), ((1E99, 0), 'from 10 to 100'), ((30, -1), 'from 0 to 9,999'), ((30, 10000), 'from 0 to 9,999'), ((30, .5), 'from 0 to 9,999')):
    r = run([D(6), P(4), P(2), F(*v), F(20, 9)]); C.ok('Settings %s, %s: refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and (r.G['GQPN'], r.G['GQSEED']) == (20, 9), r.msgs or r.err)
r = run([D(6), P(4), P(1), F([1, 2], 0)]); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'])
r = run([K(33), K(47), TAP(60, 60)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['gqDraw'] == 1, DR); r = run([D(1), K(8), K(50), TAP(200, 90)]); C.ok('after the answer the guess stays', not bad(r) and r.G['GQGS'] == 0 and DR['gqDraw'] == 2, DR)
r = run([D(2), D(2)]); C.ok('Zoom: half the size and back', not bad(r) and has(r, 'drawn at half the size.', 'back at full size.') and r.G['GQZM'] == 1)
for ev, p in (([], 1), ([D(1)], 2)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/6' % p))
r = run([D(4)] + W8 + [D(5), E_]); C.ok('Help on Many opens at page 4', not bad(r) and has(r, 'help 4/6') and DR['gqManyRun'] == 1)
r = run([D(5), K(8), K(8), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/6', ' '.join(txt(r, i)[0] for i in pages(r))) == list('1234565'))
C.ok('help says what the words, least squares and r squared mean', has(r, 'very close, 0.70 fairly close, 0.40 loose, and 0.20 weak.', '(least squares)', 'measured in squares', 'a miss of 0.50 or more earns 0') and has(run([]), 'Teaching aid only. Not validated for clinical, forensic, or legal use.'))
r = run([D(6), P(7)], end=()); C.ok('Quit gives the words of the end', r.ended and r.ret == 'CorrLab: no plot guessed; see CR_VALS', r.ret)
layout(L); C.end()
