#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_tour.py -- reads the captures of FinanceLab beta ver03's tours on the Virtual Calculator (verify/round61/vc_financelab_ver03/).

The calculator worked out every number on these screens in its own 12 digits.  Each capture's words are read (OCR, tesseract, by
tools/vc_cloud_v2/vcdrive.py) and the numbers on it are compared, digit for digit, with the same numbers worked out at 50 digits by
round61/bond_reference_v1.py and round61/cflo_amrt_reference_v1.py (mpmath) and written as the program writes them: prices and yields with
up to four decimals, rates with up to six, money with two.  Where a finger or a key chose the value (a yield dragged to 13.33%, I% dragged
to 10.82%), the value is read off the screen first and the number beside it is worked out at that value.  The plots are also looked at
pixel by pixel: the curve in blue, the point in red, the IRR% rates in green, the bars in magenta and blue.

    python3 verify/round61/read_tour.py
"""
import os, re, sys, datetime
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V
import bond_reference_v1 as BR
import cflo_amrt_reference_v1 as CR
mp.mp.dps = 50
DIR = os.path.join(HERE, 'vc_financelab_ver03')
D = datetime.date
FAILS, N = [], [0]


def fx(x, d):
    t = str(Decimal(mp.nstr(mp.mpf(x), 40)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    return t


def trim(t, k):
    if '.' not in t: return t
    a, b = t.split('.')
    while len(b) > k and b.endswith('0'): b = b[:-1]
    return a + ('.' + b if b else '')


def dec4(x): return trim(fx(x, 4), 2)
def rate6(x): return trim(fx(x, 6), 2)
def rates(x): return tuple(trim(fx(x, d), 2) for d in (6, 5, 4))     # the program shows the decimals that its bound decides


def ipct(s):
    """I% as read after "At": tesseract reads "I% = " as "1" or "I", so a fifth digit in front is that 1"""
    if len(s) >= 5 and s[0] == '1': s = s[1:]
    return mp.mpf(s) / 100
def dig(s): return re.sub(r'[^0-9]', '', s)


TEXT = {}


def text(name):
    if name not in TEXT:
        TEXT[name] = V.norm(V.ocr(os.path.join(DIR, name + '.png'), None, 6))
    return TEXT[name]


PANEL = {}


def panel(name):
    """the first line of the answer's green panel (font 2, green on light green), read alone: tesseract misses it in the whole page"""
    if name not in PANEL:
        PANEL[name] = V.norm(V.ocr(os.path.join(DIR, name + '.png'), (308, 17, 6, 155), 7))
    return PANEL[name]


def has(name, what, words, first_line=False):
    """every expected number (its digits; a tuple is a choice of texts, any one of which will do) and word is in the capture's text
    (words compared without case, because tesseract reads a menu's item number into its first letter)"""
    t = text(name) + (panel(name) if first_line else '')
    miss = [w for w in what if (all(dig(a) not in t for a in w) if isinstance(w, tuple) else dig(w) not in t)]
    miss += [w for w in words if V.norm(w).lower() not in t.lower()]
    N[0] += 1
    print(('ok    ' if not miss else 'FAIL  ') + name + ': ' + ', '.join([' or '.join(w) if isinstance(w, tuple) else w for w in what] + words)
          + (('   missing: %s' % miss) if miss else ''))
    if miss: FAILS.append(name)


def colours(name, box, want):
    """counts of pixels of each named colour inside box = (x0, y0, x1, y1)"""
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

# ---------------------------------------------------------------- the opening page and FinanceLab's menu
for c in ('g01_welcome', 'h01_welcome'):
    has(c, [], ['beta ver03', 'Beyond the Iconic 12C: Doing Business with the Prime', 'Four pages'])
has('f02_menu', [], ['Classic 12C (money over time)', 'Bonds: price and yield', 'Cash flows: NPV and IRR', 'Amortization of a loan', 'Help', 'Quit'])

