# -*- coding: utf-8 -*-
"""tippett_ref.py -- round 36: the arithmetic of TippettLab beta ver01, worked out in Python with NumPy, SciPy and
mpmath, so that the verify script can set the program's numbers beside it.  Nothing here is copied from the
program: each number is worked out from its definition in the sources.

  The practice sets.  Each set is 100 same-source and 400 different-source comparisons whose log10 LRs follow a
  bell curve: x = mu + sigma z, where z runs through the quantiles of the standard normal curve, z_i =
  Phi^-1((i - 0.5) / N).  A bell curve of mean m and SD s = root(2 m / ln 10) for the same-source log10 LRs and of
  mean -m and the same SD for the different-source ones is a set of calibrated LRs (van Leeuwen and Brummer 2013,
  cited by the Handbook of Forensic Statistics, 2020, p. 158): the LR of such an LR is the LR itself.
  The rates of misleading evidence (Handbook, Chapter 1, p. 23): the share of same-source LRs below 1 and the
  share of different-source LRs above 1.
  The Tippett plot (Handbook p. 23; Aitken and Taroni 2004, p. 328): for each x, the share of each kind of LR whose
  log10 is greater than x; Morrison's style (Handbook p. 485): the same-source share at or below x, the
  different-source share at or above x.
  Cllr (Handbook, equation 20.23, p. 484): (1/2) [(1/Ns) sum log2(1 + 1/LR_s) + (1/Nd) sum log2(1 + LR_d)].
  Cllr min: the Cllr after the pool-adjacent-violators algorithm (PAV; Brummer and du Preez 2006, Handbook p. 154)
  has given each LR the best value that keeps their order; worked out here twice, by PAV and, independently, from
  the convex hull of the ROC curve (Fawcett and Niculescu-Mizil 2007), which gives the same LRs.
  The best shift and stretch (logistic-regression calibration, Handbook p. 485): the a and b that make the Cllr of
  10^(a + b log10 LR) smallest, found here by SciPy's minimizer, not by Newton's method as the program does.
"""
import math
from fractions import Fraction as Fr
import numpy as np
from scipy import stats, optimize
import mpmath

NS, ND = 100, 400
LN10 = math.log(10.0)

# the seven practice sets: (menu item, mean of the same-source log10 LRs, mean of the different-source ones, SD)
S15 = math.sqrt(2 * 1.5 / LN10)
EXAMPLES = {
    1: ('Well calibrated', 1.5, -1.5, S15),
    2: ('Leans towards the same source', 2.5, -0.5, S15),
    3: ('Overconfident: LRs too strong', 3.0, -3.0, 2 * S15),
    4: ('Underconfident: LRs too weak', 0.75, -0.75, S15 / 2),
    5: ('Weak but well calibrated', 0.5, -0.5, math.sqrt(2 * 0.5 / LN10)),
    6: ('Always LR = 1: no information', 0.0, 0.0, 0.0),
    7: ('Points the wrong way', -1.5, 1.5, S15),
}


def zq(n):
    return [float(stats.norm.ppf((i - 0.5) / n)) for i in range(1, n + 1)]


def ex_lists(n):
    _, ms, md, s = EXAMPLES[n]
    return [ms + s * z for z in zq(NS)], [md + s * z for z in zq(ND)]


def adjust(xs, xd, a, b):
    return [a + b * x for x in xs], [a + b * x for x in xd]


def cost_s(x):
    """the cost in bits of a same-source LR whose log10 is x: log2(1 + 10^-x)"""
    return float((mpmath.log1p(mpmath.power(10, -mpmath.mpf(x))) / mpmath.log(2)))


def cost_d(x):
    return float((mpmath.log1p(mpmath.power(10, mpmath.mpf(x))) / mpmath.log(2)))


def cllr_parts(xs, xd):
    cs = mpmath.fsum((mpmath.log1p(mpmath.power(10, -mpmath.mpf(x))) / mpmath.log(2)) for x in xs) / len(xs)
    cd = mpmath.fsum((mpmath.log1p(mpmath.power(10, mpmath.mpf(x))) / mpmath.log(2)) for x in xd) / len(xd)
    return float(cs), float(cd), float((cs + cd) / 2)


def cllr(xs, xd):
    return cllr_parts(xs, xd)[2]


def pav_blocks(xs, xd):
    """PAV over the scores in increasing order, ties pooled first: a list of blocks (n, s), s the same-source
    comparisons among the block's n"""
    pts = sorted([(x, 1) for x in xs] + [(x, 0) for x in xd])
    groups = []
    for x, lab in pts:
        if groups and groups[-1][0] == x:
            groups[-1][1] += 1; groups[-1][2] += lab
        else:
            groups.append([x, 1, lab])
    st = []
    for _, n, s in groups:
        st.append([n, s])
        while len(st) >= 2 and Fr(st[-2][1], st[-2][0]) >= Fr(st[-1][1], st[-1][0]):
            n2, s2 = st.pop(); st[-1][0] += n2; st[-1][1] += s2
    return st


def cllr_from_blocks(blocks, ns, nd):
    tot_s = mpmath.mpf(0); tot_d = mpmath.mpf(0)
    for n, s in blocks:
        d = n - s
        if s > 0:
            tot_s += s * mpmath.log(mpmath.mpf(s * nd + d * ns) / (s * nd), 2)
        if d > 0:
            tot_d += d * mpmath.log(mpmath.mpf(d * ns + s * nd) / (d * ns), 2)
    return float((tot_s / ns + tot_d / nd) / 2)


