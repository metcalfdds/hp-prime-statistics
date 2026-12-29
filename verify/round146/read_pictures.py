#!/usr/bin/env python3
"""read_pictures.py: round 146.  What the photographs of the Virtual Calculator show, measured from their dots
(calculator/*.png; each is the 320 x 240 screen at twice its size).  Round 142's script, with the parts that this round needs.

  1. The first page of Norm3's Help: eleven rows of text (title, nine lines, the line at the foot); where each row
     ends on the calculator, beside where the PC runner's letter widths say it ends; none past the page's frame.
  2. Against round 142's photograph of the same page in beta ver08: only the first of the nine rows differs.
  3. That page is the same, dot for dot, before and after x0 went from 115 to 124.
  4. Norm3's picture: the colour under the curve left of x0 (light blue) and right of it (light red), at both x0.
Prints one line a check; exit 1 at any FAIL."""
import json, os, re, sys, warnings
from collections import Counter
warnings.simplefilter('ignore')
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'calculator'); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/round105/test']
from ppl import tw
N = [0, 0]


def ok(name, good, detail=''):
    N[0] += 1; N[1] += not good; print('%s  %s%s' % ('PASS' if good else 'FAIL', name, ('  [%s]' % str(detail)[:500]) if detail != '' else '')); return good


def screen(name):
    "the picture at the calculator's own size: 320 x 240, one dot of each 2 x 2"
    im = Image.open(os.path.join(C, name)).convert('RGB'); assert im.size == (640, 480), im.size
    assert all(im.getpixel((x, y)) == im.getpixel((x + 1, y + 1)) for x in range(0, 640, 62) for y in range(0, 480, 46))
    return im.resize((320, 240), Image.NEAREST)


def rows(im, x0, x1, y0, y1, ink, gap=2):
    "the rows of text in a part of the screen: (top, bottom, first dot, last dot) of each band of rows that hold ink"
    px = im.load(); out = []; cur = None
    for y in range(y0, y1 + 1):
        xs = [x for x in range(x0, x1 + 1) if ink(px[x, y])]
        if xs:
            if cur is None: cur = [y, y, min(xs), max(xs)]
            else: cur[1] = y; cur[2] = min(cur[2], min(xs)); cur[3] = max(cur[3], max(xs))
        elif cur is not None and y - cur[1] > gap: out.append(tuple(cur)); cur = None
    if cur is not None: out.append(tuple(cur))
    return out


print('1. the first page of Norm3\'s Help')
H9 = json.load(open(R + 'verify/round146/words.json', encoding='utf-8'))['programs']['Norm3']['lines']
O9 = json.load(open(R + 'verify/round142/words.json', encoding='utf-8'))['programs']['Norm3']['lines']
NEW = [k + 1 for k in range(9) if H9[k] != O9[k]]                                 # the rows of the page (the title is row 0) that are new
assert len(H9) == 9 and NEW == [1, 2, 4, 9], NEW
src = open(R + 'programs/Norm3_beta_ver09.txt', encoding='utf-8').read(); assert all('"%s"' % t in src for t in H9)
h = screen('norm3_5_help_first_page.png'); ph = h.load(); bg = Counter(h.getdata()).most_common(1)[0][0]
ink = lambda p: sum(abs(p[i] - bg[i]) for i in range(3)) > 60
frame = [x for x in range(300, 320) if ph[x, 120] != bg and ph[x, 120] != (255, 255, 255)]
tr = rows(h, 8, 308, 6, 232, ink)
if ok('eleven rows of text inside the frame', len(tr) == 11, len(tr)):
    want = ['Help: reading the result'] + H9 + ['Any key or tap = Help pages']; bad = []
    for (t, bt, l, r), w in zip(tr, want):
        pc = 14 + int(tw(w, 3 if w == want[0] else 2) + 0.999)                    # the title is in the next larger font
        print('      rows %3d to %3d  ends at dot %3d on the calculator, %3d by the PC runner\'s widths   %s' % (t, bt, r, pc, w))
        if abs(r + 1 - pc) > 4 or r > 306: bad.append((w, r, pc))
    ok('each row ends within 4 dots of where the PC runner\'s letter widths put it, and none past dot 306 (the frame is at dot %s)' % (frame[0] if frame else '?'), not bad, bad)

print('2. the same page in beta ver08 (round 142\'s photograph)')
o = Image.open(R + 'verify/round142/calculator/norm3_5_help_first_page.png').convert('RGB').resize((320, 240), Image.NEAREST); po = o.load()
off = sorted({y for y in range(240) for x in range(320) if ph[x, y] != po[x, y]})
row_of = lambda y: next((k for k, t in enumerate(tr) if t[0] <= y <= t[1]), None)
hit = sorted({row_of(y) for y in off}, key=str)
ok('the two pages differ only in the rows of the four new lines, which are the lines 1, 2, 4 and 9 of the nine', len(tr) == 11 and hit == NEW, (hit, off[:2], off[-2:]))

print('3. the same page after x0 moved')
g = screen('norm3_7_help_first_page_again.png')
ok('the page at x0 = 124 is the page at x0 = 115, dot for dot', list(h.getdata()) == list(g.getdata()))

print('4. the colours of Norm3\'s picture')
for name, x0v in (('norm3_3_picture.png', 115), ('norm3_6_x0_124.png', 124)):
    p = screen(name); pp = p.load()
    col = [(len([y for y in range(40, 200) if pp[x, y] == (255, 0, 0)]), x) for x in range(320)]; n, xr = max(col); ys = [y for y in range(40, 200) if pp[xr, y] == (255, 0, 0)]
    left = pp[xr - 6, max(ys) - 4]; right = pp[xr + 3, max(ys) - 2]
    ok('%s: the red line at x0 = %d stands at dot %d; under the curve the dots left of it are %s (light blue) and right of it %s (light red)' % (name, x0v, xr, left, right),
       n > 20 and left == (170, 205, 255) and right == (255, 235, 235), (n, xr, left, right))

print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
