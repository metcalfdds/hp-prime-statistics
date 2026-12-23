"""test_FieldLab.py -- the four-point standard (verify/standard/README.md) for FieldLab. References: Coulomb's law in SI units with the constant of CODATA 2018; field lines followed again in steps of 0.05 pixels; the rings against the volts of the law."""
import numpy as np
from kit_number import *
KC = 8.9875517923e9; PX = 5e-4                                    # one pixel is 0.05 cm
L = Lab('extras/showcase/FieldLab_beta_ver04.txt', 'FIELDLAB', quiet=('vxRender',)); D = S; E_ = K(4); DR = {}
for k in ('vxDraw', 'vxRings', 'vxLines', 'vxRender'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=55, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
def I(r, *k): return [[int(x) for x in r.G[c]] if isinstance(r.G[c], list) else int(r.G[c]) for c in k]
def law(ch, x, y):
    ex = ey = v = 0
    for a, b, q in ch:
        dx, dy = (x - a) * PX, (y - b) * PX; r = math.hypot(dx, dy); ex += KC * q * 1e-9 * dx / r ** 3; ey += KC * q * 1e-9 * dy / r ** 3; v += KC * q * 1e-9 / r
    return ex, ey, v
def sig(v):
    "as the band writes it: three digits, with about where they are rounded"
    if abs(v) < 1e-9: return '= 0'
    k = max(0, math.floor(math.log10(abs(v)))); q = 10.0 ** (k - 2); w = half(v / q, 0) * q; return ('= ' if abs(w - v) < 1e-7 else 'about ') + fx(w, max(0, 2 - k))
SETS = {1: [(100, 116, 1), (220, 116, -1)], 2: [(100, 116, 1), (220, 116, 1)], 3: [(100, 116, 2), (220, 116, -1)], 4: [(100, 66, 1), (220, 66, -1), (100, 166, -1), (220, 166, 1)], 5: [(x, y, q) for y, q in ((56, 1), (176, -1)) for x in (100, 160, 220)]}
SET = lambda i: [D(6), P(1), P(i)]; now = lambda r: list(zip(*I(r, 'VXX', 'VXY', 'VXQ')))
print('1. The probe against Coulomb\'s law')
noL = [D(6), P(3), D(6), P(4)]                                     # no lines, no rings: quick
for i, pts in ((1, ((160, 60), (20, 30), (160, 116))), (2, ((160, 117), (300, 200))), (3, ((160, 60), (120, 116), (20, 30))), (4, ((160, 50), (60, 180))), (5, ((160, 116), (310, 20)))):
    for x, y in pts:
        r = run(noL + SET(i) + [TAP(x, y)]); ex, ey, v = law(SETS[i], x, y); e = math.hypot(ex, ey); T = [mi(t) for t in last(r)]; w = mi('Probe: E %s N/C, V %s volts' % (sig(e), sig(v))); H = r.H.get('FD_VALS', r.G.get('FD_VALS'))
        C.ok('set %d, probe at %d, %d: %s' % (i, x, y, w), not bad(r) and w in T and abs(float(H[2]) / max(e, 1) - e / max(e, 1)) < 1e-9 and abs(float(H[3]) - v) < 1e-6 * max(1, abs(v)) and int(H[0]) == len(SETS[i]) and int(H[1]) == sum(c[2] for c in SETS[i]), (bad(r), T[:3], H))
r = run(noL + SET(2) + [TAP(160, 116)]); C.ok('between two equal + charges: E = 0', 'Probe: E = 0 N/C' in ' '.join(last(r)), last(r)[:2])
C.ok('help 2: 1 nC, 1 cm away', round(KC * 1e-9 / 1e-4, -2) == 89900 and round(KC * 1e-9 / 1e-2) == 899)
print('2. The field lines against lines followed in steps of 0.05 pixels')
def fine(ch, x, y, d):
    ch = np.array(ch, float); n = 0; ox = oy = 0
    def g(x, y): dx, dy = x - ch[:, 0], y - ch[:, 1]; r = np.hypot(dx, dy); w = ch[:, 2] / r ** 3; a, b = (w * dx).sum(), (w * dy).sum(); e = math.hypot(a, b); return a / e * d, b / e * d, r
    while n < 60000:
        a, b, r = g(x, y); j = int(r.argmin()); n += 1
        if ch[j, 2] * d < 0 and r[j] <= 4 + 2 * abs(ch[j, 2]): return j + 1, x, y
        if ox * a + oy * b < 0: return -1, x, y
        ox, oy = a, b; h = .05 if r[j] < 60 else .3; a, b, _ = g(x + h / 2 * a, y + h / 2 * b); x += h * a; y += h * b
        if not (-160 <= x <= 480 and -150 <= y <= 380): return 0, x, y
    return 0, x, y
def lines(i):
    TR = []; r = None; f = L.p.ns['f_VXTR']; ch = SETS[i]
    def g(x, y, d, m): e = f(x, y, d, m); n = int(L.p.G['VXTRN']); TR.append((float(x), float(y), int(d), int(e), [(float(a), float(b)) for a, b in zip(L.p.G['VXTRX'][:n], L.p.G['VXTRY'][:n])])); return e
    fl = L.p.ns['f_VXLINES']; L.p.ns['f_VXTR'] = g; L.p.ns['f_VXLINES'] = lambda: (TR.clear(), fl())[1]      # only the last picture counts
    try: r = run([D(6), P(4)] + SET(i))
    finally: L.p.ns['f_VXTR'] = f; L.p.ns['f_VXLINES'] = fl
    return r, TR
def turn(p):
    v = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])]; return sum(a[0] * b[0] + a[1] * b[1] < 0 for a, b in zip(v, v[1:-1]))
