#!/usr/bin/env python3
"""A model of NetLab's arithmetic in the calculator's 12 digits (round 38, 30 Nov 2026).

Python's decimal module at 12 significant digits, rounding half away from zero (tippett12_model's add, sub, mul and
div), each step in the order of NetLab's routines (nwRowP, nwSums, nwPrior, nwWork, nwSteps), and the texts that
NetLab writes of these numbers, made as its routines make them (nwPct, nwSix, nwOddT, nwInN, nwT).  Beside them, the
same texts of the exact numbers, from the fractions of net_ref.py at 40 digits.

The tables are typed decimals, which the calculator holds exactly, but for the DNA network's 2 / 3 and 1 / 1,001; a
row's chance is a product of up to four of them and a sum adds up to 16 rows, so a chance now is a quotient of sums
that 12 digits round.  Lessons Learned rule 57: every text a program writes of a number that passes through several
steps is compared with the text of the exact number.  The verify script (part A6) runs it.
"""
import os, sys
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction as Fr
import mpmath

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round35'))
sys.path.insert(0, os.path.join(HERE, '..', 'round36'))
sys.path.insert(0, HERE)
import glass12_model as G12  # noqa: E402
import tippett12_model as T12  # noqa: E402
import net_ref as REF  # noqa: E402

add, sub, mul, div = T12.add, T12.sub, T12.mul, T12.div
D = Decimal
MINUS = chr(8722)
mpmath.mp.dps = 40


def exact(x):
    """a Fraction as a Decimal of 40 digits, for the texts of the exact numbers"""
    with localcontext() as c:
        c.prec = 40; c.rounding = ROUND_HALF_UP
        return D(x.numerator) / D(x.denominator)


def d12(x):
    """a Fraction as the calculator holds it: typed decimals exactly, 2 / 3 rounded to 12 digits"""
    with localcontext() as c:
        c.prec = 12; c.rounding = ROUND_HALF_UP
        return +(D(x.numerator) / D(x.denominator))


# ---------------------------------------------------------------- the texts, as NetLab writes them
def strip(s):
    if '.' in s:
        s = s.rstrip('0')
        if s.endswith('.'): s = s[:-1]
    return s


def pct(v):
    """nwPct (GlassLab's glPct): one decimal, with the program's words at the two ends"""
    v = D(v)
    if v >= D('0.9995'):
        return '100%' if v >= 1 else '> 99.9%'
    if v < D('0.0005'):
        return '0%' if v <= 0 else '< 0.1%'
    return format(G12.round_half_away(mul(D(100), v), 1), 'f') + '%'


def pct_exact(v):
    v = D(v)
    if v >= D('0.9995'):
        return '100%' if v >= 1 else '> 99.9%'
    if v < D('0.0005'):
        return '0%' if v <= 0 else '< 0.1%'
    return format(G12.round_half_away(D(100) * v, 1), 'f') + '%'


def six(v, d, twelve=True):
    """nwSix(v, d): d significant digits from the number itself, the zeros at the end of its decimals taken off;
    from 1E10 on and below 0.0001 with a power of ten (nwEV, then its mantissa's zeros taken off)"""
    v = D(v)
    if v == 0: return '0'
    if v < 0: return MINUS + six(-v, d, twelve)
    k = v.adjusted()
    if k >= 10 or k < -4:
        m = G12.round_half_away(v.scaleb(-k), d - 1)
        if m >= 10: m = m / 10; k += 1
        ms = strip(format(m.quantize(D(1).scaleb(-(d - 1))), 'f'))
        return ms + 'E' + (str(k) if k >= 0 else MINUS + str(-k))
    if k >= d:
        m = D(10) ** (k - d + 1)
        r = G12.round_half_away(v.scaleb(-(k - d + 1)), 0) * m
        s = format(r.quantize(D(1)), 'f')
    else:
        dd = d - 1 - k
        r = G12.round_half_away(v, dd)
        s = format(r, 'f')
    return G12.commas(strip(s))


def odds(o, twelve=True):
    """nwOddT: X to 1, or 1 to X for odds below 1"""
    o = D(o)
    if o >= 1: return six(o, 5) + ' to 1'
    inv = div(D(1), o) if twelve else exact(1 / Fr(o))
    return '1 to ' + six(inv, 5)


