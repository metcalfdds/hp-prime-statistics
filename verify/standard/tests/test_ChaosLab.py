"""test_ChaosLab.py -- the four-point standard (verify/standard/README.md) for ChaosLab. References: every move made again from the places before and after it; where points can land worked out here; the long run counted."""
from kit_number import *
L = Lab('extras/showcase/ChaosLab_beta_ver05.txt', 'CHAOSLAB'); D = S; E_ = K(4); DR = [0]
L.wrap('kgDraw', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=50, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
RULE = lambda i: [D(3), P(i)]; NAME = ('Triangle', 'Square', 'Square, no corner twice', 'Pentagon', 'Hexagon', 'Carpet', 'Fern', 'Your own rule')
FERN = {1: (0, 0, 0, .16, 0, 0), 2: (.85, .04, -.04, .85, 0, 1.6), 3: (.2, -.26, .23, .22, 0, 1.6), 4: (-.15, .28, .26, .24, 0, .44)}
print('1. The moves of the eight rules')
def steps(rule, n, seed=3, load=0):
    L.fresh(seed=seed, init='kgInit'); G = L.p.G; L.f('kgSetRule', rule)
    if load: L.f('kgSetLoad')
    out = []
    for _ in range(n): a = (float(G['KGPX']), float(G['KGPY']), float(G['KGFX']), float(G['KGFY'])); c = int(L.f('kgMove')); out.append((a, c, (float(G['KGPX']), float(G['KGPY']), float(G['KGFX']), float(G['KGFY']))))
    return G, out
R = {1: .5, 2: .5, 3: .5, 4: .618, 5: 2 / 3, 6: 2 / 3, 8: .7}; N = {1: 3, 2: 4, 3: 4, 4: 5, 5: 6, 6: 8, 7: 4, 8: 7}; q = []
for rule in range(1, 9):
    G, o = steps(rule, 3000); X, Y = [float(x) for x in G['KGCX']], [float(x) for x in G['KGCY']]; n = N[rule]; cnt = [sum(c == k for _, c, _ in o) for k in range(1, n + 1)]
    if int(G['KGNC']) != n or [int(x) for x in G['KGCNT']][:n] != cnt or int(G['KGN']) != 3000: q.append((rule, 'counts'))
    for a, c, b in o:
        if rule == 7: k = FERN[c]; w = (k[0] * a[2] + k[1] * a[3] + k[4], k[2] * a[2] + k[3] * a[3] + k[5]); ok = abs(w[0] - b[2]) + abs(w[1] - b[3]) < 1e-9 and abs(b[0] - (14 + 29.2 * b[3])) + abs(b[1] - (112 - 29.2 * (b[2] - .237))) < 1e-9
        else: ok = abs(a[0] + R[rule] * (X[c - 1] - a[0]) - b[0]) + abs(a[1] + R[rule] * (Y[c - 1] - a[1]) - b[1]) < 1e-9
        if not ok: q.append((rule, a, c, b)); break
    p = (.01, .85, .07, .07) if rule == 7 else [1 / n] * n
    if any(abs(cnt[i] / 3000 - p[i]) > 4.5 * (p[i] * (1 - p[i]) / 3000) ** .5 for i in range(n)): q.append((rule, 'long run', cnt))
C.ok('24,000 moves: each one goes the fraction of the way toward its corner (or by its rule of the fern), and the counts and the long run fit', not q, q[:2])
G, o = steps(3, 3000); C.ok('no corner twice: never the same one again', all(a[1] != b[1] for a, b in zip(o, o[1:]))); G, o = steps(1, 4000, load=1); C.ok('corner A loaded: A in about half of the moves, the others in a quarter', abs(sum(c == 1 for _, c, _ in o) / 4000 - .5) < .035 and [float(x) for x in G['KGPR'][:3]] == [.5, .25, .25])
G, o = steps(1, 3000); Y = [float(x) for x in G['KGCY']]; C.ok('help 2: the middle of the triangle stays empty after the first points', not any(abs(b[0] - 160) < 20 and abs(b[1] - (Y[0] + .62 * (Y[1] - Y[0]))) < 8 for _, _, b in o[10:]))
g = lambda c: (1 - 1 / (2 * (1 + math.cos(math.radians(c))))); C.ok('the pentagon\'s 0.618 and the hexagon\'s 2/3: the copies just touch', abs(g(72) - .618034) < 1e-6 and abs(g(60) - 2 / 3) < 1e-9)
C.ok('help 4: every move of the fern shrinks; three of them also turn and shift', all(abs(FERN[k][0] * FERN[k][3] - FERN[k][1] * FERN[k][2]) < 1 for k in FERN) and FERN[1][1:3] == (0, 0) and all(FERN[k][1] and FERN[k][5] for k in (2, 3, 4)))
print('2. What the pages say')
for ev, w in (([D(6), P(3)], 'The colors have changed.  The points start again.'), ([D(6), P(2)], 'Corner A now has the probability 1/2.  The points start again.'), ([D(6), P(2)] * 2, 'The corners now have equal probabilities.  The points start again.'), ([D(6), P(4)], 'The corners are back in their places.  The points start again.'), (RULE(7) + [D(6), P(4)], 'The fern has no corners.  The points start again.')):
    r = run([K(50)] + ev); C.ok('"%s"' % w, not bad(r) and w in last(r) and r.G['KGN'] == 0, last(r)[:3])
r = run(RULE(7) + [K(50)]); C.ok('the fern in color', has(r, 'Fern: 100 points.  Each color is one of its four moves.')); r = run([D(6), P(3)] + RULE(7) + [K(50)]); C.ok('the fern with all points blue', 'Fern: 100 points.  All points are blue.' in last(r), last(r)); r = run([D(6), P(3)] + RULE(7) + [D(6), NOPICK]); C.ok('and its menu offers one color for each move', 'one for each move' in str(r.screens))
for rule, w in ((3, 'With no corner twice, probabilities stay equal, so nothing changed.'), (7, "The fern's moves keep their own probabilities, so nothing changed.")): r = run(RULE(rule) + [K(50), D(6), P(2)]); C.ok('Probabilities with %s is refused in words' % NAME[rule - 1], w in last(r) and r.G['KGN'] == 100)
q = []
for s in range(1, 8): r = run([D(1), D(1)], seed=s); G = r.G; c = int(G['KGLAST']); T = last(r); q += [s] if 'Move 2: corner %s came up.  Its probability was 1/3.' % 'ABC'[c - 1] not in T or 'The point jumped halfway to %s, to the red ring.' % 'ABC'[c - 1] not in T else []
C.ok('Step tells the corner and its probability', not q, q); r = run(RULE(3) + [D(1), D(1)]); C.ok('no corner twice: 1/4 for the first move, then 1/3', has(r, 'Its probability was 1/4.', 'Its probability was 1/3.')); r = run([D(6), P(2)] + [D(1)] * 6); C.ok('loaded: 1/2 for A and 1/4 for the others', has(r, 'corner A came up.  Its probability was 1/2.') and find(r, 'came up.  Its probability was 1/4.'))
r = run([K(50), D(4)]); G = r.G; T = last(r); w = [fx(half(100 * int(x) / 100, 1), 1) + '%' for x in G['KGCNT'][:3]]; C.ok('Bars: the three proportions as percents', all(x in T for x in w) and '100 points.  Bars show proportions; black lines, probabilities.' in T, (w, T))
print('3. The forms, the finger and the keys')
for n, f, w in ((2, .5, 'from 3 to 8'), (9, .5, 'from 3 to 8'), (3.5, .5, 'from 3 to 8'), (5, .29, 'from 0.3 to 0.8'), (5, .81, 'from 0.3 to 0.8'), (5, .3335, '3 decimals at most'), (1E99, -1, 'from 3 to 8')): r = run(RULE(8) + [F(n, f)]); C.ok('your own rule with %s corners and %s: refused, nothing changed' % (n, f), not bad(r) and any(w in x and 'not changed' in x for x in last(r)) and r.G['KGRULE'] == 1, last(r)[:3])
r = run(RULE(8) + [F(3, .3)]); C.ok('3 corners and 0.3 are taken', r.G['KGNC'] == 3 and r.G['KGRAT'] == .3 and r.G['KGRULE'] == 8); r = run(RULE(8) + [CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and r.G['KGRULE'] == 1)
L.wrap('kgAdd', lambda f, m_, s_: f(m_, 0)); r = run([D(2)] * 20 + [K(50)]); C.ok('20,000 points at most, with a sentence', r.G['KGN'] == 20000 and 'The picture holds 20,000 points at most, so none were added.' in last(r), (r.err, r.G['KGN'])); r = run([K(50), K(45)]); C.ok('+ adds 100, \u2212 clears', not bad(r) and r.G['KGN'] == 0)
for ev, w in (([TAP(160, 120)], 'Put a finger on a corner, a disc with a letter, to drag it.'), (RULE(7) + [TAP(160, 120)], 'The fern has no corners to drag.  Soft key Rule has the other rules.')): r = run(ev); C.ok('"%s"' % w[:32], w in last(r))
r = run([TAP(165, 30)]); C.ok('a finger near corner A moves it and marks 1,000 points', [int(r.G[k][0]) for k in ('KGCX', 'KGCY')] == [165, 30] and r.G['KGN'] == 1000, r.err); r = run([K(33), K(47), TAP(100, 5), D(4), TAP(100, 100)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 2, DR)
print('4. Help, the end and the words')
for ev, p in (([], 1), ([D(4)], 3), (RULE(7), 4), (RULE(7) + [D(4)], 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/5' % p))
r = run([D(5)] + [K(8)] * 4 + [K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/5', ' '.join(txt(r, i)[0] for i in pages(r))) == list('123454')); C.ok('the opening page: what to do, and not validated', has(r, 'Watch a point repeatedly move toward a randomly', 'not validated for forensic or legal use'))
r = run([D(1), D(6), P(6)], end=()); C.ok('Quit gives the words of the end, and KG_VALS', r.ended and r.ret == 'ChaosLab: Triangle, 1 point; see KG_VALS' and [float(x) for x in r.G['KG_VALS'][:4]] == [1, 3, .5, 1] and sum(r.G['KG_VALS'][4]) == 1, r.ret)
layout(L); C.end()
