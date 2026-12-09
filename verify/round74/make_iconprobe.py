#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_iconprobe.py -- writes diagnostics/IconProbe_beta1.txt (round 74, 9 Dec 2026): can a program of ours carry a small
photograph?  Roger, 9 Dec 2026, 11:40: "CAn our programs use photos?", and at 11:49: "OK let's try that --small photos".

Other authors' programs in D:\\HP-Prime hold pictures in ICON lines (a PNG file written as hexadecimal digits) and draw them with
BLIT_P(G0, x, y, "name").  The first probe of this round held six ordinary PNG files, and the Virtual Calculator drew none of
them, though Check passed and GROBW_P gave their width.  A picture of another author's program (IMC2) drew at once.  The
difference: that picture's PNG has a tRNS chunk (one alpha value for each colour of its palette), and every alpha is 0.  A PNG
file says 0 for "see-through" and 255 for "solid", and the Prime reads the number the other way round, as its own colours do
(#AARRGGBB with AA = 0 solid).  An ordinary PNG has no alpha, which a PNG reader takes as 255: to the Prime, see-through.

So this probe holds seven made-up pictures of a stain on paper (drawn here with numpy from a fixed seed: no photograph of
anything), some with alpha 0 and some as an ordinary PNG, and draws each one:

    ipA  72 x 54, palette of 64, alpha 0        ipB  72 x 54, palette of 64, ordinary (no alpha)
    ipC  72 x 54, RGBA, alpha 0                 ipF  72 x 54, RGBA, ordinary (alpha 255)
    ipG  72 x 54, palette of 16 at 4 bits, alpha 0
    ipD  160 x 120, palette of 256, alpha 0     ipE  320 x 240, palette of 256, alpha 0

    python3 verify/round74/make_iconprobe.py
"""
import io, os, sys, binascii
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
OUT = os.path.join('diagnostics', 'IconProbe_beta1.txt')


def picture(w, h, seed=74):
    """a made-up photograph: off-white paper with uneven light and grain, and a dark red stain with a soft edge and a tail"""
    rng = np.random.RandomState(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    u, v = xx / w, yy / h
    paper = np.stack([236 - 26 * u - 10 * v, 232 - 28 * u - 12 * v, 220 - 30 * u - 16 * v], -1)
    paper += rng.normal(0, 3.0, (h, w, 1))
    a, c = np.radians(25), (0.46 * w, 0.52 * h)
    px, py = (xx - c[0]) * np.cos(a) + (yy - c[1]) * np.sin(a), -(xx - c[0]) * np.sin(a) + (yy - c[1]) * np.cos(a)
    d = np.sqrt((px / (0.30 * w)) ** 2 + (py / (0.085 * w)) ** 2)
    tail = np.sqrt(((px - 0.37 * w) / (0.07 * w)) ** 2 + (py / (0.022 * w)) ** 2)
    dot = np.sqrt(((px - 0.47 * w) / (0.02 * w)) ** 2 + (py / (0.02 * w)) ** 2)
    m = np.clip(np.maximum.reduce([1.15 - d, 1.15 - tail, 1.15 - dot]) * 6, 0, 1)[..., None]
    blood = np.stack([120 + 40 * np.clip(d, 0, 1), 8 + 10 * np.clip(d, 0, 1), 10 + 8 * np.clip(d, 0, 1)], -1) + rng.normal(0, 4.0, (h, w, 1))
    img = Image.fromarray(np.clip(paper * (1 - m) + blood * m, 0, 255).astype(np.uint8), 'RGB')
    return img.filter(ImageFilter.GaussianBlur(0.6))


def png(img, kind, colours=None):
    """kind: 'P0' a palette with a tRNS chunk of zeros; 'P' a palette, ordinary; 'RGBA0' alpha 0; 'RGBA' alpha 255"""
    kw = {}
    if kind in ('P0', 'P'):
        img = img.quantize(colours, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
        if kind == 'P0': kw['transparency'] = bytes(colours)
    else:
        img = img.convert('RGBA'); img.putalpha(0 if kind == 'RGBA0' else 255)
    b = io.BytesIO(); img.save(b, 'PNG', optimize=True, **kw)
    return b.getvalue()


small, mid, big = picture(72, 54), picture(160, 120), picture(320, 240)
ICONS = [('ipA', png(small, 'P0', 64), '72 x 54, palette 64, alpha 0'), ('ipB', png(small, 'P', 64), '72 x 54, palette 64, ordinary'),
         ('ipC', png(small, 'RGBA0'), '72 x 54, RGBA, alpha 0'), ('ipF', png(small, 'RGBA'), '72 x 54, RGBA, ordinary'),
         ('ipG', png(small, 'P0', 16), '72 x 54, palette 16, alpha 0'), ('ipD', png(mid, 'P0', 256), '160 x 120, palette 256, alpha 0'),
         ('ipE', png(big, 'P0', 256), '320 x 240, palette 256, alpha 0')]
head = ['#pragma mode( separator(.,;) integer(h32) )', '',
        '// ============================================================',
        '// ICONPROBE - beta 1 (a diagnostic, not one of the Statisticles)',
        '// Can a program carry a small photograph?  Seven made-up pictures',
        '//   of a stain on paper, each in an ICON line (a PNG file written',
        '//   as hexadecimal digits), drawn with BLIT_P(G0, x, y, "name"), as',
        '//   other authors\' programs in D:\\HP-Prime do (Pong, IMC2).',
        '// Roger, 9 Dec 2026, 11:40: "CAn our programs use photos?"',
        '// Written by verify/round74/make_iconprobe.py; the pictures are',
        '//   drawn there with numpy from a fixed seed.',
        '// WHAT IT SHOWS: the Prime draws a PNG only where its alpha is 0.',
        '//   A PNG file says 0 for see-through and 255 for solid, and the',
        '//   Prime reads the number the other way round.  So a picture needs',
        '//   a tRNS chunk of zeros (palette) or an alpha channel of zeros',
        '//   (RGBA); an ordinary PNG is not drawn at all.',
        '//']
for nm, data, what in ICONS:
    head.append('//   %s  %-31s %6s bytes of PNG, %7s characters here' % (nm, what, format(len(data), ','), format(2 * len(data), ',')))
head += ['// Page 1: A, B, C and F in a row, then D, and A at twice its size by',
         '//   the 10-argument BLIT_P.',
         '// Page 2: the whole-screen picture (E), then A, A copied through',
         '//   the graphic G1, and G at the right; the time of 20 drawings of',
         '//   E and 200 of A; and what GROBW_P and GROBH_P say about "ipA".',
         '// ============================================================', '']
body = '''EXPORT IP_VALS;

EXPORT IconProbe()
BEGIN
  LOCAL ipT, ipK, ipE1, ipA1, ipW, ipH;
  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;
  // ---- page 1 ----
  RECT_P(G0, 0, 0, 319, 239, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P("IconProbe 1/2.  Palette: A alpha 0, B ordinary.  RGBA: C alpha 0, F ordinary", G0, 4, 2, 1, #000000h, 312);
  BLIT_P(G0, 4, 18, "ipA");
  BLIT_P(G0, 82, 18, "ipB");
  BLIT_P(G0, 160, 18, "ipC");
  BLIT_P(G0, 238, 18, "ipF");
  TEXTOUT_P("D 160 x 120, palette 256", G0, 4, 76, 1, #000000h, 160);
  BLIT_P(G0, 4, 90, "ipD");
  TEXTOUT_P("A at twice its size", G0, 170, 76, 1, #000000h, 140);
  BLIT_P(G0, 170, 90, 314, 198, "ipA", 0, 0, 72, 54);
  TEXTOUT_P("Any key: page 2", G0, 4, 222, 1, #1E90FFh, 200);
  WAIT(-1);
  // ---- page 2 ----
  ipT := TICKS;
  FOR ipK FROM 1 TO 20 DO BLIT_P(G0, 0, 0, "ipE"); END;
  ipE1 := (TICKS - ipT) / 20;
  ipT := TICKS;
  FOR ipK FROM 1 TO 200 DO BLIT_P(G0, 244, 4, "ipA"); END;
  ipA1 := (TICKS - ipT) / 200;
  DIMGROB_P(G1, 72, 54, #FFFFFFh);
  BLIT_P(G1, 0, 0, "ipA");
  BLIT_P(G0, 244, 62, G1);
  BLIT_P(G0, 244, 120, "ipG");
  ipW := -1; ipH := -1;
  IFERR ipW := GROBW_P("ipA"); ipH := GROBH_P("ipA"); THEN ipW := -2; END;
  RECT_P(G0, 0, 200, 319, 239, #FFFFFFh, #FFFFFFh);
  TEXTOUT_P("IconProbe 2/2: E 320 x 240; at the right A, A through G1, and G", G0, 4, 202, 1, #000000h, 312);
  TEXTOUT_P("E: " + STRING(ROUND(ipE1, 2), 2, 2) + " ms a drawing.  A: " + STRING(ROUND(ipA1, 3), 2, 3) + " ms.  GROBW, GROBH: " +
    STRING(ipW, 1, 0) + ", " + STRING(ipH, 1, 0), G0, 4, 215, 1, #C800C8h, 312);
  TEXTOUT_P("Any key: end", G0, 4, 228, 1, #1E90FFh, 200);
  WAIT(-1);
  IP_VALS := {ipE1, ipA1, ipW, ipH};
  RETURN "IconProbe: E " + STRING(ROUND(ipE1, 2), 2, 2) + " ms, A " + STRING(ROUND(ipA1, 3), 2, 3) + " ms; see IP_VALS";
END;
'''
NL = chr(10)
src = NL.join(head) + NL + NL.join('ICON %s %s;' % (nm, binascii.hexlify(data).decode().upper()) for nm, data, what in ICONS) + NL + NL + body
io.open(OUT, 'w', encoding='utf-8', newline=NL).write(src)
for nm, data, what in ICONS: print('%s  %-31s %7d bytes, %7d characters' % (nm, what, len(data), 2 * len(data)))
print('wrote %s: %d characters' % (OUT, len(src)))
picture(72, 54).resize((288, 216), Image.NEAREST).save(os.path.join(HERE, 'iconprobe_test_picture_x4.png'))
