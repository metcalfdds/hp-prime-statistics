#!/usr/bin/env python3
"""read_pictures.py: round 142.  What the photographs of the Virtual Calculator show, measured from their dots
(calculator/*.png; each is the 320 x 240 screen at twice its size).

  1. The two message boxes, Norm3's and EpiStats2x2's, are the same picture, dot for dot, inside the box: the same
     two lines of the approved line.  Their place and size are printed.
  2. The first page of Norm3's Help: eleven rows of text (title, nine lines, the line at the foot); where each row
     ends on the calculator, beside where the PC runner's letter widths say it ends; none past the page's frame.
  3. That page is the same, dot for dot, before and after x0 went from 115 to 124.
  4. Norm3's picture: the colour under the curve left of x0 and right of it, at x0 = 115 and at 124.
  5. AnovaLab's first screen: the rows of text between the second sentence and the red box, and where each ends.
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


print('1. the two message boxes')
a, b = screen('norm3_2_box.png'), screen('epistats_2_box.png'); pa = a.load()
edge = [(x, y) for y in range(60, 180) for x in range(320) if pa[x, y] == (0, 0, 0) and pa[x + 1, y] == (0, 0, 0) and pa[x + 2, y] == (0, 0, 0)]
x0, x1, y0, y1 = min(x for x, _ in edge), max(x for x, _ in edge) + 2, min(y for _, y in edge), max(y for _, y in edge)
ok('Norm3\'s box: its black frame runs from dot (%d, %d) to (%d, %d), so the box is %d dots wide and %d high' % (x0, y0, x1, y1, x1 - x0 + 1, y1 - y0 + 1), 0 < x0 and x1 < 319 and 20 < y1 - y0 < 60, (x0, y0, x1, y1))
same = all(a.getpixel((x, y)) == b.getpixel((x, y)) for y in range(y0 - 2, y1 + 5) for x in range(x0 - 2, x1 + 5))
ok('EpiStats2x2\'s box is the same picture there, dot for dot', same)
bgb = pa[x0 + 3, y0 + 3]
tr = rows(a, x0 + 2, x1 - 3, y0 + 2, y1 - 2, lambda p: sum(abs(p[i] - bgb[i]) for i in range(3)) > 60, gap=0)
ok('the box shows two rows of text: %s' % '; '.join('rows %d to %d, dots %d to %d (%d wide)' % (t, bt, l, r, r - l + 1) for t, bt, l, r in tr), len(tr) == 2 and all(r - l + 1 <= 225 for _, _, l, r in tr), tr)

print('2. the first page of Norm3\'s Help')
E = json.load(open(os.path.join(HERE, 'edits.json'), encoding='utf-8'))
H9 = [t for t in re.findall(r'"([^"]*)"', '\n'.join(next(o for o in E['programs']['Norm3']['ops'] if 'measure' in o)['new'])) if t not in ('Help: reading the result', 'Any key or tap = Help pages', '')]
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

print('5. AnovaLab\'s first screen')
s = screen('anovalab_1_first_screen.png'); ps = s.load()
darkink = lambda p: sum(p) < 600
tr = rows(s, 4, 316, 20, 118, darkink, gap=0)
for t, bt, l, r in tr: print('      rows %3d to %3d  dots %3d to %3d' % (t, bt, l, r))
pc = [10 + int(tw(w, 1) + 0.999) for w in ('When the table opens, tap Dots to compare', 'the insect counts for the six sprays.')]
ok('four rows of text above the red box; the third and fourth end at dots %d and %d (%d and %d by the PC runner\'s widths)' % (tr[2][3] if len(tr) > 3 else -1, tr[3][3] if len(tr) > 3 else -1, pc[0], pc[1]),
   len(tr) == 4 and abs(tr[2][3] + 1 - pc[0]) <= 4 and abs(tr[3][3] + 1 - pc[1]) <= 4 and all(r < 316 for _, _, _, r in tr), tr)
print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
