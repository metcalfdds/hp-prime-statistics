#!/usr/bin/env python3
"""fcst12_model_v2.py -- FinanceLab beta ver07's forecasting, order-size and break-even pages, worked in a model of the Prime's
12 digits.  Version 2 (round 65) is round 64's fcst12_model_v1.py with go12 as beta ver07 has fyFcGo: a forecast e^w with w
below -1,100 is refused (None), where v1, like beta ver06, gave 0 (Codex's review of pull request #87), and with edges(), which
tries forecasts on both sides of w = -1,100 and w = 1,100.

Each step of fyFcFit, fyFcGo, fyEqCalc, fyEqCost and fyBeCalc is done in Python's decimal module at 12 significant digits,
rounded half to even after every operation, with LN, EXP and the power 0.5 taken as correctly rounded 12-digit functions (mpmath
at 40 digits, then rounded), in the program's own order (../round61/bond12_model_v1.py has the operations).  The exact answers
are worked out by mpmath at 50 digits from the same typed values.  The text that the program shows is chosen as fyV4 and fyDecE
choose it, from the 12-digit value and its bound; it is right when the exact value, rounded to the same decimals (or the same
significant digits), gives the same digits.

    import fcst12_model_v2 as F12
    F12.fit12(xs, ys, model), F12.go12(model, fit, way, value)      the forecasting page's arithmetic
    F12.fit_exact(xs, ys, model), F12.go_exact(model, fit, way, value)
    F12.eoq12(vals, lit), F12.be12(vals, lit)                     the order-size and break-even pages' arithmetic
    F12.v4(value, bound) -> (kind, places)                         how fyV4 shows a value: ('d', decimals) or ('s', digits)
    F12.same_text(model_value, bound, exact_value)                 True when the shown digits are the exact value's

    F12.edges() -> dict                                           forecasts near the ends of e^w, from -1,100 to 1,100
    python3 verify/round65/fcst12_model_v2.py                       (a sweep; prints a summary)
"""
import os, sys, random
from decimal import Decimal, localcontext, ROUND_HALF_UP, ROUND_DOWN
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round61'))
import bond12_model_v1 as B12  # noqa: E402
D = Decimal
r12, op = B12.r12, B12.op
mp.mp.dps = 50
TEN10 = D('0.0000000001')


def add(a, b): return op(a, b, '+')
def sub(a, b): return op(a, b, '-')
def mul(a, b): return op(a, b, '*')
def div(a, b): return op(a, b, '/')
def LN(x): return B12.fn12(mp.log, x)
def EXP(x): return B12.fn12(mp.exp, x)
def SQRT(x): return B12.fn12(mp.sqrt, x)


# ---------------------------------------------------------------- forecasting

def fit12(xs, ys, m):
    """fyFcFit in 12 digits: the list it returns (indexes 0 to 20)"""
    n = len(xs)
    u = [r12(x) for x in xs]; w = [r12(y) for y in ys]
    tu = 1 if m in (2, 4) else 0; tw = 1 if m >= 3 else 0
    if tu: u = [LN(x) for x in u]
    if tw: w = [LN(y) for y in w]
    u1, w1 = u[0], w[0]
    ub = wb = ua = wa = us = ws = D(0)
    for j in range(n):
        du = sub(u[j], u1); dw = sub(w[j], w1)
        ub = add(ub, du); wb = add(wb, dw)
        ua = max(ua, abs(u[j])); wa = max(wa, abs(w[j])); us = max(us, abs(du)); ws = max(ws, abs(dw))
    ub = div(ub, n); wb = div(wb, n)
    su = sw = suw = D(0)
    for j in range(n):
        du = sub(sub(u[j], u1), ub); dw = sub(sub(w[j], w1), wb)
        su = add(su, mul(du, du)); sw = add(sw, mul(dw, dw)); suw = add(suw, mul(du, dw))
    M = div(suw, su)
    b0 = sub(add(w1, wb), mul(M, add(u1, ub)))
    s = SQRT(div(sw, su))
    Ds = SQRT(su); rn = SQRT(D(n))
    r = D(2)
    if sw > 0: r = max(D(-1), min(D(1), div(suw, SQRT(mul(su, sw)))))
    inner = add(add(abs(M), s), div(add(mul(tu, mul(ua, add(s, mul(2, abs(M))))), mul(tw, wa)), Ds))
    eM = mul(mul(TEN10, rn), inner)
    eb = add(mul(mul(TEN10, rn), add(wa, mul(abs(M), ua))), mul(eM, ua))
    er = D(2)
    if sw > 0:
        er = mul(mul(TEN10, rn), add(add(1, mul(tu, div(ua, Ds))), mul(tw, div(wa, SQRT(sw)))))
        if tw == 1 and wa > mul(1000000, SQRT(sw)): er = D(2)
    cl = 1 if tu == 1 and ua > mul(1000000, Ds) else 0
    BB, eB, ov = b0, eb, 0
    if m >= 3:
        if abs(b0) > 1100: BB, ov = D(0), 1
        else:
            BB = EXP(b0)
            eB = mul(BB, add(mul(D('1.1'), eb), TEN10))
    return [M, b0, BB, r, eM, u1, w1, ub, wb, ua, wa, us, ws, eb, eB, ov, er, cl, tu, tw, n]


