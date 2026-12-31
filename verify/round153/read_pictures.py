#!/usr/bin/env python3
"""read_pictures.py: round 153.  What the photographs of the Virtual Calculator show, measured from their dots
(calculator/*.png; each is the calculator's 320 x 240 screen, one dot of the photograph's 2 x 2 for each).

  1. The line under the chart in eleven photographs (a mean, a tolerance interval, Wald, Wilson, and Exact, each at
     95 % and at 99.9 %, and a mean with no line yet): where it ends on the calculator, beside where the PC runner's
     letter widths say it ends; none past dot 317, which is where its room of 316 dots ends.
  2. The header "hits: 47 of 50 (94.0 %)," ends before "all 50:" begins at dot 172.
  3. Pages 1 to 6 of Help: every line of each page, where it ends on the calculator, beside the PC runner's widths;
     none past dot 307, which is where its room of 296 dots ends; the page's frame is at dot 315.
  4. No line of those six pages is one word alone.
  5. The sentence in the Program Catalog's box: five rows (the program's name and four rows of the sentence), as
     tools/msgbox_fit_v1.py sets it, and the last row has two words.
Prints one line a check; exit 1 at any FAIL."""
import json, os, re, sys, warnings
from collections import Counter
warnings.simplefilter('ignore')
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'calculator'); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/standard/tests', R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
from ppl import tw
from kit_lab import Lab, K, P, S, F
import msgbox_fit_v1 as box
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))['CICatcher']
N = [0, 0]; MU, SG = '\u03bc', '\u03c3'


def ok(name, good, detail=''):
    N[0] += 1; N[1] += not good; print('%s  %s%s' % ('PASS' if good else 'FAIL', name, ('  [%s]' % str(detail)[:500]) if detail not in ('', [], ()) else '')); return good


def screen(name):
    im = Image.open(os.path.join(C, name)).convert('RGB'); assert im.size == (320, 240), im.size; return im


def last_dot(im, x0, x1, y0, y1, bg, far=60):
    "the last dot of rows y0..y1, between x0 and x1, that is not the background"
    px = im.load(); xs = [x for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if sum(abs(px[x, y][i] - bg[i]) for i in range(3)) > far]
    return max(xs) if xs else None


pc = lambda x, t, font=1: x + int(tw(t, font) + 0.999) - 1          # the last dot by the PC runner's letter widths

print('1. the line under the chart')
UNDER = [('02_t_no_line_yet.png', 'Batting average: in the long run, about 95 hits (blue) in 100.'), ('03_t_50_lines.png', 'Batting average: in the long run, about 95 hits (blue) in 100.'),
         ('06_t_level_999.png', 'Batting average: in the long run, about 999 hits (blue) in 1,000.'),
         ('13_tolerance_50_lines.png', 'Batting average: about 95 hits in 100. A hit holds 90 % or more.'), ('15_tolerance_level_999.png', 'Batting average: about 999 hits in 1,000. A hit holds 90 % or more.'),
         ('16_wald_50_lines.png', 'Target batting average: 95 hits in 100, but Wald often falls short.'), ('17_wald_level_999.png', 'Target batting average: 999 hits in 1,000, but Wald often falls short.'),
         ('18_wilson_50_lines.png', 'Batting average: about 95 hits in 100, averaged over every p.'), ('19_wilson_level_999.png', 'Batting average: about 999 hits in 1,000, averaged over every p.'),
         ('20_exact_50_lines.png', 'Batting average: at least 95 hits (blue) in 100, whatever p is.'), ('21_exact_level_999.png', 'Batting average: at least 999 hits (blue) in 1,000, whatever p is.')]
src = open(R + B['file'], encoding='utf-8').read(); bad = []; worst = 0
for f, t in UNDER:
    r = last_dot(screen(f), 0, 319, 195, 206, (255, 255, 255)); p = pc(2, t); worst = max(worst, r or 0)
    print('      ends at dot %3d on the calculator, %3d by the PC runner\'s widths   %s' % (r, p, t))
    if r is None or abs(r - p) > 3 or r > 317: bad.append((f, r, p))
ok('eleven photographs: each line ends within three dots of where the PC runner puts it, and none past dot 317 (the farthest ends at dot %d)' % worst, len(UNDER) == 11 and not bad, bad)

