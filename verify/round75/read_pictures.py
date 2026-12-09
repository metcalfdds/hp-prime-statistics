#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_pictures.py -- compares the painted stains on the Virtual Calculator's screen with the PNG files that the program
holds (round 75, 9 Dec 2026).

For each capture of the page of one stain (verify/round75/vc_spatterlab/s10.png ... s90.png, and s32.png, at 32 degrees, which
must show the picture of 30), the 120 by 54 pixels at (194, 124) are compared with the picture's own pixels, read from
verify/round75/pictures/.  The calculator's screen holds a colour in fewer bits than a PNG file does, so a pixel agrees when
each of its three colours is within 8 of the file's; the report gives the largest difference and how many pixels are the same
to the last bit.

    python3 verify/round75/read_pictures.py
"""
import os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
bad = []
for cap, ang in (('s10', 10), ('s20', 20), ('s30', 30), ('s45', 45), ('s60', 60), ('s90', 90), ('s32', 30)):
    scr = np.array(Image.open(os.path.join(HERE, 'vc_spatterlab', cap + '.png')).convert('RGB')).astype(int)[124:178, 194:314]
    png = np.array(Image.open(os.path.join(HERE, 'pictures', 'sxP%d.png' % ang)).convert('RGB')).astype(int)
    d = np.abs(scr - png)
    same = int((d.max(axis=2) == 0).sum())
    ok = d.max() <= 8
    others = [a for a in (10, 20, 30, 45, 60, 90) if a != ang]
    wrong = [a for a in others if np.abs(scr - np.array(Image.open(os.path.join(HERE, 'pictures', 'sxP%d.png' % a)).convert('RGB')).astype(int)).max() <= 8]
    frame = np.array(Image.open(os.path.join(HERE, 'vc_spatterlab', cap + '.png')).convert('RGB'))[123, 193:315]
    print('%s  the picture of %d degrees: the largest difference of a colour %d, %d of 6,480 pixels the same to the last bit, no other '
          'picture fits (%s), the frame\'s top line one colour (%s): %s' % (cap, ang, d.max(), same, not wrong, len(set(map(tuple, frame))) == 1,
                                                                          'agrees' if ok and not wrong else 'DOES NOT AGREE'))
    if not ok or wrong: bad.append(cap)
print('\n7 captures compared, %d do not agree' % len(bad))
sys.exit(1 if bad else 0)
