# -*- coding: utf-8 -*-
"""digits12.py -- round 40 (30 Nov 2026): a model of the HP Prime's 12-digit decimal arithmetic for the steps of
BenfordLab beta ver01 that a 16-digit binary harness cannot show, for verify_BenfordLab_beta_ver01.py.

The model: every number is a decimal of 12 significant digits; each operation (+, -, *, /, a power, a square root,
LOG, EXP) gives the exact result rounded to 12 digits, half to even (Python's decimal module, whose log10, exp and
sqrt are correctly rounded); NORMALD_CDF is mpmath's normal CDF rounded to 12 digits.  The Prime's own LOG and EXP may
differ from the correctly rounded value in the last digit; the checks that use this model say where that matters.

  dig(x)           bjDig: FLOOR(LOG(x)), x / 10^e (exact), the two corrections, ROUND(m, 11), IP; returns (a, b)
  dig_by_log(x)    the reading that bjDig avoids: the first digit from the fraction of LOG(x) compared with LOG(d)
  count12(cnt, k)  bjBen and bjCount in the program's order: the shares, chi-square, the MAD
  z12(cnt, k, i)   bjZ for bar i
  upper12(df, x)   bjUpper
  text(x, d)       STRING(ROUND(x, d), 2, d): the Prime's ROUND takes a half away from zero
"""
import math
from decimal import Decimal, Context, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_FLOOR
import mpmath

C = Context(prec=12, rounding=ROUND_HALF_EVEN)
W = Context(prec=60, rounding=ROUND_HALF_EVEN)
mpmath.mp.dps = 40


def r(x):
    if isinstance(x, mpmath.mpf): x = Decimal(mpmath.nstr(x, 30, min_fixed=-600, max_fixed=600))
    return C.plus(Decimal(x)) if not isinstance(x, Decimal) else C.plus(x)


def add(a, b): return C.add(a, b)
def sub(a, b): return C.subtract(a, b)
def mul(a, b): return C.multiply(a, b)
def div(a, b): return C.divide(a, b)
def log10(x): return C.log10(x)
def exp(x): return C.exp(x)
def sqrt(x): return C.sqrt(x)


def floor(x): return Decimal(math.floor(x))


def ip(x): return Decimal(int(x))


def rnd(x, d):
    """ROUND(x, d) on the Prime: to d decimals, a half away from zero"""
    return x.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def text(x, d):
    return str(rnd(Decimal(x), d))


MAXREAL = Decimal('9.99999999999E499')


def pow10(e):
    """10^e on the Prime: exact from 1E-499 to 1E499; 10^500 is beyond the range, and on the Virtual Calculator it
    became the largest value, 9.99999999999E499 (BenfordLab's first file read 9.99999999999E499 as a 1, round 40)"""
    if e > 499: return MAXREAL
    if e < -499: return Decimal(0)
    return Decimal(1).scaleb(e)


def dig(x, clamp=True):
    """bjDig; clamp=False is the first file's bjDig, with no limit on the power of ten"""
    x = r(x)
    e = int(floor(log10(x)))
    if clamp: e = max(-499, min(499, e))
    m = div(x, pow10(e))                   # x / 10^e: exact in decimal while 10^e is in the range
    if m >= 10: m = m.scaleb(-1)
    if m < 1: m = m.scaleb(1)
    m = rnd(m, 11)
    if m >= 10: m = Decimal(1)
    a = int(ip(m))
    b = int(ip(rnd(mul(sub(m, Decimal(a)), Decimal(10)), 10)))
    return a, min(b, 9)


def dig_by_log(x):
    x = r(x)
    L = log10(x)
    f = sub(L, floor(L))
    d = 1
    for k in range(2, 10):
        if f >= log10(Decimal(k)): d = k
    return d


def ncdf(x):
    return r(mpmath.ncdf(mpmath.mpf(str(x))))


def upper12(df, x):
    x = r(x)
    if x <= 0: return Decimal(1)
    h = div(x, Decimal(2))
    if df % 2 == 0:
        m = df // 2
        t = exp(-h); s = t
        for j in range(1, m):
            t = div(mul(t, h), Decimal(j)); s = add(s, t)
        return min(Decimal(1), s)
    m = (df - 1) // 2
    s = mul(Decimal(2), ncdf(-sqrt(x)))
    if m >= 1:
        t = mul(sqrt(div(mul(Decimal(2), x), Decimal('3.14159265359'))), exp(-h)); s = add(s, t)
        for j in range(2, m + 1):
            t = div(mul(t, x), Decimal(2 * j - 1)); s = add(s, t)
    return min(Decimal(1), s)


def shares12(kind):
    one = Decimal(1)
    if kind == 1:
        return [log10(add(one, div(one, Decimal(d)))) for d in range(1, 10)]
    if kind == 3:
        return [log10(add(one, div(one, Decimal(n)))) for n in range(10, 100)]
    out = []
    for b in range(10):
        s = Decimal(0)
        for a in range(1, 10):
            s = add(s, log10(add(one, div(one, Decimal(10 * a + b)))))
        out.append(s)
    return out


def count12(cnt, kind):
    P = shares12(kind)
    N = Decimal(sum(cnt))
    s = Decimal(0); mad = Decimal(0); low = 0
    for o, p in zip(cnt, P):
        e = mul(N, p)
        d = sub(Decimal(o), e)
        s = add(s, div(mul(d, d), e))
        mad = add(mad, abs(sub(div(Decimal(o), N), p)))
        if e < 5: low += 1
    mad = div(mad, Decimal(len(P)))
    df = len(P) - 1
    return dict(P=P, chi=s, mad=mad, low=low, df=df, p=upper12(df, s))


def z12(cnt, kind, i):
    P = shares12(kind)
    N = Decimal(sum(cnt))
    a = div(Decimal(cnt[i - 1]), N); e = P[i - 1]
    d = abs(sub(a, e)); c = div(Decimal(1), mul(Decimal(2), N))
    if c < d: d = sub(d, c)
    return div(d, sqrt(div(mul(e, sub(Decimal(1), e)), N)))