def typed(v):
    """nwT (glT) for a typed chance from 0 to 1: up to 10 significant digits, zeros at the end taken off"""
    v = D(v)
    if v == 0: return '0'
    dd = min(12, max(0, 9 - v.adjusted()))
    return G12.commas(strip(format(G12.round_half_away(v, dd), 'f')))


def inn(v, twelve=True):
    """nwInN: as typed from 0.01, and 1 in N below"""
    v = D(v)
    if v <= 0: return '0'
    if v >= D('0.01'): return typed(v)
    inv = div(D(1), v) if twelve else D(1) / v
    return '1 in ' + six(inv, 5)


# ---------------------------------------------------------------- the arithmetic in 12 digits
def under1(v, other):
    """nwUnder1: a chance that 12 digits round to 1 while the other state's rows add up to more than 0"""
    return D('0.99999999999') if (other > 0 and v >= 1) else v


def tables12(N):
    """the tables as the calculator holds them"""
    return [d12(a) for a in N['a']], [d12(b) for b in N['b']]


def row12(N, ta, tb, r):
    """nwRowP: rpP := 1, then box by box rpP * c or rpP * (1 - c)"""
    p = D(1)
    for b in range(1, N['n'] + 1):
        c = ta[b - 1]
        if N['up'][b - 1] > 0 and REF.state(N, r, N['up'][b - 1]) == 2:
            c = tb[b - 1]
        p = mul(p, c) if REF.state(N, r, b) == 1 else mul(p, sub(D(1), c))
    return p


def sums12(N, ta, tb, kn):
    """nwSums: the rows from 1 to 2^n, added in that order"""
    e = D(0); s1 = [D(0)] * N['n']; s2 = [D(0)] * N['n']
    for r in range(1, 2 ** N['n'] + 1):
        if REF.agrees(N, r, kn):
            p = row12(N, ta, tb, r)
            e = add(e, p)
            for b in range(1, N['n'] + 1):
                if REF.state(N, r, b) == 1: s1[b - 1] = add(s1[b - 1], p)
                else: s2[b - 1] = add(s2[b - 1], p)
    return e, s1, s2


def work12(N, kn, order=None):
    """nwPrior and nwWork: the chances before and now, the question's sums, the odds and the LR; and nwSteps' chance
    and factor at each step when order is given"""
    ta, tb = tables12(N)
    n, q, qs = N['n'], N['qb'] - 1, N['qs']
    e0, a0, z0 = sums12(N, ta, tb, [0] * n)
    b1 = [under1(div(a0[b], e0), z0[b]) for b in range(n)]; b2 = [under1(div(z0[b], e0), a0[b]) for b in range(n)]
    fb, ab = (a0[q], z0[q]) if qs == 1 else (z0[q], a0[q])
    e, a, z = sums12(N, ta, tb, kn)
    c1, c2 = [], []
    for b in range(n):
        if kn[b] == 1: c1.append(D(1)); c2.append(D(0))
        elif kn[b] == 2: c1.append(D(0)); c2.append(D(1))
        else: c1.append(under1(div(a[b], e), z[b])); c2.append(under1(div(z[b], e), a[b]))
    f, g = (a[q], z[q]) if qs == 1 else (z[q], a[q])
    out = {'b1': b1, 'b2': b2, 'c1': c1, 'c2': c2, 'pe': e, 'for': f, 'against': g, 'fb': fb, 'ab': ab,
           's1': a, 's2': z, 'odds': None, 'lr': None}
    if kn[q] == 0 and f > 0 and g > 0:
        out['odds'] = div(f, g)
        if any(kn) and fb > 0 and ab > 0:
            out['lr'] = div(div(f, fb), div(g, ab))
    if order is not None:
        st, k, prev = [], [0] * n, None
        for i in [None] + list(order):
            if i is not None: k[i - 1] = kn[i - 1]
            ee, aa, zz = sums12(N, ta, tb, k)
            ff, gg = (aa[q], zz[q]) if qs == 1 else (zz[q], aa[q])
            o = div(ff, gg) if (ff > 0 and gg > 0) else None
            fac = div(o, prev) if (o is not None and prev is not None) else None
            st.append({'p': under1(div(ff, ee), gg), 'factor': fac})
            prev = o
        out['steps'] = st
    return out


