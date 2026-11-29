# -*- coding: utf-8 -*-
"""decimal12_model.py -- round 26 (29 Nov 2026): RegressLab's arithmetic (rgFit, rgRow, rgAtRow, rgMSd), written again
in Python step for step, so that it can be run in 12 significant digits (Python's decimal module), as a model of what
the calculator's 12 digits do to it.  The PC harness counts in 16 digits and cannot show that; the Virtual Calculator
shows only the digits on its screens.  The verify script (check A9) runs this model in double precision and finds the
harness's own numbers (so the model is the program's arithmetic), then in 12 digits against the exact answer.

    fit(y, cols, deg=None, prec=None)   prec None: double precision; 12: twelve significant digits
"""
import decimal, math

D = decimal.Decimal


def _num(prec):
    if prec is None:
        return float, math.sqrt, float
    decimal.setcontext(decimal.Context(prec=prec))
    return (lambda v: v if isinstance(v, D) else +D(repr(float(v)))), (lambda v: v.sqrt()), float


def _pw(v, e, one):
    """v to a whole power e of 0 or more, by repeated products, v^0 = 1 (rgPw)"""
    r = one
    for _ in range(e): r = r * v
    return r


def fit(y, cols, deg=None, prec=None):
    """y: a list; cols: the predictors' columns (several), or [x] with deg = d (a curve).  Returns None when the program
    would refuse the fit, otherwise its numbers as floats."""
    N, sq, fl = _num(prec)
    zero, one = N(0), N(1)
    n = len(y)
    Y = [N(v) for v in y]
    raw = [[N(v) for v in c] for c in cols]

    def msd(L):                       # rgMSd: the mean, then the SD from the deviations in a second pass
        m = sum(L, zero) / N(n)
        q = sum(((v - m) ** 2 for v in L), zero)
        return m, sq(q / N(n - 1))
    ym, ysd = msd(Y)
    SST = ysd ** 2 * N(n - 1)
    p = (deg + 1) if deg is not None else len(cols) + 1
    if n - p < 1: return None
    ms, sds = [], []
    for c in (raw[:1] if deg is not None else raw):
        m, s = msd(c)
        if s <= abs(m) * N('0.000000001'): return None
        ms.append(m); sds.append(s)
    A = [[one] * n] + [[zero] * n for _ in range(p - 1)]          # column by column
    if deg is not None:
        for i in range(n):
            z = (raw[0][i] - ms[0]) / sds[0]
            for j in range(1, p): A[j][i] = A[j - 1][i] * z
    else:
        for j in range(1, p):
            for i in range(n): A[j][i] = (raw[j - 1][i] - ms[j - 1]) / sds[j - 1]
    cn = [sq(sum((A[j][i] ** 2 for i in range(n)), zero)) for j in range(p)]
    Q = list(Y)
    for k in range(p):                # the Householder reflections
        al = sq(sum((A[k][i] ** 2 for i in range(k, n)), zero))
        if al <= cn[k] * N('0.000001'): return None
        if A[k][k] > 0: al = -al
        v = [A[k][i] for i in range(k, n)]
        v[0] = v[0] - al
        vv = sum((t ** 2 for t in v), zero)
        for j in range(k + 1, p):
            f = sum((v[i - k] * A[j][i] for i in range(k, n)), zero)
            f = N(2) * f / vv
            for i in range(k, n): A[j][i] = A[j][i] - f * v[i - k]
        f = sum((v[i - k] * Q[i] for i in range(k, n)), zero)
        f = N(2) * f / vv
        for i in range(k, n): Q[i] = Q[i] - f * v[i - k]
        A[k][k] = al
    R = lambda i, j: A[j][i]          # R(i, j) for i <= j
    c = [zero] * p
    for i in range(p - 1, -1, -1):
        s = Q[i]
        for j in range(i + 1, p): s = s - R(i, j) * c[j]
        c[i] = s / R(i, i)
    Ri = [[zero] * p for _ in range(p)]
    for j in range(p):
        Ri[j][j] = one / R(j, j)
        for i in range(j - 1, -1, -1):
            s = zero
            for k in range(i + 1, j + 1): s = s + R(i, k) * Ri[k][j]
            Ri[i][j] = -s / R(i, i)
    SSE = sum((Q[i] ** 2 for i in range(p, n)), zero)
    SSR = sum((Q[i] ** 2 for i in range(1, p)), zero)
    df = n - p
    s = sq(SSE / N(df))
    T = [[zero] * p for _ in range(p)]
    if deg is not None:
        for j in range(p):
            for k in range(j, p):
                T[j][k] = N(math.comb(k, j)) * _pw(-ms[0], k - j, one) / _pw(sds[0], k, one)
    else:
        T[0][0] = one
        for j in range(1, p):
            T[j][j] = one / sds[j - 1]; T[0][j] = -ms[j - 1] / sds[j - 1]
    b, se = [], []
    for j in range(p):
        b.append(sum((T[j][k] * c[k] for k in range(j, p)), zero))
        g = zero
        for k in range(j, p):
            r = sum((T[j][m] * Ri[m][k] for m in range(j, k + 1)), zero)
            g = g + r ** 2
        se.append(s * sq(g))
    lev, res = [], []
    for i in range(n):
        a = [one] + [A0 for A0 in (_row(raw, ms, sds, i, deg, p, N, one))]
        f = sum((a[j] * c[j] for j in range(p)), zero)
        hh = zero
        for k in range(p):
            w = sum((Ri[j][k] * a[j] for j in range(k + 1)), zero)
            hh = hh + w ** 2
        lev.append(fl(hh)); res.append(fl(Y[i] - f))
    r2 = min(1.0, fl(SSR / SST))
    return dict(b=[fl(v) for v in b], se=[fl(v) for v in se], SSE=fl(SSE), SSR=fl(SSR), SST=fl(SST), s=fl(s), R2=r2, lev=lev, res=res)


def _row(raw, ms, sds, i, deg, p, N, one):
    """the scaled row of point i without its constant (rgRow)"""
    if deg is not None:
        z = (raw[0][i] - ms[0]) / sds[0]
        out, v = [], one
        for _ in range(1, p): v = v * z; out.append(v)
        return out
    return [(raw[j][i] - ms[j]) / sds[j] for j in range(p - 1)]
