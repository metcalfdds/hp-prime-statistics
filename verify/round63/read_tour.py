#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- reads the captures of FinanceLab beta ver05's tour of its two new pages on the Virtual Calculator
(verify/round63/vc_financelab_ver05/).

The calculator worked out every number on these screens in its own 12 digits.  Each capture's words are read (OCR, tesseract, by
tools/vc_cloud_v2/vcdrive.py; a message box alone, cut from the capture by its frame) and the numbers on it are compared, digit
for digit, with the same numbers worked out at 50 digits or exactly by icnv_deprc_reference_v1.py and written as the program
writes them: rates with up to four decimals, money with two.  Where a finger chose the value (P dragged along the curve), the value
is read off the screen first and the number beside it is worked out at that value.  The plots are also looked at pixel by pixel:
the curve in blue, the point in red, the rate at every instant in green; the steps in blue beside the magenta curve; the three
methods' lines and bars in magenta, green and blue.

    python3 verify/round63/read_tour.py
"""
import os, re, sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F
from PIL import Image
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V
import icnv_deprc_reference_v1 as RF
mp.mp.dps = 50
DIR = os.path.join(HERE, 'vc_financelab_ver05')
FAILS, N = [], [0]


def fx(x, d):
    return str(Decimal(mp.nstr(mp.mpf(x), 40)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def trim(t, k):
    if '.' not in t: return t
    a, b = t.split('.')
    while len(b) > k and b.endswith('0'): b = b[:-1]
    return a + ('.' + b if b else '')


def dec4(x): return trim(fx(x, 4), 2)
def money(x): return '{:,.2f}'.format(x)
def dig(s): return re.sub(r'[^0-9]', '', s)


TEXT = {}
BOX = {'r21_refused': (230, 100, 44, 93), 'r23_returned': (222, 115, 47, 84), 's04_returned': (222, 115, 47, 84)}


def text(name):
    if name not in TEXT:
        TEXT[name] = V.norm(V.ocr(os.path.join(DIR, name + '.png'), BOX.get(name), 6))
    return TEXT[name]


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


BLUE, RED, GRN, MAG = (0, 60, 200), (255, 0, 0), (0, 140, 60), (200, 0, 200)

has('r01_welcome', [], ['beta ver05', 'Six pages', 'Interest rates: nominal and effective, with two plots', 'Depreciation: three methods, year by year'])
has('r02_menu', [], ['Interest rates: NOM% and EFF%', 'Depreciation: DB, SOYD, SL', 'Help', 'Quit'])
e4 = RF.eff(6.7, 4)
has('r03_icnv', [dec4(e4), dec4(100 + e4), dec4(RF.eff(6.7))], ['Solved: EFF%', 'Compounded quarterly, 4 times a year (the PER menu)'])
has('r04_curve', [dec4(e4)], ['At P = 4, EFF% is'])
colours('r04_curve', (40, 32, 312, 176), {'blue curve': (BLUE, 150), 'red point': (RED, 20), 'green line': (GRN, 40)})
for c in ('r05_curve_drag', 'r06_curve_left', 'r07_icnv_after'):
    m = re.search(r'AtP(\d+)EFFis', text(c)) or re.search(r'Compounded(\d+)timesayear', text(c))
    if m:
        P = int(m.group(1))
        has(c, [dec4(RF.eff(6.7, P))], [])
    else:
        N[0] += 1; FAILS.append(c); print('FAIL  ' + c + ': no P read')
has('r08_grow', [dec4(100 + RF.eff(6.7, 1000))], ['Blue: 1,000 times a year, 100 grows to', 'Magenta: every instant, ' + dec4(100 + RF.eff(6.7))])
colours('r08_grow', (40, 32, 312, 176), {'blue steps': (BLUE, 150)})
has('r09_grow_left', [dec4(100 + RF.eff(6.7, 4))], ['Blue: quarterly, 4 times a year, 100 grows to'])
colours('r09_grow_left', (40, 32, 312, 176), {'blue steps': (BLUE, 150), 'magenta curve': (MAG, 100)})
has('r10_cont', [dec4(RF.eff(6.7))], ['continuous', 'Compounded at every instant (the CONT menu)'])
has('r11_grow_cont', [dec4(100 + RF.eff(6.7))], ['At every instant, 100 grows to'])
colours('r11_grow_cont', (40, 32, 312, 176), {'magenta curve': (MAG, 150)})
has('r12_canada', [dec4(RF.nom(12.36, 12))], ['Solved: NOM%', '12.36'])
has('r13_18monthly', [dec4(RF.eff(18, 12))], ['Solved: EFF%'])
m5 = RF.rdv_cents(10000, 500, 5, 200)
y1 = [RF.year(m5[k], 1) for k in ('DB', 'SOYD', 'SL')]
has('r14_deprc', [money(v) for yy in y1 for v in yy], ['Year 1 of 5', 'DB, 200%'])
has('r15_plot', [money(F(50000 + m5[k][1], 100)) for k in ('DB', 'SOYD', 'SL')], ['Book value after year 1 of 5'])
colours('r15_plot', (40, 32, 312, 176), {'DB magenta': (MAG, 60), 'SOYD green': (GRN, 60), 'SL blue': (BLUE, 60), 'year red': (RED, 20)})
has('r16_plot_y3', [money(F(50000 + m5[k][3], 100)) for k in ('DB', 'SOYD', 'SL')], ['Book value after year 3 of 5'])
has('r17_bars', [money(RF.year(m5[k], 3)[0]) for k in ('DB', 'SOYD', 'SL')], ['Depreciation in year 3 of 5'])
colours('r17_bars', (40, 32, 312, 176), {'DB magenta': (MAG, 100), 'SOYD green': (GRN, 100), 'SL blue': (BLUE, 100), 'year red': (RED, 20)})
y3 = [RF.year(m5[k], 3) for k in ('DB', 'SOYD', 'SL')]
has('r18_deprc_y3', [money(v) for yy in y3 for v in yy], ['Year 3 of 5'])
cam = RF.rdv_cents(12000, 500, 10, 200)
yc = [RF.year(cam[k], 3) for k in ('DB', 'SOYD', 'SL')]
has('r19_camera', [money(v) for yy in yc for v in yy] + ['1,672.72'], ['Year 3 of 10'])
has('r20_camera_plot', [money(RF.year(cam[k], 3)[0]) for k in ('DB', 'SOYD', 'SL')], ['Depreciation in year 3 of 10'])
colours('r20_camera_plot', (40, 32, 312, 176), {'DB magenta': (MAG, 100), 'SOYD green': (GRN, 100), 'SL blue': (BLUE, 100), 'year red': (RED, 20)})
has('r21_refused', [], ['YR# must be a whole number from 1 to LIFE (10), so nothing was changed.'])
has('r22_help1', [], ['Depreciation help 1/2: Three methods', '5 + 4 + 3 + 2 + 1 = 15'])
has('r23_returned', [], ['FinanceLab: last answer', 'see the six FIN_ lists in Home'])

# ---- the second tour (tour_half_cents.py): values exactly half a cent, after Codex's review of pull request #86 ----
cx = RF.rdv_cents('999951950.00', 0, 19, 3)
has('s02_codex_half', [money(v) for k in ('DB', 'SOYD', 'SL') for v in RF.year(cx[k], 2)] + ['996,796,699.96'], ['Year 2 of 19', 'DB, 3%'])
hc = RF.rdv_cents('8975.41', '5557.81', 19, 150)
has('s03_year1_half', [money(v) for k in ('DB', 'SOYD', 'SL') for v in RF.year(hc[k], 1)] + ['2,709.02'], ['Year 1 of 19', 'DB, 150%'])
has('s04_returned', [money(RF.year(hc['DB'], 1)[0])], ['FinanceLab: last answer, DB', 'in year 1'])

print('%d readings, %d failed%s' % (N[0], len(FAILS), (': ' + ', '.join(FAILS)) if FAILS else ''))