# ---------------------------------------------------------------- bonds
S82, M82 = D(2004, 4, 28), D(2018, 6, 4)
p82, ai82 = BR.price(S82, M82, 6.75, 4.75)
for c in ('f03_bond', 'g02_bond'):
    has(c, [dec4(p82), dec4(ai82), dec4(p82 + ai82)], ['Accrued: 146 of 183 days since the coupon of 4 Dec 2003', '29 coupons of 3.375'])
sl = -mp.diff(lambda y: BR.price(S82, M82, 6.75, y)[0], mp.mpf('4.75'))
has('f04_curve', [dec4(p82), fx(sl, 2)], ['At YLD% 4.75, PRICE is'])
colours('f04_curve', (40, 32, 312, 176), {'blue curve': (BLUE, 200), 'red point': (RED, 20), 'magenta tangent': (MAG, 20)})
for c in ('f05_curve_drag', 'f06_curve_left'):
    m = re.search(r'AtYLD(\d+)PRICEis(\d+)', text(c))
    y = mp.mpf(m.group(1)) / 100 if m else None
    has(c, [dec4(BR.price(S82, M82, 6.75, y)[0])] if m else ['(no yield read)'], [])
has('f07_bond_after', [dec4(BR.price(S82, M82, 6.75, mp.mpf('13.23'))[0])], ['13.23'])
has('f09_yield_122', [dec4(BR.yld_from(S82, M82, 6.75, mp.mpf('122.125')))], ['122.125'])
has('f10_30_360', [dec4(BR.price(D(2004, 8, 28), D(2008, 6, 1), 5.5, mp.mpf('4.75'), 100, 2, '360')[0])], ['30/360 days'])
has('f11_yearly', [dec4(BR.price(D(2004, 8, 15), D(2023, 12, 1), 6.5, 7, 100, 1, 'actual')[0])], ['Coupons once a year'])
has('f12_zero', [dec4(BR.price(D(1986, 5, 19), D(2000, 6, 30), 0, 10, 100, 2, '360')[0])], ['a zero coupon bond'])
has('f13_call', [dec4(BR.yld_from(D(2012, 4, 15), D(2020, 10, 15), 5.5, 101, 104, 2, 'actual'))], ['redeemed at 104'])
has('g05_mat_ok', [dec4(BR.price(S82, D(2030, 12, 31), 6.75, mp.mpf('4.75'))[0])], ['31 Dec 2030'])
has('g07_price99', [dec4(BR.yld_from(S82, D(2030, 12, 31), 6.75, 99))], ['99.00'])

# ---------------------------------------------------------------- cash flows
CF1 = CR.CF1
irr1 = CR.irrs(CF1)[0]
for c in ('g09_cflo', 'h02_cflo'):
    has(c, [fx(CR.npv(10.5, CF1), 2), fx(CR.nus(10.5, CF1), 2), fx(CR.nfv(10.5, CF1), 2), '54,000.00'], ['NPV ='], first_line=True)
has('g10_irr', [rates(irr1)], ['IRR% ='])
has('g11_npv', [fx(CR.npv(10.5, CF1), 2), rates(irr1)], ['Green: IRR%'])
colours('g11_npv', (60, 32, 312, 176), {'blue curve': (BLUE, 150), 'red I%': (RED, 20), 'green IRR%': (GRN, 20)})
for c in ('g12_npv_drag', 'g13_npv_wide'):
    m = re.search(r'At\D*?(\d{3,5})aperiodNPV(\d+)', text(c))
    i = ipct(m.group(1)) if m else None
    has(c, [fx(CR.npv(i, CF1), 2)] if m else ['(no rate read)'], [])
