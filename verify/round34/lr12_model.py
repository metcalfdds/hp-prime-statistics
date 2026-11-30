# -*- coding: utf-8 -*-
"""lr12_model.py -- round 34 (30 Nov 2026): a model of LRLab's arithmetic in the calculator's 12 digits.

Python's decimal module at 12 digits, rounding half away from zero (ROUND_HALF_UP in the decimal module), each step in the
order of LRLab's own routines, and the exact numbers beside them (mpmath at 60 digits, or exact fractions).  Used by
verify/round34/digits12_lrlab_limits.py and by verify/verify_LRLab_beta_ver02.py (A9 and A10).
"""
import math
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
from fractions import Fraction as Fr
import mpmath
mpmath.mp.dps = 60
C12 = D('0.217147240952')
MINUS = '−'


def r4(v):
    return D('%.4g' % v)


def typed(v, n=12):
    """a number as a student could type it: n significant digits at most"""
    v = mpmath.mpf(v)
    if v == 0: return D(0)
    k = int(mpmath.floor(mpmath.log10(abs(v))))
    return D(mpmath.nstr(v, 30, strip_zeros=False)).quantize(D(1).scaleb(k - n + 1), rounding=ROUND_HALF_UP).normalize()


def draw_curve(rng):
    """a mean and an SD as a student types them: a mean with 0 to 3 decimals, an SD with four significant digits"""
    while True:
        s = r4(10 ** rng.uniform(-4, 3)); m = D(str(round(rng.uniform(-10000, 10000), rng.choice([0, 1, 2, 3]))))
        if abs(m) / 100000 <= s: return m, s


# ---------------------------------------------------------------- lrCalc
def r6(v):
    """lrR6: v to six significant digits, by a power of ten (inside a 12-digit context)"""
    if v == 0: return D(0)
    k = abs(v).adjusted() - 5
    return (v / D(10) ** k).quantize(D(1), rounding=ROUND_HALF_UP) * D(10) ** k


def z2(x, m, s):
    """lrZ2: (x - m) / s as q + c (inside a 12-digit context)"""
    xh = x.quantize(D('1E-6'), rounding=ROUND_HALF_UP); mh = m.quantize(D('1E-6'), rounding=ROUND_HALF_UP)
    a = xh - mh
    lo = (x - xh) - (m - mh)
    q = a / s
    p = q * s
    qh = r6(q); ql = q - qh; sh = r6(s); sl = s - sh
    e = (((qh * sh - p) + qh * sl) + ql * sh) + ql * sl
    r = (a - p) - e
    return q, (r + lo) / s


def l12(x, mp, sp, md, sd, how='v4'):
    """lrCalc's log10 LR in 12 digits: v1 as beta ver01, v2 and v3 two rewrites that were tried, v4 as beta ver02"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        x, mp, sp, md, sd = (+v for v in (x, mp, sp, md, sd))
        if how == 'v4':
            qp, cp = z2(x, mp, sp); qd, cd = z2(x, md, sd)
            dm = (qd - qp) + (cd - cp); dp = (qd + qp) + (cd + cp)
        elif how == 'v3':
            a = x - mp; b = x - md; q = sp * sd
            dm = (b * sp - a * sd) / q; dp = (b * sp + a * sd) / q
        else:
            zp = (x - mp) / sp; zd = (x - md) / sd
            dm = (zd - zp) if how == 'v1' else (zp * (sp - sd) / sd + (mp - md) / sd)
            dp = zd + zp
        return (sd / sp).log10() + C12 * dm * dp


def heights12(x, mp, sp, md, sd):
    """lrLNum and lrLDen of beta ver02 in 12 digits: each z as the 12-digit sum q + c, then the log10 of each height"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        x, mp, sp, md, sd = (+v for v in (x, mp, sp, md, sd))
        out = []
        for m, s in ((mp, sp), (md, sd)):
            q, cc = z2(x, m, s); z = q + cc
            out.append(-s.log10() - D('0.399089934179') - C12 * z ** 2)
        return out


def heights_exact(x, mp, sp, md, sd):
    x, mp, sp, md, sd = (mpmath.mpf(str(v)) for v in (x, mp, sp, md, sd))
    return [-mpmath.log10(s) - mpmath.log10(mpmath.sqrt(2 * mpmath.pi)) - ((x - m) / s) ** 2 / (2 * mpmath.log(10))
            for m, s in ((mp, sp), (md, sd))]


