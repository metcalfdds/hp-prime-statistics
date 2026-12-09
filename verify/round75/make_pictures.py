#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_pictures.py -- paints the six stains of SpatterLab beta ver02's page of one stain (round 75, 9 Dec 2026), for the
angles of impact 10, 20, 30, 45, 60 and 90 degrees, and writes them to verify/round75/pictures/sxP10.png ... sxP90.png.

Roger, 9 Dec 2026, 12:27: "the drawn images are fine, but those from the photograph test worked ok too", and at 12:29: "well,
let's do version 2 so we can demo how to do that".

Each picture is painted here with numpy from a fixed seed; it is not a photograph of anything.  It is 120 by 54 pixels: paper
with uneven light and grain, and a stain 16 pixels wide and 16 / sin A long, its long axis across the picture, with a darker
rim, and for an angle under 75 degrees a tail and a small drop at its right end (the way the drop was moving).

Each is saved as a PNG file with a palette of 32 colours and a tRNS chunk of 32 zeros, because the Prime draws a pixel of a
picture only where its alpha is 0 (diagnostics/IconProbe_beta1.txt, round 74).

    python3 verify/round75/make_pictures.py            (writes the six files and pictures_x3.png, a sheet 3 times their size)
"""
import io, os
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ANGLES = (10, 20, 30, 45, 60, 90)
W, H, COLOURS = 120, 54, 32


def paint(angle):
    rng = np.random.RandomState(7500 + angle)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    u, v = xx / W, yy / H
    paper = np.stack([238 - 20 * u - 8 * v, 234 - 22 * u - 10 * v, 222 - 24 * u - 14 * v], -1) + rng.normal(0, 2.5, (H, W, 1))
    a = 8 / np.sin(np.radians(angle))                       # the stain's half length; its half width is 8
    tail = min(14.0, 0.25 * a + 4) if angle < 75 else 0.0
    extra = tail + 8 if tail else 0.0                       # the tail, a gap and the small drop
    cx, cy = (W - (2 * a + extra)) / 2 + a, H / 2 + 0.5
    d = np.sqrt(((xx - cx) / a) ** 2 + ((yy - cy) / 8) ** 2)
    m = np.clip((1.06 - d) * 7, 0, 1)
    if tail:
        tx = xx - (cx + a - 2)                               # along the tail, from just inside the stain's end
        half = 3.2 * np.clip(1 - tx / (tail + 2), 0, 1) + 0.6
        mt = np.clip((half - np.abs(yy - cy)) * 1.5, 0, 1) * ((tx >= 0) & (tx <= tail + 2))
        dd = np.sqrt((xx - (cx + a + tail + 4.5)) ** 2 + (yy - cy) ** 2)
        m = np.maximum.reduce([m, mt, np.clip((2.4 - dd) * 1.5, 0, 1)])
    rim = np.clip(1 - np.abs(d - 0.92) / 0.14, 0, 1)        # a darker rim, as on a dried stain
    blood = np.stack([150 - 38 * rim, 14 - 6 * rim, 16 - 6 * rim], -1) + 14 * np.clip(0.6 - d, 0, 1)[..., None] + rng.normal(0, 3.5, (H, W, 1))
    img = Image.fromarray(np.clip(paper * (1 - m[..., None]) + blood * m[..., None], 0, 255).astype(np.uint8), 'RGB')
    return img.filter(ImageFilter.GaussianBlur(0.5))


def png(img, palette):
    q = img.quantize(palette=palette, dither=Image.FLOYDSTEINBERG)
    b = io.BytesIO(); q.save(b, 'PNG', optimize=True, transparency=bytes(COLOURS))
    return b.getvalue()


def pictures():
    """{angle: the PNG file's bytes}.  One palette of 32 colours serves all six pictures: it is taken from the six laid side
    by side, with the long stain of 10 degrees three times, so that the reds have their share of the colours and the small
    round stain of 90 degrees is not left with one pale red."""
    painted = {a: paint(a) for a in ANGLES}
    both = Image.new('RGB', (W, H * 8))
    for k, a in enumerate((10, 10, 10) + ANGLES[1:]):
        both.paste(painted[a], (0, k * H))
    palette = both.quantize(COLOURS, method=Image.MEDIANCUT, dither=Image.NONE)
    return {a: png(painted[a], palette) for a in ANGLES}


if __name__ == '__main__':
    pics = pictures()
    sheet = Image.new('RGB', (3 * (3 * W + 12) + 12, 2 * (3 * H + 12) + 12), 'white')
    for k, a in enumerate(ANGLES):
        open(os.path.join(HERE, 'pictures', 'sxP%d.png' % a), 'wb').write(pics[a])
        im = Image.open(io.BytesIO(pics[a])).convert('RGB').resize((3 * W, 3 * H), Image.NEAREST)
        sheet.paste(im, (12 + (k % 3) * (3 * W + 12), 12 + (k // 3) * (3 * H + 12)))
        print('sxP%d.png  %d bytes, %d characters in the program' % (a, len(pics[a]), 2 * len(pics[a])))
    sheet.save(os.path.join(HERE, 'pictures_x3.png'))
    print('all six: %d characters' % sum(2 * len(p) for p in pics.values()))
