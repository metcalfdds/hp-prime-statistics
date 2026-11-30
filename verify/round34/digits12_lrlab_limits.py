# -*- coding: utf-8 -*-
"""digits12_lrlab_limits.py -- round 34 (30 Nov 2026): how many digits of what LRLab works out can be written?

Round 33 (verify/round33/digits12_lrlab.py) found that LRLab beta ver01, which writes an LR in full up to 9,999,999,999,
writes some LRs of 8 to 10 digits with a last digit that is not the exact LR's, because an LR worked out from logarithms
does not keep all of the calculator's 12 digits.  This script is the model behind beta ver02 (verify/round34/lr12_model.py:
Python's decimal module at 12 digits, rounding half away from zero, each step in the order of LRLab's routines), against
the exact numbers (mpmath, 60 digits), for values a student can type: means from -10,000 to 10,000, SDs from 0.0001 to
1,000 and no smaller than the mean / 100,000, x from -10,000 to 10,000, each with up to 12 significant digits.

Four ways to work out the LR's logarithm L = LOG(SD_d / SD_p) + 0.217147240952 (z_d - z_p)(z_d + z_p) are compared:
    v1  z = (x - mean) / SD, then z_d - z_p and z_d + z_p                                        (lrCalc of beta ver01)
    v2  z_d - z_p worked out as z_p (SD_p - SD_d) / SD_d + (mean_p - mean_d) / SD_d             (tried, and worse)
    v3  z_d - z_p and z_d + z_p as (b SD_p -/+ a SD_d) / (SD_p SD_d), a = x - mean_p, b = x - mean_d   (tried)
    v4  each z as q + c to about 24 digits (lrZ2 of beta ver02): x and the mean split at their sixth decimal, q = a / SD,
        and what is left over, a - q SD, worked out exactly, with q SD split into products of six-digit parts (Dekker)
Part 0: Dekker's product in 12 decimal digits, against exact products: q SD = p + e exactly, for random q and SD.
Part 1, "near": x within 40 SDs of both means.  For each limit T, the number of LRs from 1 to 1E10 whose text is not the
exact LR's when an LR is written with four significant digits, in full below T and with a power of ten from T; and the
six-digit text of the page of every number (in full below 1,000,000, as lrEL of beta ver02 writes it).  Parts 1 and 2 also
count the six-digit texts of the page of every number (the LR and the two heights) by the size of their logarithms, with six
significant digits everywhere, with five from a logarithm of 40 (either way), and as beta ver02's lrEL writes them: at most
five significant digits from a logarithm of 10 and at most four from 100 (a number known through its logarithm L carries
an error in L that grows with L, so it keeps fewer digits as L grows).
Part 2, "far": x from 40 to 100,000,000 SDs from mean_p, and mean_d so that the LR's logarithm is from -299 to 299 (the LR
is still held as a number), the LR written as beta ver02 writes it.
Part 3, the points where the LR is 1 and where it is largest or smallest (lrCross), written as the page of every number
writes them (lrXd: the decimals of the chart's step), for SDs of four significant digits and for SDs of 12 digits that
differ only in their last digits: lrCross of beta ver01 (crL = LN(SD_d / SD_p)) and of beta ver02 (lrLnR: crL from the
series of ln(1 + u) for u = (SD_d - SD_p) / SD_p below 0.0001, as ProfileLab's pfL1p), each with lrXd as it was (in full below 1E9),
with at most 9 significant digits, and as beta ver02 writes it (at most 8, in full below 1E8 and with four significant
digits and a power of ten from there); and the LR there as lrTop writes it (three significant digits, or as many as show
how it differs from 1, up to six, and "just above 1" or "just below 1" when six still show 1).  A text that differs only because the exact number
lies within one unit of the 12th significant digit of a half-way point between two texts is counted apart, as a near
tie: 12 digits cannot tell which side of the half-way point such a number is on.

    python3 verify/round34/digits12_lrlab_limits.py [NEAR] [FAR] [CROSS]     (20,000, 20,000 and 20,000 for the output)
"""
import os, sys, random
from decimal import localcontext, ROUND_HALF_UP
import mpmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lr12_model import (typed, r6, l12, lr12, lx, txt, tie_gap, step, cross12, cross_exact, xd_text, xd_gap,  # noqa: E402
                        sample_near, sample_far, sample_cross, heights12, heights_exact, el12, el_exact, graded, top_text)

# the six-digit texts of the page of every number (the LR and the two heights, each from its logarithm by lrEL), by the size
# of the logarithm, for three rules: six significant digits everywhere, and five from a logarithm of 40 or of 100 (either way)
LBANDS = [(0, 10), (10, 40), (40, 100), (100, 300), (300, 1000)]
CUTS = [None, (40, 5), 'graded']
six = {cut: {b: [0, 0] for b in LBANDS} for cut in CUTS}


