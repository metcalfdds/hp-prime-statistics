"""Reads CorrLab's pages off captures of the Virtual Calculator (320 x 240 pixels, the calculator's own screen).

    python3 read_plot.py plot FILE...    the plot of the main page: every blue pixel inside the frame (x 9 to 133, y 35 to 159) is taken as a
                                         point, and the Pearson r of those pixels is printed.  A point is a square of 3 pixels, so the r of the
                                         pixels is the r of the points to about 0.01; compare it with the r that the page shows.
    python3 read_plot.py many FILE...    the chart of many plots: the height in pixels of each of the 40 bars (x = 42 + 6 i, upward from y = 131),
                                         the tallest bar, and the average r that the bars give (each bar at the middle of its bin), to compare
                                         with the average that the page shows.
"""
import sys
from PIL import Image


def blue(p): return p[0] < 70 and p[1] < 120 and p[2] > 150


mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB')
    if mode == 'plot':
        pts = [(x, -y) for x in range(9, 134) for y in range(35, 160) if blue(im.getpixel((x, y)))]
        n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
        xx = sum((p[0] - mx) ** 2 for p in pts); yy = sum((p[1] - my) ** 2 for p in pts); xy = sum((p[0] - mx) * (p[1] - my) for p in pts)
        mag = sum(1 for x in range(9, 134) for y in range(35, 160) if im.getpixel((x, y))[0] > 180 and im.getpixel((x, y))[1] < 60 and im.getpixel((x, y))[2] > 180)
        print('%s  blue pixels %d (about %d points)  r of the pixels %.3f  magenta pixels %d' % (path, n, round(n / 9.0), xy / (xx * yy) ** 0.5, mag))
    else:
        hs = []
        for i in range(40):
            x = 42 + 6 * i; h = 0
            while h < 95 and blue(im.getpixel((x, 131 - h))): h += 1
            hs.append(h)
        tot = sum(hs); mean = sum(h * (-1 + 0.05 * i + 0.025) for i, h in enumerate(hs)) / tot
        print('%s  bars %s  tallest %d  average r from the bars %.3f' % (path, [h for h in hs if h], max(hs), mean))
