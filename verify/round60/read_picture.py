#!/usr/bin/env python3
"""read_picture.py -- reads a capture of MandelLab's page on the Virtual Calculator and compares its picture, rows 26 to
217, with the model of verify_MandelLab_beta_ver01.py, pixel for pixel (round 60, 6 Dec 2026).

    python3 verify/round60/read_picture.py CAPTURE.png CX CY W STEPS PALETTE

It prints how many of the 61,440 pixels have the model's colour exactly, how many are within 8 of it in each of red,
green and blue (the screen's 16-bit colour keeps 5 or 6 bits of each), and how many are farther.
"""
import sys, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import importlib.util


def model(cx, cy, w, it, p):
    spec = importlib.util.spec_from_file_location('vm', os.path.join(os.path.dirname(HERE), 'verify_MandelLab_beta_ver01.py'))
    src = open(spec.origin, encoding='utf-8').read()
    ns = {}
    head = src[:src.index('ALLC, ERRS')]
    head = head[head.index('def pal('):]
    exec('import math\nimport numpy as np\nKEYS = %r\n' % {1: [(0, 7, 100), (32, 107, 203), (237, 255, 255), (255, 170, 0)],
                                                        2: [(40, 0, 0), (200, 30, 0), (255, 200, 0), (255, 255, 200)],
                                                        3: [(0, 40, 60), (0, 140, 140), (200, 255, 200), (0, 100, 40)]} + head, ns)
    return ns['colours'](ns['escape'](cx, cy, w, it), it, p)


def compare(png, cx, cy, w, it, p):
    a = np.asarray(Image.open(png).convert('RGB')).astype(int)
    if a.shape[:2] != (240, 320):
        raise SystemExit('the capture is %s, not 320 by 240' % (a.shape[:2],))
    C = model(cx, cy, w, it, p)
    m = np.stack([(C >> 16) & 255, (C >> 8) & 255, C & 255], -1)
    d = np.abs(a[26:218] - m).max(-1)
    return int((d == 0).sum()), int(((d > 0) & (d <= 8)).sum()), int((d > 8).sum()), d


if __name__ == '__main__':
    png = sys.argv[1]
    cx, cy, w = (float(v) for v in sys.argv[2:5])
    it, p = int(sys.argv[5]), int(sys.argv[6])
    same, near, far, d = compare(png, cx, cy, w, it, p)
    print('%s: %d of 61,440 pixels the same, %d within 8, %d farther' % (os.path.basename(png), same, near, far))
    if far:
        ys, xs = np.nonzero(d > 8)
        print('  the first farther ones (x, y on the screen):', list(zip(xs[:8].tolist(), (ys[:8] + 26).tolist())))
