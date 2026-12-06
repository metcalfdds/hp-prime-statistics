#!/usr/bin/env python3
"""bond12_model_v1.py -- FinanceLab beta ver03's bond price and net present value, worked in a model of the Prime's 12 digits.

Each step of fyBdPr (the clean price of a bond) and of fyCfNpv (the NPV of a list of cash flows) is done in Python's decimal
module at 12 significant digits, rounded half to even after every operation, with LNP1, EXPM1 and EXP taken as correctly rounded
12-digit functions (mpmath at 40 digits, then rounded), in the program's own order, as verify/round56/digits12_model_v1.py does
for the Classic 12C page.  The verify script compares the model's answers with the exact ones (mpmath at 50 digits) and with the
bounds the program works out for itself (fyBdErr and fyCfErr): a bound that the 12 digits can break would let the program show
a digit that is not the exact answer's (Lessons Learned rules 56, 57 and 108).

    import bond12_model_v1 as B12
    B12.price12(N, A, E, DSC, DSM, cpn, yld, rv, per)      the price as the calculator would work it out
    B12.npv12(amounts, times, ipct)                        the NPV as the calculator would work it out
"""
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
import mpmath as mp
mp.mp.dps = 50
D = Decimal


def r12(x):
    with localcontext() as c:
        c.prec = 12
        c.rounding = ROUND_HALF_EVEN
        return +D(x)


def fn12(f, x):
    return r12(mp.nstr(f(mp.mpf(str(x))), 40))


def LNP1(x): return fn12(mp.log1p, x)
def EXPM1(x): return fn12(mp.expm1, x)
def EXP(x): return fn12(mp.exp, x)


def op(a, b, how):
    """one operation of two 12-digit numbers, rounded to 12 digits"""
    with localcontext() as c:
        c.prec = 60
        a, b = D(a), D(b)
        if how == '+': v = a + b
        elif how == '-': v = a - b
        elif how == '*': v = a * b
        else: v = a / b
    return r12(v)


def price12(N, A, E, DSC, DSM, cpn, yld, rv, per):
    """fyBdPr in 12 digits, in the program's order:
         bpC := fyBdC / fyBdPer
         N = 1:  100 * (RV + bpC) / (100 + DSM / E * Y / per) - bpC * A / E
         more:   bpX := LNP1(Y / (100 * per)); bpF := DSC / E; bpS := EXPM1(-N bpX) / EXPM1(-bpX)
                 RV * EXP(-(N - 1 + bpF) * bpX) + bpC * EXP(-bpF * bpX) * bpS - bpC * A / E"""
    cpn, yld, rv = r12(cpn), r12(yld), r12(rv)
    c = op(cpn, per, '/')
    ai = op(op(c, A, '*'), E, '/')
    if N == 1:
        den = op(100, op(op(op(DSM, E, '/'), yld, '*'), per, '/'), '+')
        return op(op(op(100, op(rv, c, '+'), '*'), den, '/'), ai, '-')
    x = LNP1(op(yld, op(100, per, '*'), '/'))
    f = op(DSC, E, '/')
    s = D(N)
    if x != 0:
        s = op(EXPM1(op(-N, x, '*')), EXPM1(-x), '/')
    t1 = op(rv, EXP(op(-op(op(N - 1, f, '+'), x, '*'), 1, '*')), '*')
    t2 = op(op(c, EXP(op(-f, x, '*')), '*'), s, '*')
    return op(op(t1, t2, '+'), ai, '-')


def npv12(amounts, times, ipct):
    """fyCfNpv in 12 digits at the rate ipct (% a period), with x = LNP1(ipct / 100) and i = EXPM1(x), as fyCfDraw calls it"""
    x = LNP1(op(r12(ipct), 100, '/'))
    i = EXPM1(x)
    s = r12(amounts[0]); t = 0
    for a, n in zip(amounts[1:], times[1:]):
        u = D(n)
        if i != 0:
            u = op(-EXPM1(op(-n, x, '*')), i, '/')
        s = op(s, op(op(r12(a), u, '*'), EXP(op(-t, x, '*')), '*'), '+')
        t += n
    return s
