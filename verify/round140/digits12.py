# BetaDistLab beta ver01: the decimals on the page Math.
# The page shows t, a and b with as many decimals as it takes for its own arithmetic to come out as shown:
# a and b from the t shown; the mean and the SD of the check from the a and b shown; and a and b as shown
# on the same side of 1 as they are unrounded (a shown 1.000 may stand for 0.9997, never for 1.0000002).
# This runs the rule of bdMDig in a model of the calculator's 12 digits (Decimal) and in a PC's 16 (float)
# over 20,005 scales, counts the decimals it ends with, and counts the scales where the arithmetic does
# not come out.   python3 verify/round140/digits12.py   (about half a minute)
import math, random, sys, collections
from decimal import Decimal as D, getcontext, ROUND_HALF_UP, ROUND_FLOOR
getcontext().prec = 12
def rnd(x, d): return (+x).quantize(D(1).scaleb(-d), rounding=ROUND_HALF_UP) if isinstance(x, D) else float(D(repr(x)).quantize(D(1).scaleb(-d), rounding=ROUND_HALF_UP))
def sqrt(x): return x.sqrt() if isinstance(x, D) else math.sqrt(x)
def flog(x): return int(math.floor(math.log10(float(x))))
def rule(L, U, m, s):
    "the decimals of a and b (e) and of t (d), and whether the arithmetic of the page comes out with them"
    A, B, R = m - L, U - m, U - L; t = A * B / (s * s) - 1; a, b = t * A / R, t * B / R
    e = 3 if min(a, b) < 100 else 1; cap = min(10, 10 - flog(max(a, b))); capd = min(11, 11 - flog(t)); d = max(4, e)
    while True:
        P, Q = rnd(a, e), rnd(b, e); ok = False; d = max(4, e)
        if P > 0 and Q > 0 and (P > 1) == (a > 1) and (Q > 1) == (b > 1):
            mm = L + R * P / (P + Q); ss = R * sqrt(P * Q / ((P + Q) * (P + Q) * (P + Q + 1)))
            if rnd(mm, 2) == m and rnd(ss, 2) == s:
                while True:
                    T = rnd(t, d); ok = rnd(T * A / R, e) == P and rnd(T * B / R, e) == Q
                    if ok or d >= capd: break
                    d += 1
        if ok or e >= cap: break
        e += 1
    return e, d, ok
def forms(rng, n):
    out = []
    while len(out) < n:
        R = 10 ** rng.uniform(0, 5.3); L = round(rng.uniform(-99999, 99999 - R), rng.choice((0, 0, 1, 2))); U = round(min(99999, L + R), rng.choice((0, 0, 2))); R = U - L
        if R < 1: continue
        m = round(L + R * rng.choice((rng.uniform(.01, .99), rng.uniform(.01, .05), rng.uniform(.95, .99))), 2)
        if not L + .01 * R <= m <= U - .01 * R: continue
        hi = math.sqrt((m - L) * (U - m) / 1.01); lo = R / 100; s = round(math.exp(rng.uniform(math.log(lo), math.log(hi))), 2)
        if lo <= s <= hi and s > 0: out.append((L, U, m, s))
    return out
if __name__ == '__main__':
    fs = forms(random.Random(140), 20000) + [(200, 800, 492, 127), (200, 800, 510, 138), (400, 1600, 1002, 233.35), (40, 160, 100, 15), (0, 20, 15.57, 4)]
    for name, N in (('12 digits', lambda v: D(repr(v))), ('16 digits', float)):
        ce, cd = collections.Counter(), collections.Counter(); bad = []
        for f in fs:
            e, d, ok = rule(*[N(v) for v in f]); ce[e] += 1; cd[d] += 1
            if not ok: bad.append((f, e, d))
        print('%s: %d scales; decimals of a and b: %s; of t: %s; the arithmetic does not come out: %d %s' % (name, len(fs), dict(sorted(ce.items())), dict(sorted(cd.items())), len(bad), bad[:3]))
    for f in fs[-5:]: print(f, rule(*[D(repr(v)) for v in f]))