m = re.search(r'Period3(\d+)worth(\d+)nowat(\d+)', text('g16_flows_tap'))
i16 = ipct(m.group(3)) if m else mp.mpf(0)
has('g16_flows_tap', ['5,500.00', fx(5500 / (1 + i16 / 100) ** 3, 2)], ['Period 3'])
colours('g15_flows', (40, 32, 312, 176), {'green arrows': (GRN, 40), 'red arrow': (RED, 20), 'magenta values now': (MAG, 4)})
has('h04_flows_nopv', [], ["Periods across, 0 = now; PV shows each one's value now"])
MIRR = [(-180000, 1), (100000, 5), (-100000, 5), (0, 9), (200000, 1)]
r3 = CR.irrs(MIRR)
has('g19_three', [fx(CR.npv(10, MIRR), 2)] + [rates(x) for x in r3], ['12 periods a year'], first_line=True)
colours('g20_three_npv', (60, 32, 312, 176), {'green IRR% rates': (GRN, 40), 'blue curve': (BLUE, 100)})
CF2 = [(-50000, 1), (5000, 3), (10000, 4), (0, 1), (15000, 3)]
has('g22_grouped', [fx(CR.npv(9, CF2), 2), fx(CR.nus(9, CF2), 2), rates(CR.irrs(CF2)[0])], ['3: 1 to 3'], first_line=True)
has('g23_returned', [rates(CR.irrs(CF2)[0])], ['FinanceLab', 'last answer', 'FIN_AMRT'])

# ---------------------------------------------------------------- amortization (the 19BII's loan, then the 12c guide's)
L19 = (65000, mp.mpf('12.5') / 12, -693.72)


def bar(first, last, loan=L19):
    i_, p_, b_ = CR.amort(*loan, first, last)
    return [fx(i_, 2), fx(p_, 2), fx(b_, 2)]


has('f32_amrt_none', [], ['No schedule yet', 'The Classic 12C page holds no payment (PMT is 0).'])
has('f33_amrt_19b', bar(1, 12), ['Bar 1 of 30'])
colours('f33_amrt_19b', (40, 28, 312, 93), {'magenta interest': (MAG, 800), 'blue principal': (BLUE, 300)})
has('f34_amrt_bar3', bar(25, 36), ['Bar 3 of 30: payments 25 to 36 of 360'])
m = re.search(r'Bar(\d+)of30', text('f35_amrt_tap'))
k35 = int(m.group(1)) if m else 0
has('f35_amrt_tap', bar(12 * k35 - 11, 12 * k35) if m else ['(no bar read)'], [])
has('f36_amrt_p18', bar(1, 18), ['Each bar is 18 payments'])
has('f37_amrt_bar2', bar(19, 36), ['Bar 2 of 20'])
L12 = (250000, mp.mpf('5.25') / 12, -1498.12)
has('f38_amrt_12c', bar(1, 12, L12), ['of 300'])
has('f49_returned', [bar(1, 12, L12)[2]], ['FinanceLab', 'last answer', 'balance'])

# ---------------------------------------------------------------- tour 4: the file Checked after Codex's review of pull request #84
has('k01_welcome', [], ['beta ver03', 'Beyond the Iconic 12C: Doing Business with the Prime'])
has('k02_amrt_none', [], ['No schedule yet', 'The Classic 12C page holds no payment (PMT is 0).'])
has('k03_amrt_19b', bar(1, 12), ['Bar 1 of 30'])
has('k04_amrt_bar3', bar(25, 36), ['Bar 3 of 30: payments 25 to 36 of 360'])
has('k05_cflo', [fx(CR.npv(10.5, CF1), 2), fx(CR.nus(10.5, CF1), 2), fx(CR.nfv(10.5, CF1), 2), '54,000.00'], ['NPV ='], first_line=True)
has('k06_irr', [rates(irr1)], ['IRR% ='])
has('k07_returned', [rates(irr1)], ['FinanceLab', 'last answer', 'FIN_VALS'])

# ---------------------------------------------------------------- help pages
for c, w in [('f41_bond_help1', 'Bonds help 1/3: What a bond is'), ('f42_bond_help2', 'Bonds help 2/3: Price and yield'),
             ('f43_bond_help3', 'Bonds help 3/3: Interest owed; credits'), ('f44_cf_help1', 'Cash flows help 1/3: Flows and times'),
             ('f45_cf_help2', 'Cash flows help 2/3: NPV, NUS, NFV'), ('f46_cf_help3', 'Cash flows help 3/3'),
             ('f47_am_help1', 'Amortization help 1/2: Where it goes'), ('f48_am_help2', 'Amortization help 2/2: Cents; credits')]:
    has(c, [], [w])

print('\n%d readings, %d failed' % (N[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
