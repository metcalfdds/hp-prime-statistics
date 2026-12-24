# BetaDistLab beta ver01: the prototype of its arithmetic.  The incomplete beta function by the same steps as the
# program (Lanczos log-gamma, the continued fraction of Numerical Recipes 6.4), in a PC's 16 digits (float) and in
# a model of the calculator's 12 digits (Decimal), against SciPy over 4,000 random cases.  It was run before the PPL
# was written, to choose the method and the limits.   python3 verify/round140/prototype_12_digits.py   (needs SciPy)
import math, random, sys
from decimal import Decimal as D, getcontext, ROUND_HALF_EVEN
from scipy import stats, special
getcontext().prec = 12
LC = ['676.5203681218851', '-1259.1392167224028', '771.32342877765313', '-176.61502916214059', '12.507343278686905', '-0.13857109526572012', '9.9843695780195716E-6', '1.5056327351493116E-7']
def ln(x): return x.ln()
def ex(x): return x.exp()
def lgam(x, N=D):
    # Lanczos g = 7 as the fleet carries it; below 0.5 by the recurrence
    if N is D:
        x = D(x)
        if x < D('0.5'): return lgam(x + 1) - ln(x)
        y = x - 1; a = D('0.99999999999980993')
        for j, c in enumerate(LC, 1): a = a + D(c) / (y + j)
        t = y + D('7.5')
        return D('0.918938533204673') + (y + D('0.5')) * ln(t) - t + ln(a)
    if x < 0.5: return lgam(x + 1, float) - math.log(x)
    y = x - 1; a = 0.99999999999980993
    for j, c in enumerate(LC, 1): a += float(c) / (y + j)
    t = y + 7.5
    return 0.918938533204673 + (y + 0.5) * math.log(t) - t + math.log(a)
def betacf(a, b, x, N=D, cap=300):
    one = N(1); tiny = N('1E-300') if N is D else 1e-300
    qab = a + b; qap = a + 1; qam = a - 1
    c = one; d = one - qab * x / qap
    if abs(d) < tiny: d = tiny
    d = one / d; h = d; m = 0
    while m < cap:
        m += 1; m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = one + aa * d
        if abs(d) < tiny: d = tiny
        c = one + aa / c
        if abs(c) < tiny: c = tiny
        d = one / d; h = h * d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = one + aa * d
        if abs(d) < tiny: d = tiny
        c = one + aa / c
        if abs(c) < tiny: c = tiny
        d = one / d; de = d * c; h = h * de
        if abs(de - one) < (N('0.00000000001') if N is D else 1e-11): break
    return h, m
def betai(a, b, x, N=D):
    a = N(a); b = N(b); x = N(x)
    if x <= 0: return N(0), 0
    if x >= 1: return N(1), 0
    lnf = (lambda v: ln(v)) if N is D else math.log
    exf = (lambda v: ex(v)) if N is D else math.exp
    L = lgam(a + b, N) - lgam(a, N) - lgam(b, N) + a * lnf(x) + b * lnf(1 - x)
    if x < (a + 1) / (a + b + 2):
        h, m = betacf(a, b, x, N); return exf(L) * h / a, m
    h, m = betacf(b, a, 1 - x, N); return 1 - exf(L) * h / b, m
def fit(L, U, m, s):
    mu = (m - L) / (U - L); v = (s / (U - L)) ** 2; t = mu * (1 - mu) / v - 1
    return mu * t, (1 - mu) * t
if __name__ == '__main__':
    random.seed(7)
    worst12 = 0; worst16 = 0; maxit = 0; n = 0
    for _ in range(4000):
        R = 1.0
        mu = random.uniform(0.01, 0.99)
        smax = math.sqrt(mu * (1 - mu)) / math.sqrt(1.01)
        sd = math.exp(random.uniform(math.log(0.01), math.log(smax)))
        t = mu * (1 - mu) / sd ** 2 - 1
        a, b = mu * t, (1 - mu) * t
        x = random.choice([random.uniform(0.0005, 0.9995), min(0.9995, max(0.0005, random.gauss(mu, sd)))])
        ref = stats.beta.cdf(x, a, b); refu = stats.beta.sf(x, a, b)
        p16, m16 = betai(a, b, x, float)
        p12, m12 = betai(D(repr(round(a, 9))), D(repr(round(b, 9))), D(repr(round(x, 9))), D)
        ref12 = stats.beta.cdf(round(x, 9), round(a, 9), round(b, 9))
        worst16 = max(worst16, abs(p16 - ref)); e12 = abs(float(p12) - ref12)
        if e12 > worst12: worst12 = e12; w = (a, b, x, ref12, float(p12))
        maxit = max(maxit, m16, m12); n += 1
    print('incomplete beta, %d cases: worst error 16 digits %.2e, 12 digits %.2e, most CF steps %d' % (n, worst16, worst12, maxit))
    print('  worst 12-digit case a=%.4f b=%.4f x=%.6f ref=%.9f got=%.9f' % w)
