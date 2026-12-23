"""test_Keno.py: beta ver01 (from git) beside beta ver02, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver03.)"""
from kit_games import *
import kit_games, random
from fractions import Fraction as Fr
def run(f, ev, **k): return kit_games.run(f, ev, quiet=('keManyRun',), **k)
NEW = ROOT + 'extras/games/Keno_beta_ver05.txt'; OLD = old('extras/games/Keno_beta_ver01.txt')
p0 = fresh(NEW); p0.ns['f_KEINIT'](); PAY = p0.G['KEPAYS']
pr = lambda k, c: Fr(math.comb(k, c) * math.comb(80 - k, 20 - c), math.comb(80, 20)) if c <= k else Fr(0)
def netdist(k, g):
    d = {0: 1.0}
    for _ in range(g):
        e = {}
        for v, q in d.items():
            for c in range(k + 1): w = v + PAY[k - 1][c] - 1; e[w] = e.get(w, 0) + q * float(pr(k, c))
        d = e
    return d
rows = []
for k in (1, 2, 8, 9, 10):
    d = netdist(k, 10); s = 0
    for v in sorted(d):
        s += d[v]
        if s >= .5: break
    rows.append((k, v, sum(q for w, q in d.items() if w < v)))
print('exact, 10 games: ' + '; '.join('%d spots: median %d, worse than it %.3f of the players' % r for r in rows))
def many(path, k, *form, seed=1):
    p = fresh(path, seed); p.ns['f_KEINIT'](); p.busy = 1; p.G['KEK'] = k; p.G['KEMP'], p.G['KEMG'] = form; p.ns['f_KEMANYRUN'](); p.ns['f_KEMANYDRAW'](); p.snap('x'); return shown(p), sorted(p.G['KEMD'])
for sd in range(1, 30):   # a run whose median is the worst net, as the exact median is
    (a, n), (b, m) = many(OLD, 2, 100, 10, seed=sd), many(NEW, 2, 100, 10, seed=sd); med = (m[49] + m[50]) / 2
    if med == -10: break
T.ok('2 spots, 10 games: the median is %g and %d of 100 did worse' % (med, sum(x < med for x in m)), [t for t in a if 'Median' in t], [t for t in b if 'Median' in t], m == n and "middle of the players' nets" in str(b))
# how often the interval holds the expected net
def cover(k, reps=1500):
    r = random.Random(k); cs = [PAY[k - 1][c] - 1 for c in range(k + 1)]; q = [float(pr(k, c)) for c in range(k + 1)]; mu = 50 * sum(a * b for a, b in zip(cs, q)); h = 0
    for _ in range(reps):
        z = r.choices(cs, q, k=5000); x = [sum(z[i:i + 50]) for i in range(0, 5000, 50)]; av = sum(x) / 100; sd = math.sqrt(sum((t - av) ** 2 for t in x) / 99); h += abs(av - mu) <= 1.959964 * sd / 10
    return h / reps
cv = {k: cover(k) for k in (2, 5, 8, 10)}
for sd in range(1, 40):
    a, _ = many(OLD, 8, 100, 50, seed=sd); b, _ = many(NEW, 8, 100, 50, seed=sd)
    if 'misses' in str(a): break
f = lambda t: [z for z in t if 'CI' in z]
T.ok('the interval holds the expected net, 1,500 runs of 100 players of 50 games: ' + ', '.join('%d spots %.0f%%' % (k, 100 * v) for k, v in cv.items()), f(a), f(b), cv[5] < .92 and cv[8] < .7 and 'rough 95% CI' in str(b) and 'misses it: few big prizes.' in str(b))
def broke(path):
    p = fresh(path); p.ns['f_KEINIT'](); p.ns['f_KEQUICK'](); p.G['KECHIPS'] = 0; p.ns['f_KEDRAW'](); return p.G['KENOTE']
T.ok('Draw with 0 chips', broke(OLD), broke(NEW), 'Start a new game' in broke(NEW))
def short(path):
    p = fresh(path); p.ns['f_KEINIT'](); p.ns['f_KEQUICK'](); p.G['KECHIPS'] = 5; p.G['KEBET'] = 10; p.ns['f_KEDRAW'](); return p.G['KENOTE']
T.ok('  Draw with 5 chips and a bet of 10', short(OLD), short(NEW), short(OLD) == short(NEW))
def one(path, k):
    ev = [K(30)] + [TAP(20 + 30 * i, 40) for i in range(k)] + [S(6), P(2), K(4), S(4), K(4), S(5), K(4), K(4)]; p = run(path, ev); return [t for i in frames(p) for t in shown(p, i) if re.search(r'\d+ spots?\b', t)]
a, b = one(OLD, 1), one(NEW, 1)
T.ok('one spot: the pay table, the catches and many players', a, b, len(b) >= 3 and not re.search(r'\b1 spots', ' '.join(b)))
T.ok('  two spots', one(OLD, 2), one(NEW, 2), one(OLD, 2) == one(NEW, 2))
def adds(path):
    p = run(path, [K(30), S(6), P(2), K(4), K(4)]); r = []
    for t in visible(p.screens[3][1]):
        if t[1].endswith('Adds'): r.append(('Adds ends at x =', round(t[2] + tw(t[1], 1))))
        if re.fullmatch(r'0\.\d{4}', t[1]): r.append(round(t[2] + tw(t[1], 1)))
    return r
a, b = adds(OLD), adds(NEW)
T.ok('the pay table: where Adds and its numbers end', a, b, abs(b[0][1] - 300) <= 2 and all(abs(x - 300) <= 2 for x in b[1:]))
T.end()
