#!/usr/bin/env python3
"""A model of LineupLab's arithmetic in the calculator's 12 digits (round 37, 30 Nov 2026).

Python's decimal module at 12 significant digits, rounding half away from zero (tippett12_model's q, add, sub, mul
and div), each step in the order of LineupLab's routines (luRates, luArea, luShare, luStepB, luGuilty), and the
texts that LineupLab writes of these numbers, made as its routines make them (luPct, luSig, luIn: glass12_model's
fixed and sig).  Beside them, the same texts of the exact numbers, from the fractions of lineup_ref.py.

The counts are whole numbers far below 10^12, so every sum of counts is exact on the calculator; what 12 digits can
change is a quotient and what is made from it.  Lessons Learned rule 57: every text a program writes of a number that
passes through several steps is compared with the text of the exact number.  The verify script (part A9) runs it.
"""
import os, sys
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round35'))
sys.path.insert(0, os.path.join(HERE, '..', 'round36'))
sys.path.insert(0, HERE)
import glass12_model as G12  # noqa: E402
import tippett12_model as T12  # noqa: E402
import lineup_ref as REF  # noqa: E402

q, add, sub, mul, div = T12.q, T12.add, T12.sub, T12.mul, T12.div
D = Decimal


def exact(x):
    """a Fraction as a Decimal of 40 digits, for the texts of the exact numbers"""
    with localcontext() as c:
        c.prec = 40; c.rounding = ROUND_HALF_UP
        return D(x.numerator) / D(x.denominator)


def pct(v):
    """luPct(v): one decimal, with the program's words at the two ends"""
    if v >= D('0.9995'):
        return '100%' if v >= 1 else '> 99.9%'
    if v < D('0.0005'):
        return '0%' if v <= 0 else '< 0.1%'
    r = G12.round_half_away(mul(D(100), v), 1)
    return format(r, 'f') + '%'


def pct_exact(v):
    if v >= D('0.9995'):
        return '100%' if v >= 1 else '> 99.9%'
    if v < D('0.0005'):
        return '0%' if v <= 0 else '< 0.1%'
    return format(G12.round_half_away(D(100) * v, 1), 'f') + '%'


def sig3(v):
    return G12.sig(v, 3)


# ---------------------------------------------------------------- the steps, as LineupLab takes them
def rates12(p, j):
    """luRates: luCum(rsC, rsI) / rsN, and luCum(rsC, rsI) / rsM / rsN, left to right (j from 0)"""
    c, f = sum(p['c'][j:]), sum(p['f'][j:])
    hr = div(D(c), D(p['ntp']))
    far = div(div(D(f), D(p['m'])), D(p['nta']))
    return hr, far


def area12(p, q_):
    """luArea in 12 digits, from (0, 0) along the points from the highest level down"""
    K = len(p['c'])
    s, x0, y0 = D(0), D(0), D(0)
    for j in range(K - 1, -1, -1):
        if x0 < q_:
            hr, far = rates12(p, j)
            x1, y1 = far, hr
            if x1 > q_:
                y1 = add(y0, div(mul(sub(y1, y0), sub(q_, x0)), sub(x1, x0)))
                x1 = q_
            s = add(s, div(mul(sub(x1, x0), add(y0, y1)), D(2)))
            x0, y0 = x1, y1
    return s


def q12(procs):
    return min(rates12(p, 0)[1] for p in procs)


def share12(p, g, br):
    """luShare: br is None for the study's own share, else the Decimal that luBr holds"""
    x = D(sum(p['c'][j] for j in g))
    y = div(D(sum(p['f'][j] for j in g)), D(p['m']))
    if br is None:
        if add(x, y) <= 0:
            return None
        return div(x, add(x, y))
    h = div(x, D(p['ntp'])); r = div(y, D(p['nta']))
    d = add(mul(br, h), mul(sub(D(1), br), r))
    if d <= 0:
        return None
    return div(mul(br, h), d)


def steps_b():
    """the values of luBr that Up and Down reach from the study's own share: 50% first, then steps of 5%"""
    out, b = [], D('0.5')
    for _ in range(9):
        b = G12.round_half_away(add(b, mul(D('0.05'), D(1))), 6); out.append(b)
    b = D('0.5')
    for _ in range(9):
        b = G12.round_half_away(add(b, mul(D('0.05'), D(-1))), 6); out.append(b)
    return sorted(set([D('0.5')] + [max(D('0.05'), min(D('0.95'), v)) for v in out]))


def typed_b(v):
    """luGuilty: luBr := gyV / 100"""
    return div(D(v), D(100))


# ---------------------------------------------------------------- the texts, both ways
def texts(study):
    """every text of a number that LineupLab's panels and tables write for a study, at 12 digits and exact"""
    S = REF.studies()[study]
    out = []
    procs = S['procs']
    q_ = q12(procs); qx = REF.q_of(procs)
    out.append(('area limit', pct(q_), pct_exact(exact(qx))))
    for p in procs:
        pts = REF.roc(p)
        out.append((p['name'] + ' area', sig3(area12(p, q_)), sig3(exact(REF.area(pts, qx)))))
        for j in range(len(S['levels'])):
            hr, far = rates12(p, j)
            HR, FAR, DR = REF.rates(p, j)
            out.append((p['name'] + ' %d correct' % S['levels'][j], pct(hr), pct_exact(exact(HR))))
            out.append((p['name'] + ' %d false' % S['levels'][j], pct(far), pct_exact(exact(FAR))))
            if DR is not None:
                out.append((p['name'] + ' %d ratio' % S['levels'][j], sig3(div(hr, far)), sig3(exact(DR))))
            out.append((p['name'] + ' %d innocent' % S['levels'][j], G12.fixed(div(D(p['f'][j]), D(p['m'])), 1 if p['m'] > 1 else 0),
                        G12.fixed(exact(F(p['f'][j], p['m'])), 1 if p['m'] > 1 else 0)))
        for each in (False, True):
            for g in REF.groups(S['levels'], each):
                brs = [(None, None)] + [(b, F(str(b))) for b in steps_b()] + [(typed_b(v), F(v, 100)) for v in (1, 37, 99)]
                for b12, bx in brs:
                    v12 = share12(p, g, b12); vx = REF.share_right(p, g, bx)
                    t12 = 'none' if v12 is None else pct(v12)
                    tx = 'none' if vx is None else pct_exact(exact(vx))
                    out.append((p['name'] + ' group %s at %s' % ([S['levels'][j] for j in g], b12), t12, tx))
    return out


if __name__ == '__main__':
    for st in (1, 2):
        T = texts(st)
        bad = [t for t in T if t[1] != t[2]]
        print('study %d: %d texts, %d differ' % (st, len(T), len(bad)))
        for b in bad[:10]:
            print('  ', b)
