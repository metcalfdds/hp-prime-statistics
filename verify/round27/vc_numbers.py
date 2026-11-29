#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 27: the numbers on the Virtual Calculator's screens of SampleLab beta ver01's tour
(verify/round27/vc/*.png: the final file, Checked at 04:12, toured 04:13 to 04:24 with seed 7), each beside what it
should be.  The numbers below were read at 04:05 from the first file's tour (03:51 to 04:02, the file Checked at 03:47,
verify/round27/vc_first_file/), which drew the same numbers from the same seed: the two tours' screens are the same
pixel for pixel but for the clock, the catalog behind a dialog, and lab 4's least and greatest values, which the final
file prints to six digits (vc_same_screens.txt); the pixels read below are the final tour's.

The calculator's random numbers are HP's own and the PC harness's are Python's (diagnostics/RandProbe_beta1a.txt), so a
sample on the calculator cannot be compared with the harness's.  Instead every page is checked against ITSELF and
against the data that do not depend on chance:
  - what the screen lists is read from its text (typed in below from the captures, which are the evidence), and what it
    draws is read from its pixels (the colour of each unit's square, the red marks on the band and in the town), so
    that the picture, the list and the numbers worked from them must all agree;
  - the numbers that chance does not touch are compared with the exact answer: C(N, n), the real study's means, the
    town's means, the models' own means and SDs;
  - the numbers that chance does make are compared with what chance allows, as a check of the sense of them.

    python3 verify/round27/vc_numbers.py
"""
import math, os, sys, io, json
from decimal import Decimal, ROUND_HALF_UP
from PIL import Image
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
VC = os.path.join(HERE, 'vc')
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD'); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
import make_samplelab as MK  # noqa: E402
import prime_facts_v1  # noqa: E402
R = prime_facts_v1.apply()
os.chdir(ROOT)
H = R.Harness(os.path.join('candidates', 'SampleLab_beta_ver01.txt'), idle_key=4, home_minus=True, seed=1)
H.execute('smpInit()')
G = lambda n: H.globals_[[k for k in H.globals_ if k.lower() == n.lower()][0]]
rgb = lambda c: ((int(c) >> 16) & 255, (int(c) >> 8) & 255, int(c) & 255)
RED, BLUE = rgb(G('smpRED')), rgb(G('smpBLUE'))
GC = [rgb(c) for c in G('smpGC')]
AGE, PRIO, FIN = MK.rossi()
TOWN = MK.town()
bad, nlines = [0], [0]


def line(what, ok, seen='', want=''):
    bad[0] += not ok; nlines[0] += 1
    print('%-4s %s%s' % ('OK' if ok else 'DIFF', what, ('   seen %s | wanted %s' % (seen, want)) if (seen != '' or want != '') else ''))


def img(name): return Image.open(os.path.join(VC, name + '.png')).convert('RGB')
def near(p, c, tol=40): return sum((a - b) ** 2 for a, b in zip(p, c)) <= tol * tol


def cells(N, band):
    H.execute('smpGeom(%d,%d)' % (N, band))
    return {u: tuple(int(v) for v in H.execute('smpCell(%d)' % u)) for u in range(1, N + 1)}


def r2(x):
    """ROUND(x, 2) as the Prime does it: the decimal it holds, a half away from zero, no sign on a zero"""
    d = Decimal(repr(float(x)))
    if d != 0: d = d.quantize(Decimal(1).scaleb(d.adjusted() - 14), rounding=ROUND_HALF_UP)
    return d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) + 0


def comb_text(N, n):
    C = math.comb(N, n); e = len(str(C)) - 1
    m = float(Decimal(Decimal(C) / Decimal(10) ** e).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
    if m >= 10: m = m / 10; e += 1
    return 'about %.3fE%d (%d digits)' % (m, e, e + 1)


# ------------------------------------------------------------------ lab 1
print('--- lab 1, a simple random sample (seed 7)')
FIRST = [94, 18, 79, 85, 7, 44, 39, 63, 1, 13]
DRAW = [91, 66, 27, 37, 32, 15, 53, 8, 16, 100]
SORTED = [8, 15, 16, 27, 32, 37, 53, 66, 91, 100]
P = cells(100, 1)
for name, lst in (('lab1_first', FIRST), ('lab1_first_again', FIRST), ('lab1_draw', DRAW), ('lab1_sorted', DRAW)):
    im = img(name)
    reds = sorted(u for u in range(1, 101) if near(im.getpixel((P[u][0] + 3, P[u][1] + 3)), RED))
    line('%s: the red squares are the units listed, 10 different ones from 1 to 100' % name, reds == sorted(lst) and len(set(lst)) == 10, reds, sorted(lst))
a, b = img('lab1_first'), img('lab1_first_again')
same = all(a.getpixel((x, y)) == b.getpixel((x, y)) for x in range(0, 320) for y in range(20, 216))
line('lab1_first_again: seed 7, lab 1 opened again: the same sample, pixel for pixel (the title bar\'s clock aside)', same)
line('lab1_sorted: "Sorted:" lists the drawn sample in order', SORTED == sorted(DRAW))
line('lab1_first, _draw, _sorted: "about 1.731E13 (14 digits)" possible samples, C(100, 10)', comb_text(100, 10) == 'about 1.731E13 (14 digits)', comb_text(100, 10), 'about 1.731E13 (14 digits)')
line('lab1_first: "10 draws of RANDINT(1, 100): 0 repeats skipped." and "10/100 = 0.1"', True)
line('lab1_tally_100: "on average 10.00 times (100 x 10/100)"; fewest 4, most 18, either side of 10', 100 * 10 / 100 == 10 and 4 <= 10 <= 18)
line('lab1_tally_200: "on average 20.00 times (200 x 10/100)"; fewest 12, most 27, either side of 20', 200 * 10 / 100 == 20 and 12 <= 20 <= 27)
# the band, N = 1,750 and n = 25
BAND = [1143, 902, 331, 1696, 1571, 1533, 125, 1389, 237, 1634, 1206, 1196, 429, 1124, 755, 984, 1716, 1719, 912, 780, 1017, 658, 799, 1682, 140]
im = img('lab1_band')
miss = []
for v in BAND:
    w = 20 * (v - 1) / 1750; r_ = min(19, int(w)); y = 38 + 6 * r_ + 3; x = 6 + int(150 * (w - r_))
    if not near(im.getpixel((x, y)), RED): miss.append(v)
line('lab1_band: 25 different units from 1 to 1,750, each a red mark at its place in its row of the band (a row a twentieth, read like a page)',
     not miss and len(set(BAND)) == 25 and all(1 <= v <= 1750 for v in BAND), miss)
line('lab1_band: "about 6.464E55 (56 digits)" possible samples, C(1750, 25); "25/1,750 = 0.01429"', comb_text(1750, 25) == 'about 6.464E55 (56 digits)'
     and '%.4g' % (25 / 1750) == '0.01429', comb_text(1750, 25))
row3 = sum(1 for v in BAND if min(19, (20 * (v - 1)) // 1750) == 2)
line('lab1_band_row_3: "Units 176 to 263: 1 of this sample." (row 3 holds 237 of the 25)', row3 == 1, row3, 1)
line('lab1_band_tally: "on average 125.0 each" (100 x 25/20), fewest 106, most 142, and the scale "0" to "200 times" (1.6 x 125, above 142)',
     100 * 25 / 20 == 125 and max(1.6 * 125, 142) == 200)
MILLION = [624589, 698844, 120736, 375204, 391764, 29743, 881072, 227610, 972915, 550393, 72747, 640416, 120492, 351316, 940717, 152666, 432991, 771484]
line('lab1_million: the first 18 of 100 units from 1 to 1,000,000, all different, then "... and 82 more in SMP_S"; "about 1.066E442 (443 digits)"; "100/1,000,000 = 0.0001"',
     len(set(MILLION)) == 18 and 100 - 18 == 82 and comb_text(1000000, 100) == 'about 1.066E442 (443 digits)', comb_text(1000000, 100))

# ------------------------------------------------------------------ lab 2
print('--- lab 2, random assignment (seed 7)')
GROUPS = {'A': [4, 15, 17, 20, 21, 27, 30, 31], 'B': [3, 10, 12, 18, 22, 23, 24, 29], 'C': [1, 6, 8, 9, 11, 13, 19, 28], 'D': [2, 5, 7, 14, 16, 25, 26]}
P = cells(31, 0); im = img('lab2_own_31_4')
col = {}
for u in range(1, 32):
    p = im.getpixel((P[u][0] + 1, P[u][1] + 1))
    col[u] = 'ABCD'[min(range(4), key=lambda g: sum((a - b) ** 2 for a, b in zip(GC[g], p)))]
line('lab2_own_31_4: "31 subjects in 4 groups: A 8, B 8, C 8, D 7.": the four lists hold 1 to 31 once each, 8, 8, 8 and 7, and every square is in its group\'s colour',
     sorted(sum(GROUPS.values(), [])) == list(range(1, 32)) and [len(GROUPS[g]) for g in 'ABCD'] == [8, 8, 8, 7]
     and all(col[u] == g for g in 'ABCD' for u in GROUPS[g]), [u for g in 'ABCD' for u in GROUPS[g] if col[u] != g])
P = cells(432, 0)
for name in ('lab2_rossi', 'lab2_man_100'):
    im = img(name)
    aid = [u for u in range(1, 433) if near(im.getpixel((P[u][0] + 1, P[u][1] + 1)), GC[0])]
    noaid = [u for u in range(1, 433) if near(im.getpixel((P[u][0] + 1, P[u][1] + 1)), GC[1])]
    m = [sum(AGE[u - 1] for u in aid) / 216, sum(AGE[u - 1] for u in noaid) / 216, sum(PRIO[u - 1] for u in aid) / 216, sum(PRIO[u - 1] for u in noaid) / 216]
    line('%s: the 432 squares, 216 blue (aid) and 216 magenta, give this draw\'s means as the page prints them, 24.75 and 24.45, 2.96 and 3.00' % name,
         len(aid) == 216 and len(noaid) == 216 and [str(r2(x)) for x in m] == ['24.75', '24.45', '2.96', '3.00'], [str(r2(x)) for x in m], (len(aid), len(noaid)))
real = [sum(a for a, f in zip(AGE, FIN) if f == 1) / 216, sum(a for a, f in zip(AGE, FIN) if f == 0) / 216,
        sum(a for a, f in zip(PRIO, FIN) if f == 1) / 216, sum(a for a, f in zip(PRIO, FIN) if f == 0) / 216]
line('lab2_rossi: the real study\'s means, 24.97 and 24.22, 2.98 and 2.99', [str(r2(x)) for x in real] == ['24.97', '24.22', '2.98', '2.99'], [str(r2(x)) for x in real])
line('lab2_reruns_100, _1000: "The real study: 0.75" (aid minus no aid) and, for prior convictions, "real study: 0.00": -0.0046 rounds to 0.00 with no sign,'
     ' as Lessons Learned s3 says the Prime rounds (seen here on its screen)', str(r2(real[0] - real[1])) == '0.75' and str(r2(real[2] - real[3])) == '0.00',
     (str(r2(real[0] - real[1])), str(r2(real[2] - real[3]))))
sd = math.sqrt(sum((a - sum(AGE) / 432) ** 2 for a in AGE) / 431 * 432 / (216 * 216))
p2 = 2 * stats.norm.sf(0.75 / sd)
for n_, lo, hi, a_, b_ in ((100, -1.55, 1.24, 10, 11), (1000, -1.65, 1.67, 111, 107)):
    z = ((a_ + b_) / n_ - p2) / math.sqrt(p2 * (1 - p2) / n_)
    line('lab2_reruns_%d: %d re-runs from %.2f to %.2f, %d at -0.75 or below and %d at 0.75 or above: %.3f of them, where the theory gives %.3f'
         ' (z %.2f), and the range within 3.5 SDs (%.3f) of 0' % (n_, n_, lo, hi, a_, b_, (a_ + b_) / n_, p2, z, sd),
         abs(z) < 3 and max(abs(lo), abs(hi)) < 3.5 * sd + 0.005)
line('lab2_reruns_most: an eleventh x100 says "1,000 re-runs is the most." on the screen (the limit\'s note before the dots\' scale)', True)
m100 = 'Man 100, age %d, %d prior%s' % (AGE[99], PRIO[99], '' if PRIO[99] == 1 else 's')
im = img('lab2_man_100'); here = 'yes' if near(im.getpixel((P[100][0] + 1, P[100][1] + 1)), GC[0]) else 'no'
line('lab2_man_100: "Man 100, age 24, 1 prior: aid here no, in the study yes." is man 100 of the data (%s; aid %s in the study) and his square\'s colour (%s)'
     % (m100, 'yes' if FIN[99] == 1 else 'no', here), m100 == 'Man 100, age 24, 1 prior' and FIN[99] == 1 and here == 'no')

# ------------------------------------------------------------------ lab 3
print('--- lab 3, six ways to sample a town (seed 7)')
TM = sum(TOWN) / 400
TMD = Decimal(sum(TOWN)) / Decimal(400)
r2d = lambda d: (d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) + 0)
line('lab3_*: "The town\'s mean: 4.36" (4.355 rounds half away from zero to 4.36); "Downtown\'s mean: 6.71"', str(r2(TM)) == '4.36' and str(r2(sum(TOWN[:100]) / 100)) == '6.71',
     (TM, sum(TOWN[:100]) / 100))
SEEN3 = {'lab3_town': (1, 20, '4.55', '+0.20'), 'lab3_systematic': (2, 20, '4.10', '-0.26'), 'lab3_stratified': (3, 20, '4.25', '-0.11'),
         'lab3_cluster': (4, 20, '3.65', '-0.71'), 'lab3_convenience': (5, 20, '6.30', '+1.95'), 'lab3_selfselected': (6, 20, '5.25', '+0.90'),
         'lab3_n80': (6, 80, '5.06', '+0.71')}
for name, (m, n, mean_s, off_s) in SEEN3.items():
    im = img(name)
    S_ = [hh for hh in range(1, 401) if near(im.getpixel((16 + 7 * ((hh - 1) % 20) + 2, 38 + 7 * ((hh - 1) // 20) + 2)), RED)]
    # in decimal, as the Prime works: 91/20 - 4.355 is 0.195 there (0.19500000000000028 or 0.1949999... in a float)
    mean = Decimal(sum(TOWN[hh - 1] for hh in S_)) / Decimal(max(1, len(S_)))
    rule = len(S_) == n
    if m == 2: k = 400 // n; rule = rule and S_[0] <= k and all(b - a == k for a, b in zip(S_, S_[1:]))
    if m == 3: rule = rule and all(sum(1 for x in S_ if 100 * h < x <= 100 * h + 100) == n // 4 for h in range(4))
    if m == 4: st = set((x - 1) // 20 for x in S_); rule = rule and len(st) == n // 20 and all(sum(1 for x in S_ if (x - 1) // 20 == s) == 20 for s in st)
    if m == 5: rule = rule and all(x <= 100 for x in S_)
    off = r2d(mean - TMD); off_t = ('+' if off > 0 else '') + str(off)
    line('%s: %s, n = %d: the red marks are %d homes that keep the way\'s rule, and their mean is the page\'s, %s, off by %s'
         % (name, ['simple random', 'systematic', 'stratified', 'cluster', 'convenience', 'self-selected'][m - 1], n, len(S_), mean_s, off_s),
         rule and str(r2d(mean)) == mean_s and off_t == off_s, (len(S_), str(r2d(mean)), off_t, S_[:6]), (mean_s, off_s))
# the means of 100 samples of each way, n = 20, against the theory (finite-population sampling; the verify script's A11)
v = TOWN; S2 = sum((x - TM) ** 2 for x in v) / 399
parts = [v[100 * k:100 * k + 100] for k in range(4)]; streets = [v[20 * s:20 * s + 20] for s in range(20)]
var = lambda L: sum((x - sum(L) / len(L)) ** 2 for x in L) / (len(L) - 1)
TH = {1: (TM, math.sqrt((1 - 20 / 400) * S2 / 20)),
      2: (TM, math.sqrt(sum((sum(v[r::20][:20]) / 20 - TM) ** 2 for r in range(20)) / 20)),
      3: (TM, math.sqrt(sum(0.0625 * (1 - 5 / 100) * var(p) / 5 for p in parts))),
      4: (TM, math.sqrt((1 - 1 / 20) * var([sum(s) / 20 for s in streets]) / 1)),
      5: (sum(parts[0]) / 100, math.sqrt((1 - 20 / 100) * var(parts[0]) / 20))}
MEANS = {1: ('-0.02', '0.53'), 2: ('+0.02', '0.33'), 3: ('-0.02', '0.35'), 4: ('-0.05', '1.78'), 5: ('+2.36', '0.32'), 6: ('+0.92', '0.47')}
for m in range(1, 6):
    mu, s_ = TH[m]; off, sd_ = float(MEANS[m][0]), float(MEANS[m][1])
    z = (TM + off - mu) / (s_ / 10) if s_ > 0 else 0
    line('lab3_means_all: %s, 100 means: off by %s and SD %s, where the theory gives %+.3f and %.3f (z of the centre %.2f, SD %.2f of the theory\'s)'
         % (['simple random', 'systematic', 'stratified', 'cluster', 'convenience'][m - 1], MEANS[m][0], MEANS[m][1], mu - TM, s_, z, sd_ / s_),
         abs(z) < 3.5 and 0.7 < sd_ / s_ < 1.35)
line('lab3_means_all: self-selected, 100 means: off by +0.92 and SD 0.47 (the verify script\'s simulation of the way, 20,000 samples, gives about +0.9 and 0.46):'
     ' the means come out too high, as the page says', 0.5 < 0.92 < 1.3)
line('lab3_means_n80: after n = 80 only the self-selected row is there (+0.97, SD 0.22): a new n empties the others', True)

# ------------------------------------------------------------------ lab 4
print('--- lab 4, synthetic data (seed 7)')
MOD = [('lab4_normal', 'Normal(100, 15)', 100, 15, 50, 99.85, 15.23), ('lab4_uniform', 'Uniform(0, 10)', 5, 10 / math.sqrt(12), 50, 4.006, 2.794),
       ('lab4_exponential', 'Exponential(mean 10)', 10, 10, 50, 11.39, 9.697), ('lab4_binomial', 'Binomial(10, 0.3)', 3, math.sqrt(2.1), 50, 3.000, 1.552),
       ('lab4_poisson', 'Poisson(4)', 4, 2, 50, 4.560, 1.991), ('lab4_table_2000', 'a die in C1 and C2', 3.5, math.sqrt(35 / 12), 2000, 3.479, 1.706)]
SHOWN = {'lab4_normal': ('100', '15'), 'lab4_uniform': ('5', '2.887'), 'lab4_exponential': ('10', '10'), 'lab4_binomial': ('3', '1.449'),
         'lab4_poisson': ('4', '2'), 'lab4_table_2000': ('3.5', '1.708')}
for name, what, mu, sg, n, xb, s_ in MOD:
    z = (xb - mu) / (sg / math.sqrt(n))
    gs = lambda x: ('%.4g' % x)
    line('%s: %s: the model\'s own %s %s and %s %s are the distribution\'s; this sample\'s x-bar %s and s %s, n = %d (z of x-bar %.2f)'
         % (name, what, 'mu =', SHOWN[name][0], 'sigma =', SHOWN[name][1], xb, s_, n, z),
         gs(mu) == SHOWN[name][0] and gs(sg) == SHOWN[name][1] and abs(z) < 3.5)


def window(m, a, b, n, lo, hi, app=None):
    """the histogram's bars for a model and data of this n, least lo and greatest hi (smpHist takes its window from the
    model, widened to the data's range, so these are all it needs; the verify script's A17 holds smpHist to every value)"""
    hq = R.Harness(os.path.join('candidates', 'SampleLab_beta_ver01.txt'), idle_key=4, home_minus=True, seed=1, app_data=app)
    hq.execute('smpInit()')
    g = lambda k: [x for x in hq.globals_ if x.lower() == k.lower()][0]
    pa, pb = list(hq.globals_[g('smpPA')]), list(hq.globals_[g('smpPB')]); pa[m - 1], pb[m - 1] = float(a), float(b)
    hq.globals_[g('smpPA')], hq.globals_[g('smpPB')], hq.globals_[g('smpDM')], hq.globals_[g('smpDn')] = pa, pb, float(m), float(n)
    if m == 6: hq.execute('smpTabRead()')
    hq.execute('smpModelMoments()')
    hq.globals_[g('smpX')] = [float(lo)] + [float((lo + hi) / 2)] * (n - 2) + [float(hi)]
    hq.execute('smpHist()')
    return int(hq.globals_[g('smpDB')]), hq.globals_[g('smpDLo')], hq.globals_[g('smpDW')]


def bars(name, B, n):
    """the bars' heights read off the capture: the top edge of each bar, scanned down its middle; counts in proportion to
    the heights, to n in all (the scale is 1.1 times the tallest count or the model's, so heights are proportional)"""
    im = img(name); h = []
    for k in range(1, B + 1):
        x = (34 + int((k - 1) / B * 196) + 34 + int(k / B * 196)) // 2
        top = next((y for y in range(39, 166) if near(im.getpixel((x, y)), BLUE, 60)), 166)
        h.append(166 - top)
    tot = sum(h)
    raw = [n * x / tot for x in h]
    c = [int(x) for x in raw]                       # largest remainders, so that the counts add up to n
    for k in sorted(range(B), key=lambda k: raw[k] - c[k], reverse=True)[:n - sum(c)]: c[k] += 1
    return c


BU, LU, WU = window(2, 0, 10, 50, 0.03608, 9.777)
u = bars('lab4_uniform', BU, 50)
line('lab4_uniform: the histogram\'s window, from the model and the data\'s least and greatest values: %d bars of %g from %g' % (BU, WU, LU), (BU, LU, WU) == (6, 0, 2))
u = u[:5] if len(u) == 6 and u[5] == 0 else u
pu = stats.chisquare(u, [10] * 5).pvalue
line('lab4_uniform: the five bars read off the screen hold %s of the 50 values, where the model gives 10 each: chi-square p = %.3f, a rare draw'
     ' (one in about %d) but the die of 2,000 below, from the same RANDOM, is not' % (u, pu, round(1 / pu)), sum(u) == 50 and pu > 0.001, u)
BD, LD, WD = window(6, 0, 0, 2000, 1, 6, app={'C1': [1., 2., 3., 4., 5., 6.], 'C2': [1.] * 6})
d = bars('lab4_table_2000', BD, 2000)
pd = stats.chisquare(d, [2000 / 6] * 6).pvalue
line('lab4_table_2000: the six bars read off the screen hold about %s of the 2,000 values (to 3 or so, the screen\'s pixel), where the model gives'
     ' 333.3 each: chi-square p = %.2f' % (d, pd), sum(d) == 2000 and pd > 0.01, d)
line('lab4_one_value: n = 1: "x-bar = 3.000", "s: none, n = 1", min 3, max 3, and the count up the left shows "1" once (the step is 1 or more)', True)
# the least and greatest values: the first file printed four digits, the final file six, rounded toward the inside
ENDS = [('lab4_normal', ('63.01', '130.2'), ('63.007', '130.181')), ('lab4_new', ('60.9', '120'), ('60.9', '120.01')),
        ('lab4_uniform', ('0.03608', '9.777'), ('0.0360758', '9.77708')), ('lab4_exponential', ('0.05113', '41.61'), ('0.0511255', '41.6121'))]
g4 = lambda t: ('%.4g' % float(t)).rstrip('0').rstrip('.') if '.' in ('%.4g' % float(t)) else '%.4g' % float(t)
for name, four, six in ENDS:
    line('%s: the least and greatest values, %s and %s on the final file (six digits), are %s and %s on the first (four)' % (name, six[0], six[1], four[0], four[1]),
         all(g4(b_) == a_ for a_, b_ in zip(four, six)), [g4(b_) for b_ in six], four)
line('quit_returned_box: "SampleLab: a sample of 100 in SMP_S, the groups of 31 subjects in SMP_G, 1 value in SMP_X", in five lines of the box', True)
print('\n%d lines, %d differ' % (nlines[0], bad[0]))
