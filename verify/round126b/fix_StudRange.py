"""fix_StudRange.py: builds StudRange beta ver05 from beta ver04 (round 126)"""
from pk import *
S = Prg('StudRange', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 126: Q CRIT AND HSD WITH MANY MEANS WERE WRONG, and here numbers do change.  With
//   36 means or more at alpha 0.01, or 81 or more at 0.05, the search for q crit left the curve, gave up after 30
//   rounds and handed back its last guess without a word: k = 40, df = 120, alpha 0.01 gave 7.0748 for a true 6.3156
//   (Virtual Calculator, 22 Dec 2026).  With 34 means or fewer no wrong value was found.
//   - THE SEARCH now goes by the logarithm of the upper tail and stays between two bounds, so it cannot leave.  It
//     needs at most 12 rounds instead of 32.
//   - FINER GRIDS where the last decimals were not right: with more than 30 means, and at df 4 to 19 with more than
//     20 means or an alpha below 0.005.
//   - THE H0 SIMULATION WAS THE SAME AFTER EVERY START: MicroPython's urandom begins at the same place each time the
//     calculator is switched on.  It is now started from PPL's RANDOM, which differs.
''')
S.cut('''def qsolve(k, v, target, no, ni):
''', '''# ---------- beta 15: the two ends of the df range ----------
''', '''def qsolve(k, v, target, no, ni):
    # beta ver05: solve 1 - scdf(q) = al on the scale of ln(1 - F), which
    # is nearly straight, by secant steps kept between two bounds
    al = 1.0 - target
    lo = 0.0
    hi = 0.0
    q1 = 2.0 + 0.5 * pow(k, 0.6) * (1.0 + 4.0 / max(v, 1.0))
    q0 = 0.0
    g0 = 0.0
    j = 0
    while j < 60:
        p = 1.0 - scdf(q1, k, v, no, ni)
        g1 = log(al / max(p, 1e-13))
        if g1 < 0.0:
            lo = q1
        else:
            hi = q1
        if abs(p - al) < 1e-9 * al:
            break
        if j > 0 and abs(q1 - q0) < 2e-6 * q1:
            break
        if j > 0 and g1 != g0:
            q2 = q1 - g1 * (q1 - q0) / (g1 - g0)
        elif g1 < 0.0:
            q2 = 1.2 * q1
        else:
            q2 = 0.85 * q1
        if hi > 0.0:
            if q2 <= lo or q2 >= hi:
                q2 = 0.5 * (lo + hi)
        elif q2 <= lo or q2 > 3.0 * q1:
            q2 = 1.5 * q1
        q0 = q1
        g0 = g1
        q1 = q2
        j += 1
    return q1

def qcrit(k, v, alpha):
    # beta ver05: finer grids where 64 x 96 lost the last decimals
    no = 64
    ni = 96
    if k > 30:
        ni = 128
    if v >= 4.0 and v < 20.0 and (k > 20 or alpha < 0.005):
        no = 128
    return qsolve(k, v, 1.0 - alpha, no, ni)


''')
r('# 32x48 for the plot; secant root-finder (about 9 CDF evaluations).', '# 32x48 for the plot; q crit by a bracketed search (6-12 CDF runs).')
r('''    from urandom import random as rnd
''', '''    from urandom import random as rnd, seed
    # beta ver05: urandom gives the same numbers after every start of the
    # calculator; PPL's RANDOM does not
    seed(int(num("RANDOM") * 1000000000))
''')
S.save()