def graded(L, n, cut):
    """the significant digits that lrEL writes: n, or with cut = (K, m) at most m when |L| >= K, or with cut = 'graded'
    (beta ver02) at most 5 from |L| = 10 and at most 4 from |L| = 100"""
    if cut == 'graded':
        if abs(L) >= 100: return min(n, 4)
        if abs(L) >= 10: return min(n, 5)
        return n
    if cut and abs(L) >= cut[0]: return min(n, cut[1])
    return n


def el12(L, n, cut='graded'):
    """lrEL(L, n) in 12 digits as a tuple like txt's: in full from 0.0001 to below 10^n (beta ver02), the mantissa from
    the logarithm's fraction otherwise (lrEF); the significant digits by graded()"""
    n = graded(L, n, cut)
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        if -4 <= L < n:
            v = D(10) ** L; k = v.adjusted(); d = max(0, n - 1 - k)
            r = v.quantize(D(1).scaleb(-d), rounding=ROUND_HALF_UP)
            if r < D(10) ** n: return ('f', int(r.scaleb(d)), d)
        k = int(L.to_integral_value(rounding='ROUND_FLOOR'))
        m = (D(10) ** (L - k)).quantize(D(1).scaleb(1 - n), rounding=ROUND_HALF_UP)
        if m >= 10: m = (m / 10).quantize(D(1).scaleb(1 - n), rounding=ROUND_HALF_UP); k += 1
        return ('e', int(m.scaleb(n - 1)), k)


def el_exact(L, n, cut='graded'):
    """the exact number 10^L's text by lrEL's rule"""
    n = graded(L, n, cut)
    return txt(mpmath.power(10, L), 10 ** n - mpmath.mpf('0.5') * 10 ** max(0, 0), n) if L >= -4 else txt(mpmath.power(10, L), 0, n)


def top_text(L, exact=False):
    """lrTop: the LR at its largest or smallest, given by its logarithm L (a 12-digit Decimal, or with exact an mpf): three
    significant digits, or as many as show how it differs from 1, up to six; ('word', 'above'/'below') when six still show 1"""
    if exact:
        if L == 0 or abs(L) >= 1: return el_exact(L, 3)
        v = mpmath.power(10, L)
        for n in range(3, 7):
            d = n - 1 if L > 0 else n
            if mpmath.floor(v * mpmath.power(10, d) + mpmath.mpf('0.5')) != mpmath.power(10, d): return el_exact(L, n)
        return ('word', 'above' if L > 0 else 'below')
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        if L == 0 or abs(L) >= 1: return el12(L, 3)
        v = D(10) ** L
        for n in range(3, 7):
            d = n - 1 if L > 0 else n
            if v.quantize(D(1).scaleb(-d), rounding=ROUND_HALF_UP) != 1: return el12(L, n)
        return ('word', 'above' if L > 0 else 'below')


def lr12(L):
    """lrLR := 10 ^ lrL10 in 12 digits"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        return D(10) ** L


def lx(x, mp, sp, md, sd):
    """the exact log10 LR"""
    x, mp, sp, md, sd = (mpmath.mpf(str(v)) for v in (x, mp, sp, md, sd))
    zp = (x - mp) / sp; zd = (x - md) / sd
    return mpmath.log10(sd / sp) + (zd - zp) * (zd + zp) / (2 * mpmath.log(10))


# ---------------------------------------------------------------- texts
def txt(v, T, n=4):
    """a positive number with n significant digits, in full from 0.0001 to below T and with a power of ten otherwise,
    rounded half away from zero, as a tuple (kind, digits, decimals or power of ten)"""
    v = mpmath.mpf(str(v)) if isinstance(v, D) else (mpmath.mpf(v.numerator) / v.denominator if isinstance(v, Fr) else v)
    k = int(mpmath.floor(mpmath.log10(v)))
    if mpmath.power(10, k) > v: k -= 1
    if mpmath.power(10, k + 1) <= v: k += 1
    if mpmath.mpf('0.0001') <= v < T:
        d = max(0, n - 1 - k)
        return ('f', int(mpmath.floor(v * mpmath.power(10, d) + mpmath.mpf('0.5'))), d)
    m = int(mpmath.floor(v / mpmath.power(10, k) * 10 ** (n - 1) + mpmath.mpf('0.5')))
    if m >= 10 ** n: m = (m + 5) // 10; k += 1
    return ('e', m, k)


def ulps12(v, mid):
    """the distance from v to the half-way point mid, in units of the calculator's 12th significant digit (of mid)"""
    k = int(mpmath.floor(mpmath.log10(abs(mid)))) if mid else 0
    return float(abs(v - mid) / mpmath.power(10, k - 11))


