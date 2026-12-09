#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- round 77 (9 Dec 2026): reads the captures of ChaosLab beta ver01's tour on the Virtual Calculator
(verify/round77/vc_chaoslab/) and checks each picture against the geometry of its rule, pixel by pixel.

The calculator's random numbers are HP's own, so no capture can be compared with the PC harness's picture.  What can be
checked is what the game's rule says about every point, whatever numbers were drawn:
  - a point is colored for the corner that came up, and it must lie in the small copy of the figure at that corner
    (the half-size triangle, the quarter of the square, the small pentagon, the small hexagon, the third-size square);
  - the triangle's middle and the carpet's middle ninth stay empty; the square with the jump halfway has no empty cell,
    and the square with no corner twice has many;
  - the fern stays inside its bounds, and its stem is one row of pixels;
  - on the page of the shares, each bar's top is near its black line, which stands at the chance;
  - the bands that tesseract read during the tour count the points as the keys that were pressed say.

    python3 verify/round77/read_tour.py > verify/round77/read_tour_output.txt
"""
import math, os, re, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'vc_chaoslab')
BLU, MAG, GRN, ORNG, TEAL, PURP, BRWN, GRAY = (0, 60, 200), (200, 0, 200), (0, 140, 60), (255, 69, 0), (0, 140, 160), (110, 0, 200), (140, 90, 0), (90, 90, 90)
COL8 = [BLU, MAG, GRN, ORNG, TEAL, PURP, BRWN, GRAY]
FCOL = [ORNG, GRN, BLU, MAG]
WARM, BLACK = (180, 180, 180), (0, 0, 0)
SQ = [(76, 28), (244, 28), (244, 196), (76, 196)]
CARPET = [(76, 28), (160, 28), (244, 28), (244, 112), (244, 196), (160, 196), (76, 196), (76, 112)]
FAIL, NPASS = [], [0]


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:600]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def rnd(x): return float(math.floor(x + 0.5))
def poly(n, cx, cy, r): return [(rnd(cx + r * math.cos(2 * math.pi * k / n - math.pi / 2)), rnd(cy + r * math.sin(2 * math.pi * k / n - math.pi / 2))) for k in range(n)]
def img(name): return Image.open(os.path.join(D, name + '.png')).convert('RGB')


def points(im, corners, colors):
    """the colored pixels of the picture's part of a page, 16 to 203 down, as {color index: [(x, y)]}, without the corners' discs"""
    out = {k: [] for k in range(len(colors))}
    px = im.load()
    for y in range(16, 204):
        for x in range(320):
            c = px[x, y]
            if c in colors and all(math.hypot(x - cx, y - cy) > 9.5 for cx, cy in corners):
                out[colors.index(c)].append((x, y))
    return out


def seg_dist(p, a, b):
    t = max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)))
    return math.hypot(p[0] - a[0] - t * (b[0] - a[0]), p[1] - a[1] - t * (b[1] - a[1]))


def outside(p, pg):
    """how far the point lies outside the convex figure pg (corners in order round it); 0 when it is inside"""
    n = len(pg)
    s = [(pg[(k + 1) % n][0] - pg[k][0]) * (p[1] - pg[k][1]) - (pg[(k + 1) % n][1] - pg[k][1]) * (p[0] - pg[k][0]) for k in range(n)]
    if all(v >= 0 for v in s) or all(v <= 0 for v in s): return 0.0
    return min(seg_dist(p, pg[k], pg[(k + 1) % n]) for k in range(n))


def in_copies(name, corners, r, hull=None, tol=1.5):
    """every colored pixel lies within tol pixels of the small copy at its own corner; returns (pixels, the worst miss)"""
    im = img(name); hull = hull or corners
    pts = points(im, corners, COL8[:len(corners)])
    worst, n = 0.0, 0
    for k, lst in pts.items():
        cp = [(corners[k][0] + (1 - r) * (x - corners[k][0]), corners[k][1] + (1 - r) * (y - corners[k][1])) for x, y in hull]
        for p in lst:
            worst = max(worst, outside(p, cp)); n += 1
    return pts, n, worst


LOGS = {}
for ln in open(os.path.join(D, 'tour_log.txt'), encoding='utf-8'):
    m = re.match(r'(\d\d:\d\d:\d\d)  (\S+)  (.*) \| band: (.*)$', ln.rstrip('\n'))
    if m: LOGS[m.group(2)] = (m.group(1), m.group(3), m.group(4))
print('read_tour.py: %d captures in the log, from %s to %s' % (len(LOGS), min(v[0] for v in LOGS.values()), max(v[0] for v in LOGS.values())))

# ---- the bands that tesseract read ----
want = {'p01': 'TriangleSoftkeyStepmakesonemove', 't3003': 'Triangle3003pointsAfingerdragsacorner',
        'sh1': '3003pointsBarsaresharesandblacklinesarechances', 'sh2': '3104pointsBarsaresharesandblacklinesarechances',
        'd1': 'Triangle150pointsAfingerdragsacorner', 'd2': 'Triangle1000pointsAfingerdragsacorner', 'd3': 'Triangle3000pointsAfingerdragsacorner',
        'n1': 'Putafingeronacorneradiscwithalettertodragit', 'p03': 'TriangleSoftkeyStepmakesonemove',
        'r2': 'Square3001pointsAfingerdragsacorner', 'r3': 'Squarenocornertwice3001pointsAfingerdragsacorner',
        'r4': 'Pentagon3001pointsAfingerdragsacorner', 'r5': 'Hexagon3001pointsAfingerdragsacorner', 'r6': 'Carpet6001pointsAfingerdragsacorner',
        'r7': 'Fern6001pointsEachcolorisoneofitsfourmoves', 'n2': 'ThefernhasnocornerstodragSoftkeyRulehastheotherrules',
        'n3': 'Thefernsfourmoveskeeptheirownchancessonothingchanged', 'r8_0': 'YourownruleSoftkeyStepmakesonemove',
        'r8': 'Yourownrule3000pointsAfingerdragsacorner', 'l1': 'Triangle3001pointsCornerAschanceis12',
        'b1': 'Triangle1000pointsCornerAschanceis12', 'p05': 'TriangleSoftkeyStepmakesonemove',
        'c20000': 'Triangle20000pointsAfingerdragsacorner', 'c_no': 'Thepictureholds20000pointsatmostsononewereadded',
        'c_sh': '20000pointsBarsaresharesandblacklinesarechances'}
badb = [(k, LOGS.get(k, ('', '', ''))[2]) for k, v in want.items() if LOGS.get(k, ('', '', ''))[2] != v]
steps = [LOGS[k][2] for k in ('s1', 's2', 's3', 's4', 'r2_s', 'r3_s', 'r4_s', 'r5_s', 'r6_s', 'r7_s', 'l_s')]
oks = (all(re.fullmatch(r'Move%dcorner[ABC]cameupItschancewas13' % n, s) for n, s in zip((1, 2, 3, 3004), steps[:4]))
       and re.fullmatch(r'Move1corner[A-D]cameupItschancewas14', steps[4]) and re.fullmatch(r'Move1corner[A-D]cameupItschancewas14', steps[5])
       and re.fullmatch(r'Move1corner[A-E]cameupItschancewas15', steps[6]) and re.fullmatch(r'Move1corner[A-F]cameupItschancewas16', steps[7])
       and re.fullmatch(r'Move1corner[A-H]cameupItschancewas18', steps[8]) and re.fullmatch(r'Move1rule[1-4]oftheferncameupItschancewas0(01|85|07)', steps[9])
       and re.fullmatch(r'Move1corner(AcameupItschancewas12|[BC]cameupItschancewas14)', steps[10]))
check('R1 the bands that tesseract read on %d pages count the points as the keys that were pressed say (3 Steps and 3 times +1,000 make 3,003; a '
      'dragged corner shows 150 points while the finger is down and 1,000 when it lifts; 20 times +1,000 make 20,000, and one more is refused), '
      'and each Step names a corner of its figure and that corner\'s chance: 1/3, 1/4, 1/5, 1/6 and 1/8 with equal chances, the fern\'s own, '
      'and 1/2 or 1/4 with corner A of the triangle loaded' % len(want), not badb and bool(oks), (badb[:4], steps))

# ---- the triangle ----
TRI = poly(3, 160, 138, 112)
res = {}
for nm, cn in (('t3003', TRI), ('c20000', TRI), ('l1', TRI), ('d2', [(220.0, 70.0)] + TRI[1:]), ('d3', [(220.0, 70.0)] + TRI[1:])):
    pts, n, worst = in_copies(nm, cn, 0.5)
    mid = [(cn[0][0] + cn[1][0]) / 2, (cn[0][1] + cn[1][1]) / 2], [(cn[1][0] + cn[2][0]) / 2, (cn[1][1] + cn[2][1]) / 2], [(cn[2][0] + cn[0][0]) / 2, (cn[2][1] + cn[0][1]) / 2]
    cen = (sum(c[0] for c in cn) / 3, sum(c[1] for c in cn) / 3)
    hole = [(cen[0] + 0.9 * (x - cen[0]), cen[1] + 0.9 * (y - cen[1])) for x, y in mid]
    inmid = sum(1 for lst in pts.values() for p in lst if outside(p, hole) == 0 and min(seg_dist(p, hole[k], hole[(k + 1) % 3]) for k in range(3)) > 1.5)
    res[nm] = (n, round(worst, 2), inmid, [len(pts[k]) for k in range(3)])
check('R2 the triangle, on five captures (3,003 points; 20,000 points; corner A loaded; corner A dragged to (220, 70), at 1,000 and at 3,000 '
      'points): every colored pixel lies in the half-size triangle at the corner of its color, within 1.5 pixels, and none lies in the '
      'middle; pixels, the worst miss, pixels in the middle, and the pixels of each color: %s' % res,
      all(v[1] <= 1.5 and v[2] == 0 and v[0] > 300 and min(v[3]) > 50 for v in res.values()) and res['c20000'][0] > 4000
      and res['l1'][3][0] > res['l1'][3][1] and res['l1'][3][0] > res['l1'][3][2], res)

# ---- the two squares ----
r2, n2, w2 = in_copies('r2', SQ, 0.5); r3, n3, w3 = in_copies('r3', SQ, 0.5)
cells2 = set((int((x - 76) / 21), int((y - 28) / 21)) for lst in r2.values() for x, y in lst if 76 <= x < 244 and 28 <= y < 196)
cells3 = set((int((x - 76) / 10.5), int((y - 28) / 10.5)) for lst in r3.values() for x, y in lst if 76 <= x < 244 and 28 <= y < 196)
check('R3 the two squares at 3,001 points: every colored pixel lies in the quarter of the square at the corner of its color (worst miss %.2f '
      'and %.2f pixels); with the jump halfway all %d of the 64 cells of an 8 by 8 grid hold a point (%s pixels); with no corner twice %d of '
      'the 256 cells of a 16 by 16 grid are empty (%s pixels)' % (w2, w3, len(cells2), n2, 256 - len(cells3), n3),
      w2 <= 1.5 and w3 <= 1.5 and len(cells2) == 64 and 256 - len(cells3) >= 60 and n2 > 2000 and n3 > 1000, (w2, w3, len(cells2), len(cells3)))

# ---- the pentagon, the hexagon, the figure of 7 corners, the carpet ----
PEN, HEX, HEP = poly(5, 160, 114, 86), poly(6, 160, 110, 86), poly(7, 160, 110, 86)
r4, n4, w4 = in_copies('r4', PEN, 0.618); r5, n5, w5 = in_copies('r5', HEX, 2 / 3); r8, n8, w8 = in_copies('r8', HEP, 0.7)
hull = [CARPET[0], CARPET[2], CARPET[4], CARPET[6]]
r6, n6, w6 = in_copies('r6', CARPET, 2 / 3, hull=hull)
midc = sum(1 for lst in r6.values() for x, y in lst if 133.5 < x < 186.5 and 85.5 < y < 138.5)
check('R4 the pentagon (0.618), the hexagon (2/3), the rule "Your own" with 7 corners (0.7) and the carpet (8 points, 2/3): every colored '
      'pixel lies in the small copy of the figure at the corner of its color, within 1.5 pixels (worst misses %.2f, %.2f, %.2f and %.2f, on '
      '%d, %d, %d and %d pixels), each color has pixels, and no pixel lies in the carpet\'s middle ninth' % (w4, w5, w8, w6, n4, n5, n8, n6),
      max(w4, w5, w8, w6) <= 1.5 and midc == 0 and min(n4, n5, n8, n6) > 1000 and all(len(v) > 30 for d_ in (r4, r5, r8, r6) for v in d_.values()),
      (w4, w5, w8, w6, midc, [len(v) for v in r6.values()]))

# ---- the fern ----
im = img('r7'); fp = points(im, [], FCOL)
allf = [p for lst in fp.values() for p in lst]
rows_stem = sorted(set(y for x, y in fp[0]))
check('R5 the fern at 6,001 points: %d colored pixels, all 14 to 306 across and 41 to 183 down; the stem\'s pixels (move 1, orange) are on one '
      'row, %s, which is 112 - 29.2 (0 - 0.237) = 118.9; move 2 (green) has the most pixels (%d of them), and each of the four moves has some'
      % (len(allf), rows_stem, len(fp[1])),
      len(allf) > 3000 and all(14 <= x <= 306 and 41 <= y <= 183 for x, y in allf) and rows_stem == [119] and len(fp[1]) > 0.6 * len(allf)
      and min(len(v) for v in fp.values()) > 5, ([len(v) for v in fp.values()], rows_stem))

# ---- all points blue ----
im = img('b1'); bp = points(im, TRI, COL8[:3] + [WARM])
check('R6 "Colors: all points blue": the 1,000 points are blue but for the 10 gray ones (%d blue pixels, %d magenta, %d green, %d gray outside '
      'the corners\' discs)' % (len(bp[0]), len(bp[1]), len(bp[2]), len(bp[3])), len(bp[0]) > 300 and not bp[1] and not bp[2] and len(bp[3]) <= 10, {k: len(v) for k, v in bp.items()})

# ---- the pages of the shares ----


def bars(name, n, chances, top, colors):
    """for each bar: the row of its top, and the row of the black line at its chance; (x of the slot's middle) from the program's own layout"""
    im = img(name); px = im.load(); out = []
    for k in range(n):
        xm = int(round(40 + (k + 0.5) * 270 / n))
        ys = [y for y in range(20, 190) if px[xm, y] == colors[k]]
        yb = [y for y in range(20, 191) if px[int(round(40 + (k + 0.15) * 270 / n)), y] == BLACK]
        out.append((min(ys) if ys else 190, min(yb) if yb else None, 190 - int(math.floor(150 * chances[k] / top + 0.5))))
    return out


sh = {'sh1': bars('sh1', 3, [1 / 3] * 3, 0.4, COL8), 'c_sh': bars('c_sh', 3, [1 / 3] * 3, 0.4, COL8), 'l_sh': bars('l_sh', 3, [0.5, 0.25, 0.25], 0.6, COL8),
      'r2_sh': bars('r2_sh', 4, [0.25] * 4, 0.4, COL8), 'r3_sh': bars('r3_sh', 4, [0.25] * 4, 0.4, COL8), 'r4_sh': bars('r4_sh', 5, [0.2] * 5, 0.4, COL8),
      'r5_sh': bars('r5_sh', 6, [1 / 6] * 6, 0.2, COL8), 'r6_sh': bars('r6_sh', 8, [0.125] * 8, 0.2, COL8),
      'r7_sh': bars('r7_sh', 4, [0.01, 0.85, 0.07, 0.07], 1.0, FCOL)}
badl = [(k, v) for k, v in sh.items() if any(b[1] != b[2] for b in v)]
far = [(k, v) for k, v in sh.items() if any(abs(b[0] - b[2]) > (4 if k == 'c_sh' else 12) for b in v)]
check('R7 the pages of the shares, on nine captures: each black line stands on the row that its chance gives (1/3 on a scale to 40%%; 1/2 and '
      '1/4 on a scale to 60%%; 1/4, 1/5, 1/6 and 1/8; the fern\'s 0.01, 0.85, 0.07 and 0.07 on a scale to 100%%), and each bar\'s top is near its '
      'line: within 12 rows at 3,000 or 6,000 points and within 4 rows at 20,000 points (the triangle at 20,000: tops at rows %s, lines at %s)'
      % ([b[0] for b in sh['c_sh']], [b[2] for b in sh['c_sh']]), not badl and not far, (badl[:2], far[:2]))

# ---- a Step ----
im = img('s1'); px = im.load()
red = [(x, y) for y in range(16, 204) for x in range(320) if px[x, y] == (255, 0, 0)]
line = [(x, y) for y in range(16, 204) for x in range(320) if px[x, y] == GRAY]
cx_, cy_ = sum(p[0] for p in red) / len(red), sum(p[1] for p in red) / len(red)
blk = [(x, y) for y in range(30, 200) for x in range(60, 260) if px[x, y] == BLACK]
bx_, by_ = sum(p[0] for p in blk) / max(1, len(blk)), sum(p[1] for p in blk) / max(1, len(blk))
m_ = re.match(r'Move1corner([ABC])', LOGS['s1'][2]); corner = TRI['ABC'.index(m_.group(1))]
half = ((bx_ + corner[0]) / 2, (by_ + corner[1]) / 2)
check('R8 the first Step: a red ring (%d red pixels round (%.1f, %.1f), 3 to 6 pixels from it), a black dot at (%.1f, %.1f), and a gray line of %d '
      'pixels; the ring\'s middle is halfway from the black dot to corner %s, within a pixel (%.1f, %.1f)'
      % (len(red), cx_, cy_, bx_, by_, len(line), m_.group(1), half[0], half[1]),
      len(red) > 20 and all(3 <= math.hypot(x - cx_, y - cy_) <= 6.5 for x, y in red) and 5 <= len(blk) <= 30 and len(line) > 20
      and math.hypot(cx_ - half[0], cy_ - half[1]) <= 1.0, (len(red), len(blk), len(line), (cx_, cy_), half))

# ---- the returned line ----
im = img('ret').crop((88, 84, 272, 146)).resize((736, 248), Image.LANCZOS)
tmp = os.path.join('/tmp', 'kg_ret.png'); im.save(tmp)
txt = re.sub(r'[^A-Za-z0-9,;:_]', '', subprocess.run(['tesseract', tmp, '-', '--psm', '6'], capture_output=True, text=True).stdout)
check('R9 Esc ends the program, and the Program Catalog shows the returned line in its box, whole, in three lines: tesseract reads "%s"' % txt,
      'ChaosLab:Triangle,20,000points;seeKG_VALS' in txt.replace('ChaosLab_beta_ver01', ''), txt)
print('\n%d checks, %d failed' % (NPASS[0] + len(FAIL), len(FAIL)))
sys.exit(1 if FAIL else 0)
