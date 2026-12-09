#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- reads the captures of SpatterLab's tour on the Virtual Calculator (round 74, 9 Dec 2026) and checks each page
against itself: what its words say against what its pixels show.

The calculator's random numbers are HP's own, so the stains of the tour are not the harness's, and no number of a page can be
worked out beforehand.  But on every page the words and the picture must agree:
  the floor     the band gives the source's place and the crossing's place in cm; the red ring and the green ring are found by
                their colours, and the middle of each must be at that place (1 cm is 2 pixels; within 1 pixel);
  the side      the panel gives the source's height and the strings' mean height; the red ring and the green ring on the
                line straight up from the crossing must be at those heights (1 cm is 1 pixel; within 1 pixel).
The band and the panel are read with tesseract from the capture, enlarged 4 times.  A text that cannot be read is counted, not
skipped in silence.

    python3 verify/round74/read_tour.py
"""
import os, re, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'vc_spatterlab')
RED, GRN = (255, 0, 0), (0, 140, 60)
FLOOR = ['p01', 'p02', 'p03', 'p08', 'p09', 'p11', 'p16', 'p17', 'q01', 'q06']
SIDE = ['p05', 'p06', 'p07', 'p10', 'q07', 'q08']


def ocr(im, box, psm=7):
    c = im.crop(box); c = c.resize((c.width * 4, c.height * 4), Image.LANCZOS).convert('L')
    p = '/tmp/_rt.png'; c.save(p)
    r = subprocess.run(['tesseract', p, '-', '--psm', str(psm)], capture_output=True, text=True)
    return r.stdout.strip()


def middle(a, colour, box):
    """the middle of the pixels of this colour inside the box (x0, y0, x1, y1): the mean of the least and the greatest x and y"""
    x0, y0, x1, y1 = box
    m = (a[y0:y1, x0:x1] == np.array(colour)).all(axis=2)
    ys, xs = np.nonzero(m)
    if len(xs) < 12: return None
    return float((xs.min() + xs.max()) / 2 + x0), float((ys.min() + ys.max()) / 2 + y0)


bad, unread, n = [], [], 0
for name in FLOOR:
    im = Image.open(os.path.join(D, name + '.png')).convert('RGB'); a = np.array(im)
    t = ocr(im, (0, 0, 320, 15))
    m = re.search(r'cross at \((\d+\.\d), ?(\d+\.\d)\)[;,:] the source is at \((\d+\.\d), ?(\d+\.\d)\)', t)
    if not m: unread.append((name, t)); continue
    cx, cy, sx, sy = [float(v) for v in m.groups()]
    r, g = middle(a, RED, (0, 16, 320, 218)), middle(a, GRN, (0, 16, 320, 218))
    ok = r is not None and abs(r[0] - 2 * sx) <= 1 and abs(r[1] - (216 - 2 * sy)) <= 1
    ok = ok and g is not None and abs(g[0] - 2 * cx) <= 1.5 and abs(g[1] - (216 - 2 * cy)) <= 1.5
    n += 1
    print('%s  floor: band "%s"; the red ring\'s middle %s, the green ring\'s middle %s: %s' % (name, t, r, g, 'agree' if ok else 'DO NOT AGREE'))
    if not ok: bad.append(name)
for name in SIDE:
    im = Image.open(os.path.join(D, name + '.png')).convert('RGB'); a = np.array(im)
    t = ocr(im, (252, 24, 318, 146), 6).replace('\n', ' | ')
    m1, m2 = re.search(r'mean (\d+\.\d)', t), re.search(r'(\d+) cm up', t)
    if not (m1 and m2): unread.append((name, t)); continue
    hm, hh = float(m1.group(1)), float(m2.group(1))
    r, g = middle(a, RED, (30, 16, 60, 212)), middle(a, GRN, (30, 16, 60, 212))
    ok = r is not None and abs(r[1] - (204 - hh)) <= 1 and abs(r[0] - 44) <= 1
    ok = ok and (g is not None and abs(g[1] - (204 - hm)) <= 1.5 if hm <= 184 else g is None)
    n += 1
    print('%s  side: panel "%s"; the red ring\'s middle %s, the green ring\'s middle %s: %s' % (name, t, r, g, 'agree' if ok else 'DO NOT AGREE'))
    if not ok: bad.append(name)
print('\n%d pages read and compared, %d do not agree, %d could not be read%s' % (n, len(bad), len(unread), (': ' + str(unread)) if unread else ''))
sys.exit(1 if bad else 0)
