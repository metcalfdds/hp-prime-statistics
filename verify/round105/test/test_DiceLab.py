"""test_DiceLab.py: beta ver03 (from git) beside beta ver04, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver05.)"""
from kit_games import *
from collections import Counter
import kit_games
def run(f, ev, **k): return kit_games.run(f, ev, quiet=('dzManyRun',), **k)
NEW = ROOT + 'programs/DiceLab_beta_ver07.txt'; OLD = old('programs/DiceLab_beta_ver03.txt')
def parts(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, mx), -1, -1):
        if a * k < n: break
        for r in parts(n - a, k - 1, a): yield (a,) + r
def ways(c, n):
    m = math.factorial(6)
    for v in Counter(c).values(): m //= math.factorial(v)
    w = math.factorial(n)
    for a in c: w //= math.factorial(a)
    return m * w
def winback(n, q):   # points that n rolls win back with the best call, over every outcome
    s = 0
    for c in parts(n, 6, n):
        s += ways(c, n) * max(6.0 ** -n, sum((1 / q) ** a * ((1 - 1 / q) / 5) ** (n - a) for a in c) / 6) / 2
    return 100 * s - 50
def accused(n, al):
    q5 = lambda x: math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2) * (1 + x / 3)
    return sum(ways(c, n) for c in parts(n, 6, n) if q5(sum((a - n / 6) ** 2 for a in c) * 6 / n) < al) / 6 ** n
def page(path, k):
    p = run(path, [K(30), S(5)] + [K(30)] * (k - 1) + [K(4), K(4)]); return shown(p, k + 1)
w = winback(30, 4); a, b = page(OLD, 1), page(NEW, 1)
T.ok('help 1/6: 30 rolls of a die loaded 1 time in 4 win back %.2f points at best and cost 3 (exact; 10 rolls cost 1 point since beta ver06)' % w, [t for t in a if 'enough' in t], [t for t in b if '30 rolls' in t or 'average' in t], 7.5 < w < 8.5 and any('rolls cost 3 points and win back about 8' in t for t in b))
a, b = page(OLD, 3), page(NEW, 3)
T.ok('help 3/6', [t for t in a if 'lower' in t], [t for t in b if 'lower' in t], any('lower the misses; the rule sets the false accusations' in t for t in b))
r = {n: accused(n, .05) for n in (6, 7, 12, 20, 30, 60)}
ev = [K(30), S(6), P(4), K(4), K(4)]; a, b = run(OLD, ev, seed=3), run(NEW, ev, seed=3)
T.ok('Many: fair dice accused at alpha 0.05, exact: ' + ', '.join('n = %d %.1f%%' % (n, 100 * v) for n, v in r.items()), has(a, 'fair dice are', 3), has(b, 'fair dice are', 3), abs(r[20] - .05) < .005 and 'With 20 rolls or more' in has(b, 'fair dice are', 3)[0])
T.ok('help 4/6', page(OLD, 4)[5], page(NEW, 4)[5], 'With 20 rolls or more' in page(NEW, 4)[5])
# the seed: Again, and the student's own dice after the page of many dice
sd = [K(30), S(6), P(5), P(2), F(42)]
def many(path):
    p = run(path, sd + [S(6), P(4), S(1), S(1), K(4), K(4)]); return [[t for t in shown(p, i) if t.startswith(('Fair dice', 'Loaded dice caught'))] for i in frames(p) if has(p, 'Fair dice accused', i)]
a, b = many(OLD), many(NEW)
T.ok('seed 42: Many, Again, Again', a, b, len({str(z) for z in b}) == 3)
def dice(path, ev):
    p = run(path, sd + ev + [K(4)]); return p.G['DZC']
A = dice(OLD, [S(2), S(2)]), dice(OLD, [S(2), S(6), P(4), K(4), S(2)]); C = dice(NEW, [S(2), S(2)]), dice(NEW, [S(2), S(6), P(4), S(1), K(4), S(2)])
T.ok('seed 42: the counts of 20 rolls, without and with the page of many dice after the first 10', A, C, A[0] != A[1] and C[0] == C[1])
def cases(path, rolls):
    out = []; p = fresh(path); p.ns['f_DZINIT'](); p.G['DZSEED'] = 42; p.ns['f_DZGAME']()
    for r_ in rolls:
        p.ns['f_DZROLLN'](r_); out.append((p.G['DZLD'], p.G['DZFACE'])); p.ns['f_DZCALL'](1); p.ns['f_DZNEW']()
    return out
A, C = [[cases(f, r_) for r_ in ([10] * 6, [1, 30, 100, 7, 10, 2])] for f in (OLD, NEW)]
T.ok('seed 42: (loaded, face) of six cases for two students who roll differently', A, C, C[0] == C[1])
p = fresh(NEW); p.ns['f_DZINIT'](); p.G['DZSEED'] = 42; p.ns['f_DZGAME'](); L = Counter(); FC = Counter()
for _ in range(6000): L[p.G['DZLD']] += 1; FC[p.G['DZFACE']] += 1; p.ns['f_DZNEW']()
T.ok('  6,000 seeded cases: loaded about half, the faces alike', '', '%.3f; %s' % (L[1] / 6000, sorted(FC.values())), abs(L[1] / 6000 - .5) < .025 and min(FC.values()) > 880)
# the wrong call, and a typed alpha
def wrong(path):
    p = fresh(path); p.ns['f_DZINIT'](); p.G['DZLD'] = 1; p.ns['f_DZROLLN'](10); p.ns['f_DZCALL'](1); p.ns['f_DZDRAW'](); p.snap('x'); return has(p, 'You said'), p.G['DZPTS']
a, b = wrong(OLD), wrong(NEW)
T.ok('a miss after 10 rolls, and the points', a, b, 'less 1 for rolls' in b[0][0] and a[1] == -60 and b[1] == -51)
al = [K(30), S(6), P(4), S(2), F(30, 0.0125, 20), K(4), K(4)]
a, b = run(OLD, al), run(NEW, al); i = frames(b)[3]
T.ok('alpha typed as 0.0125', shown(a, i)[0], shown(b, i)[0], '0.0125' in shown(b, i)[0])
T.ok('  alpha 0.05 still shows 3 decimals', '', shown(run(NEW, ev), 3)[0], shown(run(NEW, ev), 3)[0].endswith('0.050'))
T.end()
