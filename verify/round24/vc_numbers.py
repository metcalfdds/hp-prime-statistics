#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 24: the numbers that were READ on the Virtual Calculator's screens during the tour of OCLab
beta ver01 (verify/round24/vc/*.png, 28 Nov 2026, 21:42 to 21:48, the tour of the final file), each beside SciPy's value.  The pictures are the
evidence; this script only does the arithmetic that they are compared with.

    python3 verify/round24/vc_numbers.py
"""
import math, warnings
warnings.filterwarnings('ignore')
from scipy import stats

bad = 0


def line(what, seen, ref):
    global bad
    ok = all(abs(float(s) - r) <= 0.5 * 10 ** -len(s.split('.')[1]) + 1e-9 for s, r in zip(seen, ref))      # within half a unit of the last decimal shown
    bad += not ok
    print('%-4s %-66s seen %s | SciPy %s' % ('OK' if ok else 'DIFF', what, ' '.join(seen), ' '.join('%.4f' % r for r in ref)))


def z2(mu, n, mu0=100, sd=15, a=0.05):
    d = abs(mu - mu0) * math.sqrt(n) / sd; zc = stats.norm.isf(a / 2)
    rej = stats.norm.cdf(-zc - d) + stats.norm.cdf(d - zc)
    return stats.norm.cdf(zc - d) - stats.norm.cdf(-zc - d), rej


def t_areas(mu, n, side, mu0=100, sd=15, a=0.05):
    d = (mu - mu0) * math.sqrt(n) / sd; nu = n - 1
    tc = stats.t.isf(a / 2 if side == 1 else a, nu)
    lo, up = stats.nct.cdf(-tc, nu, d), stats.nct.sf(tc, nu, d)
    mid = stats.nct.cdf(tc, nu, d) - lo
    return (mid, lo + up) if side == 1 else (lo + mid, up)


# start_chart_z.png: the first chart, marker at 110
for n, seen in zip((4, 9, 16, 25, 36), (('0.7341', '0.2659'), ('0.4840', '0.5160'), ('0.2399', '0.7601'), ('0.0848', '0.9152'), ('0.0207', '0.9793'))):
    line('z-test, two-sided, mu = 110, n = %d: not rejected, rejected' % n, seen, z2(110, n))
# test_tails_z2.png: Tails at mu = 82.2, n = 4 and n = 9: lower tail, middle
d4 = (82.2 - 100) * 2 / 15; zc = stats.norm.isf(0.025)
line('Tails, z, mu = 82.2, n = 4: lower tail, middle', ('0.6603', '0.3397'), (stats.norm.cdf(-zc - d4), stats.norm.cdf(zc - d4) - stats.norm.cdf(-zc - d4)))
d9 = (82.2 - 100) * 3 / 15
line('Tails, z, mu = 82.2, n = 9: lower tail, middle', ('0.9452', '0.0548'), (stats.norm.cdf(-zc - d9), stats.norm.cdf(zc - d9) - stats.norm.cdf(-zc - d9)))
# ttest_chart_t.png: the t-test, two-sided, marker at 112.5, n = 4
line('t-test, two-sided, mu = 112.5, n = 4: not rejected, rejected', ('0.7816', '0.2184'), t_areas(112.5, 4, 1))
# ttest_tails_t_upper.png: the upper-tail t-test at 112.5: the rest, upper tail; and its t crit
for n, seen, tc in zip((4, 9, 16, 25, 36), (('0.6358', '0.3642'), ('0.2623', '0.7377'), ('0.0627', '0.9373'), ('0.0082', '0.9918'), ('0.0006', '0.9994')), ('2.353', '1.860', '1.753', '1.711', '1.690')):
    line('t-test, upper tail, mu = 112.5, n = %d: the rest, upper tail' % n, seen, t_areas(112.5, n, 2))
    line('   its t crit', (tc,), (stats.t.isf(0.05, n - 1),))
# find_findn_page.png: upper-tail, true mean 112.5, power 0.8: z n = 9 (0.8038), t n = 11 (0.8226)
d = 12.5 / 15
pz = lambda n: stats.norm.cdf(d * math.sqrt(n) - stats.norm.isf(0.05))
pt = lambda n: stats.nct.sf(stats.t.isf(0.05, n - 1), n - 1, d * math.sqrt(n))
line('Find n, upper tail, d = 0.8333, power 0.8: power of the z-test at n = 9', ('0.8038',), (pz(9),))
line('   and at n = 8, which must be below 0.8', ('%.4f' % pz(8),), (pz(8),))
line('Find n: power of the t-test at n = 11', ('0.8226',), (pt(11),))
line('Find n: beta beside the power, z at n = 9 and t at n = 11', ('0.1962', '0.1774'), (stats.norm.cdf(stats.norm.isf(0.05) - d * 3), stats.nct.cdf(stats.t.isf(0.05, 10), 10, d * math.sqrt(11))))
line('   and at n = 10, which must be below 0.8', ('%.4f' % pt(10),), (pt(10),))
if not (pz(8) < 0.8 <= pz(9) and pt(10) < 0.8 <= pt(11)): bad += 1; print('DIFF the smallest n')
# plan_chart_two_plans.png and plan_findplan_page.png
line('plan n = 50, c = 2 at p = 0.05: accept, reject', ('0.5405', '0.4595'), (stats.binom.cdf(2, 50, 0.05), stats.binom.sf(2, 50, 0.05)))
line('plan n = 110, c = 3 at p = 0.05: accept, reject', ('0.1945', '0.8055'), (stats.binom.cdf(3, 110, 0.05), stats.binom.sf(3, 110, 0.05)))
line('found plan n = 110, c = 3 at p1 = 0.01: accept, reject', ('0.9750', '0.0250'), (stats.binom.cdf(3, 110, 0.01), stats.binom.sf(3, 110, 0.01)))
line('found plan n = 110, c = 3 at p2 = 0.06: accept, reject', ('0.0980', '0.9020'), (stats.binom.cdf(3, 110, 0.06), stats.binom.sf(3, 110, 0.06)))
# lot_chart_hp65_lot.png: N = 200, n = 20, c = 0, M = 4
line('HP-65 lot, N = 200, n = 20, c = 0, M = 4: accept, reject', ('0.6539', '0.3461'), (stats.hypergeom.cdf(0, 200, 4, 20), stats.hypergeom.sf(0, 200, 4, 20)))
# lot_chart_hp65_process.png: n = 200, c = 1 at p = 0.01
line('HP-65 process, n = 200, c = 1 at p = 0.01: accept, reject', ('0.4046', '0.5954'), (stats.binom.cdf(1, 200, 0.01), stats.binom.sf(1, 200, 0.01)))
# lot_chart_sleep.png: Student's sleep data, mu = 1.58, s = 1.23: n = 5, 10, 20
for n, seen in zip((5, 10, 20), (('0.4160', '0.5840'), ('0.0504', '0.9496'), ('0.0003', '0.9997'))):
    line('sleep data, t-test, two-sided, mu = 1.58, n = %d: not rejected, rejected' % n, seen, t_areas(1.58, n, 1, 0, 1.23))
print('\n%d lines differ' % bad)
