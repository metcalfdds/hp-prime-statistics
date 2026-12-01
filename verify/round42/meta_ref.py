# -*- coding: utf-8 -*-
"""meta_ref.py -- round 42: a reference for MetaLab beta ver01, in mpmath at 40 digits, written from the formulas of
the sources (verify/round42/source_numbers.json), not from the program: each study's effect and variance (Wilson,
2017), the fixed-effect and DerSimonian-Laird random-effects combination, Q and its p-value (mpmath's regularized
incomplete gamma function), I-squared (Higgins et al., 2003), the prediction interval (Higgins, Thompson and
Spiegelhalter, 2009, eq. 12; the t quantile from SciPy), Egger's test, and the One study pages; and the program's
rules for writing a number, so that a verify script can say what text the exact numbers give.
"""
import math
from decimal import Decimal, ROUND_HALF_UP
import mpmath as mp
from scipy import stats

mp.mp.dps = 40
Z = mp.sqrt(2) * mp.erfinv(mp.mpf('0.95'))          # 1.95996398454005423552...
Z12 = mp.mpf('1.95996398454')                      # the program's constant
MINUS = chr(8722)
ONE = mp.mpf(1)


# ------------------------------------------------------------------ the effects
def effects(kind, meas, cols):
    """kind 1 counts (e1, n1, e2, n2), 2 means (n1, m1, s1, n2, m2, s2), 3 effects (y, se).  meas 1 RR, 2 OR, 3 RD,
    4 g, 5 MD, 6 as typed.  Returns a list of dicts y, v, ok (has an effect), add (0.5 added)."""
    out = []
    k = len(cols[0])
    for i in range(k):
        r = dict(y=mp.mpf(0), v=mp.mpf(1), ok=1, add=0)
        if kind == 1:
            a, n1, c, n2 = [mp.mpf(cols[j][i]) for j in range(4)]
            b, d = n1 - a, n2 - c
            if meas <= 2 and ((a == 0 and c == 0) or (b == 0 and d == 0)):
                r['ok'] = 0
            else:
                if a == 0 or b == 0 or c == 0 or d == 0:
                    a, b, c, d = a + mp.mpf('0.5'), b + mp.mpf('0.5'), c + mp.mpf('0.5'), d + mp.mpf('0.5')
                    n1, n2 = n1 + 1, n2 + 1
                    r['add'] = 1
                if meas == 1:
                    r['y'] = mp.log((a / n1) / (c / n2)); r['v'] = 1 / a - 1 / n1 + 1 / c - 1 / n2
                elif meas == 2:
                    r['y'] = mp.log(a * d / (b * c)); r['v'] = 1 / a + 1 / b + 1 / c + 1 / d
                else:
                    p1, p2 = a / n1, c / n2
                    r['y'] = p1 - p2; r['v'] = p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2
        elif kind == 2:
            n1, m1, s1, n2, m2, s2 = [mp.mpf(cols[j][i]) for j in range(6)]
            if meas == 4:
                sp = mp.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
                J = 1 - 3 / (4 * (n1 + n2) - 9)
                g = J * (m1 - m2) / sp
                r['y'] = g; r['v'] = (n1 + n2) / (n1 * n2) + g ** 2 / (2 * (n1 + n2))
            else:
                r['y'] = m1 - m2; r['v'] = s1 ** 2 / n1 + s2 ** 2 / n2
        else:
            r['y'] = mp.mpf(cols[0][i]); r['v'] = mp.mpf(cols[1][i]) ** 2
        out.append(r)
    return out


def chi2_upper(df, x):
    if x <= 0: return ONE
    return mp.gammainc(mp.mpf(df) / 2, mp.mpf(x) / 2, mp.inf, regularized=True)


def t975(df):
    """the 97.5th percentile of t with df degrees of freedom (SciPy, to about 15 digits)"""
    return mp.mpf(repr(float(stats.t.ppf(0.975, df))))


