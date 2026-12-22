"""kit_dist.py -- tails and percentage points of t (1), F (2), chi-square (3) and z (4), from the incomplete beta and gamma functions, worked out apart from the programs; verify/round115/check.R compares them with R."""
import math
def ibeta(a, b, x):
    if x <= 0: return 0.
    if x >= 1: return 1.
    if x > (a + 1) / (a + b + 2): return 1 - ibeta(b, a, 1 - x)
    f = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x)) / a; c = 1.; d = 1 / (1 - (a + b) * x / (a + 1)); h = d
    for m in range(1, 2000):
        for n in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))): d = 1 / (1 + n * d); c = 1 + n / c; h *= c * d
        if abs(c * d - 1) < 1e-15: break
    return f * h
def up(k, v, a=1, b=1):
    "the upper tail"
    if k == 1: t = ibeta(a / 2, .5, a / (a + v * v)) / 2; return t if v >= 0 else 1 - t
    if k == 2: return 1. if v <= 0 else ibeta(b / 2, a / 2, b / (b + a * v))
    if k == 4: return math.erfc(v / 2 ** .5) / 2
def gq(a, v):  # upper tail of chi-square
    if v <= 0: return 1.
    h = 0 if a % 2 == 0 else .5; return (0 if a % 2 == 0 else math.erfc((v / 2) ** .5)) + math.fsum(math.exp(-v / 2 + (i + h) * math.log(v / 2) - math.lgamma(i + h + 1)) for i in range(0, a // 2))
def pv(k, v, a=1, b=1): return min(1., 2 * up(k, abs(v), a, b)) if k in (1, 4) else gq(a, v) if k == 3 else up(k, v, a, b)
def crit(k, p, a=1, b=1):
    lo, hi = (0., 1e9) if k in (2, 3) else (-1e9, 1e9); f = lambda x: gq(a, x) if k == 3 else up(k, x, a, b)
    for _ in range(200): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > p else (lo, m)
    return lo
