#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_dates.py -- reads the captures of FinanceLab beta ver04's tour of the 12C's dates on the Virtual Calculator
(verify/round62/vc_financelab_ver04/).

The calculator worked out every number on these screens in its own 12 digits.  Each capture's words are read (OCR, tesseract, by
tools/vc_cloud_v2/vcdrive.py) and the numbers on it are compared, digit for digit, with the same numbers worked out at 50 digits by
round61/bond_reference_v1.py (mpmath) and written as the program writes them (a price with up to four decimals).  The dates the
student typed are read back from the page ("15 Jan 2010"), the form's number and help line are read as the calculator shows them (six decimals, so that 15.012010 and 12.312030 keep
the last 0 of their years),
the refusals' boxes are read whole, and the settings line is looked at pixel by pixel for its orange while D.MY is on.

    python3 verify/round62/read_dates.py
"""
import os, re, sys, datetime
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round61'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V
import bond_reference_v1 as BR
mp.mp.dps = 50
DIR = os.path.join(HERE, 'vc_financelab_ver04')
D = datetime.date
FAILS, N = [], [0]


def fx(x, d):
    return str(Decimal(mp.nstr(mp.mpf(x), 40)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


def trim(t, k):
    if '.' not in t: return t
    a, b = t.split('.')
    while len(b) > k and b.endswith('0'): b = b[:-1]
    return a + ('.' + b if b else '')


def dec4(x): return trim(fx(x, 4), 2)
def dig(s): return re.sub(r'[^0-9]', '', s)


TEXT = {}
# a message box stands over the Program Catalog, whose rows tesseract reads into the box's words: read the box alone,
# crop = (w, h, x, y), from its frame on the capture
BOX = {'m08_refused': (228, 100, 45, 93), 'm14_dmy_refused': (216, 100, 51, 93), 'm17_returned': (213, 120, 52, 77)}


def text(name):
    if name not in TEXT:
        TEXT[name] = V.norm(V.ocr(os.path.join(DIR, name + '.png'), BOX.get(name), 6))
    return TEXT[name]


def has(name, what, words, absent=()):
    """every expected number (its digits) and word is in the capture's text, and no word of `absent` is"""
    t = text(name)
    miss = [w for w in what if dig(w) not in t]
    miss += [w for w in words if V.norm(w).lower() not in t.lower()]
    miss += ['(not) ' + w for w in absent if V.norm(w).lower() in t.lower()]
    N[0] += 1
    print(('ok    ' if not miss else 'FAIL  ') + name + ': ' + ', '.join(list(what) + list(words) + ['not ' + w for w in absent])
          + (('   missing: %s' % miss) if miss else ''))
    if miss: FAILS.append(name)


def colour(name, box, c, n):
    """at least n pixels of colour c inside box = (x0, y0, x1, y1)"""
    im = Image.open(os.path.join(DIR, name + '.png')).convert('RGB')
    k = sum(1 for x in range(box[0], box[2]) for y in range(box[1], box[3])
            if max(abs(im.getpixel((x, y))[j] - c[j]) for j in range(3)) <= 12)
    N[0] += 1
    ok = (k >= n) if n > 0 else (k == 0)
    print(('ok    ' if ok else 'FAIL  ') + name + ': %d pixels of %s in %s (%s)' % (k, c, box, ('at least %d' % n) if n > 0 else 'none'))
    if not ok: FAILS.append(name + ' pixels')


ORNG = (255, 69, 0)
SETTINGS = (4, 12, 316, 24)          # the settings line at y = 13, font 1
p82 = BR.price(D(2004, 4, 28), D(2018, 6, 4), 6.75, 4.75)[0]
p_a = BR.price(D(2010, 1, 15), D(2018, 6, 4), 6.75, 4.75)[0]
p_b = BR.price(D(2010, 1, 15), D(2030, 12, 31), 6.75, 4.75)[0]
p_c = BR.price(D(2004, 4, 28), D(2030, 12, 31), 6.75, 4.75)[0]

has('m01_welcome', [], ['beta ver04', 'Beyond the Iconic 12C: Doing Business with the Prime'])
has('m02_bond', [dec4(p82)], ['28 Apr 2004', '4 Jun 2018', 'redeemed at 100'], ['D.MY'])
colour('m02_bond', SETTINGS, ORNG, 0)
has('m03_sett_form', ['4.282004'], ['SETT: the day you buy the bond', 'Date', 'M.DDYYYY, as the 12C: 4.282004 is 28 Apr 2004'])
has('m04_sett_typed', ['1.152010'], [])
has('m05_sett_ok', [dec4(p_a)], ['15 Jan 2010', '4 Jun 2018'])
has('m06_mat_form', ['6.042018'], ['MAT: the day the bond ends'])
has('m07_mat_ok', [dec4(p_b)], ['15 Jan 2010', '31 Dec 2030'])
has('m08_refused', [], ['A date is typed as M.DDYYYY, as on the 12C (4.282004 is 28 Apr 2004), so nothing was changed.'])
has('m09_after_refused', [dec4(p_b)], ['15 Jan 2010', '31 Dec 2030'])
has('m10_menu', [], ['Type dates as D.MMYYYY (D.MY)'])
has('m11_dmy', [dec4(p_b)], ['redeemed at 100, D.MY'])
colour('m11_dmy', SETTINGS, ORNG, 15)
has('m12_dmy_form', ['15.012010'], ['D.MMYYYY, as the 12C: 28.042004 is 28 Apr 2004'])
has('m13_dmy_ok', [dec4(p_c)], ['28 Apr 2004', '31 Dec 2030', 'D.MY'])
has('m14_dmy_refused', [], ['The month must be from 1 to 12 (January is 1), so nothing was changed.'])
has('m15_menu2', [], ['Type dates as M.DDYYYY (M.DY)'])
has('m16_mdy', [dec4(p_c)], ['28 Apr 2004', '31 Dec 2030', 'redeemed at 100'], ['D.MY'])
colour('m16_mdy', SETTINGS, ORNG, 0)
has('m16b_mat_form', ['12.312030'], ['MAT: the day the bond ends', 'M.DDYYYY, as the 12C: 4.282004 is 28 Apr 2004'])
has('m16c_cancelled', [dec4(p_c)], ['28 Apr 2004', '31 Dec 2030'])
has('m17_returned', [dec4(p_c)], ['FinanceLab: last answer, PRICE'])

print('%d readings, %d failed%s' % (N[0], len(FAILS), (': ' + ', '.join(FAILS)) if FAILS else ''))