def pool(eff, use):
    """the combination over the studies with ok = 1 and use = 1"""
    idx = [i for i, r in enumerate(eff) if r['ok'] == 1 and use[i] == 1]
    res = dict(k=len(idx), idx=idx)
    if len(idx) < 2: return res
    w = {i: 1 / eff[i]['v'] for i in idx}
    W = sum(w.values())
    mF = sum(w[i] * eff[i]['y'] for i in idx) / W
    Q = sum(w[i] * (eff[i]['y'] - mF) ** 2 for i in idx)
    df = len(idx) - 1
    C = W - sum(x ** 2 for x in w.values()) / W
    t2 = max(mp.mpf(0), (Q - df) / C)
    I2 = max(mp.mpf(0), 100 * (Q - df) / Q) if Q > 0 else mp.mpf(0)
    wr = {i: 1 / (eff[i]['v'] + t2) for i in idx}
    Wr = sum(wr.values())
    mR = sum(wr[i] * eff[i]['y'] for i in idx) / Wr
    sR = 1 / mp.sqrt(Wr)
    res.update(mF=mF, sF=1 / mp.sqrt(W), Q=Q, df=df, pQ=chi2_upper(df, Q), I2=I2, t2=t2, mR=mR, sR=sR,
               wF={i: 100 * w[i] / W for i in idx}, wR={i: 100 * wr[i] / Wr for i in idx})
    if len(idx) >= 3:
        t = t975(len(idx) - 2)
        res['PIlo'] = mR - t * mp.sqrt(t2 + sR ** 2); res['PIhi'] = mR + t * mp.sqrt(t2 + sR ** 2)
    return res


def egger(eff, use):
    idx = [i for i, r in enumerate(eff) if r['ok'] == 1 and use[i] == 1]
    if len(idx) < 3: return None
    x = [1 / mp.sqrt(eff[i]['v']) for i in idx]
    z = [eff[i]['y'] * xi for i, xi in zip(idx, x)]
    n = len(x); mx = sum(x) / n; mz = sum(z) / n
    sxx = sum((a - mx) ** 2 for a in x)
    if sxx <= mp.mpf('1e-10') * n * mx ** 2: return None
    b1 = sum((a - mx) * (b - mz) for a, b in zip(x, z)) / sxx
    b0 = mz - b1 * mx
    r = sum((b - b0 - b1 * a) ** 2 for a, b in zip(x, z))
    se = mp.sqrt(r / (n - 2) * (mp.mpf(1) / n + mx ** 2 / sxx))
    if se == 0: return dict(b0=b0, se=0, t=0, df=n - 2, p=-1)
    t = b0 / se
    p = mp.mpf(repr(float(2 * stats.t.cdf(-abs(float(t)), n - 2))))
    return dict(b0=b0, se=se, t=t, df=n - 2, p=p)


# ------------------------------------------------------------------ One study
def g_page(n1, n2, d):
    n1, n2, d = mp.mpf(n1), mp.mpf(n2), mp.mpf(d)
    J = 1 - 3 / (4 * (n1 + n2) - 9)
    g = J * d
    v = (n1 + n2) / (n1 * n2) + g ** 2 / (2 * (n1 + n2))
    return dict(d=d, g=g, se=mp.sqrt(v), u3=mp.ncdf(g))


def d_means(n1, m1, s1, n2, m2, s2):
    n1, m1, s1, n2, m2, s2 = [mp.mpf(x) for x in (n1, m1, s1, n2, m2, s2)]
    sp = mp.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
    return (m1 - m2) / sp, m1 - m2, mp.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)


def d_t(t, n1, n2):
    return mp.mpf(t) * mp.sqrt((mp.mpf(n1) + n2) / (mp.mpf(n1) * n2))


def t_from_p(p, n1, n2):
    return mp.mpf(repr(float(-stats.t.ppf(float(p) / 2, n1 + n2 - 2))))


def table22(a, n1, c, n2):
    r = {}
    for m in (1, 2, 3):
        e = effects(1, m, [[a], [n1], [c], [n2]])[0]
        r[m] = e
    return r


def corr(r, n):
    r, n = mp.mpf(r), mp.mpf(n)
    z = mp.atanh(r); se = 1 / mp.sqrt(n - 3)
    return dict(z=z, se=se, lo=mp.tanh(z - Z12 * se), hi=mp.tanh(z + Z12 * se))