def six_texts(Le, L12):
    if abs(Le) >= 1000: return
    b = [bb for bb in LBANDS if bb[0] <= abs(Le) < bb[1]][0]
    for cut in CUTS:
        st = six[cut][b]; st[0] += 1
        if el12(L12, 6, cut) != el_exact(Le, 6, cut):
            n_ = graded(Le, 6, cut)
            if tie_gap(mpmath.power(10, Le), 10 ** n_ - 0.5 if Le >= -4 else 0, n_) > 1: st[1] += 1


def six_all(x, mp, sp, md, sd, Le):
    six_texts(Le, l12(x, mp, sp, md, sd, 'v4'))
    for he, h12 in zip(heights_exact(x, mp, sp, md, sd), heights12(x, mp, sp, md, sd)): six_texts(he, h12)
NEAR = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
FAR = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
CROSS = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
HOWS = ('v1', 'v2', 'v3', 'v4')

# ---------------------------------------------------------------- part 0: Dekker's product in 12 digits
rng = random.Random(3); bad0 = n0 = 0
for i in range(200000):
    q = typed(mpmath.mpf(rng.uniform(1, 10)) * mpmath.power(10, rng.randint(-8, 12)) * rng.choice([-1, 1]), 12)
    s = typed(mpmath.mpf(rng.uniform(1, 10)) * mpmath.power(10, rng.randint(-4, 3)), rng.choice([1, 2, 4, 6, 9, 12]))
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        p = q * s; qh = r6(q); ql = q - qh; sh = r6(s); sl = s - sh
        e = (((qh * sh - p) + qh * sl) + ql * sh) + ql * sl
    n0 += 1
    with localcontext() as c:
        c.prec = 80
        if p + e != q * s: bad0 += 1
print('part 0: Dekker\'s product, q SD = p + e, in 12 digits: %d of %d not exact' % (bad0, n0))

# ---------------------------------------------------------------- part 1: near
rng = random.Random(7)
RULES = [10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8, 10 ** 10]
near = {h: {'worst': 0, 'bad': {T: 0 for T in RULES}, 'full': {T: 0 for T in RULES}, 'six': 0, 'near_tie': 0} for h in HOWS}
n = 0
while n < NEAR:
    x, mp, sp, md, sd = sample_near(rng)
    Le = lx(x, mp, sp, md, sd)
    if not (0 <= Le < 10): continue
    e = mpmath.power(10, Le); n += 1
    six_all(x, mp, sp, md, sd, Le)
    for h in HOWS:
        a = lr12(l12(x, mp, sp, md, sd, h))
        s = near[h]; s['worst'] = max(s['worst'], abs(mpmath.mpf(str(a)) / e - 1))
        for T in RULES:
            te = txt(e, T)
            if te[0] == 'f': s['full'][T] += 1
            if te != txt(a, T): s['bad'][T] += 1
        if txt(e, 999999.5, 6) != txt(a, 999999.5, 6):
            if tie_gap(e, 999999.5, 6) <= 1: s['near_tie'] += 1
            else: s['six'] += 1
print('part 1, near: %d LRs from 1 to 1E10, x within 40 SDs of both means' % n)
for h in HOWS:
    s = near[h]
    print('  %s  largest relative error %.1e; texts not the exact LR\'s, by the limit T below which an LR is written in full:' % (h, s['worst']))
    print('      ' + ', '.join('T = %s: %d (of %d in full)' % ('{:,}'.format(T), s['bad'][T], s['full'][T]) for T in RULES)
          + '; with six significant digits, in full below 1,000,000: %d (and %d near ties)' % (s['six'], s['near_tie']))

# ---------------------------------------------------------------- part 2: far
rng = random.Random(11)
BANDS = [(40, 1e3), (1e3, 1e5), (1e5, 1e8)]
far = {h: {b: [0, 0, 0.0, 0] for b in BANDS} for h in HOWS}   # texts, 4-digit texts not the exact's, largest error, 6-digit
first = {h: [] for h in HOWS}
n = tries = 0
while n < FAR and tries < 20 * FAR:
    tries += 1
    smp = sample_far(rng)
    if smp is None: continue
    x, mp, sp, md, sd, zpa = smp
    n += 1
    six_all(x, mp, sp, md, sd, lx(x, mp, sp, md, sd))
    e = mpmath.power(10, lx(x, mp, sp, md, sd)); te = txt(e, 9999.5); te6 = txt(e, 999999.5, 6)
    band = [b for b in BANDS if b[0] <= zpa < b[1]][0]
    for h in HOWS:
        a = lr12(l12(x, mp, sp, md, sd, h))
        s = far[h][band]; s[0] += 1; s[2] = max(s[2], float(abs(mpmath.mpf(str(a)) / e - 1)))
        if txt(a, 999999.5, 6) != te6 and tie_gap(e, 999999.5, 6) > 1: s[3] += 1
        if txt(a, 9999.5) != te and tie_gap(e, 9999.5) > 1:
            s[1] += 1
            if len(first[h]) < 2: first[h].append((str(x), str(mp), str(sp), str(md), str(sd), mpmath.nstr(e, 8)))
