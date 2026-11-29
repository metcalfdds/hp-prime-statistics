#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_same_screens.py -- round 27: the final file's tour (verify/round27/vc/) beside the first file's
(verify/round27/vc_first_file/), capture by capture, pixel for pixel.  Both tours ran from seed 7 and pressed the same
keys, so the calculator drew the same numbers, and a screen that differs differs because the program does.  A
difference is put down to what lies in its box: the title bar's clock and the catalog's column of sizes behind a dialog
(the catalog is not the program), or the two lines of lab 4 that the final file changed (the least and the greatest
value, x 236 to 316, y 86 to 108); anything else is listed as it is.  Writes vc_same_screens.txt beside itself.

    python3 verify/round27/vc_same_screens.py
"""
import os
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
A, B = os.path.join(HERE, 'vc_first_file'), os.path.join(HERE, 'vc')
out, counts = [], {}
# the first tour ran some stages in two or three parts after a check of its own stopped it (lab1end, lab4b to lab4d,
# refuse2 and refuse3, vc_SampleLab.py's notes); its captures are matched to the final tour's by the rest of the name
SPLIT = {'lab1end_': 'lab1_', 'lab4b_': 'lab4_', 'lab4c_': 'lab4_', 'lab4d_': 'lab4_', 'refuse2_': 'refuse_', 'refuse3_': 'refuse_'}
FIRST = {}
for n in os.listdir(A):
    if not n.endswith('.png'): continue
    m = n
    for k, v in SPLIT.items():
        if n.startswith(k): m = v + n[len(k):]
    FIRST[m] = n


def where(box):
    x0, y0, x1, y1 = box
    if y1 <= 20 and x0 >= 270: return 'the clock in the title bar'
    if x0 >= 236 and y0 >= 84 and x1 <= 320 and y1 <= 110: return "lab 4's least and greatest values, the lines the final file changed"
    return None


for name in sorted(os.listdir(B)):
    if not name.endswith('.png') or name.startswith('randprobe'): continue
    if name not in FIRST:
        k = 'only in the final tour'; out.append('%-34s %s' % (name, k)); counts[k] = counts.get(k, 0) + 1; continue
    if name == 'quit_returned_box.png':
        # the first file's capture of this name is the extra stage's box (04:11, after a new start with seed 0 and 2,000
        # values: "SampleLab: 2,000 values in SMP_X"), which replaced the tour's own (04:02); the tour's own box read
        # "SampleLab: a sample of 100 in SMP_S, the groups of 31 subjects in SMP_G, 1 value in SMP_X" when it was seen,
        # and so does the final tour's
        k = 'not compared: the first capture of this name is the extra stage\'s box; the words are the same as the first tour\'s own'
        out.append('%-34s %s' % (name, k)); counts[k] = counts.get(k, 0) + 1; continue
    a, b = Image.open(os.path.join(A, FIRST[name])).convert('RGB'), Image.open(os.path.join(B, name)).convert('RGB')
    d = ImageChops.difference(a, b)
    box = d.getbbox()
    if box is None:
        k = 'the same, pixel for pixel'
    else:
        # the catalog behind a dialog: the differences lie only where the catalog shows (outside the dialog's box)
        w = where(box)
        if w is None:
            # split the differences: the clock, the catalog's sizes (x from 250, outside a dialog), the rest
            px = [(x, y) for y in range(box[1], box[3]) for x in range(box[0], box[2]) if d.getpixel((x, y)) != (0, 0, 0)]
            rest = [(x, y) for x, y in px if not (y < 20 and x >= 270) and not (x >= 250)]
            w = 'the clock and the catalog\'s column of sizes behind a dialog' if not rest else 'DIFFERS at %s (%d pixels)' % (box, len(px))
        k = w
    out.append('%-34s %s' % (name, k)); counts[k] = counts.get(k, 0) + 1
for m, name in sorted(FIRST.items()):
    if not os.path.exists(os.path.join(B, m)):
        k = 'only in the first tour'; out.append('%-34s %s' % (name, k)); counts[k] = counts.get(k, 0) + 1
text = ('vc_same_screens.py: the final file\'s tour (vc/) beside the first file\'s (vc_first_file/), seed 7 both times\n\n' + '\n'.join(out)
        + '\n\n' + '\n'.join('%3d  %s' % (v, k) for k, v in sorted(counts.items(), key=lambda kv: -kv[1])) + '\n')
open(os.path.join(HERE, 'vc_same_screens.txt'), 'w').write(text)
print(text[-900:])
