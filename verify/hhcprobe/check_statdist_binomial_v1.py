#!/usr/bin/env python3
"""check_statdist_binomial_v1.py -- is BINOMIAL_CDF right at the sizes that StatDist reaches?
Roger Metcalf & Claude, 22 Dec 2026, night.

HHCProbe found BINOMIAL_CDF wrong, with no error, when n is very large and p is near 0.5.  Seven of the eight programs
that call it keep n at 200,000 or less; StatDist's negative binomial does not, because its search for the edges of the plot
goes to large k when p is small.  Part 1 counts, in the PC harness, the largest n that StatDist asks for.  Part 2 sets 12
answers of the Virtual Calculator (2.4.2, revision 15751, 22 Dec 2026, 20:21, pasted into Home and copied back) beside
values worked out in 40 digits with mpmath, each from its own side of the distribution as a check on the other.
Needs mpmath, SciPy and hp-prime-kit (HPKIT).

    python3 verify/hhcprobe/check_statdist_binomial_v1.py
"""
import glob
import os
import sys
from mpmath import mp, mpf, loggamma, log, exp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
mp.dps = 40
n_ok = n_bad = 0


def check(name, good, detail=''):
    global n_ok, n_bad
    n_ok, n_bad = n_ok + bool(good), n_bad + (not good)
    print(('PASS  ' if good else 'FAIL  ') + name + ('   ' + detail if detail else ''))


def tail(n, p, k, up):
    """P(X > k) if up, else P(X <= k): the terms from the middle outwards, each from the one before by its exact ratio"""
    p = mpf(p); j = k + 1 if up else k; s = mpf(0)
    t = exp(loggamma(n + 1) - loggamma(j + 1) - loggamma(n - j + 1) + j * log(p) + (n - j) * log(1 - p))
    while 0 <= j <= n:
        s += t
        if t < s * mpf(10) ** -32:
            break
        if up:
            t = t * (n - j) / (j + 1) * p / (1 - p); j += 1
        else:
            t = t * j / (n - j + 1) * (1 - p) / p; j -= 1
    return s


print('1. The largest n that StatDist asks for (PC harness)')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import prime_facts_v1                                                       # noqa: E402
R = prime_facts_v1.apply()
prog = sorted(glob.glob(os.path.join(ROOT, 'programs', 'StatDist_beta_ver*.txt')))[-1]
h = R.Harness(); h.load_text(open(prog, encoding='utf-8').read(), 'StatDist')
seen = []; f0 = h._table['BINOMIAL_CDF']
h._table['BINOMIAL_CDF'] = lambda a, site: (seen.append(a[:]), f0(a, site))[1]
top = 0
for r, p in ((1000, 0.001), (1000, 0.002), (1000, 0.005), (1000, 0.01), (1000, 0.5), (100, 0.001), (1, 0.001), (3, 0.4)):
    seen.clear()
    for call in ('st_icdf(26,{%s,%s,0},0.001)', 'st_icdf(26,{%s,%s,0},0.999)', 'st_sf(26,{%s,%s,0},10000)'):
        h.execute(call % (r, p))
    m = max(seen, key=lambda a: a[0]); top = max(top, m[0])
    print('      r = %d, p = %s: n up to %d, with a success chance of %s' % (r, p, m[0], m[1]))
print('      program: ' + os.path.basename(prog))
check('the largest is 1,105,839', top == 1105839)

print('2. The calculator beside 40 digits')
ASKED = [(1000000, '0.999', 999000, '0.5042115767'), (1000000, '0.001', 999, '0.495788423300'),
         (1105839, '0.999', 1104839, '0.999418230484'), (1105839, '0.001', 999, '5.81769516057e-4'),
         (901000, '0.999', 900000, '6.15908096225e-4'), (901000, '0.001', 999, '0.999384091904'),
         (1100000, '0.999', 1099000, '0.998945989545'), (1100000, '0.001', 999, '1.05401045538e-3'),
         (500000, '0.998', 499000, '0.504217873173'), (500000, '0.002', 999, '0.495782126827'),
         (250000, '0.996', 249000, '0.504230535287'), (333333, '0.997', 332333, '0.5042115767')]
worst = mpf(0)
for n, p, k, v in ASKED:
    lo, hi = tail(n, p, k, False), tail(n, p, k, True)
    assert abs(lo + hi - 1) < mpf(10) ** -25
    d = mpf(v) - lo; worst = max(worst, abs(d))
    check('BINOMIAL_CDF(%d, %s, %d) = %s, right when rounded to 6 decimals' % (n, p, k, v),
          abs(d) < 3e-8 and mp.nint(mpf(v) * 10 ** 6) == mp.nint(lo * 10 ** 6), 'exact %s, difference %s' % (mp.nstr(lo, 12), mp.nstr(d, 2)))
print('      largest difference: %s' % mp.nstr(worst, 2))
print('%d checks, %d failures' % (n_ok + n_bad, n_bad))
sys.exit(1 if n_bad else 0)
