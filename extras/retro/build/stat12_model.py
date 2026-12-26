"""stat12_model.py: RetroRPN's statistics in a model of the Prime's numbers: 12 digits, nothing under 1E-499 (it is 0), nothing over 9.99999999999E499 (it stops there).
Random data with magnitudes over the whole range go to beta ver01's arithmetic, beta ver02's and beta ver03's, and to exact fractions.
    python3 stat12_model.py [SETS]"""
import random, sys
from decimal import Decimal as D, Context, ROUND_HALF_UP
from fractions import Fraction as F
CT = Context(prec=12, Emax=10**6, Emin=-10**6, rounding=ROUND_HALF_UP); TOP = D('9.99999999999E499'); LOW = D('1E-499')
def n(x): x = CT.plus(x); return D(0) if abs(x) < LOW else x if abs(x) <= TOP else TOP.copy_sign(x)
add = lambda a, b: n(CT.add(a, b)); sub = lambda a, b: n(CT.subtract(a, b)); mul = lambda a, b: n(CT.multiply(a, b)); div = lambda a, b: n(CT.divide(a, b)); root = lambda a: n(CT.sqrt(a))
def out(x): return None if abs(x) >= TOP else x                 # rtOut: "too big"
p10 = lambda x: n(D(10) ** x.adjusted())
def total(X, k=D(1)):
    s = m = D(0)
    for x in X: s = add(s, div(x, k)); m = max(m, abs(s))
    return s, m
def v1(op, X):
    c = D(len(X)); s = total(X)[0]
    if op == 'total': return out(s)
    m = div(s, c)
    if op == 'mean': return out(m)
    if op == 'sd':
        q = D(0)
        for x in X: d = sub(x, m); q = add(q, mul(d, d))
        return out(root(div(q, c - 1)))
    L = sorted(X); h = len(X) // 2; return out(L[h]) if len(X) % 2 else out(div(add(L[h - 1], L[h]), D(2)))
def unit(X): t = max(map(abs, X)); return D(100000) if t > D('1E400') else D('1E-100') if 0 < t < D('1E-400') else D(1)
def sd(X, k):
    c = D(len(X)); m = div(total(X, k)[0], c); d = [sub(div(x, k), m) for x in X]; t = max(map(abs, d)); w = p10(t) if t > D('1E150') or 0 < t < D('1E-150') else D(1); q = D(0)
    for z in d: z = div(z, w); q = add(q, mul(z, z))
    return out(mul(mul(root(div(q, c - 1)), w), k))
def v2(op, X):
    k = unit(X); c = D(len(X)); s = total(X, k)[0]
    if op == 'total': return out(mul(s, k))
    if op == 'mean': return out(mul(div(s, c), k))
    if op == 'sd': return sd(X, k)
    L = sorted(X); h = len(X) // 2; return out(L[h]) if len(X) % 2 else out(mul(div(add(div(L[h - 1], k), div(L[h], k)), D(2)), k))
def v3(op, X):
    c = D(len(X))
    if op in ('total', 'mean'):
        t = max(map(abs, X)); k = D('1E-100') if 0 < t < D('1E-400') else D(1); s, m = total(X, k)
        if m >= D('9.99E499'): k = D(100000); s = total(X, k)[0]
        return out(mul(s if op == 'total' else div(s, c), k))
    if op == 'sd': return sd(X, unit(X))
    L = sorted(X); h = len(X) // 2
    if len(X) % 2: return out(L[h])
    a, b = L[h - 1], L[h]; k = D(100000) if max(abs(a), abs(b)) > D('1E400') else D(1)
    return out(mul(div(add(div(a, k), div(b, k)), D(2)), k))
