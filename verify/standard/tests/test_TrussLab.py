"""test_TrussLab.py -- the four-point standard (verify/standard/README.md) for TrussLab. Reference: every force again with numpy.linalg.solve on equations written here, and with the method of sections for four bars."""
import numpy as np
from kit_number import *
L = Lab('extras/showcase/TrussLab_beta_ver04.txt', 'TRUSSLAB'); D = S; E_ = K(4); DR = [0]
L.wrap('jwDraw', lambda f: DR.__setitem__(0, DR[0] + 1) or f())
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=50, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
def truss(t):
    if t == 1: J = [(4 * i, 0) for i in range(7)] + [(4 * i + 2, 12 ** .5) for i in range(6)]; B = [(i, i + 1) for i in range(6)] + [(i, i + 1) for i in range(7, 12)] + [b for i in range(6) for b in ((i, i + 7), (i + 7, i + 1))]
    else: J = [(4 * i, 0) for i in range(7)] + [(4 * i + 4, 4) for i in range(5)]; B = [(i, i + 1) for i in range(6)] + [(i, i + 1) for i in range(7, 11)] + [(0, 7)] + ([(7, 2), (8, 3), (10, 3), (11, 4)] if t == 2 else [(1, 8), (2, 9), (4, 9), (5, 10)]) + [(6, 11)] + [(i, i + 6) for i in range(1, 6)]
    return np.array(J, float), B
