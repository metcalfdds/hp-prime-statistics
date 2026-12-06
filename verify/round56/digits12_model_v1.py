#!/usr/bin/env python3
"""digits12_model_v1.py -- FinanceLab beta ver01's money, worked in a model of the Prime's 12 digits.

Each step of fySolveM (PV, PMT, FV) and of fySolveN is done in Python's decimal module at 12 significant digits, rounded
half to even after every operation, with LNP1, EXPM1, EXP and LN taken as correctly rounded 12-digit functions (mpmath at 40
digits, then rounded), in the program's own order.  The text the program would write (fyMoney: 2 decimals below
10,000,000,000) is compared with the text of the exact answer (mpmath at 50 digits from the exact decimal inputs).  A text
whose exact value lies within 2 units of the 12th significant digit of a half-cent is a near tie and is counted apart
(Lessons Learned rules 57 and 62).  It prints, for each size of answer (a power of ten), how many texts differ.

A whole number or a last digit is chosen only when the value lies farther than its bound from the half-way point of
that digit (fyHalf, added after a run of this model found the whole number 93,724,829 where the exact answer's was
93,724,828: 6 Dec 2026, after the Virtual Calculator's tour).

    python3 verify/round56/digits12_model_v1.py [N]      (N random problems of each kind, 4,000 at first)
"""
import sys, random
from decimal import Decimal, getcontext, ROUND_HALF_EVEN, ROUND_HALF_UP, localcontext
import mpmath as mp
mp.mp.dps = 50
getcontext().prec = 12
getcontext().rounding = ROUND_HALF_EVEN
D = Decimal


def r12(x):
    with localcontext() as c:
        c.prec = 12
        return +D(x)


def fn12(f, x):
    return r12(mp.nstr(f(mp.mpf(str(x))), 40))


LNP1 = lambda x: fn12(mp.log1p, x)
EXPM1 = lambda x: fn12(mp.expm1, x)
EXP = lambda x: fn12(mp.exp, x)


def model_money(t, n, ipct, pv, pm, fv, beg, oc):
    """fySolveM in 12 digits: n, ipct, money as Decimals already of 12 digits"""
    N = D(int(n)); fr = n - N
    ip = r12(ipct / 100)
    g = r12(N * LNP1(ip))
    vN = EXP(-g)
    if ip == 0:
        an = N
    else:
        an = r12(-EXPM1(-N * LNP1(ip)) / ip)
    c = r12(1 + ip * beg)
    if fr == 0:
        a = D(1)
    elif oc:
        a = EXP(r12(fr * LNP1(ip)))
    else:
        a = r12(1 + ip * fr)
    if t == 3:
        t1, t2, k = r12(r12(c * pm) * an), r12(fv * vN), r12(1 / a)
    elif t == 4:
        t1, t2, k = r12(pv * a), r12(fv * vN), r12(1 / r12(c * an))
    else:
        t1, t2, k = r12(pv * a), r12(r12(c * pm) * an), EXP(g)
    x = r12(-r12(t1 + t2) * k)
    bound = D('1E-11') * (abs(g) + 10) * (abs(t1) + abs(t2)) * k
    return x, bound


def exact_money(t, n, ipct, pv, pm, fv, beg, oc):
    n, ipct, pv, pm, fv = [mp.mpf(str(v)) for v in (n, ipct, pv, pm, fv)]
    N = int(mp.floor(n)); fr = n - N
    i = ipct / 100
    a = 1 if fr == 0 else ((1 + i) ** fr if oc else 1 + i * fr)
    an = N if i == 0 else (1 - (1 + i) ** (-N)) / i
    c = 1 + i * beg
    v = (1 + i) ** (-N)
    if t == 3: return -(c * pm * an + fv * v) / a
    if t == 4: return -(pv * a + fv * v) / (c * an)
    return -(pv * a + c * pm * an) / v


def rand_problem(rng, t):
    """a random problem: n of 1 to 5,000 (a fifth with an odd first period), i from -5% to 30% a period, money of up to
    10^9 in size with cents, each register 0 one time in seven, End or Begin, simple or compound"""
    n = rng.choice([rng.randint(1, 60), rng.randint(1, 480), rng.randint(1, 5000)])
    if rng.random() < 0.2:
        n = r12(D(n) + D(rng.randint(1, 29)) / 30)
    ipct = r12(D(rng.choice([rng.uniform(0.01, 2), rng.uniform(2, 30), rng.uniform(-5, -0.01)])))
    scale = 10 ** rng.randint(0, 9)

    def money():
        return r12(D(rng.uniform(-1, 1) * scale).quantize(D('0.01'))) if rng.random() < 0.85 else D(0)
    return D(n), ipct, money(), money(), money(), rng.randint(0, 1), rng.randint(0, 1)


def pw(v):
    """the power of ten of a positive number, as fyPw finds it"""
    return D(v).adjusted()


