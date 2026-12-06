"""Reads RRLab's two pages off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_survey.py survey FILE...   the 200 squares (20 across and 10 down, 8 pixels apart, from (6, 36)): how many are blue (a person
                                            who said yes), how many are red (a person with the trait) and how many are gray
    python3 read_survey.py many FILE...     the height in pixels of each of the 16 bars, and the places across of the two orange lines
"""
import sys
from PIL import Image


def near(p, c, d=40): return max(abs(p[i] - c[i]) for i in range(3)) <= d


mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB'); name = path.split('/')[-1]
    if mode == 'survey':
        n = {'blue': 0, 'red': 0, 'gray': 0, 'other': 0}
        for i in range(200):
            p = im.getpixel((6 + 8 * (i % 20) + 3, 36 + 8 * (i // 20) + 3))
            n['blue' if near(p, (0, 60, 200)) else 'red' if near(p, (255, 0, 0)) else 'gray' if near(p, (225, 228, 235)) else 'other'] += 1
        print('%s  blue %d, red %d, gray %d, other %d' % (name, n['blue'], n['red'], n['gray'], n['other']))
    else:
        out = []
        for b in range(16):
            x = 24 + 17 * b + 5; hgt = 0
            for y in range(148, 36, -1):
                if near(im.getpixel((x, y)), (0, 60, 200), 60): hgt += 1
                else: break
            out.append(hgt)
        orange = sorted(x for x in range(17, 304) if all(near(im.getpixel((x, y)), (255, 69, 0), 60) for y in (38, 40, 42)))
        print('%s  bars: %s (in all %d pixels of height); orange lines at x = %s' % (name, out, sum(out), orange))
