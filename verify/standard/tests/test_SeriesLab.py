"""test_SeriesLab.py -- the four-point standard (verify/standard/README.md) for SeriesLab. References: the counts made again from the random numbers; the fit by numpy.linalg.lstsq; how far the jump strays by 20,000 series in NumPy."""
import numpy as np
from kit_number import *
L = Lab('programs/SeriesLab_beta_ver05.txt', 'SERIESLAB'); D = S; E_ = K(4); DR = [0]
L.wrap('jqDraw', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=40, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
sg = lambda v, n=1: ('+' if v > 0 else '') + fx(v, n); m = np.arange(1, 49)
def fit(y, M): D_ = (m >= M) * 1.; return np.linalg.lstsq(np.c_[np.ones(48), m, D_], y, rcond=None)[0]
print('1. The counts and the three numbers')
q = []; n = 0
for s in range(1, 9):
    L.fresh(seed=s, init='jqInit'); G = L.p.G; z = np.array([float(x) for x in G['JQZ']])
    for b, e, M in ((-5, 0, 25), (0, -15, 25), (5, -12, 25), (-10, -30, 7), (10, 30, 42), (3, 11, 30), (0, 0, 7)):
        G.update(JQB=b, JQE=e, JQM=M, JQNOTE=''); L.f('jqMake'); T = [mi(x) for x in L.draw('jqDraw')]; y = [int(x) for x in G['JQY']]; w = [max(0, math.floor(100 + b / 10 * (i - 24.5) + e * (i >= M) + 4 * z[i - 1] + .5)) for i in range(1, 49)]; n += 1
        if y != w: q.append((s, b, e, M, 'counts')); continue
        a1, a2 = np.mean(y[:M - 1]), np.mean(y[M - 1:]); ch = half(half(a2, 1) - half(a1, 1), 1); jp = half(float(fit(np.array(y, float), M)[2]), 1); tr = half(ch - jp, 1)
        q += [(s, b, e, M, x, T) for x in ('Before: %s a month.  After: %s.  Change: %s.' % (fx(half(a1, 1), 1), fx(half(a2, 1), 1), sg(ch)), 'By the orange line, the trend made %s of that change,' % sg(tr), 'and the jump at the red line made the other %s.' % sg(jp), 'The truth, set by the second slider: a real effect of %s.' % sg(e, 0), 'Trend: %s a month' % sg(b / 10), 'Real effect: %s' % sg(e, 0)) if x not in T]
        if abs(24 * fit(np.array(y, float), M)[1] - tr) > .16: q.append((s, b, e, M, 'slope x 24'))
C.ok('%d pages: the counts, the averages, the change, the trend\'s part (24 times the slope) and the jump' % n, not q, q[:2])
g = np.random.default_rng(5); q = []; ch0 = []
for b, e, M in ((-.5, 0, 25), (0, -15, 25), (.5, -12, 25), (1, 30, 42), (-1, -30, 7)):
    Y = np.round(100 + b * (m - 24.5) + e * (m >= M) + 4 * g.normal(size=(20000, 48))); j = fit(Y.T, M)[2]; c = Y[:, M - 1:].mean(1) - Y[:, :M - 1].mean(1); q.append((abs(j - e) <= 4).mean()); ch0.append((c.mean(), (abs(c - j) <= 4).mean()))
C.ok('help 2: the jump is usually within 4 of the truth (more than 9 series in 10)', min(q) > .9, [round(x, 3) for x in q]); C.ok('help 1 and 3: about 12 lower at the start; within 4 with a trend of 0; near 0 with +0.5 and \u221212', abs(ch0[0][0] + 12) < .1 and ch0[1][1] > .9 and abs(ch0[2][0]) < .1, ch0[:3])
print('2. The truth stays in sight')
for nm, ev in (('New', [D(1)] * 3), ('New in the menu', [D(6), P(1)]), ('Back to the start', [D(6), P(2)]), ('a new seed', [D(6), P(3), F(4)])): r = run([TAP(277, 150)] + ev); T = last(r); C.ok('after %s the last line is the truth, and the note stands under the title' % nm, not bad(r) and any(x.startswith('The truth, set by the second slider: a real effect of ') for x in T) and not any('Drag it.' in x for x in T), T)
print('3. The seed, the finger and the keys')
SD = lambda s: [D(6), P(3), F(s)]; ys = lambda ev: [int(x) for x in run(ev).G['JQY']]
C.ok('a seed gives the same counts, and the same next ones, whatever the sliders did', ys(SD(7)) == ys(SD(7)) and ys(SD(7) + [D(1)]) == ys(SD(7) + [TAP(152, 132), D(1), D(6), P(2)]) and ys(SD(7)) != ys(SD(8))); C.ok('seed 0 after a seed: other counts', ys(SD(7) + SD(0)) != ys(SD(7) + [D(1)]))
for v in (-1, 10000, .5, 1E99): r = run(SD(v) + [F(9)]); C.ok('a seed of %s is refused in words, and the form comes back' % v, r.err is None and not r.left and len(r.msgs) == 1 and 'from 0 to 9,999' in r.msgs[0] and r.G['JQSEED'] == 9, r.msgs or r.err)
C.ok('a list is not taken by the number field', run(SD([1])).msgs[:1] == ['(field refused a list)']); r = run([D(6), P(3), CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and r.G['JQSEED'] == 0)
r = run([TAP(148, 132), TAP(148, 150)]); C.ok('the left ends: \u22121.0 and \u221230', (r.G['JQB'], r.G['JQE']) == (-10, -30)); r = run([TAP(319, 132), TAP(319, 150)]); C.ok('the right ends: +1.0 and +30', (r.G['JQB'], r.G['JQE']) == (10, 30)); r = run([TAP(227, 132), TAP(227, 150)]); C.ok('the middle: 0 and 0', (r.G['JQB'], r.G['JQE']) == (0, 0))
q = [(x, run([TAP(x, 80)]).G['JQM']) for x in (9, 55, 151, 200, 312)]; C.ok('a finger on the plot: month 7 to 42', [int(b) for _, b in q] == [7, 8, 24, 32, 42], q)
r = run([K(33), K(47), D(2), D(3), D(4), TAP(60, 132), TAP(200, 210)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 1, DR)
print('4. Help, the end and the words')
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('help: right goes on, left goes back', not bad(r) and re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343')); C.ok('help: at the start; both parts are estimates; a finger', has(r, 'At the start the second slider is at 0', 'Both parts are estimates, because', 'All three need a finger.', 'are usually within 4 of each other.'))
C.ok('the opening page: what to do, and not validated', has(r, 'Did an event change a monthly count, or was the', 'not validated for forensic or legal use')); r = run([D(6), P(5)], end=()); v = [float(x) for x in r.G['IT_VALS']]; C.ok('Quit gives the words of the end, and IT_VALS', r.ended and mi(r.ret) == 'SeriesLab: change %s, of which trend %s and jump %s; see IT_VALS' % tuple(sg(x) for x in v[5:]) and abs(v[5] - v[6] - v[7]) < 1e-9, r.ret)
print('Round 127: the small faults of the Virtual Calculator check')
N0 = 'New counts, without a seed.'; N1 = 'New counts with the new seed.'; a, b = (run([D(6), P(3), F(s)]) for s in (0, 5)); C.ok('seed 0 and seed 5: the note says which', has(a, N0) and not has(a, N1) and has(b, N1) and not has(b, N0), (last(a)[-3:], last(b)[-3:]))
layout(L); C.end()
