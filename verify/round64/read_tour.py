#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- reads the captures of FinanceLab beta ver06's tour of its three new pages on the Virtual Calculator
(verify/round64/vc_financelab_ver06/, made by tour_pages.py there).

The calculator worked out every number on these screens in its own 12 digits.  Each capture's words are read (OCR, tesseract, by
tools/vc_cloud_v2/vcdrive.py; a message box alone, cut from the capture by its frame) and the numbers on it are compared, digit
for digit, with the same numbers worked out at 50 digits by fcst_eoq_brev_reference_v1.py, rounded to the decimals that the
calculator chose to show (up to four, each decided by its bound).  Where a finger chose the value (x on the forecasting plot, the
order size, the units sold), the value is read off the screen first and the number beside it is worked out at that value.  The
plots are also looked at pixel by pixel: the curves, the points and the lines in their colours.

    python3 verify/round64/read_tour.py
"""
import os, re, sys
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V
import fcst_eoq_brev_reference_v1 as RF
mp.mp.dps = 50
DIR = os.path.join(HERE, 'vc_financelab_ver06')
FAILS, N = [], [0]


def fx(x, d):
    """x to d decimals, a half away from zero, with commas"""
    v = Decimal(mp.nstr(mp.mpf(x), 40, strip_zeros=False)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return '{:,}'.format(v)


def dig(s): return re.sub(r'[^0-9]', '', s)


TEXT = {}
BOX = {'r13_refused': (232, 50, 44, 98), 'r25_returned': (272, 72, 46, 82)}


def text(name):
    if name not in TEXT:
        TEXT[name] = V.norm(V.ocr(os.path.join(DIR, name + '.png'), BOX.get(name), 6))
    return TEXT[name]


def line(name, y, h=14, x=4, w=312):
    """one line of a capture read alone, with its punctuation (tesseract misses a line of font 2 in a coloured panel, and runs
    the digits of two numbers together when the commas and points are taken out: Lessons Learned v7zzzc, section 16)"""
    return V.ocr(os.path.join(DIR, name + '.png'), (w, h, x, y), 7).replace(' ,', ',').replace(', ', ',')


def has_line(name, y, what, words, h=14):
    t = line(name, y, h)
    miss = [w for w in what if w not in t.replace(' ', '')]
    miss += [w for w in words if V.norm(w).lower() not in V.norm(t).lower()]
    N[0] += 1
    print(('ok    ' if not miss else 'FAIL  ') + name + ' (line at y = %d): ' % y + ', '.join(list(what) + list(words))
          + (('   missing: %s; read "%s"' % (miss, t)) if miss else ''))
    if miss: FAILS.append(name)
    return t


def has(name, what, words):
    t = text(name)
    miss = [w for w in what if dig(w) not in t]
    miss += [w for w in words if V.norm(w).lower() not in t.lower()]
    N[0] += 1
    print(('ok    ' if not miss else 'FAIL  ') + name + ': ' + ', '.join(list(what) + list(words)) + (('   missing: %s' % miss) if miss else ''))
    if miss: FAILS.append(name)


def colours(name, box, want):
    im = Image.open(os.path.join(DIR, name + '.png')).convert('RGB')
    cnt = {k: 0 for k in want}
    for x in range(box[0], box[2]):
        for y in range(box[1], box[3]):
            p = im.getpixel((x, y))
            for k, (c, n) in want.items():
                if max(abs(p[j] - c[j]) for j in range(3)) <= 12: cnt[k] += 1
    bad = [k for k, (c, n) in want.items() if cnt[k] < n]
    N[0] += 1
    print(('ok    ' if not bad else 'FAIL  ') + name + ': pixels ' + ', '.join('%s %d (at least %d)' % (k, cnt[k], want[k][1]) for k in want))
    if bad: FAILS.append(name + ' pixels')


BLUE, RED, GRN, MAG, ORNG, BLK = (0, 60, 200), (255, 0, 0), (0, 140, 60), (200, 0, 200), (255, 69, 0), (0, 0, 0)
PLOT = (40, 32, 312, 176)

LIN = RF.fit(*RF.ADS, 1); EXP = RF.fit(*RF.ADS, 3)
has('r01_welcome', [], ['beta ver06', 'Nine pages', 'Forecasting: a line or a curve through pairs of numbers',
                        'Order size (EOQ) and break-even, each with its plot', "FinanceLab's list; Esc there ends FinanceLab."])
has('r02_menu', [], ['FinanceLab: Cancel or Esc quits', 'Forecast, EOQ, break-even', 'Depreciation: DB, SOYD, SL', 'Help'])
has('r03_more', [], ['Forecasting: curve fits', 'Order size: EOQ', 'Break-even: units and profit'])
has('r04_fcst', [fx(LIN['M'], 3), fx(LIN['B'], 2), fx(LIN['r'], 4)], ['for x = 7.00, by LIN', 'CORR: LIN 0.8995, LOG 0.8398, EXP 0.9097, PWR 0.8704'])
has_line('r04_fcst', 156, ['y=' + fx(RF.y_of(LIN, 7), 3)], ['Forecast'], 17)
has('r05_model', ['0.8398', '0.9097', '0.8704'], ['Curve-fitting model', 'LIN: B + M x, CORR 0.8995', 'Best fit: the largest'])
has('r06_best', [fx(EXP['M'], 4), fx(EXP['B'], 3), fx(EXP['r'], 4)], ['6 pairs (x, y); EXP', 'for x = 7.00, by EXP'])
has_line('r06_best', 156, ['y=' + fx(RF.y_of(EXP, 7), 3)], ['Forecast'], 17)
has('r07_plot', [fx(RF.y_of(EXP, 7), 3)], ['EXP: x = 7.00 gives y =', 'Magenta: the EXP curve, CORR 0.9097'])
colours('r07_plot', PLOT, {'magenta curve': (MAG, 150), 'red point': (RED, 20), 'black pairs': (BLK, 60)})
for c in ('r08_drag', 'r09_all'):
    m = re.search(r'EXPx(\d)(\d\d)givesy', text(c))
    if m:
        x = mp.mpf(m.group(1) + '.' + m.group(2))
        has(c, [fx(RF.y_of(EXP, x), 3)], ['gives y ='])
    else:
        N[0] += 1; FAILS.append(c); print('FAIL  ' + c + ': no x read')
colours('r09_all', PLOT, {'blue LIN': (BLUE, 60), 'green LOG': (GRN, 60), 'orange EXP': (ORNG, 60), 'magenta PWR': (MAG, 60)})
has('r09_all', [], ['Blue LIN, green LOG, orange EXP, magenta PWR'])
has('r11_ex12c', [], ['7 pairs (x, y); LIN', 'for y = 48.00'])
# the decimals are the calculator's own choice (its bound decides them), so the number read is compared with the exact value
# rounded to as many decimals as it shows (here three)
t11 = line('r11_ex12c', 156, 17)
m11 = re.search(r'x = ?([\d,]+\.(\d+))', t11)
d11 = len(m11.group(2)) if m11 else 2
has_line('r11_ex12c', 156, ['x=' + fx(RF.x_of(RF.fit(*RF.HOURS, 1), 48), d11)], ['Forecast'], 17)
P3 = RF.fit(*RF.DRINKS3, 4)
has('r12_ex_pwr', [fx(RF.x_of(P3, 800), 4), fx(P3['r'], 4)], ['3 pairs (x, y); PWR', 'for y = 800.00'])
has('r13_refused', [], ['y can have at most four decimals, so nothing was changed.'])
q = RF.eoq(35, 10000, 20, 4.73); c = RF.costs(35, 10000, 20, 4.73, q)
has('r14_eoq', [fx(q, 4), fx(10000 / q, 4), fx(365 * q / 10000, 4), fx(c[0], 4), fx(c[2], 4)],
    ['Solved: EOQ =', 'orders a year, one every', 'At the EOQ the two are equal, and their total is least.'])
has('r15_eoq_plot', [fx(q, 4), fx(c[2], 4)], ['(green):', 'a year, the least'])
colours('r15_eoq_plot', PLOT, {'blue ordering': (BLUE, 80), 'orange carrying': (ORNG, 80), 'magenta both': (MAG, 150), 'green EOQ': (GRN, 30)})
t16 = line('r16_eoq_drag', 189)
m = re.search(r'Order ?([\d,]+\.\d\d)', t16)
if m:
    qq = mp.mpf(m.group(1).replace(',', '')); cc = RF.costs(35, 10000, 20, 4.73, qq)
    has_line('r16_eoq_drag', 189, [fx(cc[2], 4)], ['Order', 'a year'])
    colours('r16_eoq_drag', PLOT, {'green EOQ': (GRN, 30), 'red tried': (RED, 15)})
    t17 = line('r17_stock', 12)
    ms = re.search(r'Orders of ?([\d,]+\.\d\d)', t17)
    qs = mp.mpf(ms.group(1).replace(',', '')) if ms else qq
    has_line('r17_stock', 12, [fx(mp.mpf(10000) / qs, 4), fx(mp.mpf(365) * qs / 10000, 2)], ['a year, one every'])
    has('r17_stock', [fx(qs / 2, 2)], ['Green: the average stock, half an order'])
    colours('r17_stock', PLOT, {'blue stock': (BLUE, 150), 'green average': (GRN, 30)})
else:
    N[0] += 1; FAILS.append('r16_eoq_drag'); print('FAIL  r16_eoq_drag: no order size read: "%s"' % t16)
has('r18_eoq_fixco', ['35.00'], ['Solved: FIXCO ='])
has('r19_brev', ['3,200.00', '3,000.00', '50.00', '960,000.00'], ['Solved: UNITS =', 'Break-even: FIXED / (PRICE - COST) =', 'PROFIT = UNITS'])
has('r20_chart', ['3,000.00', '3,200.00', '10,000.00'], ['Break-even at', 'units (green): revenue = cost', 'units (red): a profit of'])
colours('r20_chart', PLOT, {'blue revenue': (BLUE, 150), 'magenta cost': (MAG, 150), 'green point': (GRN, 20), 'red units': (RED, 40)})
t21 = line('r21_chart_drag', 189)
m = re.search(r'([\d,]+\.\d\d) ?units', t21)
if m:
    u = mp.mpf(m.group(1).replace(',', ''))
    has_line('r21_chart_drag', 189, [fx(abs(50 * u - 150000), 2)], ['units (red): a ' + ('profit' if u >= 3000 else 'loss') + ' of'])
    has('r22_brev_after', [fx(u, 2), fx(50 * u - 150000, 2)], ['Solved: PROFIT ='])
else:
    N[0] += 2; FAILS += ['r21_chart_drag', 'r22_brev_after']; print('FAIL  r21_chart_drag: no units read: "%s"' % t21)
has('r23_filters', ['220,000.00', '10,000.00', '45.00', '23.00'], ['Solved: FIXED ='])
has('r24_help1', [], ['Break-even help 1/2: Profit and loss', 'PROFIT = UNITS'])
has('r25_returned', ['220,000.00'], ['FinanceLab: last answer,', 'FIXED 220,000.00; see the', 'nine FIN_ lists in Home'])

print('%d readings, %d failed%s' % (N[0], len(FAILS), (': ' + ', '.join(FAILS)) if FAILS else ''))
