"""test_Roulette.py: beta ver01 (from git) beside beta ver02, one check for each fault mended in round 105.  (Since round 107 the new file is beta ver03.)"""
from kit_games import *
import kit_games, random
def run(f, ev, **k): return kit_games.run(f, ev, quiet=('rwManyRun',), **k)
NEW = ROOT + 'extras/games/Roulette_beta_ver04.txt'; OLD = old('extras/games/Roulette_beta_ver01.txt')
def ahead(cover, n):
    w = 36 / cover; p = cover / 37; return sum(math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log1p(-p)) for k in range(n + 1) if w * k > n)
A = {(c, n): ahead(c, n) for c in (1, 18) for n in (10, 100, 1000, 10000)}
def many(path, bk, bn, mp, ms, seed=1):
    p = fresh(path, seed); p.ns['f_RWINIT'](); p.busy = 1; p.G['RWBK'] = bk; p.G['RWBN'] = bn; p.G['RWMP'] = mp; p.G['RWMS'] = ms; p.ns['f_RWMANYRUN'](); p.ns['f_RWMANYDRAW'](); p.snap('x'); return p
a, b = many(OLD, 8, 17, 200, 100), many(NEW, 8, 17, 200, 100)
T.ok('probability of ending ahead (exact), one number: %s; red: %s, for 10, 100, 1,000 and 10,000 spins' % tuple(', '.join('%.3f' % A[c, n] for n in (10, 100, 1000, 10000)) for c in (1, 18)), shown(a)[-1], shown(b)[-1], A[1, 100] > A[1, 10] and 'takes longest' in shown(b)[-1])
T.ok('  the numbers of the page are the same', '', [t for t in shown(b) if 'net' in t or 'Ahead' in t], [t for t in shown(a) if 'net' in t or 'Ahead' in t] == [t for t in shown(b) if 'net' in t or 'Ahead' in t])
def ball(path, ev):
    p = run(path, [K(30)] + ev + [K(4)]); s = p.screens[-1][1]; return sum(1 for i in s if i[0] == 'R' and i[3] - i[1] == 6 and i[4] - i[2] == 6), [t[1] for t in visible(s) if t[3] == 102 and t[4] == 3]
ev = [S(4), S(1), S(6)]
T.ok('+100 with no spin played, back at the table: balls drawn, the number in the hub', ball(OLD, ev), ball(NEW, ev), ball(NEW, ev) == (0, []) and ball(OLD, ev)[0] == 1)
T.ok('  after a spin the ball is there', ball(OLD, [S(1)]), ball(NEW, [S(1)]), ball(NEW, [S(1)]) == ball(OLD, [S(1)]) and ball(NEW, [S(1)])[0] == 1)
def cover(mp, ms, c, reps=4000):
    r = random.Random(9); w = 36 / c; e = -ms / 37; h = 0
    for _ in range(reps):
        x = [w * sum(r.random() < c / 37 for _ in range(ms)) - ms for _ in range(mp)]; m = sum(x) / mp; h += abs(m - e) <= 1.959964 * math.sqrt(sum((t - m) ** 2 for t in x) / (mp - 1)) / mp ** .5
    return h / reps
c1, c2 = cover(20, 10, 1, 20000), cover(100, 10, 18, 2000)
h = [shown(run(f, [K(30), S(6), P(7)] + [K(30)] * 4 + [K(4), K(4)]), 7) for f in (OLD, NEW)]
T.ok('how often the interval holds the expected net: 20 players, 10 spins, one number %.1f%%; 100 players, 10 spins, red %.1f%%' % (100 * c1, 100 * c2), [t for t in h[0] if '95 runs' in t], [t for t in h[1] if '95 runs' in t], .88 < c1 < .92 and '90 to 95 runs' in str(h[1]))
T.ok('help 5/9: the gray bars', [t for t in h[0] if 'gray' in t], [t for t in h[1] if 'gray' in t], any('broke even' in t for t in h[1]))
def left(path, *z):
    p = many(path, *z); return [(t[1], round(t[2])) for t in visible(p.screens[-1][1]) if t[3] == 154][0]
a, b = left(OLD, 8, 17, 200, 10), left(NEW, 8, 17, 200, 10)
T.ok('10 spins on one number: the left label and its place', a, b, b[0] == CH + '10' if (CH := '\u2212') else 0)
a, b = left(OLD, 1, 0, 200, 100), left(NEW, 1, 0, 200, 100)
T.ok('  100 spins on red: an even net, as every net is there', a, b, b == (CH + '32', 34))
def chip(path, n):
    p = fresh(path); p.ns['f_RWINIT'](); p.G['RWCHIPS'] = 100 + n; p.cur.setdefault('G1', []); p.ns['f_RWTABLE'](1); p.cur['G0'] = p.cur['G1']; p.snap('x'); return has(p, 'Your net')
T.ok('a net of +1, -1 and +2', [chip(OLD, n) for n in (1, -1, 2)], [chip(NEW, n) for n in (1, -1, 2)], [chip(NEW, n)[0].split()[-1] for n in (1, -1, 2)] == ['chip', 'chip', 'chips'])
def box(path):
    p = fresh(path); out = []; f = p.ns['f_RWBUSY']; p.ns['f_RWBUSY'] = lambda s: (out.append(s), f(s))[1]; p.run([K(30), S(4), S(1), S(2), K(4), K(4)]); return out
T.ok('+100 then +1000: the boxes', box(OLD), box(NEW), box(NEW) == ['Spinning 1,000 times ...'])
def cost(path, ev):
    p = run(path, [K(30), S(5), S(2), F(1000, 100)] + ev + [K(4), K(4)]); i = [j for j, s in enumerate(p.screens) if s[0].startswith('before')]; return round(p.screens[i[-2]][2] * .00017, 2), shown(p, i[-2])[:1], p.err
a, b = cost(OLD, [K(50)]), cost(NEW, [K(50)])
T.ok('1,000 players: seconds of work after a key with no job', a, b, b[0] < .1 and b[1] == a[1] and not b[2])
b = cost(NEW, [S(5), K(4)])
T.ok('  after Help the page is drawn again', '', b, b[1] == a[1])
T.end()
