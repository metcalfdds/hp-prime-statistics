#!/usr/bin/env python3
"""A model of GlassLab's arithmetic in the calculator's 12 digits (round 35, 30 Nov 2026).

Python's decimal module at 12 significant digits, rounding half away from zero, each step in the order of
GlassLab's routines (glElem, glLSE, glCalcR, glCoinc, glKminV), and the texts that GlassLab writes, made the way its
routines make them (glF, glSig, glEL, glLRs, glPr).  Beside it, the exact numbers: Fractions where the data are
exact, and mpmath at 40 digits where a square root, a logarithm or an exponential comes in.

Lessons Learned rule 57: a program whose numbers pass through many steps gets a model of the calculator's 12 digits,
and every text it writes is compared with the text of the exact number.  The verify script (part A9) runs it.
"""
import math
from decimal import Decimal, localcontext, ROUND_HALF_UP, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
import mpmath

mpmath.mp.dps = 40
CTX12 = dict(prec=12, rounding=ROUND_HALF_UP)
MINUS = chr(8722)


def d12(x):
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        return +Decimal(x) if not isinstance(x, float) else +Decimal(repr(x))


# ---------------------------------------------------------------- texts, as GlassLab writes them
def commas(s):
    """glCm: a comma every three digits in each run of four or more digits that does not follow a point"""
    out, i, n = '', 0, len(s)
    while i < n:
        if s[i].isdigit():
            j = i
            while j + 1 < n and s[j + 1].isdigit(): j += 1
            run = s[i:j + 1]
            if len(run) >= 4 and (i == 0 or s[i - 1] != '.'):
                k = len(run) % 3 or 3
                o = run[:k]
                while k < len(run): o += ',' + run[k:k + 3]; k += 3
                out += o
            else:
                out += run
            i = j + 1
        else:
            out += s[i]; i += 1
    return out


def round_half_away(v, d):
    """ROUND(v, d) on the Prime: the decimal it holds, a tie away from zero"""
    q = Decimal(1).scaleb(-d)
    return Decimal(v).quantize(q, rounding=ROUND_HALF_UP)


def fixed(v, d):
    """glF(v, d): STRING(ROUND(v, d), 2, d) with commas, for a Decimal or an mpf"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    r = round_half_away(v, d)
    if r == 0: r = abs(r)
    s = format(r, 'f')
    if s.startswith('-'): s = MINUS + s[1:]
    return commas(s)


def pow10(v):
    """glK: the k with 10^k <= v < 10^(k+1)"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    return v.adjusted()


def sig(v, n):
    """glSig(v, n) for 0.0001 <= |v| < 1E12, and 0; with a power of ten outside (glEV)"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    if v == 0: return '0'
    if v < 0: return MINUS + sig(-v, n)
    if v < Decimal('0.0001') or v >= Decimal('1E12'):
        k = pow10(v)
        m = round_half_away(v.scaleb(-k), n - 1)
        if m >= 10: m = m / 10; k += 1
        return format(m.quantize(Decimal(1).scaleb(-(n - 1))), 'f') + 'E' + (str(k) if k >= 0 else MINUS + str(-k))
    return fixed(v, max(0, n - 1 - pow10(v)))


def el(L, n):
    """glEL(L, n): a positive number given by its log10 L"""
    L = Decimal(str(L)) if not isinstance(L, Decimal) else L
    if L >= 1000: return '> 1E999'
    if L < -999: return '< 1E' + MINUS + '999'
    m = n
    if abs(L) >= 10: m = min(m, 5)
    if abs(L) >= 100: m = min(m, 4)
    with localcontext() as c:
        c.prec = 50
        if L >= -4 and L < m:
            v = Decimal(10) ** L
            k = math.floor(L)
            if Decimal(10) ** k > v: k -= 1
            if Decimal(10) ** (k + 1) <= v: k += 1
            dd = max(0, m - 1 - k)
            if round_half_away(v, dd) < Decimal(10) ** m: return fixed(v, dd)
        k = math.floor(L)
        mm = round_half_away(Decimal(10) ** (L - k), m - 1)
        if mm >= 10: mm = mm / 10; k += 1
        return format(mm.quantize(Decimal(1).scaleb(-(m - 1))), 'f') + 'E' + (str(k) if k >= 0 else MINUS + str(-k))


def lrs(L):
    return '1' if L == 0 else el(L, 4)


def pr(v):
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    if v <= 0: return '0'
    if v < Decimal('1E-99'): return '< 1E' + MINUS + '99'
    return sig(v, 3)


def dst(v):
    """glDst(v): a distance in SDs with three significant digits and at most two decimals, '0.00' for one that rounds to
    0, and from 1,000 on with a power of ten (glEV, as sig writes it)"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    if round_half_away(v, 2) == 0: return '0.00'
    if v < 0: return MINUS + dst(-v)
    if round_half_away(v, 2) < 10: return fixed(v, 2)
    if round_half_away(v, 1) < 100: return fixed(v, 1)
    if round_half_away(v, 0) < 1000: return fixed(v, 0)
    k = pow10(v)
    m = round_half_away(v.scaleb(-k), 2)
    if m >= 10: m = m / 10; k += 1
    return format(m.quantize(Decimal('0.01')), 'f') + 'E' + (str(k) if k >= 0 else MINUS + str(-k))