print('part 2, far: %d LRs from 1E-299 to 1E299 with x from 40 to 100,000,000 SDs from mean_p, written as beta ver02'
      ' writes them (four significant digits, in full from 0.0001 to below 10,000; six on the page of every number):' % n)
for h in HOWS:
    print('  %s  ' % h + '; '.join('%s to %s SDs: %d of %d texts not the exact LR\'s (%d with six digits), largest relative error %.1e'
                                   % ('{:,}'.format(int(b[0])), '{:,}'.format(int(b[1])), far[h][b][1], far[h][b][0], far[h][b][3],
                                      far[h][b][2]) for b in BANDS))
    for f in first[h]: print('      e.g. x, mean_p, SD_p, mean_d, SD_d, exact LR: %s' % (f,))

print('parts 1 and 2: the six-digit texts of the page of every number (the LR and the two heights, by lrEL from their logarithms,'
      ' beta ver02\'s lrCalc), texts not the exact number\'s, by the size of the logarithm:')
for cut in CUTS:
    print('  %s: ' % ('six significant digits everywhere' if cut is None else ('as beta ver02: five from a logarithm of 10, four from 100'
                       if cut == 'graded' else 'five significant digits from a logarithm of %d' % cut[0]))
          + '; '.join('%d to %d: %d of %d' % (b[0], b[1], six[cut][b][1], six[cut][b][0]) for b in LBANDS))

# ---------------------------------------------------------------- part 3: lrCross and lrXd
rng = random.Random(13)
CAPS = (None, 9, 8)
c3 = {(kind, ver, cap): [0, 0, 0, 0] for kind in ('4-digit SDs', '12-digit SDs') for ver in (1, 2) for cap in CAPS}
ex3 = {}
n = skipped3 = 0
while n < CROSS:
    kind = '4-digit SDs' if n % 2 == 0 else '12-digit SDs'
    mp, sp, md, sd = sample_cross(rng, kind == '12-digit SDs')
    ce = cross_exact(mp, sp, md, sd)
    stp = step(mp, sp, md, sd)
    n += 1
    for ver in (1, 2):
        cv = cross12(mp, sp, md, sd, ver)
        for cap in CAPS:
            s = c3[(kind, ver, cap)]
            for j in range(3):
                s[0] += 1
                t_ = xd_text(ce[j], stp, cap)
                if t_[0] == 'f' and len(str(abs(t_[1])).lstrip('0')) > 12: s[3] += 1
                if xd_text(cv[j], stp, cap) != xd_text(ce[j], stp, cap):
                    if xd_gap(ce[j], stp, cap) <= 1: s[2] += 1; continue
                    s[1] += 1
                    ex3.setdefault((kind, ver, cap), (str(mp), str(sp), str(md), str(sd), mpmath.nstr(ce[j], 16), str(cv[j])))
            if abs(ce[3]) > 299:
                skipped3 += 1; continue
            s[0] += 1
            et = mpmath.power(10, ce[3])
            if top_text(cv[3]) != top_text(ce[3], True):
                tt_ = top_text(ce[3], True)
                if tt_[0] != 'word' and tie_gap(et, 10 ** max(3, len(str(tt_[1]))) - 0.5, max(3, len(str(tt_[1])))) <= 1: s[2] += 1
                else: s[1] += 1
print('part 3: %d pairs of curves; the points where the LR is 1 and where it is largest or smallest, as the page of every number'
      ' writes them, and the LR there as lrTop writes it (%d with an LR there beyond 1E299 either'
      ' way not counted):' % (n, skipped3))
for k, s in c3.items():
    print('  %s, lrCross of beta ver0%d, lrXd %s: %d of %d texts not the exact number\'s, and %d near ties (%d texts with more than'
          ' 12 significant digits, where a near tie means nothing)' % (
        k[0], k[1], ('with at most %d significant digits' % k[2] + (' (beta ver02)' if k[2] == 8 else '')) if k[2] else 'as in beta ver01',
        s[1], s[0], s[2], s[3]))
    if k in ex3: print('      e.g. mean_p, SD_p, mean_d, SD_d, exact, in 12 digits: %s' % (ex3[k],))
