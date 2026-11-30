# -*- coding: utf-8 -*-
"""digits12_lrlab.py -- round 33 (30 Nov 2026): does LRLab beta ver01 write an LR with a last digit that is not the exact one?
ProfileLab's checks found that numbers worked out through logarithms keep about 9 or 10 digits in the calculator's 12, and
LRLab, like the first files of ProfileLab, writes an LR in full up to 9,999,999,999.  This is the same model of the calculator's
arithmetic as digits12_sweep.py (Python's decimal module at 12 digits, each step in LRLab's order), for the LR of LRLab's page of
a measurement (lrCalc, then lrLRs: lrSig(lrLR, 4), which takes LOG of the LR and 10 to that power again), against the exact LR
(mpmath, 40 digits), for random curves of two kinds: a mean of 0 and SDs of 0.5 to 3, and glass, a refractive index near 1.518
with SDs of 0.00004 to 0.004.  It counts, by the number of digits of the LR's whole part, the LRs from 1,000 to 9,999,999,999
(which LRLab writes as whole numbers) whose text is not the exact LR's, rounded half away from zero.

    python3 verify/round33/digits12_lrlab.py [CASES]        (60,000 for digits12_lrlab_output.txt)
"""
import sys, random
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
import mpmath
mpmath.mp.dps = 40
CASES = int(sys.argv[1]) if len(sys.argv) > 1 else 60000


def lr12(x, mp, sp, md, sd):
    """lrCalc's log10 LR and lrLRs's whole number, in 12 digits; None when the LR is not from 1,000 to below 1E10"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        x, mp, sp, md, sd = map(D, (x, mp, sp, md, sd))
        zp = (x - mp) / sp; zd = (x - md) / sd
        L = (sd / sp).log10() + D('0.217147240952') * (zd - zp) * (zd + zp)
        if not (3 <= L < 10): return None
        v = D(10) ** L
        v2 = D(10) ** v.log10()          # lrSig: LOG of the LR, then 10 to that power
        return v2.quantize(D(1), rounding=ROUND_HALF_UP)


def lr_exact(x, mp, sp, md, sd):
    x, mp, sp, md, sd = map(mpmath.mpf, (x, mp, sp, md, sd))
    zp = (x - mp) / sp; zd = (x - md) / sd
    v = (sd / sp) * mpmath.exp((zd ** 2 - zp ** 2) / 2)
    return mpmath.floor(v + mpmath.mpf('0.5')), v


rng = random.Random(1); bad, n, ex = {}, {}, []
for i in range(CASES):
    if rng.random() < 0.5:
        sp, sd, mp = rng.choice(['1', '0.5', '2']), rng.choice(['1', '0.5', '2', '3']), '0'
        md = str(round(rng.uniform(-8, 8), 3)); x = str(round(rng.uniform(-1, 1), 3))
    else:
        sp, sd, mp = rng.choice(['0.00004', '0.0001']), rng.choice(['0.004', '0.0004', '0.001']), '1.518'
        md = str(round(1.518 + rng.uniform(-0.004, 0.004), 5)); x = str(round(1.518 + rng.uniform(-0.0001, 0.0001), 6))
    a = lr12(x, mp, sp, md, sd)
    if a is None: continue
    b, v = lr_exact(x, mp, sp, md, sd)
    if v < 1000 or v >= mpmath.mpf('9999999999.5'): continue
    k = len(str(int(v)))
    n[k] = n.get(k, 0) + 1
    if mpmath.mpf(str(a)) != b:
        bad[k] = bad.get(k, 0) + 1
        if len(ex) < 5: ex.append((x, mp, sp, md, sd, str(a), mpmath.nstr(v, 14)))
print('%d random measurements; the LRs from 1,000 to 9,999,999,999, which LRLab beta ver01 writes as whole numbers:' % CASES)
for k in sorted(n):
    print('  %2d digits: %5d LRs, %4d with a last digit that is not the exact LR\'s' % (k, n[k], bad.get(k, 0)))
print('the first ones (x, mean and SD for Hp, mean and SD for Hd, the text in 12 digits, the exact LR):')
for e in ex: print('  ', e)
