"""test_HotSpotLab.py -- the four-point standard (verify/standard/README.md) for HotSpotLab. References: the counts made again from the dots; the probabilities of the busiest square with exact fractions; the false alarms by a simulation written here (NumPy)."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from kit_number import *
L = Lab('programs/HotSpotLab_beta_ver08.txt', 'HOTSPOTLAB'); D = S; E_ = K(4); DR = {}
for k in ('jzDraw', 'jzManyDraw', 'jzMany', 'jzNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
SEED = lambda s: [D(6), P(4), F(s)]; NH = lambda n: TAP(152 + 3 * n, 144)
def count(G):
    n = int(G['JZNH']); c = [0] * 36
    for i in range(72): x, y = (G['JZHX'][i], G['JZHY'][i]) if i < n else (G['JZBX'][i], G['JZBY'][i]); c[6 * min(5, int(6 * float(y))) + min(5, int(6 * float(x)))] += 1
    return c
def pg(r, w): return next(([mi(t) for t in txt(r, i)] for i in reversed(pages(r)) if any(w in t for t in txt(r, i)[:2])), [])
print('1. The map')
q = []
for s in range(1, 9):
    for n in (0, 1, 2, 3, 17, 50):
        r = run(SEED(s) + [NH(n), D(3)], end=(E_, E_)); G = r.G; c = count(G); v = sum((a - 2) ** 2 for a in c); T = pg(r, '72 burglaries'); M = pg(r, '200 maps'); mx, sq = ([int(x) for x in G[k]] for k in ('JZMX', 'JZSQ'))
        if bad(r): q.append(bad(r)); continue
        a, b = sum(x >= max(c) for x in mx), sum(x >= v for x in sq); rare = (a < 10) + (b < 10)
        line = 'Every dot fell at random: there is no hot spot.' if n == 0 else 'One dot of the 72 is in a hot spot.' if n == 1 else 'Two dots of the 72 are in hot spots.' if n == 2 else 'Three hot spots hold %d of the 72 dots.' % n
        ver = ('Not rare: random scatter could well give this map.' if rare == 0 else 'Rare (under 10 of 200), yet no hot spot is here: a false alarm.') if n == 0 else ('Not rare: these numbers do not show the hot spots.', 'One of the two is rare (under 10 of 200): a weak sign.', 'Both are rare (under 10 of 200): a sign of real hot spots.')[rare]
        for w in ('Busiest square: %d dots' % max(c), 'Empty squares: %d of 36' % c.count(0), 'Variance / mean: %s' % fx(v / 70, 2), 'Dots in hot spots: %d of 72' % n, line):
            if w not in T: q.append((s, n, w))
        for w in ("Your map's busiest square has %d dots (the red bar)." % max(c), 'Random scatter alone reached %d or more in %d of 200 maps.' % (max(c), a), 'Variance / mean: yours %s.  As high at random: %d of 200.' % (fx(v / 70, 2), b), ver):
            if w not in M: q.append((s, n, w, M))
        if [round(float(x), 9) for x in G['HS_VALS']] != [n, max(c), c.count(0), half(v / 70, 2), a, b]: q.append((s, n, G['HS_VALS']))
C.ok('48 maps: the busiest square, the empty ones, variance / mean, the 200 maps and the verdict', not q, q[:3])
VER = lambda n, a, b: (L.p.G.update(JZNH=n), L.f('jzRule', a, b))[1]; L.fresh(init='jzInit')
C.ok('the verdict at 9 and 10 of 200, on either number', VER(0, 10, 10).startswith('Not rare') and 'false alarm' in VER(0, 9, 10) and 'false alarm' in VER(0, 10, 9) and 'weak sign' in VER(5, 9, 10) and 'weak sign' in VER(5, 10, 9) and 'real hot spots' in VER(5, 9, 9) and VER(5, 10, 10).startswith('Not rare'))
print('2. What the help says of random scatter')
def pmax(m):
    p = [Q(1)] + [Q(0)] * 72
    for _ in range(36):
        z = [Q(0)] * 73
        for i, a in enumerate(p):
            if a:
                for j in range(min(m, 72 - i) + 1): z[i + j] += a / factorial(j)
        p = z
    return float(p[72] * factorial(72) / Q(36) ** 72)
C.ok('6 dots or more in the busiest square in nearly half of all maps, and 4 or fewer in 1 of 10 (exact)', .42 < 1 - pmax(5) < .47 and abs(pmax(4) - .106) < .001, (round(1 - pmax(5), 4), round(pmax(4), 4)))
g = np.random.default_rng(1); c = g.multinomial(72, [1 / 36] * 36, size=20000); m = c.max(1); v = ((c - 2) ** 2).sum(1); f = 0
for i in range(4000): j = g.integers(0, 20000, 200); f += (m[j] >= m[i]).sum() < 10 or (v[j] >= v[i]).sum() < 10
C.ok('about 6 random maps in 100 pass the line on one of the two numbers', .045 < f / 4000 < .075, f / 4000)
L.fresh(seed=3, init='jzInit'); a = []; b = []
for _ in range(5): L.f('jzMany'); a += [int(x) for x in L.p.G['JZMX']]; b += [int(x) for x in L.p.G['JZSQ']]
C.ok("1,000 of the program's own random maps: the same probabilities, and variance / mean near 1", abs(sum(x >= 6 for x in a) / 1000 - (1 - pmax(5))) < .05 and abs(sum(b) / 70000 - 1) < .03, (sum(x >= 6 for x in a), sum(b) / 70000))
print('3. The seed')
def dots(ev, s=5): r = run(SEED(s) + ev, end=(E_,)); return None if bad(r) else [round(float(x), 9) for x in r.G['JZBX']]
a = dots([D(1)]); C.ok('the second map of seed 5 is the same with and without a look at Many', a is not None and dots([D(3), D(3), D(1)]) == a and dots([D(3), D(1), D(3), D(1)]) == a); C.ok('and when New dots is chosen in the menu', dots([D(6), P(1)]) == a); C.ok('the maps of one seed differ, and those of two seeds', dots([]) != a and dots([], 6) != dots([]))
x, y = run(SEED(5) + [D(3)], end=(E_, E_)), run(SEED(5) + [D(3), D(1)], end=(E_, E_)); C.ok('Again with a seed draws other maps', x.G['JZSQ'] != y.G['JZSQ'] and has(y, 'Two hundred new maps with no hot spots.')); C.ok('seed 0 after a seed: other dots', dots(SEED(0)) not in (a, dots([])))
print('4. The form, the keys, help and the words')
for v in (-1, 10000, .5, 1E99): r = run(SEED(v) + [F(9)]); C.ok('a seed of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 0 to 9,999' in r.msgs[0] and r.G['JZSEED'] == 9, r.msgs or r.err)
r = run(SEED([1, 2])); C.ok('a list is not taken by the number field', r.msgs[:1] == ['(field refused a list)']); r = run([D(6), P(4), CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and DR['jzNew'] == 1)
r = run([K(33), D(2), D(4), TAP(60, 60)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['jzDraw'] == 1, DR); r = run([TAP(148, 144)]); C.ok('the ends of the slider: 0', r.G['JZNH'] == 0); r = run([TAP(310, 144)]); C.ok('and 50', r.G['JZNH'] == 50)
for ev, p, e in (([], 1, 1), ([NH(20)], 2, 1), ([D(3)], 3, 2)): r = run(ev + [D(5), E_], end=(E_,) * e); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343'))
r = run([]); C.ok('the opening page: what to do, and not validated', has(r, 'Which parts of this simulated city have the most', 'Teaching aid only. Not validated for clinical, forensic, or legal use.', 'Made-up dots.')); C.ok('HS_VALS before the 200 maps: \u22121 and \u22121', [float(x) for x in r.G['HS_VALS']][4:] == [-1, -1])
r = run([D(6), P(6)], end=()); C.ok('Quit gives the words of the end', r.ended and re.fullmatch(r'HotSpotLab: busiest square \d+ dots, variance / mean \d\.\d\d; see HS_VALS', r.ret) is not None, r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
L.fresh(init='jzInit'); q = []; two = 0
for s in range(1, 31):
    r = run([], seed=s); c = [int(x) for x in r.G['JZCT']]; n = c.count(max(c)); two += n > 1; w = 'The red square is the busiest one.' if n == 1 else 'The %d red squares share the highest count.' % n; q += [] if w in last(r) else [(s, n, last(r)[-3:])]
C.ok('30 maps, %d with a tie: the line says how many red squares there are' % two, not q and two > 3, q[:2])
N0 = 'New dots, without a seed.'; N1 = 'New dots with the new seed.'; a, b = (run([D(6), P(4), F(s)]) for s in (0, 5)); C.ok('seed 0 and seed 5: the note says which', has(a, N0) and not has(a, N1) and has(b, N1) and not has(b, N0), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
