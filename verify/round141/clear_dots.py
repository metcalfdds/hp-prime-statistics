#!/usr/bin/env python3
"""clear_dots.py PICTURES: round 141.  How much clear background each first screen leaves beside the approved line,
measured in the photographs of the Virtual Calculator (<stem>__first.png, 640 x 480: a dot of the screen is 2 x 2
pixels).  For every program that draws the line as one text in the small font, the script takes the 12 rows of dots
where the PC runner says the line stands (opening_check.json), takes the line's first and last column of ink (the
line's shape is 299 dots wide, and read_pictures.py found it there pixel for pixel), and counts the columns of clear background on each side, up to the next thing drawn there (a frame, a
box's side) or to the edge of the 320-dot screen.  A pixel is ink when its colour is not the band's most frequent one.
    python3 verify/round141/clear_dots.py PICTURES
Prints one line for each different result and the smallest gaps; writes nothing."""
import collections, json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PICS = sys.argv[1]
O = json.load(open(os.path.join(HERE, 'opening_check.json'), encoding='utf-8'))
out = collections.defaultdict(list)
INK = 299                                                  # the line's ink is 299 dots wide in font 1 (the reference shape: 598 pixels)
for e in O['programs']:
    L = e['lines']
    if len(L) != 1 or L[0].get('font', 1) != 1:
        continue
    l = L[0]; im = Image.open(os.path.join(PICS, e['file'][:-4] + '__first.png')).convert('RGB')
    band = im.crop((0, 2 * l['y'], 640, 2 * (l['y'] + 12))); px = list(band.get_flattened_data())
    bg = max(set(px), key=px.count)
    col = [any(px[r * 640 + c] != bg for r in range(24)) for c in range(640)]          # a pixel column with something in it
    dot = [col[2 * d] or col[2 * d + 1] for d in range(320)]
    first, last = l['x'], l['x'] + INK - 1               # read_pictures.py found the line's shape there, pixel for pixel
    assert dot[first] and dot[last], e['name']
    left = 0
    while first - left - 1 >= 0 and not dot[first - left - 1]: left += 1
    right = 0
    while last + right + 1 < 320 and not dot[last + right + 1]: right += 1
    out[(l['x'], first, last, left, 'the edge' if first - left == 0 else 'something drawn', right, 'the edge' if last + right == 319 else 'something drawn')].append(e['name'])
for k in sorted(out):
    print('x %2d: ink from dot %d to dot %d; clear on the left %d dots (to %s), on the right %d dots (to %s): %d program(s) (%s)'
          % (k + (len(out[k]), ', '.join(out[k][:4]) + (', ...' if len(out[k]) > 4 else ''))))
print('%d programs with the line as one text; the smallest clear gap on the left %d dots, on the right %d dots'
      % (sum(len(v) for v in out.values()), min(k[3] for k in out), min(k[5] for k in out)))
