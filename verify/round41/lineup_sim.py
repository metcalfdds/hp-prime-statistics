#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lineup_sim.py -- round 41 (1 Dec 2026): three questions about FitCheck beta ver03's lineup, answered by simulation in
Python (NumPy), with no code of the program's.  The program's own sampler is checked in the harness by
verify_FitCheck_beta_ver03.py; this script checks the design.

An automatic "viewer" stands in for a student: it picks the plot that looks least normal by a number, the correlation r
of the plot's Q-Q points (each sorted value in standard units against its Blom score), the Shapiro-Francia statistic;
the smaller r, the further the points are from a straight line.  (A person looks at more than r, but any rule at all
must find normal data 1 time in 20 when the 20 plots are alike, and that is what L1 and L2 test.)

  L1  The data normal and not rounded: every plot in standard units, the 19 others drawn from N(0, 1).  The data's
      place in the order of r among the 20 plots is the same for every place (a chi-square test on 20,000 lineups),
      and the viewer finds the data 1 time in 20.  (In standard units a normal sample's shape does not depend on its
      mean and SD, so the 20 plots are exactly alike when the data are normal.)
  L2  The data normal and rounded to whole numbers, as Rossi's ages are (n = 432, SD about 6.5 years): with the 19
      others rounded as FitCheck rounds them (normal values put in standard units, then the data's mean less its
      whole part plus Sheppard's SD sqrt(s^2 - u^2/12) times each, rounded), the data's place among the 20 is alike
      for every place, by the number of steps (different values) and by r; with the others NOT rounded, the steps
      give the data away every time; and with the data's SD times plain normal values (the obvious way), the data's
      steps are too typical, which a viewer could use.  For data that take only a few values (SD 1 or 2 units) the
      places are not quite alike: reported as a limit.
  L3  A class: K people, each with a lineup of the SAME normal data and 19 others of their own.  The number X who find
      the data is far more often large than the binomial distribution Binomial(K, 1/20) says, because the picks are
      not independent: when the data happen to look odd, many people find them.  That is why FitCheck gives no p-value
      for a class.  Shown for a viewer who always looks at r, and for one who adds a random error to r.

    python3 verify/round41/lineup_sim.py      (about a minute; writes verify/round41/lineup_sim_output.txt)
"""
import io, os, sys, time
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
T0 = time.time()


def say(s=''):
    print(s, flush=True)
    OUT.append(s)


def blom(n):
    i = np.arange(1, n + 1)
    return stats.norm.ppf((i - 0.375) / (n + 0.25))


def standard(x):
    """each row in standard units with its own mean and SD (n - 1), sorted"""
    m = x.mean(axis=-1, keepdims=True)
    s = x.std(axis=-1, ddof=1, keepdims=True)
    return np.sort((x - m) / s, axis=-1)


def qq_r(z, b):
    """the correlation of each row of sorted standard values with the Blom scores b"""
    bc = (b - b.mean()) / np.sqrt(((b - b.mean()) ** 2).sum())
    zc = z - z.mean(axis=-1, keepdims=True)
    return (zc * bc).sum(axis=-1) / np.sqrt((zc ** 2).sum(axis=-1))


def ranks_of_data(stat, pos):
    """the data's place (1 = the smallest) among the 20 values of each lineup; ties split at random"""
    L = stat.shape[0]
    noise = RNG.random(stat.shape) * 1e-9
    order = np.argsort(np.argsort(stat + noise, axis=1), axis=1) + 1
    return order[np.arange(L), pos]


RNG = np.random.default_rng(20261201)
FAILS = []


def check(name, ok, detail):
    say(('PASS ' if ok else 'FAIL ') + name + '   ' + detail)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- L1
say('L1  normal data, not rounded: the data\'s place among the 20 plots')
for n, L in ((5, 20000), (15, 20000), (30, 20000), (100, 5000), (432, 2000)):
    b = blom(n)
    plots = standard(RNG.standard_normal((L, 20, n)))      # the data are any one of the 20: all are N(0,1) samples
    pos = RNG.integers(0, 20, L)
    r = qq_r(plots, b)
    rk = ranks_of_data(r, pos)
    cnt = np.bincount(rk, minlength=21)[1:]
    chi, p = stats.chisquare(cnt)
    found = (rk == 1).mean()
    check('L1 n = %d' % n, p > 0.001 and abs(found - 0.05) < 4 * np.sqrt(0.05 * 0.95 / L),
          'places 1..20: chi-square %.1f with 19 df, p = %.3f; the viewer found the data in %.4f of %d lineups' % (chi, p, found, L))

# ---------------------------------------------------------------- L2
say('')
say('L2  normal data rounded to whole numbers: the others rounded as FitCheck rounds them, or in two other ways')


def made_up(data, how, L, n):
    """19 made-up samples for each lineup.  'fitcheck': standard normal values put in standard units, then the data's
    mean less its whole part plus Sheppard's SD sqrt(s^2 - 1/12) times each, rounded (fc_LuMake); 'plug-in': the
    data's SD times plain normal values, rounded; 'plain': normal values, not rounded"""
    dm = data.mean(axis=1, keepdims=True)
    ds = data.std(axis=1, ddof=1, keepdims=True)
    fr = (dm - np.round(dm))[:, :, None]
    z = RNG.standard_normal((L, 19, n))
    if how == 'plain':
        return z
    if how == 'plug-in':
        return np.round(fr + ds[:, :, None] * z)
    zs = (z - z.mean(axis=2, keepdims=True)) / z.std(axis=2, ddof=1, keepdims=True)
    q = np.sqrt(np.maximum(ds ** 2 - 1.0 / 12, 0.01 * ds ** 2))[:, :, None]
    return np.round(fr + q * zs)


def lineup(data, others, pos):
    L, n = data.shape
    allp = np.empty((L, 20, n))
    for k in range(20):
        idx = np.where(pos == k)[0]
        allp[idx, k, :] = data[idx]
        oth = [j for j in range(20) if j != k]
        allp[idx[:, None], np.array(oth)[None, :], :] = others[idx]
    return allp


def steps_and_r(n, sd, how, L=2000, mu=25.3):
    data = np.round(mu + sd * RNG.standard_normal((L, n)))
    data = data[data.std(axis=1, ddof=1) > 0]
    L = data.shape[0]
    others = made_up(data, how, L, n)
    pos = RNG.integers(0, 20, L)
    allp = lineup(data, others, pos)
    sdv = allp.std(axis=2, ddof=1)
    allp = allp[(sdv > 0).all(axis=1)]                     # FitCheck draws a sample with all its values the same again
    pos = pos[(sdv > 0).all(axis=1)]
    L = allp.shape[0]
    std = standard(allp)
    distinct = np.array([[len(np.unique(row)) for row in lu] for lu in std]).astype(float)
    rk_s = ranks_of_data(distinct, pos)
    rk_r = ranks_of_data(qq_r(std, blom(n)), pos)
    hs = np.bincount(rk_s, minlength=21)[1:]
    hr = np.bincount(rk_r, minlength=21)[1:]
    return L, (rk_s == 1).mean(), hs.max() / L, stats.chisquare(hs)[1], (rk_r == 1).mean(), hr.max() / L, stats.chisquare(hr)[1]


for n, sd, label in ((432, 6.5, 'like Rossi\'s ages'), (30, 2.0, 'coarse'), (100, 1.0, 'very coarse')):
    res = {}
    for how in ('fitcheck', 'plug-in', 'plain'):
        res[how] = steps_and_r(n, sd, how)
        L_, fs, bs, ps, fr_, br, pr = res[how]
        say('    n = %d, SD %.1f units (%s), others %s: a viewer who looks for the most steps found the data %.4f of %d '
            'lineups (the likeliest place %.4f, places 1..20 chi-square p = %.3f); one who looks at r found them %.4f '
            '(the likeliest place %.4f, p = %.3f)' % (n, sd, label, how, fs, L_, bs, ps, fr_, br, pr))
    if label == 'like Rossi\'s ages':
        L_, fs, bs, ps, fr_, br, pr = res['fitcheck']
        check('L2 rounded as FitCheck rounds, n = 432, SD 6.5', ps > 0.001 and pr > 0.001 and abs(fr_ - 0.05) < 0.015,
              'the data\'s place among the 20 is alike for every place, by steps and by r')
        check('L2 not rounded, n = 432, SD 6.5', res['plain'][1] > 0.99, 'the steps alone gave the data away every time')
        check('L2 plug-in, n = 432, SD 6.5', res['plug-in'][3] < 0.001,
              'with the data\'s SD times plain normal values, the data\'s steps are not alike the others\' (why FitCheck '
              'puts each made-up sample in standard units first)')
    else:
        L_, fs, bs, ps, fr_, br, pr = res['fitcheck']
        check('L2 rounded as FitCheck rounds, n = %d, SD %.1f (a limit)' % (n, sd), fs < 0.065 and fr_ < 0.065 and bs < 0.08,
              'no viewer who looks for the odd plot finds the data much more than 1 time in 20, though the places are '
              'not quite alike when the data take few values')

# ---------------------------------------------------------------- L3
say('')
say('L3  a class: K people, each with a lineup of the same normal data; X = how many find the data')
n, K, C = 30, 25, 4000
b = blom(n)
bin_tail = lambda k: stats.binom.sf(k - 1, K, 0.05)
for label, err in (('a viewer who looks at r', 0.0), ('a viewer who adds a random error to r', 1.0)):
    X = np.zeros(C, dtype=int)
    for c in range(C):
        d = standard(RNG.standard_normal((1, n)))[0]
        oth = standard(RNG.standard_normal((K, 19, n)))
        r_d = qq_r(d[None, :], b)[0]
        r_o = qq_r(oth, b)                                  # K x 19
        sd_r = np.std(r_o)
        e_d = RNG.standard_normal(K) * err * sd_r
        e_o = RNG.standard_normal((K, 19)) * err * sd_r
        X[c] = int(((r_d + e_d)[:, None] < (r_o + e_o)).all(axis=1).sum())
    rows = []
    for k in (1, 3, 5, 8, 12):
        rows.append('X >= %d: %.4f simulated, %.2e binomial' % (k, (X >= k).mean(), bin_tail(k)))
    say('    %s (%d classes of %d): mean of X/K %.4f; %s' % (label, C, K, X.mean() / K, '; '.join(rows)))
    big = (X >= 8).mean()
    check('L3 %s' % label, abs(X.mean() / K - 0.05) < 0.01 and big > 100 * bin_tail(8),
          'each person finds the data about 1 time in 20, but 8 or more of 25 do so %.4f of the time, where the '
          'binomial distribution says %.1e' % (big, bin_tail(8)))

say('')
say('%d checks, %d failed (%.0f s)' % (len([l for l in OUT if l.startswith(('PASS', 'FAIL'))]), len(FAILS), time.time() - T0))
io.open(os.path.join(HERE, 'lineup_sim_output.txt'), 'w', encoding='utf-8').write('\n'.join(OUT) + '\n')
sys.exit(1 if FAILS else 0)
