"""Reads MeasureLab's pages off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_target.py target FILE...   the middle of the blue pixels (the shots), of the orange pixels (their marked middle) and of the red
                                            pixels (the bullseye), and the standard deviation of the blue pixels across and up, in pixels
    python3 read_target.py noise FILE...    the Pearson r of the blue or magenta pixels inside the frame
"""
import sys
from PIL import Image


def near(p, c): return max(abs(p[i] - c[i]) for i in range(3)) <= 40


def mid(pts): return (sum(q[0] for q in pts) / max(1, len(pts)), sum(q[1] for q in pts) / max(1, len(pts)))


mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB'); by = {'blue': [], 'orange': [], 'red': [], 'magenta': []}
    for x in range(9, 134):
        for y in range(35, 160):
            p = im.getpixel((x, y))
            for k, c in (('blue', (0, 60, 200)), ('orange', (255, 69, 0)), ('red', (255, 0, 0)), ('magenta', (200, 0, 200))):
                if near(p, c): by[k].append((x, y)); break
    if mode == 'target':
        b, o, r = mid(by['blue']), mid(by['orange']), mid(by['red']); n = len(by['blue'])
        sdx = (sum((q[0] - b[0]) ** 2 for q in by['blue']) / max(1, n)) ** 0.5; sdy = (sum((q[1] - b[1]) ** 2 for q in by['blue']) / max(1, n)) ** 0.5
        print('%s  blue %d px, middle (%.1f, %.1f), spread %.1f across and %.1f up; orange %d px, middle (%.1f, %.1f); red %d px, middle (%.1f, %.1f); '
              'orange to red %.1f pixels' % (path, n, b[0], b[1], sdx, sdy, len(by['orange']), o[0], o[1], len(by['red']), r[0], r[1],
                                            ((o[0] - r[0]) ** 2 + (o[1] - r[1]) ** 2) ** 0.5))
    else:
        pts = [(q[0], -q[1]) for q in by['blue'] + by['magenta']]; n = len(pts); m = mid(pts)
        xx = sum((q[0] - m[0]) ** 2 for q in pts); yy = sum((q[1] - m[1]) ** 2 for q in pts); xy = sum((q[0] - m[0]) * (q[1] - m[1]) for q in pts)
        print('%s  blue %d px, magenta %d px, r of the pixels %.3f' % (path, len(by['blue']), len(by['magenta']), xy / (xx * yy) ** 0.5))
