"""Reads NetworkLab's page off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_network.py FILE...

Inside the frame it finds every person's square by its blue outline, 17 pixels each way, and names the person by the place of the square
(A to L as the program places them at the start; "new" for a square elsewhere).  For each person it says whether the square is filled blue (the
most ties), whether it has a magenta edge (a go-between) and whether it has a red edge (the picked person).
"""
import sys
from PIL import Image

POS = dict(zip('ABCDEFGHIJKL', zip([70, 34, 86, 124, 124, 26, 168, 212, 212, 268, 274, 160], [98, 62, 50, 76, 122, 126, 98, 70, 126, 58, 118, 46])))


def near(p, c, d=40): return max(abs(p[i] - c[i]) for i in range(3)) <= d


BLUE, MAG, RED = (0, 60, 200), (200, 0, 200), (255, 0, 0)
for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); found = []
    for y in range(34, 146):
        for x in range(5, 300):
            if (all(near(im.getpixel((x + k, y)), BLUE) and near(im.getpixel((x + k, y + 16)), BLUE) for k in range(17))
                    and all(near(im.getpixel((x, y + k)), BLUE) and near(im.getpixel((x + 16, y + k)), BLUE) for k in range(17))
                    and not near(im.getpixel((x - 1, y + 8)), BLUE) and not near(im.getpixel((x + 8, y - 1)), BLUE)):
                cx, cy = x + 8, y + 8
                name = next((c for c, q in POS.items() if q == (cx, cy)), 'new(%d,%d)' % (cx, cy))
                found.append((name, near(im.getpixel((x + 2, y + 2)), BLUE), near(im.getpixel((x - 2, y - 2)), MAG), near(im.getpixel((x - 4, y - 4)), RED)))
    found.sort()
    print('%s  %d people: %s; filled blue: %s; magenta edge: %s; red edge: %s' % (path.split('/')[-1], len(found), ' '.join(f[0] for f in found),
          ' '.join(f[0] for f in found if f[1]) or 'none', ' '.join(f[0] for f in found if f[2]) or 'none', ' '.join(f[0] for f in found if f[3]) or 'none'))