def cllr_min_pav(xs, xd):
    return cllr_from_blocks(pav_blocks(xs, xd), len(xs), len(xd))


def cllr_min_hull(xs, xd):
    """independently of PAV: the ROC curve's upper convex hull.  From the highest score down, each tie group adds its
    same-source share (up the y axis) and its different-source share (along the x axis); a segment of the hull gives
    every comparison in it the LR (dy) / (dx), the slope; the Cllr of those LRs is Cllr min"""
    ns, nd = len(xs), len(xd)
    pts = sorted([(x, 1) for x in xs] + [(x, 0) for x in xd], reverse=True)
    groups = []
    for x, lab in pts:
        if groups and groups[-1][0] == x:
            groups[-1][1] += lab; groups[-1][2] += 1 - lab
        else:
            groups.append([x, lab, 1 - lab])
    # the ROC points, as exact fractions: (different-source share, same-source share)
    roc = [(Fr(0), Fr(0))]
    for _, s, d in groups:
        px_, py_ = roc[-1]
        roc.append((px_ + Fr(d, nd), py_ + Fr(s, ns)))
    # the upper hull, by the monotone chain
    hull = []
    for p in roc:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) >= 0:   # hull[-1] is on or below the chord
                hull.pop()
            else:
                break
        hull.append(p)
    # each group lies on one hull segment: the comparisons of the groups between two hull points share its slope
    tot_s = mpmath.mpf(0); tot_d = mpmath.mpf(0)
    hi = 1; cur = (Fr(0), Fr(0))
    for _, s, d in groups:
        nxt = (cur[0] + Fr(d, nd), cur[1] + Fr(s, ns))
        while not (hull[hi][0] >= nxt[0] and hull[hi][1] >= nxt[1]):
            hi += 1
        (x1, y1), (x2, y2) = hull[hi - 1], hull[hi]
        dx, dy = x2 - x1, y2 - y1
        if s > 0:   # LR = dy / dx; a same-source comparison costs log2(1 + dx / dy)
            tot_s += s * (0 if dx == 0 else mpmath.log(1 + mpmath.mpf(dx.numerator * dy.denominator) / (dx.denominator * dy.numerator), 2))
        if d > 0:
            tot_d += d * (0 if dy == 0 else mpmath.log(1 + mpmath.mpf(dy.numerator * dx.denominator) / (dy.denominator * dx.numerator), 2))
        cur = nxt
        if cur == hull[hi]:
            hi = min(hi + 1, len(hull) - 1)
    return float((tot_s / ns + tot_d / nd) / 2)


def misleading(xs, xd):
    """(same-source LRs below 1, different-source LRs above 1, same-source LRs of exactly 1, different of exactly 1)"""
    return (sum(1 for x in xs if x < 0), sum(1 for x in xd if x > 0), sum(1 for x in xs if x == 0), sum(1 for x in xd if x == 0))


def counts_at(xs, xd, L):
    """the counts the panel shows at a line whose log10 LR is L: same-source larger, different-source larger,
    same-source at or below, different-source at or above"""
    return (sum(1 for x in xs if x > L), sum(1 for x in xd if x > L), sum(1 for x in xs if x <= L), sum(1 for x in xd if x >= L))


def nice(v):
    e = 10 ** math.floor(math.log10(v)); m = v / e
    if m < 1: e /= 10; m *= 10
    if m >= 10: e *= 10; m /= 10
    for k in (1, 2, 5):
        if m <= k * 1.0000001: return k * e
    return 10 * e


def axis(xs, xd):
    lo = min(min(xs), min(xd), -1.0); hi = max(max(xs), max(xd), 1.0)
    t = nice((hi - lo) / 6)
    return math.floor(lo / t + 1e-9) * t, math.ceil(hi / t - 1e-9) * t, t


def cal_fit(xs, xd):
    """the a and b that make the Cllr of a + b x smallest, by SciPy's minimizer from (0, 1)"""
    xs_, xd_ = np.array(xs), np.array(xd)
    def f(p):
        a, b = p
        us = (a + b * xs_) * LN10; ud = (a + b * xd_) * LN10
        return 0.5 * (np.mean(np.logaddexp(0, -us)) + np.mean(np.logaddexp(0, ud))) / math.log(2)
    r = optimize.minimize(f, [0.0, 1.0], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 20000})
    r = optimize.minimize(f, r.x, method='BFGS', options={'gtol': 1e-12})
    return float(r.x[0]), float(r.x[1]), float(r.fun)


if __name__ == '__main__':
    for n in sorted(EXAMPLES):
        xs, xd = ex_lists(n)
        ms, md, es, ed = misleading(xs, xd)
        c = cllr_parts(xs, xd)
        cm = cllr_min_pav(xs, xd); ch = cllr_min_hull(xs, xd)
        line = '%d %-30s mis %3d %3d  cs %.4f cd %.4f Cllr %.4f  min %.4f (hull %.4f)  cal %.4f  axis %s' % (
            n, EXAMPLES[n][0], ms, md, c[0], c[1], c[2], cm, ch, c[2] - cm, axis(xs, xd))
        if n != 6:
            a, b, cf = cal_fit(xs, xd)
            line += '  fit a %.4f b %.4f -> %.4f' % (a, b, cf)
        print(line)