def exact(op, X):       # the true answer as a decimal of 40 digits, or None when it is too big
    H = Context(prec=60, Emax=10**6, Emin=-10**6); f = [F(x) for x in X]; s = sum(f); dv = lambda q: H.divide(D(q.numerator), D(q.denominator))
    if op == 'total': r = dv(s)
    elif op == 'mean': r = dv(s / len(f))
    elif op == 'sd': m = s / len(f); r = H.sqrt(dv(sum((z - m) ** 2 for z in f) / (len(f) - 1)))
    else: L = sorted(f); h = len(f) // 2; r = dv(L[h] if len(f) % 2 else (L[h - 1] + L[h]) / 2)
    return None if abs(r) >= TOP else r
def bad(op, got, X):
    t = exact(op, X)
    if t is None or got is None: return not (t is None and got is None) and not (t is not None and abs(t) > D('9.9999E499')) and not (got is not None and abs(got) > D('9.9999E499'))
    if op in ('total', 'mean', 'sd'):       # what 12 digits lose when large numbers cancel is not a fault of the method
        slack = max(max(map(abs, X)) * D('1E-10'), LOW)          # an answer under 1E-499 can only be 0
        if op == 'sd' and t and t < max(map(abs, X)) * D('1E-6'): return False
        if op != 'sd' and abs(t) < max(map(abs, X)) * D('1E-6') : return abs(got - t) > slack
        if op != 'sd': return abs(got - t) > slack
    return abs(got - t) > max(abs(t) * D('1E-9'), D('1.01E-499'))
def number(q, kind):
    if kind == 'low': e = q.randint(-499, -492)
    elif kind == 'high': e = q.randint(492, 499)
    elif kind == 'ends': e = q.choice((q.randint(-499, -490), q.randint(490, 499), q.randint(-3, 3)))
    elif kind == 'any': e = q.randint(-499, 499)
    else: e = q.randint(-3, 5)
    return D(q.choice((1, 1, -1))) * D(q.randint(1, 999)).scaleb(-2).scaleb(e) if q.random() > .03 else D(0)
def compare(sets, seed):
    "what beta ver03 gets wrong, and where it is farther from the truth than beta ver01"
    q = random.Random(seed); wrong = []; back = []
    for i in range(sets):
        X = [n(number(q, q0)) for q0 in [q.choice(('low', 'high', 'ends', 'any', 'plain'))] for _ in range(q.randint(2, 9))]
        for op in ('total', 'mean', 'sd', 'median'):
            a, c, t = v1(op, X), v3(op, X), exact(op, X)
            if bad(op, c, X): wrong.append((op, [str(x) for x in X], str(c), str(t)[:16]))
            if None not in (a, c, t) and abs(c - t) > abs(a - t) + abs(t) * D('1E-11') + LOW: back.append((op, [str(x) for x in X], str(a), str(c), str(t)[:14]))
    return wrong, back
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000; q = random.Random(26); T = {}; back = []; plain = 0; first = {}
    for i in range(N):
        kind = q.choice(('low', 'high', 'ends', 'any', 'plain')); X = [n(number(q, kind)) for _ in range(q.randint(2, 9))]
        for op in ('total', 'mean', 'sd', 'median'):
            g = [f(op, X) for f in (v1, v2, v3)]; w = [bad(op, z, X) for z in g]
            for k in range(3): T[op, k] = T.get((op, k), 0) + w[k]
            if w[2]: first.setdefault(op, (kind, [str(x) for x in X], str(g[2]), str(exact(op, X))[:16]))
            t = exact(op, X)            # a step backward: beta ver03 is farther from the truth than beta ver01 was
            if None not in (g[0], g[2], t) and abs(g[2] - t) > abs(g[0] - t) + abs(t) * D('1E-11') + LOW: back.append((op, [str(x) for x in X], str(g[0]), str(g[2]), str(t)[:14]))
            if kind == 'plain': plain += g[0] != g[2]
    for op in ('total', 'mean', 'sd', 'median'): print('%-7s wrong in %d sets: beta ver01 %5d, ver02 %5d, ver03 %5d' % (op, N, T[op, 0], T[op, 1], T[op, 2]))
    print('ordinary data where ver03 differs from ver01:', plain); print('steps backward from ver01 to ver03:', len(back), back[:4]); print('ver03, the first wrong ones:', first)