def go12(m, F, way, v):
    """fyFcGo in 12 digits: (value, bound), or None where the program gives a reason instead"""
    M = F[0]; v = r12(v); rn = SQRT(D(F[20]))
    if way == 1:
        if m in (2, 4) and v <= 0: return None
        uu = LN(v) if m in (2, 4) else v
        d1 = sub(sub(uu, F[5]), F[7])
        ww = add(F[6], add(F[8], mul(M, d1)))
        inner = add(add(sub(uu, F[5]).copy_abs(), mul(rn, F[11])), mul(F[18], add(abs(uu), F[9])))
        e = add(mul(TEN10, add(add(mul(rn, F[12]), abs(ww)), mul(abs(M), inner))), mul(F[4], abs(d1)))
        if m <= 2: return ww, e
        if ww > 1100: return None
        if ww < -1100: return None    # refused in a sentence by beta ver07 (beta ver06 gave 0)
        R = EXP(ww)
        return R, mul(R, add(mul(D('1.1'), e), TEN10))
    if M == 0: return None
    if m >= 3 and v <= 0: return None
    ww = LN(v) if m >= 3 else v
    d1 = sub(sub(ww, F[6]), F[8])
    uu = add(F[5], add(F[7], div(d1, M)))
    inner = add(add(sub(ww, F[6]).copy_abs(), mul(rn, F[12])), mul(F[19], add(abs(ww), F[10])))
    e = add(mul(TEN10, add(add(abs(uu), mul(rn, F[11])), div(inner, abs(M)))), div(mul(abs(d1), F[4]), mul(M, M)))
    if m in (1, 3): return uu, e
    if uu > 1100: return None
    if uu < -1100: return None    # refused in a sentence by beta ver07 (beta ver06 gave 0)
    R = EXP(uu)
    return R, mul(R, add(mul(D('1.1'), e), TEN10))


def fit_exact(xs, ys, m):
    u = [mp.mpf(str(x)) for x in xs]; w = [mp.mpf(str(y)) for y in ys]
    if m in (2, 4): u = [mp.log(x) for x in u]
    if m >= 3: w = [mp.log(y) for y in w]
    n = len(u); ub = sum(u) / n; wb = sum(w) / n
    su = sum((a - ub) ** 2 for a in u); sw = sum((c - wb) ** 2 for c in w); suw = sum((a - ub) * (c - wb) for a, c in zip(u, w))
    M = suw / su; b = wb - M * ub
    r = suw / mp.sqrt(su * sw) if sw > 0 else mp.mpf(2)
    B = mp.exp(b) if m >= 3 else b
    return dict(M=M, b=b, B=B, r=r, ub=ub, wb=wb)


