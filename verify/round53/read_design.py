"""Reads the diagram of a DesignChooser design page off a capture of the Virtual Calculator (320 x 240 pixels).

    python3 read_design.py FILE...

Inside the diagram's frame (y from 23 to 85) it finds every box of a letter by its outline, 20 pixels wide and 16 high, in green (R), blue (O)
or red (X), and prints the letters row by row, from left to right.
"""
import sys
from PIL import Image


def near(p, c): return max(abs(p[i] - c[i]) for i in range(3)) <= 40


for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); found = []
    for letter, c in (('R', (0, 140, 60)), ('O', (0, 60, 200)), ('X', (255, 0, 0))):
        for y in range(23, 70):
            for x in range(9, 292):
                if (all(near(im.getpixel((x + k, y)), c) and near(im.getpixel((x + k, y + 15)), c) for k in range(20))
                        and all(near(im.getpixel((x, y + k)), c) and near(im.getpixel((x + 19, y + k)), c) for k in range(16))):
                    found.append((y, x, letter))
    rows = {}
    for y, x, letter in sorted(found): rows.setdefault(y, []).append(letter)
    print('%s  %s' % (path.split('/')[-1], '  /  '.join(' '.join(v) for k, v in sorted(rows.items())) or 'no letters'))
