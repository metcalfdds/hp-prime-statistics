# -*- coding: utf-8 -*-
"""vc_lineup.py -- round 41: reads a capture of FitCheck's lineup from the Virtual Calculator.

data_plot(png, which) finds the plot whose points are the data's: the calculator draws the made-up samples from HP's
own random numbers, which the PC harness does not have, but the data's plot is the data's alone.  Its points stand at
x = x0 + 3 + int((z + A)/(2A) 53 + 1/2), with z the Blom scores of the sample's size and A = 1.08 max |z|, and at
y = y0 + 33 - int((v + B)/(2B) 30 + 1/2), with v each value in standard units and B = 1.08 times the largest size of a
value of all 20 plots, which depends on the made-up samples; so a plot is the data's when, for some B no smaller than
the data's own, its blue points are exactly the data's points (each a 3 x 3 square below 51 values, else a pixel), the
corner that holds the plot's number left out.  Exactly one plot of a lineup should be so.

frame(png) gives the plot framed in red (the data's, once shown) and the plot framed in blue (a pick that missed).
    python3 verify/round41/vc_lineup.py PNG darwin|rossi
"""
import sys, math
from PIL import Image
from scipy import stats

DARWIN = [6.125, -8.375, 1, 2, 0.75, 2.875, 3.5, 5.125, 1.75, 3.625, 7, 3, 9.375, 7.5, -6]
ROSSI_F = [6, 21, 39, 61, 38, 41, 35, 37, 24, 18, 12, 13, 11, 12, 6, 8, 5, 3, 3, 8, 3, 5, 3, 6, 1, 6, 4, 3]
ROSSI = [16 + i + 1 for i, f in enumerate(ROSSI_F) for _ in range(f)]


def box(j):
    c, r = (j - 1) % 5, (j - 1) // 5
    return 2 + 64 * c, 32 + 40 * r


def standard(vals):
    n = len(vals); m = sum(vals) / n
    s = (sum((v - m) ** 2 for v in vals) / (n - 1)) ** 0.5
    return sorted((v - m) / s for v in vals)


def blom(n):
    return [stats.norm.ppf((i - 0.375) / (n + 0.25)) for i in range(1, n + 1)]


def is_blue(p):
    r, g, b = p[:3]
    return b > 150 and r < 70 and g < 120


def is_red(p):
    r, g, b = p[:3]
    return r > 200 and g < 70 and b < 70


def label_zone(x, y, x0, y0):
    return x0 + 2 <= x <= x0 + 16 and y0 + 1 <= y <= y0 + 13


def blue_set(im, j):
    x0, y0 = box(j); px = im.load()
    return set((x, y) for x in range(x0 + 2, x0 + 58) for y in range(y0 + 2, y0 + 35)
               if is_blue(px[x, y]) and not label_zone(x, y, x0, y0))


def expected(j, z, v, A, B, dots):
    x0, y0 = box(j)
    out = set()
    for zi, vi in zip(z, v):
        x = x0 + 3 + int((zi + A) / (2 * A) * 53 + 0.5)
        y = y0 + 33 - int((vi + B) / (2 * B) * 30 + 0.5)
        cells = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)] if dots else [(x, y)]
        out.update(c for c in cells if not label_zone(c[0], c[1], x0, y0))
    return out


def data_plot(png, which, report=False):
    vals = DARWIN if which == 'darwin' else ROSSI
    v = standard(vals); n = len(v); z = blom(n)
    A = 1.08 * max(abs(z[0]), abs(z[-1]))
    bmin = max(abs(v[0]), abs(v[-1]))
    im = Image.open(png).convert('RGB')
    hits = {}
    for j in range(1, 21):
        got = blue_set(im, j)
        for k in range(0, 4000):
            bd = bmin + k * 0.001                     # the largest size of a value of all 20 plots, from the data's up
            if expected(j, z, v, A, 1.08 * bd, n <= 50) == got:
                hits[j] = bd; break
    if report:
        print('plots whose points are the data\'s, with the largest size B/1.08 that fits: %s' % hits)
    return list(hits)[0] if len(hits) == 1 else None


def frame(png):
    im = Image.open(png).convert('RGB'); px = im.load()
    red, blue = [], []
    for j in range(1, 21):
        x0, y0 = box(j)
        edge = [(x, y0) for x in range(x0, x0 + 60)] + [(x, y0 + 1) for x in range(x0, x0 + 60)] + \
               [(x0, y) for y in range(y0, y0 + 37)] + [(x0 + 59, y) for y in range(y0, y0 + 37)]
        if sum(1 for p in edge if is_red(px[p])) > 0.9 * len(edge): red.append(j)
        if sum(1 for p in edge if is_blue(px[p])) > 0.9 * len(edge): blue.append(j)
    return red, blue


if __name__ == '__main__':
    print('data plot:', data_plot(sys.argv[1], sys.argv[2], report=True), ' frames (red, blue):', frame(sys.argv[1]))