def from_ci(ratio, est, lo, hi):
    e, l, h = (mp.log(mp.mpf(x)) for x in (est, lo, hi)) if ratio else (mp.mpf(est), mp.mpf(lo), mp.mpf(hi))
    se = (h - l) / (2 * Z12)
    z = e / se
    return dict(e=e, l=l, h=h, se=se, z=z, p=2 * mp.ncdf(-abs(z)))


# ------------------------------------------------------------------ the program's ways of writing a number
def _dec(x):
    return Decimal(mp.nstr(mp.mpf(x), 45, min_fixed=-80, max_fixed=80))


def commas(s):
    import re

    def f(m):
        rr = m.group(0)
        if m.start() > 0 and s[m.start() - 1] == '.': return rr
        k = len(rr) % 3 or 3
        o = rr[:k]
        while k < len(rr):
            o += ',' + rr[k:k + 3]; k += 3
        return o
    return re.sub(r'\d{4,}', f, s)


def fixed(x, d):
    """STRING(ROUND(x, d), 2, d): rounded once, a half away from zero, with the Prime's minus"""
    q = _dec(x).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    if q == 0: q = abs(q)
    return format(q, 'f').replace('-', MINUS)


def F(x, d):        # mqF and mqS (mqS also drops the sign of a number that rounds to 0)
    return commas(fixed(x, d))


def dec(a):
    a = mp.mpf(a)
    for lim, dd in ((mp.mpf('99.95'), 0), (mp.mpf('9.995'), 1), (mp.mpf('0.9995'), 2), (mp.mpf('0.09995'), 3),
                    (mp.mpf('0.009995'), 4), (mp.mpf('0.0009995'), 5)):
        if a >= lim: return dd
    return 6


def k10(a):
    a = mp.mpf(a)
    return int(mp.floor(mp.log10(a))) if a > 0 else 0


def e_form(x, d):
    x = mp.mpf(x); e = k10(abs(x))
    if mp.mpf(10) ** e > abs(x): e -= 1
    if mp.mpf(10) ** (e + 1) <= abs(x): e += 1
    m = _dec(x / mp.mpf(10) ** e).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    if abs(m) >= 10:
        m = m / 10; e += 1
    return format(m.quantize(Decimal(1).scaleb(-d)), 'f').replace('-', MINUS) + 'E' + str(e).replace('-', MINUS)


def num(x):
    """mqNum: three significant digits; E notation from one million up and below one millionth"""
    x = mp.mpf(x)
    if x == 0: return '0'
    a = abs(x)
    if a >= mp.mpf('1e6') or a < mp.mpf('0.000001'): return e_form(x, 2)
    return F(x, dec(a))


def st(x):
    """mqSt: a statistic such as Q, t or z, two decimals below one million in size, else as num"""
    x = mp.mpf(x)
    if abs(x) < mp.mpf('1e6'): return F(x, 2)
    return num(x)


def numT(x):
    x = mp.mpf(x)
    if x == 0: return '0'
    a = abs(x)
    if a >= 100000 or a < mp.mpf('0.001'): return e_form(x, 2)
    return num(x)


def duo(ratio, e, l, h):
    if ratio: return num(mp.exp(l)) + ' to ' + num(mp.exp(h))
    m = max(abs(e), abs(l), abs(h))
    if m >= mp.mpf('1e6') or m < mp.mpf('0.000001'): return num(l) + ' to ' + num(h)
    d = dec(m)
    return F(l, d) + ' to ' + F(h, d)


def tri(ratio, e, l, h):
    if ratio: return num(mp.exp(e)) + ' (' + duo(1, e, l, h) + ')'
    m = max(abs(e), abs(l), abs(h))
    if m >= mp.mpf('1e6') or m < mp.mpf('0.000001'): return num(e) + ' (' + duo(0, e, l, h) + ')'
    return F(e, dec(m)) + ' (' + duo(0, e, l, h) + ')'


def pv(p):
    p = mp.mpf(p)
    return 'p < 0.0001' if p < mp.mpf('0.0001') else 'p = ' + fixed(p, 4)
