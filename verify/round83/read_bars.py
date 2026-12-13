#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_bars.py -- round 83 (13 Dec 2026): reads the Virtual Calculator's captures of ChaosLab's page of bars, pixel by
pixel, and says for every bar where its percent, its black line and its top are.

In each bar's column the script finds the rows of the black line (black across the line's whole width), the rows that
hold the ink of the percent (black, and not across the whole width), and the top of the colored bar.  It asks that at
least 2 rows without ink lie between the percent and the line, and that the percent's ink ends above the bar.  A bar
that ends 3 to 16 pixels under its line must have its percent above the line (beta ver03); a bar that ends lower must
have it above the bar, under the line.  (The top of a bar that ends in the rows of its line, or in the row under them,
is hidden by the line: the first colored row is then 2 rows under the line's first row, or less.)  With a capture of beta ver02 as the first argument after --old, the same reading shows the
fault that beta ver03 mends.

    python3 verify/round83/read_bars.py                 (every v3_bars_*.png of verify/round83/vc/)
"""
import glob, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
FAIL = [0]


def dark(p): return p[0] < 110 and p[1] < 110 and p[2] < 110
def colored(p): return max(p[:3]) - min(p[:3]) > 80


def read(path, nc, want_ok=True):
    im = Image.open(path).convert('RGB'); px = im.load()
    w = 270.0 / nc
    out = []
    for k in range(nc):
        xa, xb = int(round(40 + k * w + 0.1 * w)), int(round(40 + k * w + 0.9 * w))
        ba, bb = int(round(40 + k * w + 0.2 * w)), int(round(40 + k * w + 0.8 * w))
        line, ink = [], []
        for y in range(17, 190):
            n = sum(dark(px[x, y]) for x in range(xa, xb + 1))
            if n >= 0.8 * (xb - xa + 1): line.append(y)
            elif n > 0: ink.append(y)
        top = next((y for y in range(17, 191) if sum(colored(px[x, y]) for x in range(ba, bb + 1)) > 0.5 * (bb - ba + 1)), 190)
        if len(line) != 2 or line[1] != line[0] + 1 or not ink:
            # the ink may lie in the line's rows: then the line is found, and ink rows touch it
            out.append((k, ink, line, top, None)); continue
        m = line[0]
        if ink[-1] < m: clear = m - ink[-1] - 1
        elif ink[0] > m + 1: clear = ink[0] - (m + 1) - 1
        else: clear = -1
        out.append((k, ink, line, top, clear))
    name = os.path.basename(path)
    for k, ink, line, top, clear in out:
        under = (top - line[0]) if line else None
        where = 'above the line' if (line and ink and ink[-1] < line[0] and top > line[0]) else ('above its bar' if ink and ink[-1] < top else 'ON its bar or line')
        lifted_due = under is not None and 3 <= under <= 16
        # a colored row is first seen under the black line when the bar ends in the line's rows or in the row under them, so a
        # reading of 2 or less means that the bar reaches its line, and the percent is then above both
        ok = clear is not None and clear >= 2 and bool(ink) and ink[-1] < top
        if ok and under is not None and under > 2: ok = (where == 'above the line') == lifted_due
        if want_ok and not ok: FAIL[0] += 1
        print('  %-28s bar %s: percent rows %s to %s, black line rows %s, bar top %s (%s under the line): %s clear rows, the percent %s%s'
              % (name, 'ABCDEFGH'[k], ink[0] if ink else '-', ink[-1] if ink else '-', '%d-%d' % (line[0], line[-1]) if line else '-', top,
                 under if under is not None else '-', clear, where, '' if ok else '   <-- NOT CLEAR'))
    return out


if __name__ == '__main__':
    NC = {'triangle': 3, 'loaded': 3, 'square': 4, 'fern': 4}
    files = sorted(glob.glob(os.path.join(HERE, 'vc', 'v3_bars_*.png')))
    lifted = 0
    for f in files:
        kind = os.path.basename(f).split('_')[2]
        for k, ink, line, top, clear in read(f, NC[kind]):
            if line and ink and ink[-1] < line[0] and 3 <= top - line[0] <= 16: lifted += 1
    print('%d captures of beta ver03 read; %d bars end 3 to 16 pixels under their black line and have their percent above the line; %d bars not clear'
          % (len(files), lifted, FAIL[0]))
    old = os.path.join(HERE, '..', 'round82', 'vc', 'chaos_bars.png')
    print('beta ver02, round 82\'s capture (the fault):')
    r = read(old, 3, want_ok=False)
    met = [x for x in r if x[4] is None or x[4] < 2]
    print('  %d of its 3 bars have the black line through or against the percent' % len(met))
    sys.exit(1 if FAIL[0] or not lifted or not met else 0)