def tie_gap(v, T, n=4):
    """how far the exact number v is from the nearest half-way point between two texts of txt(v, T, n), in units of the
    calculator's 12th significant digit: 1 or less is a near tie, which 12 digits cannot tell from the half-way point"""
    v = mpmath.mpf(str(v)) if isinstance(v, D) else (mpmath.mpf(v.numerator) / v.denominator if isinstance(v, Fr) else v)
    t = txt(v, T, n)
    scale = mpmath.power(10, t[2]) if t[0] == 'f' else mpmath.power(10, n - 1 - t[2])
    s = v * scale
    mid = (mpmath.floor(s) + mpmath.mpf('0.5')) / scale
    return ulps12(v, mid)


# ---------------------------------------------------------------- lrCross and lrXd
def nice(v):
    """lrNice"""
    e = 10.0 ** math.floor(math.log10(v)); m = v / e
    if m < 1: e /= 10; m *= 10
    if m >= 10: e *= 10; m /= 10
    if m <= 1.0000001: return e
    if m <= 2.0000001: return 2 * e
    if m <= 5.0000001: return 5 * e
    return 10 * e


def step(mp, sp, md, sd):
    """lrStp, the chart's step, from lrWin with x inside the window"""
    mp, sp, md, sd = map(float, (mp, sp, md, sd))
    lo = min(mp - 4 * sp, md - 4 * sd); hi = max(mp + 4 * sp, md + 4 * sd)
    tk = nice((hi - lo) / 5); x0 = math.floor(lo / tk) * tk; x1 = math.ceil(hi / tk) * tk
    return nice((x1 - x0) / 188)


def lnr(a, b):
    """lrLnR: ln(a / b), from the series of ln(1 + u) for u = (a - b) / b below 0.0001 (inside a 12-digit context)"""
    u = (a - b) / b
    if abs(u) < D('0.0001'): return u * (1 - u * (D('0.5') - u * (1 / D(3) - u / 4)))
    return (a / b).ln()


