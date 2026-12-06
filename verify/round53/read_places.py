"""Reads RTMLab's plot off a capture of the Virtual Calculator (320 x 240 pixels): the magenta and the blue pixels inside the frame (a dot is a
square of 9 pixels, so their counts over 9 are about the numbers of picked and of other places, less where dots overlap), and the middle of the
big orange dot (49 pixels), with whether it lies below the line of no change (the picked places fell), above it (they rose) or on it.

    python3 read_places.py FILE...
"""
import sys
from PIL import Image


def near(p, c): return max(abs(p[i] - c[i]) for i in range(3)) <= 40


for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); mag = blue = 0; org = []
    for x in range(9, 134):
        for y in range(35, 160):
            p = im.getpixel((x, y))
            if near(p, (200, 0, 200)): mag += 1
            elif near(p, (0, 60, 200)): blue += 1
            elif near(p, (255, 69, 0)): org.append((x, y))
    ox = sum(q[0] for q in org) / max(1, len(org)); oy = sum(q[1] for q in org) / max(1, len(org)); d = (97 - oy) - (ox - 71)
    print('%s  magenta %d px (about %.1f dots)  blue %d px (about %.1f dots)  orange %d px, middle (%.1f, %.1f): %s the line of no change by %.1f pixels'
          % (path, mag, mag / 9.0, blue, blue / 9.0, len(org), ox, oy, 'below' if d < -0.5 else ('above' if d > 0.5 else 'on'), abs(d)))
