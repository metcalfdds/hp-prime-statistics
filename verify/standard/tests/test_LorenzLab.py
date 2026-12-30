"""test_LorenzLab.py -- the four-point standard (verify/standard/README.md) for LorenzLab. References: the same steps in NumPy; the true path by steps 20 times as small; the gap's growth over many pairs of twins."""
import numpy as np
from kit_number import *
L = Lab('extras/showcase/LorenzLab_beta_ver06.txt', 'LORENZLAB', quiet=('zxJump',)); D = S; E_ = K(4); DR = [0]
L.wrap('zxDraw', lambda f: DR.__setitem__(0, DR[0] + 1) or f())
def run(ev, end=(E_,), **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=55, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
def rate(p, rho): x, y, z = p; return np.array([10 * (y - x), x * (rho - z) - y, x * y - 8 / 3 * z])
def rk(p, rho, h, n):
    for _ in range(n): a = rate(p, rho); b = rate(p + h / 2 * a, rho); c = rate(p + h / 2 * b, rho); d = rate(p + h * c, rho); p = p + h / 6 * (a + 2 * b + 2 * c + d)
    return p
def gap(p): return float(np.sqrt(((p - p[:, :1]) ** 2).sum(0)).max())
def gs(v): return None
print('1. The steps')
def go(np_, rho, start, tens, seed=1):
    L.fresh(seed=seed, init='zxInit'); G = L.p.G; G.update(ZXNP=np_, ZXR=rho, ZXSX=start[0], ZXSY=start[1], ZXSZ=start[2]); L.f('zxStart'); P0 = np.array([[float(v) for v in G[k]] for k in ('ZXX', 'ZXY', 'ZXZ')])
    for _ in range(tens): L.f('zxStep10')
    return P0, np.array([[float(v) for v in G[k]] for k in ('ZXX', 'ZXY', 'ZXZ')]), [float(v) for v in G['ZXGP'][:int(G['ZXNG'])]]
q = []
for n, rho, st in ((1, 28, (5, 5, 20)), (2, 28, (5, 5, 20)), (20, 28, (-8.3, 2.1, 33)), (2, 14, (5, 5, 20)), (20, 14, (12, 12, 5))):
    p, e, g = go(n, rho, st, 50); w = p; gg = [gap(p)]
    for _ in range(50): w = rk(w, rho, .01, 10); gg.append(gap(w))
    if abs(e - w).max() > 1e-7: q.append((n, rho, abs(e - w).max()))
    if len(g) != 51 or max(abs(a - b) for a, b in zip(g, gg)) > 1e-7: q.append((n, rho, 'gap'))
    if n == 20 and not (abs(p - p[:, :1]).max() <= .001 and gg[0] < .002): q.append('start')
    if n == 2 and abs(gg[0] - .001) > 1e-12: q.append('twin')
C.ok('500 steps for 1, 2 and 20 paths, rho 28 and 14: every point and every gap as in NumPy', not q, q)
t = [abs(go(1, 28, (5, 5, 20), 10 * k)[1][:, 0] - rk(np.array([5., 5, 20]), 28, .0005, 2000 * k)).max() for k in (1, 3)]; C.ok('the path against steps 20 times as small: within 0.001 at time 1 and 0.01 at time 3', t[0] < 1e-3 and t[1] < 1e-2, t)
f = lambda rho: ((8 / 3 * (rho - 1)) ** .5, (8 / 3 * (rho - 1)) ** .5, rho - 1); C.ok('the two gray crosses are the points where nothing changes', all(abs(rate(np.array(f(r_)), r_)).max() < 1e-12 for r_ in (28, 14)))
print('2. What the pages say')
g = np.random.default_rng(2); p = np.vstack([g.uniform(-15, 15, (2, 400)), g.uniform(10, 40, 400)]); p = rk(p, 28, .01, 1000); q_ = p + np.array([[1e-6], [0], [0]]); a = np.sqrt(((p - q_) ** 2).sum(0)); a0 = None
P1, P2 = rk(p, 28, .01, 100), rk(q_, 28, .01, 100); g1 = np.sqrt(((P1 - P2) ** 2).sum(0)); P1, P2 = rk(P1, 28, .01, 500), rk(P2, 28, .01, 500); g2 = np.sqrt(((P1 - P2) ** 2).sum(0)); m = np.log10(g2 / g1).mean() / 5
C.ok('the gap grows about 10 times in 2.5 units of time (400 pairs)', .35 < m < .45, 'every %.2f' % (1 / m)); s = []
for i in range(60):
    u = np.array([[x, x + .001] for x in (g.uniform(-15, 15),)] + [[v, v] for v in (g.uniform(-15, 15), g.uniform(10, 40))]); T = 0
    while abs(u[0, 0] - u[0, 1]) < 10 and T < 60: u = rk(u, 28, .01, 10); T += .1
    s.append(T)
C.ok('twins 0.001 apart are on different wings after about 10 units', 8 < np.median(s) < 14, round(float(np.median(s)), 1)); u = np.array([[5, 5.001], [5, 5], [20, 20]]); w = rk(u, 14, .01, 3000); C.ok('rho = 14: the paths wind in to one cross, and the gap shrinks', abs(abs(w[0, 0]) - f(14)[0]) < 1e-3 and gap(w) < 1e-4)
r = run([D(6), P(3)]); C.ok('the cloud: the widest gap at the start is below 0.002', not bad(r) and .0005 < float(r.G['ZXG0']) < .00174 and has(r, '20 paths began together; widest gap now 0.0'), last(r)[:1]); r = run([]); C.ok('the twins: 0.0010', has(r, 't = 0.0.  The twins began 0.0010 apart; now 0.0010 apart.'))
MAGL, SHR, ONE = 'Magenta line: 10 times wider every 2.5 of time.', 'The gap shrinks.  Below 0.0001 the line stays at the bottom.', 'Press Enter for the menu, or press Esc to quit.'
for ev, w in (([], MAGL), ([D(6), P(3)], MAGL), ([D(6), P(4)], SHR), ([D(6), P(1)], ONE), ([D(6), P(1), D(6), P(4)], ONE)):
    r = run(ev + [D(4)]); C.ok('the page of the gap: "%s"' % w[:30], not bad(r) and w in last(r) and sum(x in last(r) for x in (MAGL, SHR, ONE)) == 1, last(r)[-8:])
print('3. The keys and the finger')
r = run([D(2)]); C.ok('+10: 10 units of time', not r.err and abs(float(r.G['ZXT']) - 10) < 1e-9 and len(r.G['ZXGP']) == 601, (r.err, r.G['ZXT'])); L.wrap('zxStep10', lambda f: L.p.G.update(ZXNS=L.p.G['ZXNS'] + 10, ZXT=(L.p.G['ZXNS'] + 10) / 100, ZXNG=L.p.G['ZXNG'] + 1))
r = run([D(2)] * 7); C.ok('at time 60 +10 is refused with a sentence', float(r.G['ZXT']) == 60 and has(r, 'A run ends at t = 60, so +10 was not done.'), r.G['ZXT']); r = run([D(2)] * 6 + [D(1)]); C.ok('and Go too', has(r, 'The run has ended at t = 60.  Tap New to start another.')); r = run([D(1), K(33), K(33)]); C.ok('Go, and a key stops it', not r.err and r.G['ZXRUN'] == 0 and r.G['ZXT'] > 0)
r = Lab('extras/showcase/LorenzLab_beta_ver06.txt', 'LORENZLAB').run([K(1), D(2), K(33), K(33), E_], tmax=55); C.ok('a key stops +10 after a whole unit of time', not r.err and 0 < float(r.G['ZXT']) < 10 and float(r.G['ZXT']) % 1 < 1e-9 and r.G['ZXRUN'] == 0, (r.err, r.G['ZXT']))
r = run([TAP(230, 100)]); C.ok('a tap starts the paths there', [float(r.G[k]) for k in ('ZXSX', 'ZXSY', 'ZXSZ')] == [10, 10, 27.8]); r = run([TAP(2, 20)]); C.ok('a tap outside is brought to the edge', [float(r.G[k]) for k in ('ZXSX', 'ZXSZ')] == [-20, 50]); r = run([D(3)]); C.ok('New: a start from \u221215 to 15 and from 10 to 40', all(abs(float(r.G[k])) <= 15 for k in ('ZXSX', 'ZXSY')) and 10 <= float(r.G['ZXSZ']) <= 40)
r = run([K(33), K(47)]); C.ok('a key without a job draws nothing', not bad(r) and DR[0] == 1, DR)
print('4. Help, the end and the words')
for ev, p in (([], 1), ([D(4)], 2), ([D(6), P(3)], 3), ([D(6), P(4)], 4)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/5' % p))
r = run([D(5)] + [K(8)] * 4 + [K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/5', ' '.join(txt(r, i)[0] for i in pages(r))) == list('123454')); C.ok('the size of the cloud in help; the opening page: what to do', has(r, 'each under 0.002', 'Tap the Go button to start two simulated paths almost', 'not validated for forensic or legal use'))
r = run([D(6), P(6)], end=()); C.ok('Quit gives the words of the end, and ZX_VALS', r.ended and r.ret == 'LorenzLab: twins at time 0.0, gap 0.0010; see ZX_VALS' and [float(x) for x in r.G['ZX_VALS']][:6] == [2, 28, 0, 5, 5, 20], (r.ret, r.G['ZX_VALS']))
layout(L); C.end()