def cross12(mp, sp, md, sd, ver=2):
    """lrCross in 12 digits: ver 1 takes ln(SD_d / SD_p) as beta ver01 does, ver 2 from lrLnR as beta ver02 does;
    returns [a, b, x of the top or bottom, log10 LR there]"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        crD = mp - md; crV = (sd - sp) * (sd + sp)
        crL = (sd / sp).ln() if ver == 1 else lnr(sd, sp)
        crE = crD ** 2 + 2 * crV * crL
        crU = crD * sp ** 2 / crV
        crH = sp * sd * crE.sqrt() / abs(crV)
        crQ = crU + crH if crU >= 0 else crU - crH
        crR = -(sp ** 2) * (crD ** 2 + 2 * sd ** 2 * crL) / crV / crQ
        crS = (crL + crD ** 2 / (2 * crV)) / D(10).ln()
        return [mp + min(crQ, crR), mp + max(crQ, crR), mp + crU, crS]


def cross_exact(mp, sp, md, sd):
    mp, sp, md, sd = (mpmath.mpf(str(v)) for v in (mp, sp, md, sd))
    crD = mp - md; crV = (sd - sp) * (sd + sp); crL = mpmath.log(sd / sp)
    crE = crD ** 2 + 2 * crV * crL; crU = crD * sp ** 2 / crV; crH = sp * sd * mpmath.sqrt(crE) / abs(crV)
    crQ = crU + crH if crU >= 0 else crU - crH
    crR = -(sp ** 2) * (crD ** 2 + 2 * sd ** 2 * crL) / crV / crQ
    crS = (crL + crD ** 2 / (2 * crV)) / mpmath.log(10)
    return [mp + min(crQ, crR), mp + max(crQ, crR), mp + crU, crS]


def xd_text(v, stp, cap=8):
    """lrXd: the decimals of the chart's step and, with cap (beta ver02: 8), at most cap significant digits, in full
    below 10^cap (beta ver01: below 1E9, and with no cap); beyond that, four significant digits and a power of ten from
    the logarithm (lrEL(LOG(|x|), 4)): from a 12-digit number in 12 digits, from an exact one exactly"""
    big = 10 ** cap if cap else 1000000000
    v12 = v if isinstance(v, D) else None
    v = mpmath.mpf(str(v)) if isinstance(v, D) else v
    d = min(8, max(0, 1 - int(math.floor(math.log10(stp)))))
    if cap and v != 0:
        k = int(mpmath.floor(mpmath.log10(abs(v))))
        if mpmath.power(10, k) > abs(v): k -= 1
        if mpmath.power(10, k + 1) <= abs(v): k += 1
        d = min(d, max(0, cap - 1 - k))
    r = mpmath.floor(abs(v) * mpmath.power(10, d) + mpmath.mpf('0.5'))
    # beta ver02 tests the rounded number against 10^cap; beta ver01 tested x itself against 1E9
    if (r / mpmath.power(10, d) >= big) if cap == 8 else (abs(v) >= big):
        if v12 is not None:
            with localcontext() as c:
                c.prec = 12; c.rounding = ROUND_HALF_UP
                return ('big', 1 if v > 0 else -1, el12(abs(v12).log10(), 4))
        return ('big', 1 if v > 0 else -1, txt(abs(v), 0, 4))
    return ('f', int(mpmath.sign(v) * r), d)


def xd_gap(v, stp, cap=8):
    """how far the exact x is from the nearest half-way point between two of its texts, in units of the 12th digit"""
    t = xd_text(v, stp, cap)
    if t[0] == 'big': return tie_gap(abs(v), 0, 4)
    if v == 0: return 1e9
    scale = mpmath.power(10, t[2]); s = abs(v) * scale
    return ulps12(abs(v), (mpmath.floor(s) + mpmath.mpf('0.5')) / scale)


# ---------------------------------------------------------------- samples of what a student can type
def sample_near(rng):
    """x within 40 SDs of both means, every value with up to 12 significant digits"""
    while True:
        mp, sp = draw_curve(rng)
        x = typed(mpmath.mpf(str(mp)) + rng.uniform(-40, 40) * mpmath.mpf(str(sp)), 12)
        sd = r4(10 ** rng.uniform(-4, 3))
        md = typed(mpmath.mpf(str(x)) + rng.uniform(-40, 40) * mpmath.mpf(str(sd)), 12)
        if abs(x) > 10000 or abs(md) > 10000 or abs(md) / 100000 > sd: continue
        return x, mp, sp, md, sd


def sample_far(rng, tries=200):
    """x from 40 to 100,000,000 SDs from mean_p, and mean_d typed so that the log10 LR is from -299 to 299; None if no
    such values were found in the tries"""
    cc = 2 * mpmath.log(10)
    for i in range(tries):
        mp, sp = draw_curve(rng)
        zp = rng.choice([-1, 1]) * 10 ** rng.uniform(math.log10(40), 8)
        x = typed(mpmath.mpf(str(mp)) + zp * mpmath.mpf(str(sp)), rng.choice([4, 6, 8, 12]))
        if abs(x) > 10000: continue
        sd = r4(10 ** rng.uniform(-4, 3)) if rng.random() < 0.7 else typed(10 ** rng.uniform(-4, 3), 12)
        zpe = (mpmath.mpf(str(x)) - mpmath.mpf(str(mp))) / mpmath.mpf(str(sp))
        if abs(zpe) < 40: continue
        z2_ = zpe ** 2 + (rng.uniform(-299, 299) - mpmath.log10(mpmath.mpf(str(sd)) / mpmath.mpf(str(sp)))) * cc
        if z2_ < 1600: continue
        zd = mpmath.sqrt(z2_) * rng.choice([-1, 1])
        md = typed(mpmath.mpf(str(x)) - zd * mpmath.mpf(str(sd)), 12)
        if abs(md) > 10000 or abs(md) / 100000 > sd: continue
        if not (-299 <= lx(x, mp, sp, md, sd) <= 299): continue
        return x, mp, sp, md, sd, float(abs(zpe))
    return None


def sample_cross(rng, twelve):
    """two curves with SDs of four significant digits, or (twelve) of 12 digits that differ only in their last digits"""
    while True:
        mp, sp = draw_curve(rng)
        if not twelve:
            sd = r4(float(sp) * 10 ** rng.uniform(-2, 2))
        else:
            sp = typed(mpmath.mpf(str(sp)) * (1 + mpmath.mpf(rng.random()) * mpmath.mpf('1E-4')), 12)
            sd = typed(mpmath.mpf(str(sp)) * (1 + rng.choice([-1, 1]) * mpmath.power(10, rng.uniform(-11, -1))), 12)
        md = D(str(round(float(mp) + rng.uniform(-6, 6) * float(sp) * rng.choice([0, 0.01, 1, 10]), rng.choice([0, 1, 2, 3, 4]))))
        if sd == sp or not (D('0.0001') <= sd <= 1000) or abs(md) > 10000 or abs(md) / 100000 > sd or abs(mp) / 100000 > sp: continue
        return mp, sp, md, sd
