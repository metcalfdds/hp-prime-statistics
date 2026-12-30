"""test_SpatterLab.py -- the four-point standard (verify/standard/README.md) for SpatterLab. References: the flight of each drop solved here step by step from its launch; the crossing by numpy.linalg.lstsq; the strings by trigonometry."""
import numpy as np
from kit_number import *
L = Lab('extras/showcase/SpatterLab_beta_ver05.txt', 'SPATTERLAB'); D = S; E_ = K(4); DR = {}
for k in ('sxDraw', 'sxOneDraw'): L.wrap(k, lambda f, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or f(*a))
def run(ev, end=(E_,), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=50, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
fl = lambda G, k: np.array([float(x) for x in G[k]])
print('1. The stains, the lines and the strings')
def pose(seed, sx, sy, h, gr, er, hide=0, view=1):
    L.fresh(seed=seed, init='sxInit'); G = L.p.G; G.update(SXSX=sx, SXSY=sy, SXH=h, SXGRAV=gr, SXERR=er, SXHIDE=hide, SXVIEW=view); L.f('sxCalc'); L.f('sxEst'); L.f('sxVals'); return G
def land(h, d, v, T):
    "the tangent of the angle at which a drop hits the floor: launched h cm up at v cm/s with the slope T, by its speed at the time that it has gone d cm"
    c = v / (1 + T * T) ** .5; t = d / c; vy = T * c - 980.665 * t; return h + T * c * t - 490.3325 * t * t, -vy / c
q = []; n = 0; hi = []
for s in range(1, 7):
    for sx, sy, h, gr, er in ((160, 116, 60, 0, 0), (160, 116, 60, 1, 0), (60, 60, 20, 1, 0), (280, 190, 120, 0, 0), (100, 150, 10, 1, 1), (200, 80, 45, 0, 1), (160, 116, 100, 1, 1)):
        G = pose(s, sx, sy, h, gr, er); x, y = fl(G, 'SXSTX'), fl(G, 'SXSTY'); d = np.hypot(x - sx, y - sy) / 2; u = np.c_[x - sx, y - sy] / (2 * d[:, None]); A = []; n += 1
        for i in range(10):
            if gr: z, ta = land(h, d[i], 100 * float(G['SXSP'][i]), float(G['SXTT'][i])); q += [(s, i, 'lands', z)] if abs(z) > 1e-6 else []
            else: ta = h / d[i]
            A.append(math.atan(ta))
        wl = np.sin(A)
        if er: wl = np.minimum(1, wl * (1 + fl(G, 'SXER'))); a = np.radians(fl(G, 'SXED')); u = np.c_[u[:, 0] * np.cos(a) - u[:, 1] * np.sin(a), u[:, 0] * np.sin(a) + u[:, 1] * np.cos(a)]
        if abs(fl(G, 'SXWL') - wl).max() > 1e-9 or abs(fl(G, 'SXUX') - u[:, 0]).max() > 1e-9: q.append((s, sx, h, gr, er, 'stains')); continue
        use = wl <= .95
        if use.sum() < 2: q += [(s, 'use')] if G['SXCN'] else []; continue
        M = np.c_[u[:, 1], -u[:, 0]][use]; w = M[:, 0] * x[use] + M[:, 1] * y[use]; c = np.linalg.lstsq(M, w, rcond=None)[0]
        if not (0 <= c[0] <= 319 and 16 <= c[1] <= 217): q += [(s, 'off')] if G['SXCN'] else []; continue
        H = np.hypot(x[use] - c[0], y[use] - c[1]) / 2 * np.tan(np.arcsin(wl[use]))
        if not G['SXCN'] or max(abs(float(G['SXCX']) - c[0]), abs(float(G['SXCY']) - c[1]), abs(float(G['SXHM']) - H.mean()), abs(float(G['SXHLO']) - H.min()), abs(float(G['SXHHI']) - H.max())) > 1e-6: q.append((s, sx, h, gr, er, 'strings')); continue
        if not gr and not er and abs(H - h).max() > 1e-6: q.append('straight')
        if gr and not er: t = d[use] / (100 * fl(G, 'SXSP')[use] / np.sqrt(1 + fl(G, 'SXTT')[use] ** 2)); q += ['pull'] if abs(H - h - 490.3325 * t * t).max() > 1e-6 else []
        L.p.G['SXVIEW'] = 2; T = L.draw('sxSide'); dv = half(float(G['SXHM']) - h, 1); w = ['mean ' + fx(half(H.mean(), 1), 1), 'low ' + fx(half(H.min(), 1), 1), 'high ' + fx(half(H.max(), 1), 1), '%d cm up' % h] + (['The same', 'height'] if dv == 0 else ['Too high' if dv > 0 else 'Too low', 'by %s cm' % fx(abs(dv), 1)]); q += [(s, e, T) for e in w if e not in T]
        L.p.G['SXVIEW'] = 1; T = L.draw('sxFloor'); pos = lambda a, b: '(%s, %s)' % (fx(half(a / 2, 1), 1), fx(half((216 - b) / 2, 1), 1)); w = 'Lines cross at %s, source at %s cm.' % (pos(*c), pos(sx, sy)); q += [] if w in T else [(w, T)]
C.ok('%d patterns: every stain, the crossing, every string, the two pages' % n, not q, q[:2])
print('2. The hidden source')
r = run([D(6), P(4)]); v = [float(x) for x in r.G['SX_VALS']]; C.ok('a hidden source is not in the words of the end, nor in SX_VALS', not bad(r) and 'source hidden' in r.ret and 'cm up' not in r.ret and v[:4] == [10, -1, -1, -1], (r.ret, v)); C.ok('the note about New', has(r, 'The source is hidden.  Tap New to put it in a new place.'))
r = run([D(6), P(4), D(4), D(2), D(6), P(4)]); C.ok('nor on a page before it is shown; and Show brings it back', not find(r, 'cm up.  Touch') and has(r, 'hidden') and r.G['SXHIDE'] == 0 and 'source %d cm up' % r.G['SXH'] in r.ret, r.ret)
for nm, ev in (('a finger', [TAP(100, 100)]), ('the + key', [K(50)]), ('the height form', [D(6), P(5)])): r = run([D(6), P(4)] + ev); C.ok('a hidden source does not move by %s, and the page says so' % nm, 'The source is hidden, so it does not move.  Menu shows it.' in last(r) and r.G['SXH'] == 60, last(r)[:2])
r = run([]); C.ok('a source in sight is in both', r.ret == 'SpatterLab: 10 stains, source 60 cm up, strings 60.0 cm; see SX_VALS' and [float(x) for x in r.G['SX_VALS'][:4]] == [10, 80, 50, 60], r.ret)
print('3. What is on, one stain, the forms and the keys')
r = run([D(6), P(2), D(6), P(3), D(2)]); T = last(r); C.ok('both pages say that gravity and measuring error are on', not bad(r) and has(r, 'Gravity is on.', 'Measuring error is on.') and all(x in T for x in ('Gravity', 'is on.', 'Error is on.')), T); r = run([D(2)]); C.ok('and nothing when they are off', not find(r, 'is on.'))
q = []
for a in range(10, 91):
    L.p.icons = []; L.p.G['SXANG'] = a; T = L.draw('sxOneDraw'); s_ = math.sin(math.radians(a)); pic = min((10, 20, 30, 45, 60, 90), key=lambda b: (abs(b - a), b)); w = ['Width W = 4.0 mm, length L = %s mm' % fx(half(4 / s_, 1), 1), 'W / L = %s, the sine of %d degrees' % (fx(half(s_, 3), 3), a)]; q += [(a, x, T) for x in w if x not in T]; q += [] if L.p.icons == ['sxP%d' % pic] else [(a, L.p.icons)]
C.ok('one stain at 81 angles: length, W / L and the nearest painted stain', not q, q[:2])
r = run([D(3), TAP(20, 100), TAP(319, 100), K(45), D(5), E_, K(4)]); C.ok('the finger tilts from 10 to 90 degrees, \u2212 takes 5, and Help opens at page 2 and comes back', not bad(r) and has(r, 'the sine of 10 degrees', 'the sine of 90 degrees', 'help 2/5') and r.G['SXANG'] == 85, r.G['SXANG']); r = run([D(3), K(33), D(1), D(3), D(6)]); C.ok('there a key without a job draws nothing', not bad(r) and DR['sxOneDraw'] == 1, DR)
for v, w in ((9, 'from 10 to 120'), (121, 'from 10 to 120'), (-1E99, 'from 10 to 120'), (50.5, 'a whole number of cm')): r = run([D(6), P(5), F(v)]); C.ok('a height of %s is refused in words' % v, not bad(r) and any('not changed' in x and w in x for x in last(r)) and r.G['SXH'] == 60, last(r)[:2])
r = run([D(6), P(5), F(120), K(50)]); C.ok('120 cm is taken, and + stops there with a sentence', r.G['SXH'] == 120 and 'The source cannot go above 120 cm, so it was not moved.' in last(r)); r = run([D(6), P(5), F(10), K(45)]); C.ok('10 cm too', r.G['SXH'] == 10 and 'The source cannot go below 10 cm, so it was not moved.' in last(r)); r = run([D(6), P(5), CANCEL]); C.ok('the form, left with Esc: nothing changed', not bad(r) and r.G['SXH'] == 60)
r = run([TAP(100, 100), D(2), TAP(100, 104)]); C.ok('a finger moves the source, and from the side its height', (r.G['SXSX'], r.G['SXSY'], r.G['SXH']) == (100, 100, 100)); r = run([K(33), K(47), TAP(100, 5)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR['sxDraw'] == 1, DR)
print('4. Help, the end and the words')
for ev, p in (([], 1), ([D(2)], 3)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/5' % p))
r = run([D(5)] + [K(8)] * 4 + [K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/5', ' '.join(txt(r, i)[0] for i in pages(r))) == list('123454')); C.ok('help 4: 24 at most; \u22121 while hidden; the opening page: what to do', has(r, 'half long, but 24 at most', 'Drag the red ring, the starting point of the drops, and', 'not validated for forensic or legal use') and find(r, 'while hidden'))
layout(L); C.end()
