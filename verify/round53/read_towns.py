"""Reads ConfoundLab's plot off a capture of the Virtual Calculator (320 x 240 pixels): the pixels of each color inside the frame (x 9 to 133,
y 35 to 159) and the Pearson r of each color's pixels, and of all the dots' pixels together.  A dot is a square of 3 pixels and a line is 2
pixels thick, so a color's r is the r of its dots only roughly where a line of the same color runs through them; compare the r of the colors
together with the r that the page shows for all towns when town size is let go.

    python3 read_towns.py FILE...
"""
import sys
from PIL import Image
COLS = {'blue': (0, 60, 200), 'green': (0, 140, 60), 'orange': (255, 69, 0), 'magenta': (200, 0, 200), 'black': (0, 0, 0)}


def r_of(pts):
    n = len(pts)
    if n < 3: return float('nan')
    mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    xx = sum((p[0] - mx) ** 2 for p in pts); yy = sum((p[1] - my) ** 2 for p in pts); xy = sum((p[0] - mx) * (p[1] - my) for p in pts)
    return xy / (xx * yy) ** 0.5 if xx > 0 and yy > 0 else float('nan')


for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); by = {k: [] for k in COLS}
    for x in range(9, 134):
        for y in range(35, 160):
            p = im.getpixel((x, y))
            for k, c in COLS.items():
                if max(abs(p[i] - c[i]) for i in range(3)) <= 40: by[k].append((x, -y))
    allp = [q for k in by for q in by[k]]
    print(path, ' '.join('%s %d px r %.2f' % (k, len(v), r_of(v)) for k, v in by.items() if v), '| all %d px r %.3f' % (len(allp), r_of(allp)))