def kmin_text(kmin):
    """glKminV and glF(k, 2): the smallest k rounded UP to two decimals"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        v = round_half_away(+(Decimal(kmin) * 100), 6)
        v = v.to_integral_value(rounding=ROUND_CEILING) / 100
    return fixed(v, 2)


# ---------------------------------------------------------------- the elements, in 12 digits
def elem12(K, R, k, use_min):
    """K: rows of Decimal strings, R: Decimal strings; glElem's steps in 12 digits"""
    out = []
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        r = len(K); p = len(R)
        kk = Decimal(str(k))
        for j in range(p):
            s = Decimal(0)
            for i in range(r): s = +(s + Decimal(K[i][j]))
            m = +(s / r)
            dd = Decimal(0)
            for i in range(r):
                e = +(Decimal(K[i][j]) - m)
                dd = +(dd + +(e * e))
            dd = +(max(Decimal(0), +(dd / (r - 1)))).sqrt()
            u = dd
            if use_min: u = max(dd, +(Decimal('0.03') * abs(m)))
            a = +(Decimal(R[j]) - m)
            t = +(a / u) if u > 0 else (Decimal(0) if a == 0 else Decimal('1E99') * (1 if a > 0 else -1))
            lo = +(m - +(kk * u)); hi = +(m + +(kk * u))
            outside = Decimal(R[j]) < lo or Decimal(R[j]) > hi
            out.append(dict(mean=m, sd=dd, used=u, t=t, lo=lo, hi=hi, out=outside, pct=+(Decimal('0.03') * abs(m))))
    kmin = max(abs(e['t']) for e in out)
    return out, kmin


def elem_exact(K, R, k, use_min):
    out = []
    r = len(K); p = len(R)
    kk = mpmath.mpf(str(k))
    for j in range(p):
        col = [Fraction(K[i][j]) for i in range(r)]
        m = sum(col) / r
        ss = sum((v - m) ** 2 for v in col) / (r - 1)
        sd = mpmath.sqrt(mpmath.mpf(ss.numerator) / ss.denominator)
        mm = mpmath.mpf(m.numerator) / m.denominator
        pct = Fraction(3, 100) * abs(m)
        u = max(sd, mpmath.mpf(pct.numerator) / pct.denominator) if use_min else sd
        a = Fraction(R[j]) - m
        am = mpmath.mpf(a.numerator) / a.denominator
        t = am / u if u > 0 else mpmath.mpf(0 if a == 0 else (1E99 if a > 0 else -1E99))
        out.append(dict(mean=mm, sd=sd, used=u, t=t, lo=mm - kk * u, hi=mm + kk * u,
                        out=(mpmath.mpf(Fraction(R[j]).numerator) / Fraction(R[j]).denominator < mm - kk * u
                             or mpmath.mpf(Fraction(R[j]).numerator) / Fraction(R[j]).denominator > mm + kk * u),
                        pct=mpmath.mpf(pct.numerator) / pct.denominator))
    kmin = max(abs(e['t']) for e in out)
    return out, kmin


# ---------------------------------------------------------------- the refractive index, in 12 digits
C2PI = Decimal('6.28318530718'); CLN10 = Decimal('2.30258509299')


def lse12(x, v, z, c, zl, N):
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        q = +(1 / +(2 * v))
        def term(i):
            dx = +(x - z[i])
            return +(zl[i] - +(+(dx * dx) * q))
        mx = term(0)
        for i in range(1, len(z)):
            t = term(i)
            if t > mx: mx = t
        s = Decimal(0)
        for i in range(len(z)):
            t = +(term(i) - mx)
            if t > -700: s = +(s + t.exp())
        return +(+(+(+(mx + s.ln()) - Decimal(N).ln()) - +(Decimal('0.5') * +(C2PI * v).ln())) / CLN10)


