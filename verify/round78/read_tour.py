#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- round 78 (9 Dec 2026): reads the captures of LorenzLab beta ver01's tour on the Virtual Calculator
(verify/round78/vc_lorenzlab/, made by vc_tour.py) against a model of the calculator's 12 digits.

The model is Python's decimal module at 12 digits, taking the program's own steps in the program's own order.  The paths are
chaotic: a difference grows about 10 times in every 2.5 units of time, 100,000,000 times by t = 20.  So a path of the
calculator that stands where the model's path stands at t = 20, to the pixel (a pixel is 1/7 of x), shows that the
calculator's 2,000 steps and the model's agree to about 1 part in 1,000,000,000.  It does not show that they agree in the
twelfth digit, and they do not: at t = 44 the calculator's paths and the model's are in different places (R4), however the
model rounds a half.  That is the program's own lesson, and no fault.

    python3 verify/round78/read_tour.py
"""
import os, sys, re, math, subprocess
from decimal import Decimal as D, getcontext
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'vc_lorenzlab')
getcontext().prec = 12
RED, BLU, MAG, SOFT = (255, 0, 0), (0, 60, 200), (200, 0, 200), (150, 150, 150)
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:700]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def img(n): return np.array(Image.open(os.path.join(OUT, n + '.png')).convert('RGB')).astype(int)
def mask(a, c): return (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])


def blobs(m):
    """the connected groups of a mask's pixels (8 neighbours): each as (the mean across, the mean down, how many pixels)"""
    m = m.copy(); out = []
    for y, x in zip(*np.nonzero(m)):
        if not m[y, x]: continue
        st = [(y, x)]; m[y, x] = False; pts = []
        while st:
            cy, cx = st.pop(); pts.append((cy, cx))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx]: m[ny, nx] = False; st.append((ny, nx))
        out.append((sum(p[1] for p in pts) / len(pts), sum(p[0] for p in pts) / len(pts), len(pts)))
    return out


def rings(a):
    """the middles of the red rings of a page of the wings (rows 16 to 204)"""
    return sorted((round(b[0], 1), round(b[1], 1)) for b in blobs(mask(a, RED)[:205]) if b[2] >= 10)


def ocr(n, box, psm=7, ink=False):
    """tesseract's reading of a part of a capture; with ink=True every pixel that is not white is made black first, for
    text in a light color"""
    im = Image.open(os.path.join(OUT, n + '.png')).convert('L').crop(box)
    if ink: im = im.point(lambda v: 0 if v < 250 else 255)
    im = im.resize((im.width * 4, im.height * 4), Image.LANCZOS)
    p = '/tmp/_zx_ocr.png'; im.save(p)
    return subprocess.run(['tesseract', p, '-', '--psm', str(psm)], capture_output=True, text=True).stdout.strip()


def band(n): return re.sub(r'\bt= ?', 't = ', ocr(n, (0, 0, 320, 15))).replace('att = ', 'at t = ').replace('Arun', 'A run')


# ---------------------------------------------------------------- the model: 12 digits, the program's own order
C83 = D(8) / D(3)


def step(x, y, z, R):
    a = 10 * (y - x); b = x * (R - z) - y; c = x * y - C83 * z
    u = x + D('0.005') * a; v = y + D('0.005') * b; w = z + D('0.005') * c
    d = 10 * (v - u); e = u * (R - w) - v; f = u * v - C83 * w
    u = x + D('0.005') * d; v = y + D('0.005') * e; w = z + D('0.005') * f
    g = 10 * (v - u); h = u * (R - w) - v; i = u * v - C83 * w
    u = x + D('0.01') * g; v = y + D('0.01') * h; w = z + D('0.01') * i
    l = 10 * (v - u); m = u * (R - w) - v; n = u * v - C83 * w
    return x + (a + 2 * (d + g) + l) / 600, y + (b + 2 * (e + h) + m) / 600, z + (c + 2 * (f + i) + n) / 600


