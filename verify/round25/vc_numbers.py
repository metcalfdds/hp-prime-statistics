#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 25: the numbers that were READ on the Virtual Calculator's screens during the tour of BayesLab
beta ver01's final file (verify/round25/vc/*.png, 28 Nov 2026, 23:02 to 23:05), each beside SciPy's or statsmodels'
value, and the three results of the F probe (diagnostics/FProbe_beta1b.txt and the two before it).  The pictures are the
evidence; this script only does the arithmetic that they are compared with.

In the PC harness the F and normal commands are SciPy's own functions, so the verify script shows that BayesLab's
formulas are right; these readings show that the Prime's own FISHER_CDF, FISHER_ICDF, FISHER and NORMALD_CDF give the
same numbers through those formulas.

    python3 verify/round25/vc_numbers.py
"""
import math, warnings
warnings.filterwarnings('ignore')
from scipy import stats
from statsmodels.stats.proportion import proportion_confint, proportions_ztest

bad = [0]


def line(what, seen, ref):
    """seen: the texts read on the screen; ref: the numbers they stand for.  A text agrees when it is within half a unit
    of its last decimal; "< 0.0001" and "> 0.9999" agree when the number is below 0.00005 or at least 0.99995."""
    ok = True
    for s, r in zip(seen, ref):
        if s.startswith('<'): ok &= r < 0.00005
        elif s.startswith('>'): ok &= r >= 0.99995
        else:
            d = len(s.split('.')[1]) if '.' in s else 0
            ok &= abs(float(s) - r) <= 0.5 * 10 ** -d + 1e-9
    bad[0] += not ok
    print('%-4s %-70s seen %s | reference %s' % ('OK' if ok else 'DIFF', what, '  '.join(seen), '  '.join('%.6g' % r for r in ref)))


def beta_panel(name, a, b, k, n, a0, b0, level, mk, seen):
    """the numbers at the right of a proportion's chart: mean, credible interval, Wilson's interval, the data's weight,
    and the two tails at the marker"""
    t = (1 - level) / 2
    wl, wh = proportion_confint(k, n, alpha=1 - level, method='wilson')
    line('%s: Beta(%g, %g), mean' % (name, a, b), seen[0:1], (a / (a + b),))
    line('   %d%% credible interval' % round(100 * level), seen[1:3], (stats.beta.ppf(t, a, b), stats.beta.isf(t, a, b)))
    line('   %d%% Wilson CI for %d of %d' % (round(100 * level), k, n), seen[3:5], (max(0, wl), min(1, wh)))
    line('   data\'s weight, %', seen[5:6], (100 * n / (a0 + b0 + n),))
    line('   at p = %g: below, above' % mk, seen[6:8], (stats.beta.cdf(mk, a, b), stats.beta.sf(mk, a, b)))


print('--- the F probe (diagnostics/FProbe_beta1*.txt), largest errors that the calculator reported')
print('beta 1  (22:15): tails rel 8.00E-8, quantiles abs 1.93E-12, errors 0')
print('beta 1a (22:17): tails rel 8.00E-8, quantiles abs 1.93E-12, densities rel 8.75E-10, errors 0')
print('beta 1b (22:22): tails rel 4.27E-7, quantiles abs 1.93E-12, densities rel 1.03E-8, errors 0  (fprobe_beta1b_vc.png)')
print('   tail #82 of beta 1b is the upper tail of Beta(8, 14) at p = 0.9999999, a chance of %.3e: its relative error, 4.27E-7, is the largest '
      'of 362 tails (181 points from 0.0000001 to 0.9999999 at 15 pairs of a and b up to 10,500); density #52 is that of Beta(0.5, 20.5) at the same p' % stats.beta.sf(0.9999999, 8, 14))
print()
print('--- BayesLab\'s screens (verify/round25/vc/)')
beta_panel('cases_one_success', 2, 1, 1, 1, 1, 1, 0.95, 0.5, ('0.6667', '0.1581', '0.9874', '0.2065', '1.0000', '33.3', '0.2500', '0.7500'))
beta_panel('cases_seven_of_ten', 8, 4, 7, 10, 1, 1, 0.95, 0.5, ('0.6667', '0.3903', '0.8907', '0.3968', '0.8922', '83.3', '0.1133', '0.8867'))
beta_panel('prior_jeffreys', 7.5, 3.5, 7, 10, 0.5, 0.5, 0.95, 0.255, ('0.6818', '0.3942', '0.9073', '0.3968', '0.8922', '90.9', '0.0015', '0.9985'))
beta_panel('prior_level_99', 7.5, 3.5, 7, 10, 0.5, 0.5, 0.99, 0.255, ('0.6818', '0.3066', '0.9447', '0.3200', '0.9204', '90.9', '0.0015', '0.9985'))
line('refuse_marker_025: Beta(8, 4) at p = 0.250: below, above', ('0.0012', '0.9988'), (stats.beta.cdf(0.25, 8, 4), stats.beta.sf(0.25, 8, 4)))
beta_panel('examples_coin_strong', 37, 33, 7, 10, 30, 30, 0.95, 0.5, ('0.5286', '0.4120', '0.6435', '0.3968', '0.8922', '14.3', '0.3152', '0.6848'))
beta_panel('examples_castaneda', 340, 532, 339, 870, 1, 1, 0.95, 0.791, ('0.3899', '0.3578', '0.4225', '0.3578', '0.4225', '99.8', '> 0.9999', '< 0.0001'))
print('     (the chance above 0.791 that "< 0.0001" stands for is %.3e by SciPy)' % stats.beta.sf(0.791, 340, 532))
# show_show_proportion: Beta(8, 4), the marker at 0.255
line('show_show_proportion: Beta(8, 4): mean, median, SD, mode', ('0.6667', '0.6762', '0.1307', '0.7000'),
     (8 / 12, stats.beta.median(8, 4), stats.beta.std(8, 4), 7 / 10))
line('   at p = 0.255: P(p < 0.255), P(p > 0.255)', ('0.0014', '0.9986'), (stats.beta.cdf(0.255, 8, 4), stats.beta.sf(0.255, 8, 4)))
# examples_rossi and examples_show_two
line('examples_rossi: group 1 Beta(49, 169) and group 2 Beta(67, 151): the two means', ('0.2248', '0.3073'), (49 / 218, 67 / 218))
line('   at p = 0.300: group 1 below, above', ('0.9941', '0.0059'), (stats.beta.cdf(0.3, 49, 169), stats.beta.sf(0.3, 49, 169)))
line('   at p = 0.300: group 2 below, above', ('0.4142', '0.5858'), (stats.beta.cdf(0.3, 67, 151), stats.beta.sf(0.3, 67, 151)))
gt = stats.beta.expect(lambda x: stats.beta.sf(x, 49, 169), args=(67, 151))     # P(p1 > p2): group 1's upper tail averaged over group 2, SciPy's own quadrature
line('   P(p1 < p2), P(p1 > p2) (SciPy: the expectation of one curve\'s tail over the other)', ('0.9750', '0.0250'), (1 - gt, gt))
line('examples_show_two: the two credible intervals', ('0.1720', '0.2824', '0.2480', '0.3700'),
     (stats.beta.ppf(0.025, 49, 169), stats.beta.isf(0.025, 49, 169), stats.beta.ppf(0.025, 67, 151), stats.beta.isf(0.025, 67, 151)))
z, pz = proportions_ztest([48, 66], [216, 216], alternative='smaller')
line('   the z-test of two proportions: z, P(Z < z), P(Z > z)', ('-1.965', '0.0247', '0.9753'), (z, pz, 1 - pz))
# examples_mean, examples_show_mean, examples_mean_flat
w0, w1 = 1 / 25, 25 / 225
pm, ps = (w0 * 100 + w1 * 106) / (w0 + w1), math.sqrt(1 / (w0 + w1)); zc = stats.norm.isf(0.025)
line('examples_mean: posterior mean, SD', ('104.41', '2.572'), (pm, ps))
line('   95% credible interval, 95% z-interval', ('99.37', '109.45', '100.12', '111.88'), (pm - zc * ps, pm + zc * ps, 106 - zc * 3, 106 + zc * 3))
line('   data\'s weight, %; at mu = 105.0: below, above', ('73.5', '0.5904', '0.4096'), (100 * w1 / (w0 + w1), stats.norm.cdf(105, pm, ps), stats.norm.sf(105, pm, ps)))
line('examples_mean_flat: mean, SD, credible interval, at mu = 105.0: below, above', ('106.00', '3.000', '100.12', '111.88', '0.3694', '0.6306'),
     (106, 3, 106 - zc * 3, 106 + zc * 3, stats.norm.cdf(105, 106, 3), stats.norm.sf(105, 106, 3)))
print('\n%d lines differ' % bad[0])
