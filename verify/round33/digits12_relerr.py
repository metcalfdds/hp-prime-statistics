# digits12_relerr.py -- round 33 (30 Nov 2026): the relative error of the profile's "1 in N" and of 1/(N p) when the calculator's 12
# digits work them out, two ways, against the exact number (mpmath, 40 digits), in the same model as digits12_sweep.py:
#   'log'   (the first files): the loci's logarithms added up, then 10^
#   'value' (the final file):  the loci's chances multiplied, then 1 / the product, and that / N
#     python3 verify/round33/digits12_relerr.py [PROFILES]    (20,000 for digits12_relerr_output.txt)
import os, sys, json, random
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
import mpmath
mpmath.mp.dps = 40
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REC = json.load(open(os.path.join(REPO, 'verify', 'round33', 'nist1036_codis20_counts.json')))
LOCI, GROUPS = REC['loci'], REC['groups']
TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
rng = random.Random(7)
LADDER = [(1 + b + 2 * (b == 2)) * 10 ** (s // 3) for s in range(31) for b in [s % 3]] + [18000000]
errs = {k: [] for k in ('1 in, log', '1 in, value', '1/(N p), log', '1/(N p), value')}
for trial in range(TRIALS):
    g = rng.randrange(4); n = rng.choice([rng.randint(1, 20), 20])
    loci = sorted(rng.sample(range(20), n)); th = D(rng.randrange(0, 101)) / D(1000)
    prof = []
    for l in loci:
        c = REC['counts'][LOCI[l]]; cnt = c[GROUPS[g]]; tot = sum(cnt)
        idx = [i for i, v in enumerate(cnt) if v > 0]; w = [cnt[i] for i in idx]
        i1 = rng.choices(idx, w)[0]; i2 = rng.choices(idx, w)[0]
        prof.append((cnt[i1], cnt[i2], tot, i1 == i2))
    t = mpmath.mpf(str(th)); ex = mpmath.mpf(1)
    for cp, cq, tot, hom in prof:
        p = mpmath.mpf(cp) / tot; q = mpmath.mpf(cq) / tot; dd = (1 + t) * (1 + 2 * t)
        ex *= ((2 * t + (1 - t) * p) * (3 * t + (1 - t) * p) / dd) if hom else (2 * (t + (1 - t) * p) * (t + (1 - t) * q) / dd)
    N = rng.choice(LADDER)
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        one, two, three = D(1), D(2), D(3); gtD = (one + th) * (one + two * th)
        L = D(0); P = D(1)
        for cp, cq, tot, hom in prof:
            p = D(cp) / D(tot); q = D(cq) / D(tot); v = one - th
            x = ((two * th + v * p) * (three * th + v * p)) / gtD if hom else ((two * (th + v * p)) * (th + v * q)) / gtD
            L = L + x.log10(); P = P * x
        a = D(10) ** (-L); b = one / P
        aN = D(10) ** (-(L + D(N).log10())); bN = b / D(N)
    for k, v, e in (('1 in, log', a, 1 / ex), ('1 in, value', b, 1 / ex), ('1/(N p), log', aN, 1 / (ex * N)), ('1/(N p), value', bN, 1 / (ex * N))):
        errs[k].append(float(abs(mpmath.mpf(str(v)) / e - 1)))
print('%d random profiles (1 to 20 loci, theta 0 to 0.1, the four NIST groups)' % TRIALS)
for k, v in errs.items():
    v.sort()
    print('%-15s median %.1e   99.9%% %.1e   largest %.1e' % (k, v[len(v) // 2], v[int(len(v) * 0.999)], v[-1]))