print('2. the header')
h = screen('03_t_50_lines.png'); r = last_dot(h, 0, 168, 1, 12, (255, 255, 255)); p = pc(2, 'hits: 47 of 50 (94.0 %),')
ok('"hits: 47 of 50 (94.0 %%)," ends at dot %d (%d by the PC runner\'s widths), and "all 50:" begins at dot 172' % (r, p), r is not None and abs(r - p) <= 3 and r < 166, (r, p))

print('3. pages 1 to 6 of Help, and 4. no word alone')
L = Lab(R + B['file'], 'CICATCHER'); run = L.run([K(1), P(2), F(100, 15, 10, .95), S(3), S(6), P(3)] + [K(1)] * 9 + [K(4)], tmax=60); assert not run.err and run.ended, run.err
PAGES = {}
for kind, scr, *_ in run.screens:
    T = [p for p in scr if p[0] == 'T']; m = re.match(r'CICatcher help (\d)/8', str(T[0][1])) if T else None
    if m: PAGES[int(m[1])] = [(str(p[1]), p[2], p[3]) for p in T[1:-1]]
bad = []; alone = []; rows = 0; widest = (0, '')
for n in range(1, 7):
    im = screen('%02d_help_%d.png' % (6 + n, n)); bg = Counter(im.getdata()).most_common(1)[0][0]
    for t, x, y in PAGES[n]:
        if not t.strip(): continue
        rows += 1; r = last_dot(im, 6, 313, y, y + 11, bg); p = pc(x, t)
        print('      page %d, rows %3d to %3d  ends at dot %3d on the calculator, %3d by the PC runner\'s widths   %s' % (n, y, y + 11, r, p, t))
        if r is None or abs(r - p) > 3 or r > 307: bad.append((n, t, r, p))
        if r is not None and r > widest[0]: widest = (r, t)
        if ' ' not in t.strip(): alone.append((n, t))
    fr = [x for x in range(300, 320) if im.getpixel((x, 120)) not in (bg, (255, 255, 255))]
    if fr != [315]: bad.append((n, 'frame', fr))
ok('%d lines on six pages: each ends within three dots of where the PC runner puts it, and none past dot 307; the farthest ends at dot %d ("%s"); the frame is at dot 315' % (rows, widest[0], widest[1]), rows > 60 and not bad, bad[:3])
ok('no line of the six pages is one word alone', not alone, alone)

print('5. the sentence in the Program Catalog\'s box')
RET = 'CICatcher: 47 of 50 lines were hits (94.0 %%) at 95 %%, t, %s = 100, %s = 15, n = 10; see CQ_COVER' % (MU, SG)
want = box.returned_lines('CICatcher_beta_ver10', RET)
im = screen('22_returned_to_the_catalog.png'); px = im.load()
dark = lambda p: p[0] < 110 and p[1] < 110 and p[2] < 110
edge = [x for x in range(320) if dark(px[x, 120])]; top = [y for y in range(60, 200) if all(dark(px[x, y]) for x in range(100, 260))]          # the box's frame
x0, x1, y0, y1 = min(edge) + 40, max(edge) - 3, min(top) + 2, max(top) - 2                                                      # inside the frame, right of the round sign
ys = [y for y in range(y0, y1 + 1) if any(dark(px[x, y]) for x in range(x0, x1 + 1))]          # the rows that hold the dots of letters
bands = []
for y in ys:
    if bands and y - bands[-1][1] <= 2: bands[-1][1] = y
    else: bands.append([y, y])
print('      tools/msgbox_fit_v1.py: ' + ' / '.join(want))
ok('the box has five rows of text (the name and four rows of the sentence), as the tool sets it', len(want) == 5 and len(bands) == 5, (len(want), bands))
ok('the last row has two words: %s' % want[-1], len(want[-1].split()) == 2 and want[-1] == 'see CQ_COVER"', want[-1])
ok('the sentence is the one that the program gives back in the PC runner after the same keys, and it is in the file', RET in [L.run([K(1), P(2), F(100, 15, 10, .95), S(3), S(6), P(4)], tmax=60).ret] and '" lines were hits (" + ' in src)
print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