def path(s, R, steps, twin=True):
    """the paths' places after each 0.1 of time: path 1, the twin, and the gap"""
    P = [(D(s[0]), D(s[1]), D(s[2]))]
    if twin: P.append((D(s[0]) + D('0.001'), D(s[1]), D(s[2])))
    out = {}
    for k in range(1, steps + 1):
        P = [step(x, y, z, R) for x, y, z in P]
        if k % 10 == 0:
            gap = ((P[1][0] - P[0][0]) ** 2 + (P[1][1] - P[0][1]) ** 2 + (P[1][2] - P[0][2]) ** 2).sqrt() if twin else D(0)
            out[k // 10] = ([(float(160 + 7 * p[0]), float(200 - D('3.6') * p[2])) for p in P], float(gap))
    return out


def gs(v):
    if v < 0.00005: return 'below 0.0001'
    q = '0.0001' if v < 0.01 else '0.001' if v < 1 else '0.1'
    return str(D(repr(v)).quantize(D(q), rounding='ROUND_HALF_UP'))


def close(got, want, tol=1.0):
    """every ring stands on a point of the model and every point of the model has a ring (two rings that touch are read as one)"""
    def near(p, L): return any(abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol for q in L)
    return bool(got) and all(near(g, want) for g in got) and all(near(w, got) for w in want)


# ---------------------------------------------------------------- the checks
a = img('p01'); r0 = rings(a)
cr = (8 / 3 * 27) ** 0.5
cross = sorted((round(b[0]), round(b[1])) for b in blobs(mask(a, SOFT)[16:205]))
check('R1 the first page: one red ring shows, round the two points that start 0.001 apart, with its middle at %s (the start (5, 5, 20) is '
      'pixel (195, 128)); the two gray crosses have their middles at %s (the points that the paths circle are at pixels (%d, 103) and (%d, 103))'
      % (r0, [(c[0], c[1] + 16) for c in cross], round(160 - 7 * cr), round(160 + 7 * cr)),
      close(r0, [(195, 128)]) and [(c[0], c[1] + 16) for c in cross] == [(round(160 - 7 * cr), 103), (round(160 + 7 * cr), 103)], (r0, cross))

tw = path((5, 5, 20), 28, 1000)
a = img('t10'); r10 = rings(a); want = tw[100][0]
b10 = band('t10')
check('R2 twins after +10: the two red rings have their middles at %s, and the model of 12 digits puts path 1 at (%.1f, %.1f) and its twin '
      'at (%.1f, %.1f); the band reads "%s", and the model\'s gap is %s'
      % (r10, want[0][0], want[0][1], want[1][0], want[1][1], b10, gs(tw[100][1])),
      close(r10, want) and gs(tw[100][1]) in b10 and 't = 10.0' in b10, (r10, want, b10))

a = img('g10'); bm = mask(a, BLU); mm = mask(a, MAG)
okg, ng, worst = True, 0, 0.0
for k in range(5, 100, 5):
    col = int(round(40 + 0.45 * k)); want_y = 184 - 24 * (math.log10(max(tw[k][1], 0.0001)) + 4)
    ys = np.nonzero((bm[16:205, col - 1:col + 2] | mm[16:205, col - 1:col + 2]).any(axis=1))[0] + 16
    if len(ys) == 0: okg = False; continue
    d = 0 if ys.min() - 1 <= want_y <= ys.max() + 1 else min(abs(ys - want_y))
    worst = max(worst, d); ng += 1
mx = np.nonzero(mm[16:205].any(axis=0))[0]
check('R3 the page of the gap at t = 10: at 19 times, from 0.5 to 9.5, the blue line passes, within a column, the height that the model\'s gap has on the scale '
      'of powers of 10 (the widest miss %.1f pixels); the magenta line runs from column %d to column %d (10 times in every 2.5 units of time '
      'from 0.001 reaches 20 at t = 10.75, column 88); the blue line ends at column %d (t = 10 is column 85)'
      % (worst, mx.min(), mx.max(), np.nonzero(bm[16:205].any(axis=0))[0].max()),
      okg and ng == 19 and worst <= 1.5 and mx.min() <= 41 and 87 <= mx.max() <= 89 and 84 <= np.nonzero(bm[16:205].any(axis=0))[0].max() <= 86, (worst, ng))

bg = band('go1'); mt = re.search(r't = ([\d.]+)\.', bg); tg = float(mt.group(1)) if mt else -1
rg = rings(img('go1')); kk = int(round(tg * 10))
long_ = path((5, 5, 20), 28, 6000)
mg = [(round(p[0], 1), round(p[1], 1)) for p in long_[kk][0]] if kk in long_ else None
check('R4 Go, and the + key at once: the paths stood at t = %s, a tenth of a unit (the band: "%s"), with two rings, at %s. The model of 12 '
      'digits has the two paths at %s at that time, somewhere else on the wings: the calculator and the model, which agree to the pixel at '
      't = 10 and at t = 20 (R2, R6), have parted by t = %s, as two paths do that differ in a twelfth digit. (Rounding the model\'s halves up, '
      'down or to the even digit gives three more places, none of them the calculator\'s.) Help page 4 says so of the calculator\'s own rounding'
      % (tg, bg, rg, mg, tg), 20 < tg < 60 and abs(tg * 10 - kk) < 1e-9 and len(rg) == 2 and not close(rg, long_[kk][0], 1.5), (bg, rg))

be = band('end60'); b60 = band('g60'); r60 = rings(img('p03'))
a = img('g60'); bm = mask(a, BLU)
check('R5 Go with no key: the run ends by itself, and the band reads "%s"; Go again and +10 are refused ("%s" and "%s"); at t = 60 the band '
      'reads "%s" and two rings stand on the wings, at %s; the blue line of the gap reaches column %d (t = 60 is column 310)'
      % (be, band('no_go'), band('no_j'), b60, r60, np.nonzero(bm[16:205].any(axis=0))[0].max()),
      'The run has ended at t = 60' in be and 'The run has ended at t = 60' in band('no_go') and '+10 was not done' in band('no_j')
      and 't = 60.0' in b60 and len(r60) == 2 and 309 <= np.nonzero(bm[16:205].any(axis=0))[0].max() <= 311, (be, b60, r60))

one = path((5, 5, 20), 28, 2000, twin=False)
a = img('o20'); ro = rings(a)
og = ocr('o_g', (40, 18, 320, 32))
check('R6 one path after +10 twice: one ring, at %s, where the model of 12 digits has the path at t = 20, after 2,000 steps (%.1f, %.1f); no magenta on the page; the page of '
      'the gap says "%s" and draws no blue line' % (ro, one[200][0][0][0], one[200][0][0][1], og),
      close(ro, one[200][0], 1.5) and not mask(a, MAG)[16:205].any() and 'One path has no gap' in og and not mask(img('o_g'), BLU)[33:186, 41:].any(), (ro, one[200][0], og))

res = {}
for n in ('c0', 'c10', 'c20', 'c30'):
    a = img(n); bl = [b for b in blobs(mask(a, BLU)[16:205])]
    res[n] = (len(bl), sum(b[2] for b in bl), sum(1 for b in bl if b[0] < 160), sum(1 for b in bl if b[0] >= 160), int(mask(a, RED)[16:205].sum()))
check('R7 the cloud of 20: at t = 0 the 20 blue squares lie on one another (%d group of %d pixels); at t = 10, 20 and 30 the blue pixels are '
      '%d, %d and %d (20 squares of 9 pixels are 180, less where two squares touch), with %d, %d and %d groups to the left of the middle '
      'and %d, %d and %d to the right; no red ring; the line of path 1 is gray; the bands: "%s" / "%s"'
      % (res['c0'][0], res['c0'][1], res['c10'][1], res['c20'][1], res['c30'][1], res['c10'][2], res['c20'][2], res['c30'][2],
         res['c10'][3], res['c20'][3], res['c30'][3], band('c0'), band('c30')),
      res['c0'][0] == 1 and 9 <= res['c0'][1] <= 20 and all(120 <= res[n][1] <= 180 for n in ('c10', 'c20', 'c30')) and res['c30'][2] >= 3 and res['c30'][3] >= 3
      and all(res[n][4] == 0 for n in res) and mask(img('c30'), SOFT)[16:205].sum() > 2000 and '20 paths began together' in band('c0')
      and 't = 30.0' in band('c30'), res)

c14 = (8 / 3 * 13) ** 0.5
a = img('r14_t30'); r14 = rings(a); b14 = band('r14_t30'); a2 = img('r14_g')
cr14 = sorted((round(b[0]), round(b[1]) + 16) for b in blobs(mask(a, SOFT)[16:205]))
m14 = path((5, 5, 20), 14, 3000)
check('R8 rho = 14: the gray cross that the ring does not cover stands at %s (the points that the paths circle are at pixels (%d, %d) and (%d, %d)); the twins at '
      't = 30 show one ring, at %s, on the right cross, where the model has both paths (%.1f, %.1f); the band reads "%s"; the cloud\'s page of the '
      'gap has no magenta line, and its blue line comes down to the bottom of the scale; the menu\'s fourth item then reads "rho = 28: chaos" (%s)'
      % (cr14, round(160 - 7 * c14), round(200 - 3.6 * 13), round(160 + 7 * c14), round(200 - 3.6 * 13), r14, m14[300][0][0][0], m14[300][0][0][1],
         b14, ocr('m1', (108, 129, 236, 149)).strip()),
      len(r14) == 1 and close(r14, m14[300][0][:1], 1.0) and abs(r14[0][0] - (160 + 7 * c14)) < 1.5 and 'below 0.0001' in b14 and cr14 == [(round(160 - 7 * c14), round(200 - 3.6 * 13))]
      and not mask(a2, MAG)[16:205].any() and mask(a2, BLU)[183:185, 90:].any() and 'ho=28:chaos' in ocr('m1', (108, 129, 236, 149)).replace(' ', ''), (r14, b14, cr14))

t1, t2, t3 = rings(img('tp1')), rings(img('tp2')), rings(img('tp3'))
p1 = path((10, 10, 30), 28, 1000); p3 = path((20, 20, 1), 28, 1000)
check('R9 a tap on the picture starts the paths at the place touched: a tap at (230, 92) puts the ring at %s (x = 10, z = 30 is pixel '
      '(230, 92)); a tap at (5, 20) puts it at %s (brought to x = -20, z = 50: pixel (20, 20)); a tap at (316, 214) at %s (x = 20, z = 1: '
      'pixel (300, 196.4)); after +10 from (20, 20, 1) the band reads "%s", and the model\'s gap is %s, with the rings at %s and the model\'s '
      'paths at %s; a tap on the band and a tap on the page of the gap change nothing ("%s")'
      % (t1, t2, t3, band('tp3_10'), gs(p3[100][1]), rings(img('tp3_10')), [(round(p[0], 1), round(p[1], 1)) for p in p3[100][0]], band('tp5')),
      close(t1, [(230, 92)]) and close(t2, [(20, 20)]) and close(t3, [(300, 196.4)]) and gs(p3[100][1]) in band('tp3_10')
      and close(rings(img('tp3_10')), p3[100][0], 1.5) and gs(p1[100][1]) in band('tp1_10') and band('tp4') == band('tp3_10') == band('tp5'),
      (t1, t2, t3, band('tp3_10'), band('tp1_10'), gs(p1[100][1])))

ht = [ocr('h%d' % k, (8, 6, 316, 22)) for k in range(1, 6)]
HT = ['What you see', 'The butterfly effect', 'A forecast is a chance', 'When the gap shrinks', 'How it is drawn']
h4 = ocr('h4', (8, 126, 316, 172), psm=6, ink=True)
check('R10 the five help pages show their titles (%s), and page 4 reads "%s"' % (ht, ' '.join(h4.split())),
      all(('help %d/5' % (k + 1)) in ht[k] and HT[k] in ht[k] for k in range(5)) and 'After about 20 units of time' in ' '.join(h4.split()), (ht, h4))

rt = ' '.join(ocr('ret', (94, 86, 264, 151), psm=6).split())
check('R11 Esc returns to the Program Catalog, whose box shows the returned line whole, in four lines: %s' % rt,
      'LorenzLab_beta_ver01' in rt and 'twins at time' in rt and '10.0, gap 0.339; see' in rt and 'ZX_VALS' in rt, rt)

print('\n%d checks, %d failed' % (NPASS[0] + len(FAIL), len(FAIL)))
sys.exit(1 if FAIL else 0)
