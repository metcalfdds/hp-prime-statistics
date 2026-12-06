"""Reads RateLab's two pages off captures of the Virtual Calculator (320 x 240 pixels).

    python3 read_rates.py cities FILE...   for each of the five rows, the length in pixels of the blue bar (the count) and of the magenta bar
                                           (the rate): the unbroken run of the bar's color from the bar's left end, along the middle line of
                                           the row (a bar of length L is drawn from x to x + L, so it is L + 1 pixels long)
    python3 read_rates.py towns FILE...    the blue dots, counted as patches of pixels; and the two red dots, each turned back from its pixel
                                           into a number of people (90 pixels for each power of ten from 1,000 at x = 38) and a rate (0.09
                                           pixels for each unit of rate, up from y = 146)
"""
import sys
from PIL import Image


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


mode = sys.argv[1]
for path in sys.argv[2:]:
    im = Image.open(path).convert('RGB'); name = path.split('/')[-1]
    if mode == 'cities':
        out = []
        for i in range(5):
            y = 48 + 16 * i + 5
            b = 0
            while near(im.getpixel((56 + b, y)), (0, 60, 200)): b += 1
            m = 0
            while near(im.getpixel((176 + m, y)), (200, 0, 200)): m += 1
            out.append('%d and %d' % (b, m))
        print('%s  blue and magenta bars, row by row: %s' % (name, '; '.join(out)))
    else:
        blue = [(x, y) for x in range(35, 312) for y in range(35, 150) if near(im.getpixel((x, y)), (0, 60, 200))]
        red = [(x, y) for x in range(35, 312) for y in range(35, 150) if near(im.getpixel((x, y)), (255, 0, 0))]
        reds = []
        for g in patches(red):
            cx = sum(q[0] for q in g) / len(g); cy = sum(q[1] for q in g) / len(g)
            reds.append('%d px at (%.0f, %.0f): about %s people, a rate of about %.0f' % (len(g), cx, cy, format(int(round(10 ** (3 + (cx - 38) / 90), -2)), ','), (146 - cy) / 0.09))
        print('%s  blue: %d pixels in %d patches; red: %s' % (name, len(blue), len(patches(blue)), '; '.join(reds)))