def go_exact(m, F, way, v):
    v = mp.mpf(str(v))
    if way == 1:
        uu = mp.log(v) if m in (2, 4) else v
        ww = F['wb'] + F['M'] * (uu - F['ub'])
        return mp.exp(ww) if m >= 3 else ww
    ww = mp.log(v) if m >= 3 else v
    uu = F['ub'] + (ww - F['wb']) / F['M']
    return mp.exp(uu) if m in (2, 4) else uu


# ---------------------------------------------------------------- order size and break-even

def eoq12(V, lit):
    """fyEqCalc in 12 digits: (value, bound)"""
    F, S, C, P, Q = [r12(v) for v in V]
    c = div(C, 100)
    if lit == 1: v = div(mul(mul(mul(Q, Q), c), P), mul(2, S))
    if lit == 2: v = div(mul(mul(mul(Q, Q), c), P), mul(2, F))
    if lit == 3: v = div(mul(mul(200, F), S), mul(mul(Q, Q), P))
    if lit == 4: v = div(mul(mul(2, F), S), mul(mul(Q, Q), c))
    if lit == 5: v = SQRT(div(mul(mul(2, F), S), mul(c, P)))
    return v, mul(TEN10, v)


def eoq_exact(V, lit):
    F, S, C, P, Q = [mp.mpf(str(v)) for v in V]
    c = C / 100
    return {1: Q * Q * c * P / (2 * S), 2: Q * Q * c * P / (2 * F), 3: 200 * F * S / (Q * Q * P), 4: 2 * F * S / (Q * Q * c),
            5: mp.sqrt(2 * F * S / (c * P))}[lit]


def cost12(V, q):
    """fyEqCost in 12 digits: ordering, carrying, both"""
    F, S, C, P = [r12(v) for v in V[:4]]
    a = mul(div(S, q), F)
    b = mul(div(mul(div(q, 2), C), 100), P)
    return a, b, add(a, b)


def be12(V, lit):
    """fyBeCalc in 12 digits: (value, bound), or None where nothing can be worked out"""
    U, P, C, F, R = [r12(v) for v in V]
    d = sub(P, C)
    if lit == 1:
        if d == 0: return None
        v = div(add(R, F), d); return v, mul(TEN10, abs(v))
    if lit in (2, 3):
        if U == 0: return None
        v = div(add(R, F), U)
        e = mul(TEN10, add(add(abs(v), abs(C)), abs(P)))
        return (add(C, v) if lit == 2 else sub(P, v)), e
    t = mul(U, d)
    if lit == 4: return sub(t, R), mul(TEN10, add(abs(t), abs(R)))
    return sub(t, F), mul(TEN10, add(abs(t), abs(F)))


def be_exact(V, lit):
    U, P, C, F, R = [mp.mpf(str(v)) for v in V]
    return {1: lambda: (R + F) / (P - C), 2: lambda: C + (R + F) / U, 3: lambda: P - (R + F) / U, 4: lambda: U * (P - C) - R,
            5: lambda: U * (P - C) - F}[lit]()


# ---------------------------------------------------------------- the text the program chooses

def pw(x): return D(x).adjusted()


def half(v, u):
    """fyHalf: exact in decimal (u is a power of ten)"""
    with localcontext() as c:
        c.prec = 60
        q = abs(D(v)) / D(u)
        f = q - q.to_integral_value(rounding=ROUND_DOWN)
        return abs(f - D('0.5')) * D(u)


def dece(v, e, d):
    """fyDecE's choice: ('d', decimals) or ('s', significant digits)"""
    v, e = D(v), D(e)
    if v == 0: return ('d', 2)
    for k in range(int(d), -1, -1):
        u = D(10) ** (-k)
        if e == 0 or (e <= r12(u / 30) and half(v, u) > e): return ('d', k)
    return ('s', max(1, min(6, pw(abs(v)) - pw(30 * e))))