def calc12(xb, yb, m, n, sig, lam, z, c):
    """glCalcR and glCoinc in 12 digits: (Z, log10 LR with bumps, coincidence)"""
    with localcontext() as ctx:
        ctx.prec = 12; ctx.rounding = ROUND_HALF_UP
        xb, yb, sig, lam = (Decimal(str(v)) for v in (xb, yb, sig, lam))
        z = [Decimal(str(v)) for v in z]
        N = sum(c)
        zl = [+Decimal(ci).ln() for ci in c]
        smu = Decimal(0)
        for zi, ci in zip(z, c): smu = +(smu + +(ci * zi))
        mu = +(smu / N)
        dd = Decimal(0)
        for zi, ci in zip(z, c):
            e = +(zi - mu); dd = +(dd + +(ci * +(e * e)))
        s = +(+(dd / (N - 1))).sqrt()
        a2 = +(+(Decimal(1) / m) + +(Decimal(1) / n))
        Z = +(+(xb - yb) / +(sig * a2.sqrt()))
        w = +(+(+(m * xb) + +(n * yb)) / (m + n))
        h2 = +(+(lam * s) ** 2)
        v = +(sig * sig)
        Ld = +(+(+(-(+(Z * Z)) / 2) - +(Decimal('0.5') * +(+(C2PI * a2) * v).ln())) / CLN10)
        Lw = lse12(w, +(+(v / (m + n)) + h2), z, c, zl, N)
        Lx = lse12(xb, +(+(v / m) + h2), z, c, zl, N)
        Ly = lse12(yb, +(+(v / n) + h2), z, c, zl, N)
        L10 = +(+(+(Ld + Lw) - Lx) - Ly)
        # the coincidence probability, with the normal CDF's values rounded to 12 digits
        hh = +(Decimal('1.96') * +(1 + +(Decimal(n) / m)).sqrt())
        rr = +(Decimal(n).sqrt() / sig)
        cs = Decimal(0)
        for zi, ci in zip(z, c):
            g = +(+(xb - zi) * rr)
            lo, hi = +(g - hh), +(g + hh)
            def Phi(t):
                return +Decimal(str(mpmath.ncdf(mpmath.mpf(str(t)))))
            if lo >= 0: b = +(Phi(-lo) - Phi(-hi))
            else: b = +(Phi(hi) - Phi(lo))
            cs = +(cs + +(ci * b))
        C = +(cs / N)
    return Z, L10, C


def calc_exact(xb, yb, m, n, sig, lam, z, c):
    """the same three numbers at 40 digits"""
    xb, yb, sig, lam = (mpmath.mpf(str(v)) for v in (xb, yb, sig, lam))
    zz = [mpmath.mpf(str(v)) for v in z]
    N = sum(c)
    mu = sum(ci * zi for zi, ci in zip(zz, c)) / N
    s = mpmath.sqrt(sum(ci * (zi - mu) ** 2 for zi, ci in zip(zz, c)) / (N - 1))
    a2 = mpmath.mpf(1) / m + mpmath.mpf(1) / n
    Z = (xb - yb) / (sig * mpmath.sqrt(a2))
    w = (m * xb + n * yb) / (m + n)
    h2 = (lam * s) ** 2
    def L(x, var):
        return mpmath.log10(sum(ci * mpmath.npdf(x, zi, mpmath.sqrt(var)) for zi, ci in zip(zz, c)) / N)
    Ld = mpmath.log10(mpmath.npdf(xb - yb, 0, sig * mpmath.sqrt(a2)))
    L10 = Ld + L(w, sig ** 2 / (m + n) + h2) - L(xb, sig ** 2 / m + h2) - L(yb, sig ** 2 / n + h2)
    hh = mpmath.mpf('1.96') * mpmath.sqrt(1 + mpmath.mpf(n) / m)
    def between(lo, hi):
        # both points above 0: the two small upper tails, so that 40 digits are not lost to 1 - 1
        if lo >= 0: return mpmath.ncdf(-lo) - mpmath.ncdf(-hi)
        return mpmath.ncdf(hi) - mpmath.ncdf(lo)
    C = sum(ci * between((xb - zi) * mpmath.sqrt(n) / sig - hh, (xb - zi) * mpmath.sqrt(n) / sig + hh)
            for zi, ci in zip(zz, c)) / N
    return Z, L10, C


def near_tie(exact, text_of, ulps=1):
    """the exact number is within one unit of its 12th significant digit of a half-way point between two texts"""
    e = mpmath.mpf(exact)
    if e == 0: return False
    step = mpmath.mpf(10) ** (mpmath.floor(mpmath.log10(abs(e))) - 11) * ulps
    return text_of(e - step) != text_of(e + step)
