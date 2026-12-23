"""test_RTMLab.py -- the four-point standard (verify/standard/README.md) for RTMLab. References: the counts, the picked places and every average made again from the levels and the luck; what help says of groups by a simulation written here (NumPy)."""
import numpy as np
from kit_number import *
L = Lab('programs/RTMLab_beta_ver05.txt', 'RTMLAB'); D = S; E_ = K(4); DR = {}
for k in ('qkDraw', 'qkMake', 'qkNew'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
SEED = lambda s: [D(6), P(3), F(s)]; LK = lambda c: TAP(math.floor(152 + 1.5 * c + .5), 50); PK = lambda k: TAP(152 + 6 * (k - 5), 77)
up = lambda x: math.floor(x + .5)
sg = lambda v: ('+' if v > 0 else '') + fx(v, 1)
print('1. The places')
q = []
for s in range(1, 7):
    for c, k, best in ((50, 10, 0), (0, 10, 0), (100, 30, 0), (37, 5, 1), (50, 30, 1), (80, 17, 0), (100, 5, 1), (12, 23, 1)):
        r = run(SEED(s) + [LK(c), PK(k)] + [D(2)] * best); G = r.G; t, a, b = ([float(x) for x in G[z]] for z in ('QKT', 'QKE1', 'QKE2')); w1, w2 = (1 - c / 100) ** .5, (c / 100) ** .5
        y1 = [max(0, up(100 + 20 * (w1 * u + w2 * v))) for u, v in zip(t, a)]; y2 = [max(0, up(100 + 20 * (w1 * u + w2 * v))) for u, v in zip(t, b)]; T = [mi(x) for x in last(r)]
        if bad(r) or (int(G['QKC']), int(G['QKK']), int(G['QKMODE'])) != (c, k, best) or [int(x) for x in G['QKY1']] != y1 or [int(x) for x in G['QKY2']] != y2: q.append((s, c, k, 'counts', bad(r))); continue
        o = sorted(range(60), key=lambda i: ((1 if best else -1) * y1[i], i))[:k]; p1, p2 = (half(sum(y[i] for i in o) / k, 1) for y in (y1, y2)); ch = half(p2 - p1, 1); A1, A2 = half(sum(y1) / 60, 1), half(sum(y2) / 60, 1); pc = half(100 * ch / p1, 1)
        if {i for i in range(60) if G['QKPK'][i] == 1} != set(o): q.append((s, c, k, 'picked'))
        w = ['Proportion that is luck: %d%%' % c, 'Places picked: %d' % k, 'Picked, year 1: ' + fx(p1, 1), 'Picked, year 2: ' + fx(p2, 1), 'Change: %s (%s%%)' % (sg(ch), sg(pc)), 'All 60, year 1: ' + fx(A1, 1), 'All 60, year 2: ' + fx(A2, 1), 'Magenta: the %d places with the %s crimes in year 1.' % (k, 'fewest' if best else 'most')]
        if ch == 0: w += ['Nothing was done to them, and their average did not', 'change.']
        elif (ch < 0) != bool(best): w += ['Nothing was done to them, and yet they %s by %s on' % ('rose' if best else 'fell', fx(abs(ch), 1)), 'average, because %s luck helped to put them at the %s.' % (('good', 'bottom') if best else ('bad', 'top'))]
        else: w += ['Nothing was done to them, and this time they %s by %s' % ('fell' if best else 'rose', fx(abs(ch), 1)), 'on average.  Tap New: most sets of places %s.' % ('rise' if best else 'fall')]
        q += [(s, c, k, best, x, T) for x in w if x not in T]
        if any(abs(float(x) - y) > 1e-9 for x, y in zip(G['RM_VALS'], (c, k, p1, p2, ch, A1, A2))): q.append((s, 'RM_VALS', G['RM_VALS']))
C.ok('48 pages: the counts, the picked places (the first of equals), every average, the change and the words', not q, q[:2])
r = run([LK(0)]); C.ok('no luck: nothing changes', not bad(r) and r.G['QKCH'] == 0 and r.G['QKY1'] == r.G['QKY2'])
g = np.random.default_rng(3); t, a, b = g.normal(size=(3, 20000, 60)); q = []
for c in (.25, .5, 1.):
    y1, y2 = (100 + 20 * ((1 - c) ** .5 * t + c ** .5 * e) for e in (a, b)); o = np.argsort(-y1, axis=1)[:, :10]; p1, p2 = (np.take_along_axis(y, o, 1).mean() - 100 for y in (y1, y2)); q.append(abs(p2 / p1 - (1 - c)) < .01); luck = np.take_along_axis(a, o, 1).mean(); fall = (np.take_along_axis(y2, o, 1).mean(1) < np.take_along_axis(y1, o, 1).mean(1)).mean(); q.append(luck > .1 and fall > .9)
C.ok('help 2: a group keeps the proportion that is not luck of its distance; bad luck put the group at the top; it falls more than 9 times in 10', all(q), q)
d = 100 + 20 * .5 ** .5 * (t + b); d1 = 100 + 20 * .5 ** .5 * (t + a); o = np.argsort(-d1, axis=1)[:, :10]; h = np.take_along_axis(d - d1, o, 1); m = abs(h[:, :5].mean(1) - h[:, 5:].mean(1)); C.ok('help 3: by luck alone one half comes back more than the other, by several crimes', m.mean() > 5, round(m.mean(), 1))
print('2. The seed, the form and the keys')
pl = lambda ev, s=5: [round(float(x), 9) for x in run(SEED(s) + ev).G['QKT']]
C.ok('a seed gives the same places, and the same next ones, whatever the sliders and Best did', pl([D(1)]) == pl([LK(20), D(2), PK(9), D(1)]) == pl([D(6), P(1)]) and pl([]) != pl([D(1)]) and pl([], 6) != pl([])); C.ok('seed 0 after a seed: other places', pl(SEED(0)) not in (pl([]), pl([D(1)])))
for v in (-1, 10000, .5, 1E99): r = run(SEED(v) + [F(9)]); C.ok('a seed of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 0 to 9,999' in r.msgs[0] and r.G['QKSEED'] == 9, r.msgs or r.err)
C.ok('a list is not taken by the number field', run(SEED([1, 2])).msgs[:1] == ['(field refused a list)']); r = run([D(6), P(3), CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and DR['qkNew'] == 1)
r = run([K(33), D(3), D(4), TAP(60, 60)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['qkDraw'] == 1, DR); r = run([TAP(143, 50), TAP(143, 77)]); C.ok('the left ends of the sliders: 0% and 5 places', (r.G['QKC'], r.G['QKK']) == (0, 5)); r = run([TAP(315, 50), TAP(315, 77)]); C.ok('the right ends: 100% and 30 places', (r.G['QKC'], r.G['QKK']) == (100, 30))
r = run([D(2), D(2)]); C.ok('Best, then Worst', not bad(r) and r.G['QKMODE'] == 0); r = run([D(6), P(2)]); C.ok('and in the menu', r.G['QKMODE'] == 1)
print('3. Help, the end and the words')
for ev, p in (([], 1), ([D(2)], 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343')); C.ok('help: at the start; the variance; more than luck would explain', has(r, 'At the start the magenta dots are the 10 places', 'of the variance of the', 'worked only if its half came back more than luck would explain.'))
C.ok('the opening page: what to do, and not validated', has(r, 'Can high-crime places look better a year later even', 'not validated for forensic or legal use')); r = run([]); C.ok('the plot has its numbers', last(r).count('100') == 2)
r = run([D(6), P(5)], end=()); C.ok('Quit gives the words of the end', r.ended and re.fullmatch(r'RTMLab: the 10 picked places went from \d+\.\d to \d+\.\d crimes; see RM_VALS', r.ret) is not None, r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
N0 = 'New places, without a seed.'; N1 = 'New places with the new seed.'; a, b = (run([D(6), P(3), F(s)]) for s in (0, 5)); C.ok('seed 0 and seed 5: the note says which', has(a, N0) and not has(a, N1) and has(b, N1) and not has(b, N0), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