def v4(v, e):
    """fyV4's choice: ('d', decimals), ('s', significant digits) or ('?', 0)"""
    v, e = D(v), D(e)
    if v == 0: return ('d', 2)
    a = abs(v)
    d, lo = 4, 0
    if a < 1: d, lo = 3 - pw(a), -pw(a)
    if a >= D('0.00001'):
        for k in range(int(d), int(lo) - 1, -1):
            u = D('1E%d' % (-k))
            if e == 0 or (e <= r12(u / 30) and half(v, u) > e): return ('d', k)
    k = 4
    if e > 0:
        k = min(6, pw(a) - pw(30 * e))
        u = D('1E%d' % (pw(a) - k + 1))
        while k >= 1 and half(v, u) <= e:
            k -= 1; u = u * 10
    if k < 1: return ('?', 0)
    return ('s', k)


def shown(x, how):
    """the digits shown: x rounded, a half away from zero (the Prime's ROUND), to the decimals or significant digits"""
    with localcontext() as c:
        c.prec = 80
        x = D(mp.nstr(x, 60)) if not isinstance(x, D) else x
        kind, k = how
        if kind == '?': return '?'
        if kind == 'd':
            q = D('1E%d' % (-k))
            return abs(x).quantize(q, rounding=ROUND_HALF_UP).copy_sign(x) if x != 0 else D(0)
        if x == 0: return D(0)
        q = D('1E%d' % (pw(abs(x)) - k + 1))
        return abs(x).quantize(q, rounding=ROUND_HALF_UP).copy_sign(x)


NQ = 0
NCL = [0]


def same_text(vm, e, vx):
    global NQ
    how = v4(vm, e)
    if how[0] == '?': NQ += 1
    return shown(D(vm), how) == shown(vx, how), how


def corr_same(rm, er, rx):
    """fyFcRs: CORR with the digits its bound decides"""
    how = v4(rm, er)
    return shown(D(rm), how) == shown(rx, how), how


# ---------------------------------------------------------------- a sweep

def rand4(rng, lo, hi):
    return r12(D(repr(round(rng.uniform(lo, hi), 4))))


def rand_data(rng):
    """pairs of every kind: small and large, far from 0 with a small spread, positive for the models that need it"""
    n = rng.randint(2, 50)
    kind = rng.random()
    pos = rng.random() < 0.7
    sx = 10 ** rng.uniform(-3, 8.5); cx = 0 if rng.random() < 0.5 else rng.uniform(-1, 1) * 10 ** rng.uniform(0, 8.9)
    if pos: cx = abs(cx) + sx * 1.05
    xs = []
    for _ in range(n):
        x = cx + rng.uniform(-sx, sx)
        x = max(-999999999, min(999999999, x))
        if pos: x = max(0.0001, x)
        xs.append(r12(D(repr(round(x, 4)))))
    if len(set(xs)) == 1: xs[-1] = r12(xs[-1] * D('1.001') + D('0.001'))
    sy = 10 ** rng.uniform(-3, 8.5); a = rng.uniform(-1, 1) * 10 ** rng.uniform(0, 8)
    ys = []
    for x in xs:
        t = (float(x) - cx) / (sx or 1)
        if kind < 0.5: y = a + sy * (t + rng.gauss(0, 0.3))
        else: y = (abs(a) + sy) * (1.5 ** t) * (1 + rng.gauss(0, 0.05))
        if pos: y = abs(y) + 0.0001
        y = max(-999999999, min(999999999, y))
        ys.append(r12(D(repr(round(y, 4)))))
    if pos:
        ys = [max(D('0.0001'), y) for y in ys]
    return xs, ys


def ok_model(xs, ys, m):
    if len(set(xs)) < 2: return False
    if m in (2, 4) and min(xs) <= 0: return False
    if m >= 3 and min(ys) <= 0: return False
    if m in (2, 4) and len(set(LN(x) for x in xs)) < 2: return False
    return True