for i in SETS:
    r, TR = lines(i); n = sum(12 * abs(c[2]) for c in SETS[i] if c[2] > 0)
    T = [t for t in TR if any(abs(math.hypot(t[0] - a, t[1] - b) - (5 + 2 * abs(q))) < 1e-6 for a, b, q in SETS[i])]; far = []; diff = []
    for x, y, d, e, p in T:
        w = fine(SETS[i], x, y, d)
        if e != w[0] and not (len(p) >= 400): diff.append(((round(x), round(y)), e, w[0]))
        elif e > 0: far.append(math.hypot(p[-1][0] - w[1], p[-1][1] - w[2]))
    C.ok('set %d: %d lines end where the fine lines end' % (i, len(T)), not bad(r) and len(T) >= n and len(diff) <= 0, (bad(r), len(T), diff[:4])); C.ok('  and within 7 pixels of them', not far or max(far) < 7, max(far, default=0))
    C.ok('  no line shakes back and forth', not any(turn(t[4]) for t in TR), [((round(t[0]), round(t[1])), turn(t[4])) for t in TR if turn(t[4])][:3])
r, TR = lines(2); over = [max(x for x, _ in t[4]) if t[0] < 160 else 320 - min(x for x, _ in t[4]) for t in TR if abs(t[1] - 116) < 1e-6 and ((t[0] < 160) == (t[0] > 100) if t[0] < 160 else t[0] < 220)]
C.ok('two + charges: the lines along the middle stop at the middle', over and max(over) <= 163, over)
print('3. The volt rings')
SG = []; f = L.wrap('vxLev', lambda f, k: (SG.append((float(k), L.p.G['VXCX'], L.p.G['VXCY'])), f(k))[1])
r = run([D(6), P(3)]); Vv = [float(v) for v in r.G['VXV']]; q = [abs(Vv[41 * j + i] - law(SETS[1], 8 * i, 16 + 8 * j)[2]) for j in range(26) for i in range(41) if min(math.hypot(8 * i - a, 16 + 8 * j - b) for a, b, _ in SETS[1]) > 1]
C.ok('the volts of the grid are those of the law', not bad(r) and max(q) < 1e-6, max(q))
def cross(ch, y, lev): return sorted(x / 4 for x in range(0, 1279) if (law(ch, x / 4 + .01, y)[2] - lev) * (law(ch, x / 4 + .26, y)[2] - lev) < 0)
want = [cross(SETS[1], 60, 150 * k) for k in (-1, 1)]; cells = [{(cx, cy) for k, cx, cy in SG if k == s} for s in (-1, 1)]
C.ok('the rings of 150 and \u2212150 volts pass through the squares where the law puts them', all(any(cx <= x <= cx + 8 for cx, cy in c if cy <= 60 <= cy + 8) for w, c in zip(want, cells) for x in w), want)
print('4. What a press does while the picture is drawn')
L2 = Lab('extras/showcase/FieldLab_beta_ver04.txt', 'FIELDLAB'); N = {}
for k in ('vxDraw', 'vxRings', 'vxLines', 'vxRender'): L2.wrap(k, lambda f, *a, k=k: N.__setitem__(k, N.get(k, 0) + 1) or f(*a))
def run2(ev): N.clear(); return L2.run(ev, tmax=55)
r = run2([K(1), K(33), K(42), K(47), K(20), E_]); C.ok('keys without a job do not stop the drawing; Esc does', not bad(r) and N['vxRender'] == 1, (bad(r), N))
r = run2([K(1), TAP(5, 8), K(33), K(30), P(0), K(33), K(33), K(33), K(33), K(33), K(33), K(33), K(33), K(33), E_]); C.ok('a tap on the band at the top does not either; Enter opens the menu, and the picture is then drawn again', not bad(r) and N['vxRender'] >= 2, (bad(r), N))
r = run([D(6), P(3), D(6), P(3), TAP(160, 60), D(6), P(5)]); C.ok('hiding and showing the lines, and the probe, do not work the rings out again', not bad(r) and DR['vxRings'] == 1 and DR['vxLines'] == 2, DR)
r = run([TAP(100, 116), D(3)]); C.ok('another size does', DR['vxRings'] == 2 and now(r)[0][2] == 2, DR)
r = run([K(33), K(42), TAP(100, 8), K(47)]); C.ok('keys and taps without a job draw nothing', not bad(r) and DR['vxDraw'] == 1, (bad(r), DR))
for w in ('Volt rings: ', 'Field lines: '): r = run2([K(1)] + [K(33)] * 12 + [E_]); C.ok('the progress line counts: ' + w.strip(), any(w in t for i in pages(r) for t in txt(r, i)), [txt(r, i)[-8:-6] for i in pages(r)][:3])
print('5. Charges: unusual uses')
Q0 = noL
r = run(Q0 + [D(1), D(2), D(1), D(2), D(1)]); C.ok('a seventh charge is refused in words', not bad(r) and len(now(r)) == 6 and 'Six charges is the most this page holds.' in last(r), last(r)[-8:])
def apart(ch): return all(math.hypot(a[0] - b[0], a[1] - b[1]) >= 14 + 2 * abs(a[2]) + 2 * abs(b[2]) - 1e-9 for i, a in enumerate(ch) for b in ch[:i])
C.ok('  and the six stand apart', apart(now(r)), now(r))
r = run(Q0 + [TAP(60, 60), D(1)]); C.ok('a new charge goes to the probe', (60, 60, 1) in now(r) and r.G['VXPX'] == -1, now(r))
r = run(Q0 + [TAP(100, 116), D(3), D(3), D(3)]); C.ok('Size goes 1, 2, 3 and round to 1', now(r)[0][2] == 1); r = run(Q0 + [TAP(220, 116), D(3)]); C.ok('  with the same sign', now(r)[1][2] == -2)
r = run(Q0 + [TAP(100, 116), K(50), K(50), K(50)]); C.ok('+ past 3 nC is refused in words', now(r)[0][2] == 3 and any('A charge is from 3 nC to' in t for t in last(r))); r = run(Q0 + [TAP(100, 116), K(45)]); C.ok('\u2212 from 1 nC passes over 0', now(r)[0][2] == -1)
r = run(Q0 + [TAP(100, 116), D(4), TAP(220, 116), D(4)]); C.ok('the last charge stays', now(r) == [(220, 116, -1)] and 'One charge has to stay on the page.' in last(r), (now(r), last(r)[-8:]))
for k, w in ((D(3), 'then Size.'), (D(4), 'then Delete.'), (K(50), 'pick it first.')): r = run(Q0 + [k]); C.ok('without a picked charge: ' + w, any(w in t for t in last(r)) and now(r) == SETS[1])
r = run(Q0 + [D(6), P(2)]); C.ok('Flip without a picked charge', any('then flip it.' in t for t in last(r))); r = run(Q0 + [TAP(100, 116), D(6), P(2)]); C.ok('Flip', now(r)[0][2] == -1)
r = run(Q0 + [TAP(100, 116 + 9)]); C.ok('a tap on the rim of a disc picks it, not the probe', r.G['VXSEL'] == 1); r = run(Q0 + [TAP(160, 17)]); C.ok('the probe at the top edge', not bad(r) and r.G['VXPY'] == 17)
r = run(Q0 + [D(6), P(0), D(6), P(1), P(0)]); C.ok('Esc in the two menus changes nothing', not bad(r) and now(r) == SETS[1])
L.p.G = dict(L.p.G); r = run(Q0 + [D(6), P(7)], end=()); C.ok('Quit gives the line for Home', r.ret and mi(r.ret) == 'FieldLab: 2 charges, net charge 0 nC; see FD_VALS', r.ret)
r = run(Q0 + [TAP(100, 116), D(4)]); C.ok('one charge: "1 charge"', mi(r.ret) == 'FieldLab: 1 charge, net charge \u22121 nC; see FD_VALS', r.ret)
r = run([TAP(100, 116), D(4)]); C.ok('a lone \u2212 charge: 12 lines come in', not bad(r) and r.G['VXN'] == 1)
f = L.p; run(Q0); C.ok('two charges cannot be put on each other', L.f('vxOK', 1, 215, 116) == 0 and L.f('vxOK', 1, 160, 60) == 1)
print('6. Help')
def hp(ev): r = run(Q0 + ev + [D(5), E_]); return next((t for i in pages(r) for t in txt(r, i)[:1] if ' help ' in t), '')
C.ok('help opens at the page about the screen in sight', 'help 1/4' in hp([]) and 'help 2/4' in hp([TAP(160, 60)]) and 'help 3/4' in hp([TAP(100, 116)]))
r = run(Q0 + [D(5), K(8), TAP(5, 5), K(7), K(7), K(7), K(8), K(8), K(8), K(8)]); t = [x for i in pages(r) for x in txt(r, i)[:1] if ' help ' in x]; C.ok('right, a tap and left turn the pages; the last one ends', not bad(r) and [int(x.split('help ')[1][0]) for x in t] == [1, 2, 3, 2, 1, 1, 2, 3, 4], (bad(r), t))
H = ' '.join(x for i in pages(r) for x in txt(r, i))
for w in ('or comes in from far away.', 'or stops where the push is 0.', 'Rings above 750 volts are left out', 'holds how many charges', '1 nC, E is about 89,900 N/C and V about 899.', 'It shows charges at rest'): C.ok('help says: ' + w, w in H)
r = L.run([K(1), E_], tmax=55); T = txt(r, pages(r)[0]); C.ok('the opening page says what to do first, and the version', any('Where does the electric field point?' in t for t in T) and 'beta ver04' in T, T[:3])
W = [w for w in ('chance', 'share') if re.search(r'\b%s' % w, H)]; C.ok('"probability" and "proportion", never "chance" or "share"', not W, W)
print('Round 127: the small faults of the Virtual Calculator check')
r = run([]); x, y, n = r.G['VXX'], r.G['VXY'], r.G['VXN']; r = run([TAP(x[0], y[0]), D(4)]); C.ok('Delete the first charge: the note says that the letters moved up', not bad(r) and has(r, 'Charge A was taken out; the letters after it moved up.') and r.G['VXN'] == n - 1, (bad(r), last(r)[-4:]))
r = run([TAP(x[-1], y[-1]), D(4)]); C.ok('Delete the last one: nothing moved up', not bad(r) and has(r, 'Charge %s was taken out.' % 'ABCDEFGH'[int(n) - 1]), (bad(r), last(r)[-4:]))
r = run([D(6), P(6), K(4), TAP(x[0], y[0]), D(6), P(6), K(4)]); H_ = [txt(r, i)[0] for i in pages(r) if 'help' in txt(r, i)[0]]; C.ok('Help in the menu opens at the page about the screen', not bad(r) and [re.search(r'help (\d)', h)[1] for h in H_] == ['1', '3'], (bad(r), H_))
L.lay.update(L2.lay); layout(L); C.end()