def half(v, u):
    """fyHalf: how far v is from the nearest point half-way between two multiples of u (v and u decimals; the
    program works it in 12 digits, where |v| / u has room for its fraction whenever the digit is shown)"""
    with localcontext() as c:
        c.prec = 60
        r = abs(v) / u
        return abs(r - r.to_integral_value(rounding='ROUND_FLOOR') - D('0.5')) * u


def money_text(v, e):
    """fyMoney(v, e)'s choice, worked on exact decimals: ('2', text) for two decimals, ('0', text) for a whole number,
    ('E', mantissa, power) for a power of ten with k digits"""
    v = D(v); e = D(e)
    with localcontext() as c:
        c.prec = 60
        if e <= D('0.0003') and abs(v.quantize(D('0.01'), rounding=ROUND_HALF_UP)) < D('1E10'):
            if e == 0 or half(v, D('0.01')) > e:
                return ('2', v.quantize(D('0.01'), rounding=ROUND_HALF_UP))
        if e <= D('0.03') and abs(v.quantize(D('1'), rounding=ROUND_HALF_UP)) < D('1E12'):
            if e == 0 or half(v, D(1)) > e:
                return ('0', v.quantize(D('1'), rounding=ROUND_HALF_UP))
        if v == 0:
            return ('0', D(0))
        k = 6 if e <= 0 else max(1, min(6, pw(abs(v)) - pw(30 * e)))
        if e > 0:
            u = D(10) ** (pw(abs(v)) - k + 1)
            while k > 1 and half(v, u) <= e:
                k -= 1
                u *= 10
        ex = pw(abs(v))
        m = (v / D(10) ** ex).quantize(D(1).scaleb(-(k - 1)), rounding=ROUND_HALF_UP)
        if abs(m) >= 10:
            m = m / 10; ex += 1
        return ('E', m, ex)


def strict_tie(ex, kind):
    """the exact value lies within one unit of its 12th significant digit of a half-way point between two texts"""
    q = D(mp.nstr(ex, 45))
    with localcontext() as c:
        c.prec = 60
        if kind[0] == '2': unit = D('0.01')
        elif kind[0] == '0': unit = D(1)
        else: unit = D(10) ** (kind[2] - (len(str(abs(kind[1]))) - 2))
        r = q / unit
        f = abs(r - r.to_integral_value(rounding='ROUND_FLOOR') - D('0.5')) * unit
        return f <= abs(q) * D('1E-11')


def sweep(K, seed=50):
    """K random problems for each of PV, PMT and FV: the largest error over its bound, and the texts that differ"""
    rng = random.Random(seed)
    worst, tot, bad, ties, kinds = 0.0, 0, [], 0, {}
    for t in (3, 4, 5):
        for _ in range(K):
            n, ip, pv, pm, fv, beg, oc = rand_problem(rng, t)
            ex = exact_money(t, n, ip, pv, pm, fv, beg, oc)
            g = float(int(n)) * float(mp.log1p(mp.mpf(str(ip)) / 100))
            if g < -600 or (t == 5 and g > 600) or abs(ex) >= 1e15 or (t == 4 and int(n) < 1):
                continue
            md, bd = model_money(t, n, ip, pv, pm, fv, beg, oc)
            tot += 1
            err = abs(mp.mpf(str(md)) - ex)
            worst = max(worst, float(err / mp.mpf(str(bd))) if bd > 0 else (0.0 if err == 0 else 1e9))
            shown = money_text(md, bd)
            kinds[shown[0]] = kinds.get(shown[0], 0) + 1
            if shown[0] == 'E':
                k = len(str(abs(shown[1]))) - 1
                exs = money_text(D(mp.nstr(ex, 45)), D(0)) if False else None
                exv = D(mp.nstr(ex, 45))
                e_ = exv.adjusted()
                m_ = (exv / D(10) ** e_).quantize(D(1).scaleb(-(k - 1)), rounding=ROUND_HALF_UP)
                if abs(m_) >= 10: m_ = m_ / 10; e_ += 1
                exact_text = ('E', m_, e_)
            else:
                q = D(mp.nstr(ex, 45))
                with localcontext() as c:
                    c.prec = 60
                    exact_text = (shown[0], q.quantize(D('0.01') if shown[0] == '2' else D('1'), rounding=ROUND_HALF_UP))
            if exact_text != shown:
                if strict_tie(ex, shown): ties += 1
                else: bad.append((shown, exact_text, t, str(n), str(ip), str(pv), str(pm), str(fv), beg, oc))
    return tot, worst, bad, ties, kinds


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    tot, worst, bad, ties, kinds = sweep(K)
    print('%d problems: the largest error is %.3f of the bound that fySolveM works out; texts by kind %s; %d texts differ from the '
          'exact text, and %d near ties were set apart' % (tot, worst, kinds, len(bad), ties))
    for b in bad[:5]:
        print('   ', b)


if __name__ == '__main__':
    main()
