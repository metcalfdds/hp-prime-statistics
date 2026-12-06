"""Reads GraphLab's two pages off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_graph.py bars FILE...       the height in pixels of the gray bar (last year) and of the blue bar (this year), each measured
                                             up from y = 120 along its middle, and how much taller or shorter the blue bar is, in percent
    python3 read_graph.py pictures FILE...   the width in pixels of the gray house's body and of the blue house's body, each measured along
                                             y = 148 from its first to its last coloured pixel, and the blue width as a multiple of the gray
"""
import sys
from PIL import Image


def near(p, c, d=60): return max(abs(p[i] - c[i]) for i in range(3)) <= d


GRAY, BLUE = (90, 90, 90), (0, 60, 200)
mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB'); name = path.split('/')[-1]
    if mode == 'bars':
        hs = []
        for x, c in ((84, GRAY), (156, BLUE)):
            n = 0
            while n < 90 and near(im.getpixel((x, 120 - n)), c): n += 1
            hs.append(n - 1)
        print('%s  gray bar %d, blue bar %d: the blue bar is %+.1f%% against the gray' % (name, hs[0], hs[1], 100 * (hs[1] - hs[0]) / max(1, hs[0])))
    else:
        ws = []
        for c in (GRAY, BLUE):
            xs = [x for x in range(5, 150) if near(im.getpixel((x, 148)), c)]
            ws.append(max(xs) - min(xs) if xs else 0)
        print('%s  gray house %d wide, blue house %d wide: %.2f times as wide, %.2f times the area' % (name, ws[0], ws[1], ws[1] / max(1, ws[0]), (ws[1] / max(1, ws[0])) ** 2))
