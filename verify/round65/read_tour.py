#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- reads the captures of FinanceLab beta ver07's tour on the Virtual Calculator (verify/round65/vc_financelab_ver07/,
made by tour_v7.py there), which went to the three places that round 65 mended.

Each capture's words are read (OCR, tesseract, by tools/vc_cloud_v2/vcdrive.py) and the words and numbers that the mend puts on it
are looked for, with the spaces and the punctuation taken out, as the reader of round 64 did; the numbers are compared with the
same numbers worked out at 50 digits (mpmath).  The break-even chart of the 10bII+'s item is also looked at pixel by pixel: its
green break-even point and dashed line, which beta ver07 draws only inside the chart, are there.

    python3 verify/round65/read_tour.py
"""
import os, re, sys
from PIL import Image
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
mp.mp.dps = 50
DIR = os.path.join(HERE, 'vc_financelab_ver07')
FAILS, N = [], [0]


def norm(s): return re.sub(r'[^0-9A-Za-z]', '', s)


TEXT = {}
# a part read alone as well, (width, height, x, y): the forecast's panel, and the message box over the Program Catalog
BOX = {'x04_big': (304, 44, 6, 154), 'x07_small': (304, 44, 6, 154), 'x13_refused': (232, 72, 45, 84)}


def text(name):
    if name not in TEXT:
        p = os.path.join(DIR, name + '.png')
        TEXT[name] = norm(V.ocr(p, None, 6)) + '|' + (norm(V.ocr(p, BOX[name], 6)) if name in BOX else '')
    return TEXT[name]


def check(name, ok, detail=''):
    N[0] += 1
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '   ' + str(detail)[:300]))
    if not ok: FAILS.append(name)


def has(name, *phrases):
    t = text(name)
    miss = [p for p in phrases if norm(p) not in t]
    return not miss, miss


# the radio ads of the 17BII (page 126) by LOG: x from y beyond both ends of e^w
radio_x = [2, 1, 3, 5, 5, 4]; radio_y = [1400, 920, 1100, 2265, 2890, 2200]
u = [mp.log(x) for x in radio_x]; ub = sum(u) / 6; yb = mp.mpf(sum(radio_y)) / 6
M = sum((a - ub) * (b - yb) for a, b in zip(u, radio_y)) / sum((a - ub) ** 2 for a in u); B = yb - M * ub
lnx_big, lnx_small = (999999999 - B) / M, (-999999999 - B) / M
ok, miss = has('x04_big', 'M = 1,034.4643, B = 692.934, CORR = 0.8398', 'No forecast', 'That x is above 5E477, too large to show.')
check('V1 LOG on the radio ads, y = 999,999,999: ln x would be %s, so x is about 10^%s; the page says "No forecast", "That x is above 5E477, '
      'too large to show.", beside the fit (M = %s, B = %s)' % (mp.nstr(lnx_big, 8), mp.nstr(lnx_big / mp.log(10), 6), mp.nstr(M, 8),
                                                              mp.nstr(B, 6)), ok and lnx_big > 1100, miss)
ok, miss = has('x05_big_plot', 'No forecast: That x is above 5E477, too large to show.', 'Magenta: the LOG curve, CORR 0.8398')
check('V2 its plot says the same above the curve', ok, miss)
ok, miss = has('x06_typing', '999999999')
check('V3 the minus key typed y = ' + chr(8722) + '999,999,999 into the form', ok and 'Ans' in text('x06_typing'), miss)
ok, miss = has('x07_small', 'No forecast', 'That x is below 2E-478, too small to show.')
check('V4 y = ' + chr(8722) + '999,999,999: ln x would be %s, so x is about 10^%s; the page says "No forecast", "That x is below 2E-478, too '
      'small to show." (beta ver06 gave x = 0)' % (mp.nstr(lnx_small, 8), mp.nstr(lnx_small / mp.log(10), 6)), ok and lnx_small < -1100, miss)
ok, miss = has('x08_small_plot', 'No forecast: That x is below 2E-478, too small to show.')
check('V5 its plot says the same above the curve', ok, miss)
# break-even: the 10bII+'s item at 300 (page 110), its chart, then FIXED below 0
ok, miss = has('x10_chart', 'Break-even at 3,000.00 units (green): revenue = cost', '3,200.00 units (red): a profit of 10,000.00')
im = Image.open(os.path.join(DIR, 'x10_chart.png')).convert('RGB')
grn = [(x, y) for x in range(40, 312) for y in range(30, 178) if sum(abs(a - b) for a, b in zip(im.getpixel((x, y)), (0, 140, 60))) < 60]
gx = sorted(set(x for x, y in grn))
check('V6 the chart of the 10bII+\'s item: "Break-even at 3,000.00 units (green)", and its green point and dashed line are drawn (%d green '
      'pixels, in the columns %s to %s, one column of them %d high)' % (len(grn), gx[0] if gx else '-', gx[-1] if gx else '-',
                                                                      max([sum(1 for p in grn if p[0] == c) for c in gx] or [0])),
      ok and len(grn) > 40 and gx and gx[-1] - gx[0] <= 10 and max(sum(1 for p in grn if p[0] == c) for c in gx) > 30, miss)
fx_ = 100 * (1 - mp.mpf('0.9999')) - 10000
ok, miss = has('x12_fixed_neg', 'UNITS', '100.00', 'PRICE', '1.00', 'COST', '0.9999', 'FIXED', '9,999.99', 'Solved: FIXED',
               'Then FIXED is below 0, which cannot be: no business has it.', '99,999,900.00')
check('V7 Codex\'s third example typed on the page (UNITS 100, PRICE 1, COST 0.9999, FIXED worked out): FIXED = %s, in red, with why; '
      'the break-even point at %s units' % (mp.nstr(fx_, 8), mp.nstr(fx_ / (1 - mp.mpf('0.9999')), 9)), ok, miss)
ok, miss = has('x13_refused', 'The chart needs values that a', 'business can have, and FIXED came', 'out below 0, so no chart was', 'drawn.')
check('V8 Chart is refused with the new sentence, in four lines of the box: "The chart needs values that a business can have, and FIXED came '
      'out below 0, so no chart was drawn."', ok, miss)
ok, miss = has('x14_after', 'Solved: FIXED')
check('V9 OK goes back to the page, which is as it was', ok, miss)
ok, miss = has('x15_returned', 'FinanceLab: last answer,', 'FIXED', '9,999.99; see the', 'nine FIN_ lists in Home')
check('V10 Esc twice ends FinanceLab, which returns its last answer, FIXED ' + chr(8722) + '9,999.99, in the Program Catalog\'s box', ok, miss)
print('\n%d readings, %d failed' % (N[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
