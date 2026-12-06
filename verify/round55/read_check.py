#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""read_check.py -- reads the captures of CheckLab beta ver01's tour on the Virtual Calculator (verify/round55/vc_checklab/).

For each capture of the page of a result: the blue columns under the curve are found by their colour and compared with the columns where the
curve's x is beyond the statistic (SciPy's densities: every such column where the curve is 3 pixels high or more must be blue, and no
column may be blue elsewhere; the curve's black outline covers the top of each column, so a column 1 or 2 pixels high may show no blue);
the magenta dashes are found by their colour
and compared with the place of the statistic that has the printed p-value (SciPy's inverse tails); and the numbers in the page's words are
read (OCR) and compared with SciPy's p-values.  For each capture of the page of a table's value: the numbers in the page's words are read
and compared with SciPy's values.  The calculator worked these numbers out with its own commands (STUDENT_CDF, FISHER_CDF, NORMALD_CDF,
STUDENT_ICDF, FISHER_ICDF, CHISQUARE_ICDF, NORMALD_ICDF), so this is where the Prime's commands are compared with SciPy.

    python3 verify/round55/read_check.py
"""
import os, sys, math, re
from PIL import Image
import scipy.stats as SS
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'vc_cloud_v2'))
import vcdrive as V
D = os.path.join(HERE, 'vc_checklab')
BLUE, MAG = (0, 60, 200), (200, 0, 200)
fails = []


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def fx(x, d): return '%.*f' % (d, rnd0(x * 10 ** d) / 10 ** d)
def dig(s): return re.sub(r'[^0-9]', '', s)


def tail(k, v, d1, d2):
    if k == 1: return 2 * SS.t.sf(abs(v), d1)
    if k == 2: return SS.f.sf(v, d1, d2)
    if k == 3: return SS.chi2.sf(v, d1)
    return 2 * SS.norm.sf(abs(v))


def dens(k, x, d1, d2):
    if k == 1: return SS.t.pdf(x, d1)
    if k == 2: return SS.f.pdf(x, d1, d2)
    if k == 3: return SS.chi2.pdf(x, d1)
    return SS.norm.pdf(x)


def crit(k, a, d1, d2):
    if k == 1: return SS.t.isf(a, d1)
    if k == 2: return SS.f.isf(a, d1, d2)
    if k == 3: return SS.chi2.isf(a, d1)
    return SS.norm.isf(a)


def area(k, v, d1, d2):
    if k == 1: return SS.t.sf(v, d1)
    if k == 4: return SS.norm.sf(v)
    return tail(k, v, d1, d2)


def ar(v):
    s = '%.7f' % (rnd0(v * 1e7) / 1e7)
    while len(s) > 3 and s.endswith('0'): s = s[:-1]
    return s


RESULTS = [('c02_result_1', 1, 2.2, 28, 1, 0.04, 2, 2), ('c04_result_2', 1, 1.7, 28, 1, 0.04, 2, 2), ('c05_result_3', 2, 3.1, 2, 57, 0.03, 2, 2),
           ('c06_result_4', 3, 3.7, 1, 1, 0.06, 2, 2), ('c07_result_5', 4, 1.9, 1, 1, 0.06, 2, 2), ('c11_own_t', 1, 2.05, 30, 1, 0.049, 2, 3),
           ('c15_own_f', 2, 4.1, 1, 40, 0.04, 2, 2)]
for name, k, v, d1, d2, pp, ds, dp in RESULTS:
    path = os.path.join(D, name + '.png'); im = Image.open(path).convert('RGB'); px = im.load()
    blue = sorted(set(x for x in range(10, 311) for y in range(40, 120) if px[x, y] == BLUE))
    mag = sorted(set(x for x in range(10, 311) for y in range(42, 118) if px[x, y] == MAG))
    if k in (1, 4): b_ = max(4, min(abs(v) + 1, 12)); a_ = -b_
    else: a_ = 0; b_ = max(crit(k, 0.001, d1, d2), 1.2 * v)
    xs = [a_ + (b_ - a_) * (i - 1) / 150 for i in range(1, 152)]
    if a_ == 0: xs[0] = b_ / 600
    hs = [dens(k, x, d1, d2) for x in xs]; top = max(hs[1:])
    if k in (2, 3) and d1 == 1 and v > 0: top = min(top, max(8 * dens(k, v, d1, d2), dens(k, b_ / 4, d1, d2)))   # the curve is cut off at the frame's top
    xr = [a_ + (b_ - a_) * (i - 1) / 150 for i in range(1, 152)]
    beyond = [i for i in range(1, 152) if ((abs(xr[i - 1]) >= abs(v)) if k in (1, 4) else (xr[i - 1] >= v))]
    may = set(c for i in beyond if rnd0(76 * min(1, hs[i - 1] / top)) >= 1 for c in (8 + 2 * i, 9 + 2 * i))
    want = sorted(c for i in beyond if rnd0(76 * min(1, hs[i - 1] / top)) >= 3 for c in (8 + 2 * i, 9 + 2 * i))
    p = tail(k, v, d1, d2); hh = 0.5 * 10 ** -ds; gg = 0.5 * 10 ** -dp; lo = tail(k, v + hh, d1, d2); hi = tail(k, max(0, v - hh), d1, d2)
    ver = 1 if (lo < pp + gg and hi >= pp - gg) else 2
    if ver == 2 and ((pp < 0.05) != (p < 0.05)): ver = 3
    wmag = []
    if ver != 1:
        q = crit(k, pp / 2 if k in (1, 4) else pp, d1, d2)
        wmag = sorted(set(rnd0(10 + 300 * (x - a_) / (b_ - a_)) for x in ([q, -q] if k in (1, 4) else [q]) if a_ <= x <= b_))
    t = V.norm(V.ocr(path, None, 6)); td = dig(t)
    words = ['Workedoutagainp' + dig(fx(p, 4)), 'from' + dig(fx(lo, 4)) + 'to' + dig(fx(hi, 4)), ['Theprintedpvalueagrees', 'Theprintedpvaluedoesnotagree', 'Itdoesnotagreeandtheverdictchanges'][ver - 1]]
    okw = all(w in re.sub(r'[^0-9A-Za-z]', '', t) for w in words)
    # a column at the statistic itself may be on either side of the edge in the calculator's 12 digits
    edge = set(c for i in range(1, 152) if abs(abs(xr[i - 1]) - abs(v)) < 1e-9 for c in (8 + 2 * i, 9 + 2 * i))
    okb = (set(want) - set(blue)) <= edge and (set(blue) - may) <= edge
    ok = okb and mag == wmag and okw
    print('%s %-13s blue columns %d (at least %d)%s; magenta at %s (expected %s); p %s, from %s to %s, verdict %d: words %s'
          % ('ok  ' if ok else 'FAIL', name, len(blue), len(want), '' if okb else ' DIFFER %s' % sorted((set(want) - set(blue)) | (set(blue) - may))[:6], mag, wmag, fx(p, 4), fx(lo, 4), fx(hi, 4), ver, 'read' if okw else 'NOT READ: %s' % words))
    if not ok: fails.append(name)

TABLES = [('c16_table_1', 1, 100, 1, 0.1, 0.29, 3), ('c18_table_2', 1, 27, 1, 0.001, 3.69, 3), ('c19_table_3', 1, 7, 1, 0.0000005, 15.764, 3),
          ('c21_own_chi', 3, 8, 1, 0.99, 1.646482, 6), ('c22_own_f_table', 2, 4, 10, 0.05, 3.48, 2), ('c23_own_z_table', 4, 1, 1, 0.025, 1.96, 2)]
for name, k, d1, d2, a, v, dc in TABLES:
    path = os.path.join(D, name + '.png'); t = re.sub(r'[^0-9A-Za-z]', '', V.norm(V.ocr(path, None, 6)))
    r_ = crit(k, a, d1, d2); units = rnd0(abs(v - rnd0(r_ * 10 ** dc) / 10 ** dc) * 10 ** dc); ver = 1 if units == 0 else (2 if units == 1 else 3)
    words = ['Workedoutagain' + dig(fx(v, dc)) + dig(fx(r_, dc)), 'twomoreplaces' + dig(fx(r_, dc + 2)), 'uppertailof' + dig(ar(area(k, v, d1, d2))),
             ['Theprintedvalueisright', 'Itisoffbyoneinitslastplace', 'Theprintedvalueiswrong'][ver - 1]]
    if ver == 3: words.append('Itmissesby' + dig('{:,}'.format(units)) + 'units')
    miss = [w for w in words if w not in t]
    print('%s %-16s printed %s, right %s (to two more places %s), %d units off, cuts off %s: %s'
          % ('ok  ' if not miss else 'FAIL', name, fx(v, dc), fx(r_, dc), fx(r_, dc + 2), units, ar(area(k, v, d1, d2)), 'read' if not miss else 'NOT READ: %s' % miss))
    if miss: fails.append(name)
print('\n%d captures read, %d failed' % (len(RESULTS) + len(TABLES), len(fails)))
sys.exit(1 if fails else 0)