def sweep(K=4000, seed=64):
    rng = random.Random(seed)
    worst, bad, nval, ncorr, badc = D(0), [], 0, 0, []
    global NQ
    NQ = 0
    for _ in range(K):
        xs, ys = rand_data(rng)
        for m in (1, 2, 3, 4):
            if not ok_model(xs, ys, m): continue
            F = fit12(xs, ys, m)
            if F[17] == 1:
                NCL[0] += 1; continue
            X = fit_exact(xs, ys, m)
            if X['r'] <= 1 and F[3] <= 1 and F[16] < 2:       # CORR shown "none" or "?" claims no digit
                ncorr += 1
                ok, _ = corr_same(F[3], F[16], X['r'])
                worst = max(worst, abs(D(mp.nstr(X['r'] - mp.mpf(str(F[3])), 30))) / F[16])
                if not ok: badc.append((m, F[3], X['r']))
            for nm, vm, e, vx in (('M', F[0], F[4], X['M']), ('B', F[2], F[14], X['B'])):
                if m >= 3 and nm == 'B' and F[15] == 1: continue
                ratio = abs(D(mp.nstr(vx - mp.mpf(str(vm)), 30))) / e if e > 0 else D(0)
                worst = max(worst, ratio); nval += 1
                ok, how = same_text(vm, e, vx)
                if not ok or ratio > 1: bad.append((nm, m, str(vm), mp.nstr(vx, 20), str(e), how))
            for way in (1, 2):
                v = rand4(rng, float(min(xs)) - 0.5 * float(max(xs) - min(xs)), float(max(xs)) + 0.5 * float(max(xs) - min(xs))) \
                    if way == 1 else rand4(rng, float(min(ys)), float(max(ys)))
                if abs(v) >= 999999999: continue
                g = go12(m, F, way, v)
                if g is None: continue
                if X['M'] == 0: continue
                vx = go_exact(m, X, way, v)
                vm, e = g
                if e == 0: continue
                ratio = abs(D(mp.nstr(vx - mp.mpf(str(vm)), 30))) / e
                worst = max(worst, ratio); nval += 1
                ok, how = same_text(vm, e, vx)
                if not ok or ratio > 1: bad.append(('go%d' % way, m, str(vm), mp.nstr(vx, 20), str(e), how))
    return dict(values=nval, worst=worst, bad=bad, corr=ncorr, badcorr=badc)


def sweep_eoq_be(K=3000, seed=65):
    rng = random.Random(seed)
    worst, bad, n = D(0), [], 0
    for _ in range(K):
        V = [rand4(rng, 0.01, 10 ** rng.uniform(-1, 8.99)) for _ in range(5)]
        V[2] = rand4(rng, 0.01, 1000)
        V = [max(D('0.01'), v) for v in V]
        for lit in range(1, 6):
            vm, e = eoq12(V, lit); vx = eoq_exact(V, lit)
            ratio = abs(D(mp.nstr(vx - mp.mpf(str(vm)), 30))) / e
            worst = max(worst, ratio); n += 1
            if lit == 3:
                ok = True        # CARY% is shown by fyRateE, checked in the verify script
            else:
                ok, how = same_text(vm, e, vx)
            if not ok or ratio > 1: bad.append(('eoq', lit, str(vm), mp.nstr(vx, 20)))
        W = [rand4(rng, 0, 10 ** rng.uniform(0, 8.99)) for _ in range(5)]
        W[4] = rand4(rng, -999999999, 999999999) if rng.random() < 0.5 else rand4(rng, -10 ** rng.uniform(0, 8.9), 10 ** rng.uniform(0, 8.9))
        if rng.random() < 0.3: W = [D(int(w)) for w in W]
        for lit in range(1, 6):
            g = be12(W, lit)
            if g is None: continue
            vm, e = g; vx = be_exact(W, lit)
            if e == 0: continue
            ratio = abs(D(mp.nstr(vx - mp.mpf(str(vm)), 30))) / e
            worst = max(worst, ratio); n += 1
            ok, how = same_text(vm, e, vx)
            if not ok or ratio > 1: bad.append(('be', lit, [str(w) for w in W], str(vm), mp.nstr(vx, 20), how))
    return dict(values=n, worst=worst, bad=bad)



