#!/usr/bin/env python3
"""icnv_deprc12_model_v1.py -- FinanceLab beta ver05's interest rates and depreciation, worked in a model of the Prime's 12 digits.

Each step of fyIcEff, fyIcNom, fyDpR6, fyDpTP, fyDpQ, fyDpDB and fyDpCalc is done in Python's decimal module at 12 significant
digits, rounded half to even after every operation, with LNP1 and EXPM1 taken as correctly rounded 12-digit functions (mpmath at
40 digits, then rounded), in the program's own order (../round61/bond12_model_v1.py has the operations).  ROUND is the Prime's,
a half away from zero (tools/prime_facts_v1.py, fact 8); IP and FLOOR are exact.  The verify script compares the model's answers
with the exact ones (icnv_deprc_reference_v1.py): the rates against the bound that the program uses, 1E-9 of their size, and the
cents of every remaining depreciable value against the exact cents.

    import icnv_deprc12_model_v1 as M5
    M5.eff12(nom, P, cont), M5.nom12(eff, P, cont)       the rates as the calculator works them out
    M5.rdv12(basis, salv, life, fact)                    {'DB': [...], 'SOYD': [...], 'SL': [...]} in cents
"""
import os, sys
from decimal import Decimal, localcontext, ROUND_HALF_UP, ROUND_FLOOR, ROUND_DOWN
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round61'))
import bond12_model_v1 as B12
D = Decimal
r12, op, LNP1, EXPM1 = B12.r12, B12.op, B12.LNP1, B12.EXPM1


def add(a, b): return op(a, b, '+')
def sub(a, b): return op(a, b, '-')
def mul(a, b): return op(a, b, '*')
def div(a, b): return op(a, b, '/')


def ROUND0(x):
    """the Prime's ROUND(x, 0): a half away from zero"""
    x = D(x)
    with localcontext() as c:
        c.prec = 60
        return r12(abs(x).quantize(D(1), rounding=ROUND_HALF_UP).copy_sign(x) if x != 0 else D(0))


def IP(x):
    with localcontext() as c:
        c.prec = 60
        return D(x).quantize(D(1), rounding=ROUND_DOWN)


def FLOOR(x):
    with localcontext() as c:
        c.prec = 60
        return D(x).quantize(D(1), rounding=ROUND_FLOOR)


def pw(x):
    """fyPw: the power of ten of a positive number (exact here)"""
    return D(x).adjusted()


def eff12(nom, P, cont):
    """fyIcEff: 100 EXPM1(P LNP1(NOM/100/P)), or 100 EXPM1(NOM/100)"""
    if cont: return mul(100, EXPM1(div(nom, 100)))
    return mul(100, EXPM1(mul(P, LNP1(div(div(nom, 100), P)))))


def nom12(eff, P, cont):
    """fyIcNom: 100 P EXPM1(LNP1(EFF/100) / P), or 100 LNP1(EFF/100)"""
    if cont: return mul(100, LNP1(div(eff, 100)))
    return mul(mul(100, P), EXPM1(div(LNP1(div(eff, 100)), P)))


def R6(v):
    """fyDpR6: v to six significant digits, through a power of ten"""
    v = D(v)
    if v == 0: return D(0)
    k = pw(abs(v)) - 5
    p10 = D(10) ** k
    return mul(ROUND0(div(v, p10)), p10)


def TP(a, b):
    """fyDpTP: {p, e} with a b = p + e"""
    p = mul(a, b)
    ah = R6(a); al = sub(a, ah)
    bh = R6(b); bl = sub(b, bh)
    e = add(add(add(sub(mul(ah, bh), p), mul(ah, bl)), mul(al, bh)), mul(al, bl))
    return p, e


def Q(d, a, b):
    """fyDpQ: d a / b rounded to a whole number, a half up"""
    d, a, b = D(d), D(a), D(b)
    h = IP(div(d, b))
    r = sub(d, mul(h, b))
    if r < 0: h = sub(h, 1); r = add(r, b)
    if r >= b: h = add(h, 1); r = sub(r, b)
    u = IP(div(mul(r, a), b))
    v = sub(mul(r, a), mul(u, b))
    if v < 0: u = sub(u, 1); v = add(v, b)
    if v >= b: u = add(u, 1); v = sub(v, b)
    if mul(2, v) >= b: u = add(u, 1)
    return add(mul(h, a), u)


def DB(Bc, a, b, n):
    """fyDpDB: Bc (a/b)^j rounded to whole cents, a half up, j = 0 .. n; a value that is a whole number of cents or exactly
    half of one (v^j divides 2 Bc, with a/b = u/v in lowest terms) is worked out in whole numbers"""
    Bc = D(Bc)
    vj = D(0)
    if a > 0:
        u, v = D(a), D(b)
        while v > 0:
            g = u % v; u = v; v = g
        g = u
        u = div(a, g); v = div(b, g)
        vj = D(1)
    qh = div(a, b)
    p, e = TP(qh, b)
    ql = div(sub(sub(a, p), e), b)
    wh, wl = D(1), D(0)
    out = [Bc]
    for j in range(1, n + 1):
        p, e = TP(wh, qh)
        s = add(add(e, mul(wh, ql)), mul(wl, qh))
        pp = add(p, s)
        wl = sub(s, sub(pp, p))
        wh = pp
        p, e = TP(Bc, wh)
        s = add(e, mul(Bc, wl))
        k = FLOOR(p)
        fr = add(sub(p, k), s)
        x = add(k, FLOOR(add(fr, D('0.5'))))
        if vj > 0:
            vj = mul(vj, v)
            if vj > mul(2, Bc): vj = D(0)
        if vj > 0:
            if mul(2, Bc) % vj == 0:
                y = div(mul(2, Bc), vj)
                for _ in range(j): y = mul(y, u)
                x = IP(div(add(y, 1), 2))
        out.append(x)
    return out


def rdv12(basis, salv, life, fact):
    """fyDpCalc: the RDV after each year 0 .. life, in cents, by DB, SOYD and SL"""
    Bc = ROUND0(mul(D(str(basis)), 100)); Sc = ROUND0(mul(D(str(salv)), 100))
    Dc = sub(Bc, Sc); L = life
    sl = [int(Q(Dc, L - j, L)) for j in range(L + 1)]
    soyd = [int(Q(Dc, (L - j) * (L - j + 1), L * (L + 1))) for j in range(L + 1)]
    q = DB(Bc, 100 * L - fact, 100 * L, L)
    db = [0 if j == L else max(0, int(sub(q[j], Sc))) for j in range(L + 1)]
    return {'DB': db, 'SOYD': soyd, 'SL': sl}