def exact_all(N, kn, order=None):
    """the same numbers, exact, from net_ref"""
    n, q, qs = N['n'], N['qb'] - 1, N['qs']
    e0, a0, z0 = REF.sums(N, [0] * n)
    e, a, z = REF.sums(N, kn)
    ch = REF.chances(N, kn)
    Q = REF.question(N, kn)
    out = {'b1': [a0[b] / e0 for b in range(n)], 'b2': [z0[b] / e0 for b in range(n)],
           'c1': [c[0] for c in ch], 'c2': [c[1] for c in ch], 'pe': e, 'for': Q['for'], 'against': Q['against'],
           'fb': Q['fb'], 'ab': Q['ab'], 's1': a, 's2': z, 'odds': Q['odds'], 'lr': Q['lr'] if any(kn) else None}
    if order is not None:
        out['steps'] = REF.steps(N, order, kn)
    return out


def texts(N, kn, order, twelve):
    """every text that NetLab writes of these numbers, by where it stands"""
    w = work12(N, kn, order) if twelve else exact_all(N, kn, order)
    X = (lambda v: v) if twelve else (lambda v: exact(Fr(v)))
    P = pct if twelve else pct_exact
    t = {}
    for b in range(N['n']):
        t['box%d.1' % (b + 1)] = P(X(w['c1'][b])); t['box%d.2' % (b + 1)] = P(X(w['c2'][b]))
        t['before%d.1' % (b + 1)] = P(X(w['b1'][b])); t['before%d.2' % (b + 1)] = P(X(w['b2'][b]))
        t['sum%d.1' % (b + 1)] = six(X(w['s1'][b]), 5); t['sum%d.2' % (b + 1)] = six(X(w['s2'][b]), 5)
    t['pe'] = six(X(w['pe']), 5)
    for k in ('for', 'against', 'fb', 'ab'):
        t[k] = six(X(w[k]), 5)
    if w['odds'] is not None: t['odds'] = odds(X(w['odds']), twelve)
    if w['lr'] is not None: t['lr'] = six(X(w['lr']), 5)
    if order is not None:
        for i, s in enumerate(w['steps']):
            t['step%d.p' % i] = P(X(s['p']))
            if s['factor'] is not None: t['step%d.lr' % i] = six(X(s['factor']), 5)
    return t, w


ULPS = 1


def near_tie(N, kn, order, key, ulps=ULPS):
    """the exact number behind a text lies within ulps units of its 12th digit of a place where the text changes: one
    unit, as the fleet's rule 62 counts a near tie.  NetLab's numbers are sums of up to 16 rows, each a product of up to
    four rounded numbers, and quotients of such sums, and over 300 random sets of tables the model's numbers were off
    by up to 8.6 units of their 12th digit (the verify script, A6, measures it again); the first version of this model
    counted a text within 10 units apart for that reason.  But every text that the model wrote differently from the
    exact number's lay within one unit of a place where the text changes, 390 of the 404 exactly on it (an exact
    half-way point, which typed chances with few decimals often give), so one unit is the band, as for the fleet, and
    a text that the model writes wrongly outside it is a fault"""
    _, w = texts(N, kn, order, False)
    import re
    m = re.match(r'(box|before|sum)(\d)\.(\d)', key)
    if m:
        b = int(m.group(2)) - 1
        v = {'box': ('c1', 'c2'), 'before': ('b1', 'b2'), 'sum': ('s1', 's2')}[m.group(1)][int(m.group(3)) - 1]
        v = w[v][b]
        fn = (lambda e: pct_exact(D(str(e)))) if m.group(1) != 'sum' else (lambda e: six(D(str(e)), 5))
    elif key.startswith('step'):
        i = int(re.match(r'step(\d+)', key).group(1)); s = w['steps'][i]
        v = s['p'] if key.endswith('.p') else s['factor']
        fn = (lambda e: pct_exact(D(str(e)))) if key.endswith('.p') else (lambda e: six(D(str(e)), 5))
    elif key == 'odds':
        v = w['odds']; fn = lambda e: odds(D(str(e)), False)
    else:
        v = w[key]; fn = lambda e: six(D(str(e)), 5)
    return G12.near_tie(mpmath.mpf(str(exact(Fr(v)))), fn, ulps)
