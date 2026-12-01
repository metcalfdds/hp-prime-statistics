# -*- coding: utf-8 -*-
"""meta12.py -- round 42: a model of the HP Prime's 12 digits for MetaLab beta ver01's arithmetic (mqEffects and
mqPool), step by step in the program's order, with round 40's model of 12-digit decimal arithmetic
(verify/round40/digits12.py: every operation correctly rounded to 12 significant digits, half to even).  The PC
harness counts in 16 binary digits, so it cannot show what 12 decimal digits do to a long sum or a small difference;
this model can.  The Prime's own LN, EXP and STUDENT_ICDF may differ from the correctly rounded value in the last
digit; the verify script says where that could matter.
"""
import os, sys
from decimal import Decimal
import mpmath as mp
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round40'))
import digits12 as M  # noqa: E402

D = Decimal
Z12 = D('1.95996398454')


def ln(x): return M.C.ln(x)
def pw(x, n): return M.C.power(x, D(n))
def dd(x): return M.r(D(repr(float(x)))) if not isinstance(x, D) else M.r(x)


def effects12(kind, meas, cols):
    out = []
    for i in range(len(cols[0])):
        r = dict(y=D(0), v=D(1), ok=1, add=0)
        if kind == 1:
            a, n1, c, n2 = [dd(cols[j][i]) for j in range(4)]
            b, d = M.sub(n1, a), M.sub(n2, c)
            if meas <= 2 and ((a == 0 and c == 0) or (b == 0 and d == 0)):
                r['ok'] = 0
            else:
                if a == 0 or b == 0 or c == 0 or d == 0:
                    h = D('0.5')
                    a, b, c, d = M.add(a, h), M.add(b, h), M.add(c, h), M.add(d, h)
                    n1, n2 = M.add(n1, D(1)), M.add(n2, D(1))
                    r['add'] = 1
                if meas == 1:
                    r['y'] = ln(M.div(M.mul(a, n2), M.mul(c, n1)))
                    r['v'] = M.add(M.div(b, M.mul(a, n1)), M.div(d, M.mul(c, n2)))
                elif meas == 2:
                    r['y'] = ln(M.div(M.mul(a, d), M.mul(b, c)))
                    r['v'] = M.add(M.add(M.add(M.div(D(1), a), M.div(D(1), b)), M.div(D(1), c)), M.div(D(1), d))
                else:
                    r['y'] = M.sub(M.div(a, n1), M.div(c, n2))
                    r['v'] = M.add(M.div(M.mul(a, b), pw(n1, 3)), M.div(M.mul(c, d), pw(n2, 3)))
        elif kind == 2:
            n1, m1, s1, n2, m2, s2 = [dd(cols[j][i]) for j in range(6)]
            if meas == 4:
                sp = M.sqrt(M.div(M.add(M.mul(M.sub(n1, D(1)), pw(s1, 2)), M.mul(M.sub(n2, D(1)), pw(s2, 2))),
                                  M.sub(M.add(n1, n2), D(2))))
                J = M.sub(D(1), M.div(D(3), M.sub(M.mul(D(4), M.add(n1, n2)), D(9))))
                g = M.div(M.mul(J, M.sub(m1, m2)), sp)
                r['y'] = g
                r['v'] = M.add(M.div(M.add(n1, n2), M.mul(n1, n2)), M.div(pw(g, 2), M.mul(D(2), M.add(n1, n2))))
            else:
                r['y'] = M.sub(m1, m2)
                r['v'] = M.add(M.div(pw(s1, 2), n1), M.div(pw(s2, 2), n2))
        else:
            r['y'] = dd(cols[0][i]); r['v'] = pw(dd(cols[1][i]), 2)
        out.append(r)
    return out


def pool12(eff, use):
    idx = [i for i, r in enumerate(eff) if r['ok'] == 1 and use[i] == 1]
    res = dict(k=len(idx))
    if len(idx) < 2: return res
    SW = SY = S2 = D(0)
    for i in idx:
        w = M.div(D(1), eff[i]['v'])
        SW = M.add(SW, w); SY = M.add(SY, M.mul(w, eff[i]['y'])); S2 = M.add(S2, pw(w, 2))
    mF = M.div(SY, SW); sF = M.div(D(1), M.sqrt(SW))
    Q = D(0)
    for i in idx:
        Q = M.add(Q, M.div(pw(M.sub(eff[i]['y'], mF), 2), eff[i]['v']))
    df = D(len(idx) - 1)
    I2 = t2 = D(0)
    if Q > df:
        I2 = M.div(M.mul(D(100), M.sub(Q, df)), Q)
        C = M.sub(SW, M.div(S2, SW))
        t2 = M.div(M.sub(Q, df), C)
    SR = TY = D(0)
    for i in idx:
        w = M.div(D(1), M.add(eff[i]['v'], t2))
        SR = M.add(SR, w); TY = M.add(TY, M.mul(w, eff[i]['y']))
    mR = M.div(TY, SR); sR = M.div(D(1), M.sqrt(SR))
    wF = {i: M.div(D(100), M.mul(eff[i]['v'], SW)) for i in idx}
    wR = {i: M.div(D(100), M.mul(M.add(eff[i]['v'], t2), SR)) for i in idx}
    res.update(mF=mF, sF=sF, Q=Q, df=int(df), pQ=M.upper12(int(df), Q), I2=I2, t2=t2, mR=mR, sR=sR, wF=wF, wR=wR)
    if len(idx) >= 3:
        t = M.r(D(repr(float(-stats.t.ppf(0.025, len(idx) - 2)))))
        hw = M.mul(t, M.sqrt(M.add(t2, pw(sR, 2))))
        res['PIlo'] = M.sub(mR, hw); res['PIhi'] = M.add(mR, hw)
    return res


def ci(m, s):
    """the program's m - 1.95996398454 s and m + 1.95996398454 s"""
    return M.sub(m, M.mul(Z12, s)), M.add(m, M.mul(Z12, s))


def pz(m, s):
    """2 NORMALD_CDF(0, 1, -|m / s|)"""
    return M.mul(D(2), M.ncdf(-abs(M.div(m, s))))


def to_mp(x):
    return mp.mpf(str(x))


def exp12(x):
    return M.exp(x)