def edges():
    """Forecasts on both sides of the ends of e^w.  EXP through (0, 1) and (1, 0.5), y from x: w = -x ln 2 passes -1,100 at
    x = 1,586.98 (Codex's example is x = 1,600, where y is 2.24909E-482).  EXP through (0, 1) and (1, 2), y from x: w passes
    1,100 at x = 1,586.98.  LOG through (1, 0) and (10, 1), x from y: ln x = y ln 10 passes -1,100 at y = -477.72 and 1,100 at
    y = 477.72.  PWR through (1, 1) and (2, 0.5), x from y: ln x = -ln y / ln 2, which passes 1,100 at y = 4.5E-332, so the
    other end is tried by y from x.  Each value within the range must be shown with the exact value's digits, and its bound,
    the value times at least 1E-10, must be 1E-499 or more, the least the Prime holds (it is at least 1.9E-488); each value
    beyond it must be refused (None)."""
    out = {'shown': 0, 'refused': 0, 'bad': [], 'least_bound': None}
    cases = [(3, [0, 1], [1, '0.5'], 1, ['1500', '1586', '1586.9', '1587', '1600', '2000']),
             (3, [0, 1], [1, 2], 1, ['1500', '1586', '1586.9', '1587', '1600']),
             (2, [1, 10], [0, 1], 2, ['-400', '-477.7', '-477.8', '-500', '400', '477.7', '477.8']),
             (4, [1, 2], [1, '0.5'], 1, ['1E300', '9.99E476', '1E478', '1E-300'])]
    for m, xs, ys, way, vals in cases:
        xs = [D(str(x)) for x in xs]; ys = [D(str(y)) for y in ys]
        F = fit12(xs, ys, m)
        X = fit_exact([mp.mpf(str(x)) for x in xs], [mp.mpf(str(y)) for y in ys], m)
        for v in vals:
            g = go12(m, F, way, D(v))
            ex = go_exact(m, X, way, mp.mpf(v))
            lw = mp.log(abs(ex)) if ex != 0 else mp.mpf(-10 ** 6)
            inside = -1100 + 1e-6 < lw < 1100 - 1e-6
            if g is None:
                out['refused'] += 1
                if inside: out['bad'].append(('refused inside', m, v, mp.nstr(ex, 8)))
                continue
            out['shown'] += 1
            if not inside: out['bad'].append(('shown outside', m, v, str(g[0])))
            if not same_text(g[0], g[1], ex)[0]: out['bad'].append(('other digits', m, v, str(g[0]), mp.nstr(ex, 12)))
            if g[1] <= 0 or g[1] < D('1E-499'): out['bad'].append(('bound below 1E-499', m, v, str(g[1])))
            out['least_bound'] = g[1] if out['least_bound'] is None else min(out['least_bound'], g[1])
    return out

if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    r = sweep(K)
    print('forecasting: %d values (M, B and forecasts) of %d random sets of pairs; the largest error is %s of its bound; %d '
          'texts not the exact digits or errors above the bound; %d CORRs, %d with other digits'
          % (r['values'], K, mp.nstr(mp.mpf(str(r['worst'])), 3), len(r['bad']), r['corr'], len(r['badcorr'])))
    for b in r['bad'][:8]: print('  ', b)
    for b in r['badcorr'][:5]: print('  CORR', b)
    q = sweep_eoq_be(3000)
    print('order size and break-even: %d values; the largest error is %s of its bound; %d texts not the exact digits'
          % (q['values'], mp.nstr(mp.mpf(str(q['worst'])), 3), len(q['bad'])))
    for b in q['bad'][:8]: print('  ', b)
    print('texts shown as "?" (no digit known):', NQ, '; fits refused because the u are too close together:', NCL[0])
    e = edges()
    print('the ends of e^w: %d forecasts shown, each with the exact digits and a bound of %s or more; %d refused beyond the ends; '
          '%d faults' % (e['shown'], e['least_bound'], e['refused'], len(e['bad'])))
    for b in e['bad']: print('  ', b)
