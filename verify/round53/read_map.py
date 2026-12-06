"""Reads HotSpotLab's two pages off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_map.py map FILE...    for each of the 36 squares (24 pixels each, from (4, 34)): the colour that most of its pixels have,
                                       turned back into its class (0 for no dots, 1 for 1 or 2, 2 for 3 or 4, 3 for 5 or 6, 4 for 7 or more),
                                       and its blue pixels divided by 9 (a dot is 9 pixels, and dots can overlap, so this is at most the
                                       square's count); and the square with the red edge
    python3 read_map.py many FILE...   the height in pixels of each of the ten bars, and which bar is red
"""
import sys, collections
from PIL import Image

SH = [(255, 255, 255), (255, 247, 200), (255, 217, 160), (255, 176, 112), (255, 128, 112)]


def near(p, c, d=24): return max(abs(p[i] - c[i]) for i in range(3)) <= d


mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB'); name = path.split('/')[-1]
    if mode == 'map':
        cls, blue, red = [], [], None
        for i in range(36):
            x0, y0 = 4 + 24 * (i % 6), 34 + 24 * (i // 6)
            px = [im.getpixel((x, y)) for x in range(x0 + 3, x0 + 22) for y in range(y0 + 3, y0 + 22)]
            best = collections.Counter(min(range(5), key=lambda k: sum(abs(p[j] - SH[k][j]) for j in range(3))) for p in px if not near(p, (0, 60, 200), 60)).most_common(1)
            cls.append(best[0][0] if best else -1)
            blue.append(sum(1 for x in range(x0, x0 + 24) for y in range(y0, y0 + 24) if near(im.getpixel((x, y)), (0, 60, 200), 60)) / 9)
            if near(im.getpixel((x0 + 12, y0 + 1)), (255, 0, 0)) and near(im.getpixel((x0 + 1, y0 + 12)), (255, 0, 0)): red = i + 1
        print('%s  classes, row by row: %s; blue pixels / 9, in all %.1f; the red edge is on square %s (class %s, %.1f); the most blue is in square %d; '
              'empty squares (class 0): %d' % (name, ' '.join(''.join(str(c) for c in cls[6 * r:6 * r + 6]) for r in range(6)), sum(blue), red,
                                               cls[red - 1] if red else '-', blue[red - 1] if red else 0, blue.index(max(blue)) + 1, cls.count(0)))
    else:
        out, redbar = [], None
        for b in range(10):
            x = 22 + 28 * b + 18; hgt = 0; isred = False
            for y in range(148, 36, -1):
                p = im.getpixel((x, y))
                if near(p, (0, 60, 200), 60): hgt += 1
                elif near(p, (255, 0, 0), 60): hgt += 1; isred = True
                else: break
            out.append(hgt)
            if isred: redbar = b + 3
        print('%s  bars for 3, 4, ... 11, 12+: %s; the red bar is at %s' % (name, out, redbar))
