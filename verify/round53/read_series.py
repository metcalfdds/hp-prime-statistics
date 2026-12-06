"""Reads SeriesLab's main page off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_series.py FILE...

For each capture: the blue dots (the months before the program) and the magenta dots (the months from it on), each found as a patch of pixels
and placed at its month by its middle across (6 pixels a month from x = 16); the month of the red dashes; the change in pixels (the average
height of the magenta dots less that of the blue dots, up counted as more); the least-squares fit of one line with one jump to the dots'
heights, in pixels; and how far the orange pixels are from that fit, at the months where an orange pixel is in sight. The page's own numbers
are in counts and the dots are in pixels, so what can be compared is the share of the change that is the jump.
"""
import sys
from PIL import Image
import numpy as np


def near(p, c): return max(abs(p[i] - c[i]) for i in range(3)) <= 40


def patches(pts):
    left = set(pts); out = []
    while left:
        st = [left.pop()]; grp = []
        while st:
            q = st.pop(); grp.append(q)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    r = (q[0] + dx, q[1] + dy)
                    if r in left: left.remove(r); st.append(r)
        out.append(grp)
    return out


for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); by = {'blue': [], 'magenta': [], 'red': [], 'orange': []}
    for x in range(9, 312):
        for y in range(35, 124):
            p = im.getpixel((x, y))
            for k, c in (('blue', (0, 60, 200)), ('magenta', (200, 0, 200)), ('red', (255, 0, 0)), ('orange', (255, 69, 0))):
                if near(p, c): by[k].append((x, y)); break
    dots = {}
    for k in ('blue', 'magenta'):
        for g in patches(by[k]):
            cx = sum(q[0] for q in g) / len(g); cy = sum(q[1] for q in g) / len(g); m = int(round((cx - 16) / 6)) + 1
            dots.setdefault(m, []).append((k, cy, len(g)))
    months = sorted(dots); one = all(len(dots[m]) == 1 for m in months)
    nb = sum(1 for m in months if dots[m][0][0] == 'blue'); nm = sum(1 for m in months if dots[m][0][0] == 'magenta')
    redx = sorted(set(q[0] for q in by['red'])); M = int(round((redx[0] - 13) / 6)) + 1 if redx else 0
    split = all((dots[m][0][0] == 'blue') == (m < M) for m in months)
    h = {m: 124 - dots[m][0][1] for m in months}
    X = np.array([[1.0, m, 1.0 if m >= M else 0.0] for m in months]); a, b, c = np.linalg.lstsq(X, np.array([h[m] for m in months]), rcond=None)[0]
    ch = np.mean([h[m] for m in months if m >= M]) - np.mean([h[m] for m in months if m < M])
    off = []
    for m in range(1, 49):
        ys = [q[1] for q in by['orange'] if q[0] == 16 + 6 * (m - 1)]
        if ys: off.append(min(abs((124 - y) - (a + b * m + (c if m >= M else 0))) for y in ys))
    print('%s  months with a dot %d (one dot each: %s); blue %d, magenta %d; red dashes at x = %s, month %d; blue before and magenta from it on: %s; '
          'change %.1f px, slope %.3f px a month, jump %.1f px, jump as a share of the change %.2f; orange within %.1f px of the fit at %d months'
          % (path.split('/')[-1], len(months), one, nb, nm, redx, M, split, ch, b, c, c / ch if abs(ch) > 0.5 else float('nan'), max(off) if off else -1, len(off)))
