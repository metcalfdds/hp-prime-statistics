#!/usr/bin/env python3
"""A model of TippettLab's arithmetic in the calculator's 12 digits (round 36, 30 Nov 2026).

Python's decimal module at 12 significant digits, rounding half away from zero, each step in the order of
TippettLab's routines (tpExample, tpCostS, tpCostD, tpSp, tpLn1, tpCalc, tpPAV), and the texts that TippettLab writes
of these numbers, made the way its routines make them (tpC3, tpCo, tpPct, tpLRs).  Beside it, the exact numbers:
mpmath at 40 digits.  The one thing the model takes on trust is NORMALD_ICDF: the quantile z is taken as the exact
quantile rounded to 12 digits, which is the best the calculator can hold; the Virtual Calculator's tour reads the
practice sets' numbers off its screens.

Lessons Learned rule 57: a program whose numbers pass through many steps gets a model of the calculator's 12 digits,
and every text it writes is compared with the text of the exact number.  The verify script (part A9) runs it.
"""
import os, sys
from decimal import Decimal, localcontext, ROUND_HALF_UP
import mpmath

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round35'))
import glass12_model as G12  # noqa: E402  (its texts: commas, fixed, round_half_away)

mpmath.mp.dps = 40
MINUS = chr(8722)


def q(x):
    """a number as the calculator holds it: 12 significant digits, a tie away from zero"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        if isinstance(x, Decimal): return +x
        if isinstance(x, (int,)): return +Decimal(x)
        return +Decimal(mpmath.nstr(mpmath.mpf(x), 30, strip_zeros=False) if not isinstance(x, float) else repr(x))


def add(a, b):
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP; return a + b


def sub(a, b):
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP; return a - b


def mul(a, b):
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP; return a * b


def div(a, b):
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP; return a / b


def ln(a):
    """LN to 12 digits: the exact logarithm, rounded"""
    return q(mpmath.log(mpmath.mpf(str(a))))


def exp(a):
    return q(mpmath.exp(mpmath.mpf(str(a))))


def sqrt(a):
    return q(mpmath.sqrt(mpmath.mpf(str(a))))


L10 = ln(10)
L2 = ln(2)


def zq(n):
    return [q(mpmath.sqrt(2) * mpmath.erfinv(2 * (mpmath.mpf(i) - mpmath.mpf('0.5')) / n - 1)) for i in range(1, n + 1)]


ZS, ZD = zq(100), zq(400)
S1 = sqrt(div(Decimal(3), L10))
SETS = {1: ('1.5', '-1.5', S1), 2: ('2.5', '-0.5', S1), 3: ('3', '-3', mul(Decimal(2), S1)), 4: ('0.75', '-0.75', div(S1, Decimal(2))),
        5: ('0.5', '-0.5', sqrt(div(Decimal(1), L10))), 6: ('0', '0', Decimal(0)), 7: ('-1.5', '1.5', S1)}


def set12(n):
    ms, md, s = SETS[n]
    return [add(Decimal(ms), mul(s, z)) for z in ZS], [add(Decimal(md), mul(s, z)) for z in ZD]


def adjust12(xs, xd, a, b):
    a, b = q(a), q(b)
    return sorted(add(a, mul(b, x)) for x in xs), sorted(add(a, mul(b, x)) for x in xd)


# ---------------------------------------------------------------- the routines, step by step
def ex1(t):
    return Decimal(0) if t < -1000 else exp(t)


def ln1(e):
    if e < Decimal('0.0001'):
        # l1E - l1E ^ 2 / 2 + l1E ^ 3 / 3, each power one step, as the calculator works it out
        return add(sub(e, div(q(e ** 2), Decimal(2))), div(q(e ** 3), Decimal(3)))
    return ln(add(Decimal(1), e))


def sp(t):
    return add(max(t, Decimal(0)), ln1(ex1(-abs(t))))


def cost_s(x):
    return div(sp(mul(-x, L10)), L2)


def cost_d(x):
    return div(sp(mul(x, L10)), L2)


def calc12(xs, xd):
    """{cs, cd, cl, cmin, ccal}: tpCalc, with tpPAV"""
    ts = Decimal(0)
    for x in xs: ts = add(ts, cost_s(x))
    cs = div(ts, Decimal(len(xs)))
    td = Decimal(0)
    for x in xd: td = add(td, cost_d(x))
    cd = div(td, Decimal(len(xd)))
    cl = div(add(cs, cd), Decimal(2))
    cm = pav12(xs, xd)
    cc = sub(cl, cm)
    if abs(cc) < Decimal('1E-9'): cc = Decimal(0)
    return cs, cd, cl, cm, cc


def pav12(xs, xd):
    ns, nd = len(xs), len(xd)
    pts = sorted([(x, 1) for x in xs] + [(x, 0) for x in xd], key=lambda p: p[0])
    groups = []
    for x, lab in pts:
        if groups and groups[-1][0] == x:
            groups[-1][1] += 1; groups[-1][2] += lab
        else:
            groups.append([x, 1, lab])
    st = []
    for _, n, s in groups:
        st.append([n, s])
        while len(st) >= 2 and st[-2][1] * st[-1][0] >= st[-1][1] * st[-2][0]:
            n2, s2 = st.pop(); st[-1][0] += n2; st[-1][1] += s2
    ts = Decimal(0); td = Decimal(0)
    for n, s in st:
        r = n - s
        if s > 0: ts = add(ts, mul(Decimal(s), ln(div(Decimal(s * nd + r * ns), Decimal(s * nd)))))
        if r > 0: td = add(td, mul(Decimal(r), ln(div(Decimal(r * ns + s * nd), Decimal(r * ns)))))
    return div(div(add(div(ts, Decimal(ns)), div(td, Decimal(nd))), Decimal(2)), L2)


# ---------------------------------------------------------------- the exact numbers
def exact_calc(xs, xd):
    """the same numbers from the exact log10 LRs (mpmath, 40 digits)"""
    cs = mpmath.fsum((mpmath.log1p(mpmath.power(10, -x)) / mpmath.log(2)) for x in xs) / len(xs)
    cd = mpmath.fsum((mpmath.log1p(mpmath.power(10, x)) / mpmath.log(2)) for x in xd) / len(xd)
    cl = (cs + cd) / 2
    import tippett_ref as T
    blocks = T.pav_blocks([float(x) for x in xs], [float(x) for x in xd])
    ns, nd = len(xs), len(xd)
    ts = mpmath.mpf(0); td = mpmath.mpf(0)
    for n, s in blocks:
        r = n - s
        if s > 0: ts += s * mpmath.log(mpmath.mpf(s * nd + r * ns) / (s * nd), 2)
        if r > 0: td += r * mpmath.log(mpmath.mpf(r * ns + s * nd) / (r * ns), 2)
    cm = (ts / ns + td / nd) / 2
    return cs, cd, cl, cm, cl - cm


def exact_set(n):
    ms, md, _ = SETS[n]
    sd = {1: mpmath.sqrt(3 / mpmath.log(10)), 2: mpmath.sqrt(3 / mpmath.log(10)), 3: 2 * mpmath.sqrt(3 / mpmath.log(10)),
          4: mpmath.sqrt(3 / mpmath.log(10)) / 2, 5: mpmath.sqrt(1 / mpmath.log(10)), 6: mpmath.mpf(0), 7: mpmath.sqrt(3 / mpmath.log(10))}[n]
    zs = [mpmath.sqrt(2) * mpmath.erfinv(2 * (mpmath.mpf(i) - mpmath.mpf('0.5')) / 100 - 1) for i in range(1, 101)]
    zd = [mpmath.sqrt(2) * mpmath.erfinv(2 * (mpmath.mpf(i) - mpmath.mpf('0.5')) / 400 - 1) for i in range(1, 401)]
    return [mpmath.mpf(ms) + sd * z for z in zs], [mpmath.mpf(md) + sd * z for z in zd]


# ---------------------------------------------------------------- the texts
def c3(v):
    """tpC3"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    if v <= 0: return '0'
    if v < Decimal('0.0005'): return '< 0.001'
    return G12.fixed(v, 3)


def co(v):
    """tpCo"""
    v = Decimal(str(v)) if not isinstance(v, Decimal) else v
    if v < Decimal('0.0005'):
        return '0' if v <= 0 else '< 0.001'
    if G12.round_half_away(v, 3) < 10: return G12.fixed(v, 3)
    if G12.round_half_away(v, 1) < 1000: return G12.fixed(v, 1)
    return G12.fixed(v, 0)


def tie_margin(v, d):
    """how far the number v is from the nearest place where its d-decimal text would change, relative to v"""
    v = mpmath.mpf(str(v)); u = mpmath.mpf(10) ** (-d)
    frac = (v / u) - mpmath.floor(v / u)
    return abs(frac - mpmath.mpf('0.5')) * u