def forces(t, load, x):
    J, B = truss(t); n = 2 * len(J); A = np.zeros((n, n)); b = np.zeros(n); m = len(B); i = min(5, int(x // 4)); f = x / 4 - i; b[2 * i + 1] += load * (1 - f); b[2 * i + 3] += load * f
    for c, (p, q) in enumerate(B): d = J[q] - J[p]; d /= np.hypot(*d); A[2 * p:2 * p + 2, c] += d; A[2 * q:2 * q + 2, c] -= d
    A[0, m] = A[1, m + 1] = A[13, m + 2] = 1; return np.linalg.solve(A, b)
NM = ('Warren', 'Pratt', 'Howe'); KD = {1: ['Bottom bar'] * 6 + ['Top bar'] * 5 + ['Diagonal'] * 12, 2: ['Bottom bar'] * 6 + ['Top bar'] * 4 + ['Diagonal'] * 6 + ['Upright'] * 5}; KD[3] = KD[2]
def name(t, b): k = KD[t]; return '%s %d of %d' % (k[b], k[:b + 1].count(k[b]), k.count(k[b]))
def state(v): return 'no force' if abs(v) < .05 else '%s kN of %s' % (fx(abs(v) + 1e-7, 1), 'tension (stretched)' if v > 0 else 'compression (squeezed)')
print('1. The forces of the three trusses')
r = run([D(1), D(1), D(1)]); KEEP = r.G['JWKEEP']; C.ok('Truss goes from one to the next', not bad(r) and r.G['JWTYPE'] == 1 and has(r, 'Pratt truss, 24 m', 'Howe truss, 24 m'))
q = []
for t in (1, 2, 3):
    for k in range(1, 6):
        w = forces(t, 1, 4 * k)
        for b in range(len(KD[t])):
            if abs(float(KEEP[t - 1][5 * b + k - 1]) - w[b]) > 1e-10: q.append((t, k, b))
C.ok('325 forces for a load of 1 at each deck joint against NumPy', not q, q[:5])
w = forces(1, 1, 12); C.ok('sections by hand: Warren, the third bottom bar 2.5 / 3.464 \u00d7 2, the middle top bar, a diagonal 0.5 / sin 60\u00b0', near_ := (abs(w[2] - 5 / 12 ** .5) < 1e-9 and abs(w[8] + 6 / 12 ** .5) < 1e-9 and abs(abs(w[15]) - .5 / (.75 ** .5)) < 1e-9), (w[2], w[8], w[15]))
def pose(t, P_, x, sel): L.p.G.update(JWP=P_, JWLX=40 + round(10 * x), JWSEL=sel + 1, JWNOTE=''); L.f('jwForce'); return [mi(s) for s in L.draw('jwDraw')]
q = []
for t in (1, 2, 3):
    L.fresh(init='jwInit'); L.f('jwSetType', t); G = L.p.G; hi = {}
    for P_, x in ((50, 12), (60, 11.5), (100, 7.3), (10, 23.9), (30, 0), (30, 24), (70, 2.2)):
        w = forces(t, P_, x); m = len(KD[t])
        for b in range(m):
            T = pose(t, P_, x, b); inf = [forces(t, P_, 4 * k)[b] for k in range(1, 6)] if (t, P_, b) not in hi else hi[t, P_, b]; hi[t, P_, b] = inf; s = max(map(abs, inf))
            want = ['%s truss, 24 m: a load of %d kN, %s m from the left end' % (NM[t - 1], P_, fx(x, 1)), name(t, b) + ': ' + state(w[b]), fx(P_ * (1 - x / 24) + 1e-7, 2) + ' kN up', fx(P_ - round(P_ * (1 - x / 24) + 1e-7, 2), 2) + ' kN up']
            if s < .05: want.append('This bar has no force wherever the load stands.')
            else:
                a, z = '+' + fx(max(inf) + 1e-7, 1), '\u2212' + fx(-min(inf) + 1e-7, 1)
                if (a in T) != (max(inf) >= .05) or (z in T) != (min(inf) <= -.05): q.append((t, P_, b, 'scale', a, z))
            q += [(t, P_, x, b, y, T[:4]) for y in want if y not in T]
C.ok('455 pages: the bar, its force, the two supports, the scale of the plot', not q, q[:2])
q = [(P_, x) for P_ in range(10, 101, 10) for x in range(0, 241) if abs(float(fx(P_ * (1 - x / 240) + 1e-7, 2)) + float(fx(P_ * x / 240 + 1e-7, 2)) - P_) > .0101]; C.ok('the two supports as printed add up to the load at every place, to the rounding of 0.01', not q, q[:3])
print('2. What help says')
a, b = forces(2, 60, 12), forces(3, 60, 12); C.ok('the Pratt with the load in the middle: four inner diagonals stretched, two uprights squeezed, three without force', (a[11:15] > 1).all() and (a[[10, 15]] < -1).all() and sorted(np.round(a[16:21], 6)) == [-30, -30, 0, 0, 0]); C.ok('the Howe: every diagonal squeezed, every upright stretched', (b[10:16] < -1).all() and (b[16:21] > 1).all())
q = [t for t, d in ((1, 15), (2, 12), (3, 12)) if not (max(forces(t, 1, x)[d] for x in range(25)) > .1 and min(forces(t, 1, x)[d] for x in range(25)) < -.1)]; C.ok('a diagonal near the middle is stretched for part of the way and squeezed for the rest', not q, q)
print('3. The finger and the keys')
r = run([TAP(155, 180)]); C.ok('a tap on the plot puts the load there', not bad(r) and r.G['JWLX'] == 155 and [float(x) for x in r.G['TS_VALS']][:3] == [1, 50, 11.5]); r = run([TAP(100, 57)]); C.ok('a tap on a bar picks it', r.G['JWSEL'] == 7 and has(r, 'Top bar 1 of 5'), r.G['JWSEL'])
r = run([K(8), K(8), K(7)]); C.ok('right and left: half a meter', r.G['JWLX'] == 165); r = run([K(8)] * 30); C.ok('the load stops at the right end', r.G['JWLX'] == 280 and has(r, '0.00 kN up', '50.00 kN up')); r = run([K(2), K(12), K(12)]); C.ok('up and down: the bar before and the next', r.G['JWSEL'] == 4)
r = run([K(2)] * 3); C.ok('up from the first bar goes to the last', r.G['JWSEL'] == 23); r = run([D(3)] * 6); C.ok('Load + stops at 100 kN with a sentence', r.G['JWP'] == 100 and has(r, 'The load is from 10 kN to 100 kN here; it stays at 100 kN.')); r = run([K(45)] * 5); C.ok('the minus key stops at 10 kN', r.G['JWP'] == 10 and has(r, 'it stays at 10 kN.'))
r = run([D(6), P(5)]); w = forces(1, 50, 12)[:23]; C.ok('the bar with the most force', abs(abs(w[int(r.G['JWSEL']) - 1]) - abs(w).max()) < 1e-9); r = run([D(6), P(3)]); C.ok('Howe in the menu', r.G['JWTYPE'] == 3)
r = run([D(2)] + [K(33)] * 3); C.ok('Roll, and the load stands where it stood', not r.err and r.G['JWLX'] == 160, r.err); r = run([K(33), K(47), TAP(100, 20)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 1, DR)
print('4. Help, the end and the words')
for ev, p in (([], 1), ([D(1)], 2)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/4' % p))
r = run([D(5), K(8), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/4', ' '.join(txt(r, i)[0] for i in pages(r))) == list('12343')); C.ok('the opening page and the page say what to do', has(r, 'Drag the model load across the bridge.', 'not for the design of any structure', 'Drag the load, or tap a bar.  Blue = stretched, red = squeezed.'))
r = run([D(6), P(7)], end=()); C.ok('Quit gives the words of the end', r.ended and r.ret == 'TrussLab: Warren truss, 50 kN at 12.0 m; see TS_VALS', r.ret); v = [float(x) for x in r.G['TS_VALS']]; w = forces(1, 50, 12)[:23]; C.ok('TS_VALS: the largest tension and compression, the supports', abs(v[3] - w.max()) + abs(v[4] + w.min()) < 1e-8 and v[5:] == [25, 25], v)
layout(L); C.end()
