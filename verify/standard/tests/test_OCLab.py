"""test_OCLab.py -- the four-point standard (verify/standard/README.md) for OCLab. Reference: normal tails from erfc, the noncentral t by a fine sum over its s, and the binomial and hypergeometric in whole numbers or logarithms, written here apart from the program (compared with R in verify/round115/check.R)."""
from kit_number import *
from kit_dist import *
import functools, os
P = lambda n: ('pick', n); L = Lab('programs/OCLab_beta_ver06.txt', 'OCLAB'); D = S; DR = {}; RT = K(8)
for k in ('ocDraw', 'ocHlpPg', 'ocEval', 'ocBusy'): L.wrap(k, (lambda k: lambda f, *a: DR.setdefault(k, []).append(a) or f(*a))(k))
def run(ev, end=(K(4),), **k): DR.clear(); return L.run([K(1)] + ev + list(end), tmax=k.pop('tmax', 45), **k)
bad = lambda r: (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
cl = lambda T: [s.replace('\u2212', '-') for s in T]
N = lambda z: math.erfc(-z / 2 ** .5) / 2
P4 = lambda p: '0.0000' if p == 0 else '1.0000' if p == 1 else '< 0.0001' if p < .00005 else '> 0.9999' if p >= .99995 else fx(p, 4)
def near4(s, p): return s == P4(p) or (s[0] not in '<>' and abs(float(s) - p) <= .0000502)
@functools.lru_cache(None)
def crits(kn, side, al, n): q = al / 2 if side == 1 else al; return crit(4, q) if kn else crit(1, q, n - 1)
@functools.lru_cache(None)
def smesh(v):  # the density of s = sqrt(chi-square / v), on a fine mesh; ends where it is nothing
    m = ((v - 1) / v) ** .5; w = 9 / (2 * v) ** .5; a, b = max(0., m - w), m + max(w, 9 / v ** .5); k = 3000; h = (b - a) / k; lf = lambda s: (v - 1) * math.log(s) - v * s * s / 2 if s > 0 else (0. if v == 1 else -1e9); t = lf(m) if m > 0 else 0.
    x = [a + h * i for i in range(k + 1)]; f = [math.exp(lf(s) - t) * (1 if i in (0, k) else 4 if i % 2 else 2) for i, s in enumerate(x)]; W = math.fsum(f); return [(s, y / W) for s, y in zip(x, f) if y > 1e-18]
def test3(kn, side, al, M0, SD, n, mu):
    "P(lower), P(middle), P(upper) at the true mean mu"
    d = (mu - M0) * n ** .5 / SD; c = crits(kn, side, al, n)
    if kn: return N(-c - d), N(c - d) - N(-c - d) if abs(d) < c else abs(N(c - d) - N(-c - d)), N(d - c)
    g = smesh(n - 1); lo = math.fsum(w * N(-c * s - d) for s, w in g); up_ = math.fsum(w * N(d - c * s) for s, w in g); return lo, math.fsum(w * (N(c * s - d) - N(-c * s - d)) for s, w in g), up_
CL = lambda p: max(1e-300, min(1 - 1e-12, p))      # not 0 and not 1, as long as it is not so by logic
def notrej(kn, side, al, M0, SD, n, mu):
    "(P(not rejected), P(rejected)), each as a sum of its own areas"
    if side == 1: l, m, u = test3(kn, side, al, M0, SD, n, mu); return CL(m), CL(l + u)
    d = (mu - M0) * n ** .5 / SD * (1 if side == 2 else -1); c = crits(kn, side, al, n); g = [(1., 1.)] if kn else smesh(n - 1); return CL(math.fsum(w * N(c * s - d) for s, w in g)), CL(math.fsum(w * N(d - c * s) for s, w in g))
def lb(n, k): return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
@functools.lru_cache(None)
def plan(lot, n, c, p):
    if lot:
        M = round(p * lot); a, b = max(0, n - lot + M), min(n, M)
        if b <= c: return 1, 0
        if a > c: return 0, 1
        f = lambda x: math.exp(lb(M, x) + lb(lot - M, n - x) - lb(lot, n))
    else:
        if p <= 0: return 1, 0
        if p >= 1: return 0, 1
        a, b = 0, n; f = lambda x: math.exp(lb(n, x) + x * math.log(p) + (n - x) * math.log1p(-p))
    return math.fsum(f(x) for x in range(a, c + 1)), math.fsum(f(x) for x in range(c + 1, b + 1))
class Q:
    def __init__(s, **k): s.kn, s.side, s.al, s.M0, s.SD, s.ns, s.lot, s.pl = 1, 1, .05, 100, 15, (4, 9, 16, 25, 36), 0, None; s.__dict__.update(k)
    def at(s, i, x): return (plan(s.lot, *s.pl[i], x) if s.lot or x <= 0 or x >= 1 else tuple(map(CL, plan(0, *s.pl[i], x)))) if s.pl else notrej(s.kn, s.side, s.al, s.M0, s.SD, s.ns[i], x)
    def cnt(s): return len(s.pl or s.ns)
def chart(name, r, q, i=None, mk=None, curve=True):
    if bad(r): return C.ok(name, False, bad(r))
    T = cl(txt(r, i if i is not None else -1)); G = r.G; m = G['OCMK']; e = []; j = T.index('reject'); V = [s for s in T[j + 1:] if re.fullmatch(r'([<>] )?[01]\.\d{4}', s)]
    for k in range(q.cnt()):
        a, b = q.at(k, m); 
        if len(V) < 2 * k + 2 or not near4(V[2 * k], a) or not near4(V[2 * k + 1], b) or abs(G['OC_PA'][k] - a) > 2e-8 + 1e-6 * a: e.append((k + 1, V[2 * k:2 * k + 2], a, b, G['OC_PA'][k:k + 1]))
    if mk is not None and mk not in T: e.append((mk, T[j - 6:j]))
    if curve:   # the drawn line against the curve itself, at 200 places
        x0, x1 = G['OCX0'], G['OCX1']; w = 0
        for k in range(q.cnt()):
            X, Y, R_ = (G[z][33 * k:33 * k + 33] for z in ('OCCX', 'OCCY', 'OCCR'))
            if min(X) < x0 - 1e-9 or max(X) > x1 + 1e-9 or any(b < a - 1e-12 for a, b in zip(X, X[1:])): e.append(('points', k + 1, X[:3], X[-3:]))
            if any(abs(a + b - 1) > 1e-7 for a, b in zip(Y, R_)): e.append('the two heights')
            for t in range(201):
                x = x0 + (x1 - x0) * t / 200
                if q.pl and q.lot: x = min(round(x * q.lot), math.floor(x1 * q.lot + 1e-6)) / q.lot
                u = next((n for n in range(32) if X[n] <= x + 1e-12 and x <= X[n + 1] + 1e-12 and X[n + 1] > X[n]), None)
                if u is None: continue
                y = Y[u] + (Y[u + 1] - Y[u]) * (x - X[u]) / (X[u + 1] - X[u]); w = max(w, abs(y - q.at(k, x)[0]))
        if w > .02: e.append(('the line is off by', w))
    return C.ok(name, not e, e[:3])
print('1. Tests of a mean')
chart('the opening chart', run([]), Q(), mk='\u03bc = 110.0'); chart('turned over', run([D(3)]), Q()); chart('n = 4 beside n = 10,000: the narrow curve is drawn as narrow as it is', run([D(2), F(4, 10000, 0, 0, 0)]), Q(ns=(4, 10000)))
R = random.Random(1151)
for i in range(14):
    kn, side, al = R.choice([0, 1]), R.choice([1, 2, 3]), R.choice([.001, .01, .05, .1, .2]); ns = tuple(R.choice([2, 3, 4, 5, 8, 12, 20, 50, 200, 1000, 10000]) for _ in range(R.choice([1, 2, 3]))); M0, SD = R.choice([(0, 1), (100, 15), (-3.5, .02), (5000, 800)])
    q = Q(kn=kn, side=side, al=al, ns=ns, M0=M0, SD=SD); ev = [D(1), P(2), P(2 - kn), D(1), P(3), P(side), D(1), P(1), F(M0, SD, al), D(2), F(*(ns + (0,) * (5 - len(ns))))]; ev += [R.choice([K(7), K(8)]) for _ in range(R.randint(0, 6))] + [R.choice([K(50), K(45)]) for _ in range(R.randint(0, 2))]
    r = run(ev); chart('random test %d: %s, side %d, alpha %s, n %s' % (i + 1, 'z' if kn else 't', side, al, ns), r, q)
def tails(name, ev, q):
    r = run(ev + [D(4), K(1)])
    if bad(r): return C.ok(name, False, bad(r))
    T = cl(page(r, 'Both tails at')) or cl(page(r, 'Accept and reject at')); V = [s for s in T if re.fullmatch(r'([<>] )?[01]\.\d{4}', s)]; e = []; m = r.G['OCMK']; w = []
    for k in range(q.cnt()):
        if q.pl: w += list(q.at(k, m))
        else: l, a, u = test3(q.kn, q.side, q.al, q.M0, q.SD, q.ns[k], m); w += [l, a, u] if q.side == 1 else list(q.at(k, m)) if q.side == 2 else list(q.at(k, m))[::-1]; c = ('z' if q.kn else 't') + ' crit ' + fx(crits(q.kn, q.side, q.al, q.ns[k]), 3); e += [] if c in T else [c]
    if len(V) != len(w) or not all(near4(s, x) for s, x in zip(V, w)): e.append((V, w))
    if not q.pl and not any(' crit: H\u2080 is rejected when ' in s for s in T): e.append('crit is not explained')
    return C.ok(name, not e, e)
tails('Tails, two-sided z', [], Q()); tails('Tails, two-sided t', [D(1), P(2), P(2)], Q(kn=0)); tails('Tails, upper-tail t', [D(1), P(2), P(2), D(1), P(3), P(2)], Q(kn=0, side=2)); tails('Tails, lower-tail z', [D(1), P(3), P(3)], Q(side=3)); C.ok('"An upper-tail", not "A upper-tail"', has(run([D(1), P(3), P(2), D(4), K(1)]), 'An upper-tail z-test'))
r = run([D(6), P(4), P(2)]); chart("Student's sleep data", r, Q(kn=0, M0=0, SD=1.23, ns=(5, 10, 20)), mk='\u03bc = 1.58')
r = run([D(1), P(2), P(2)]); n0 = len(DR['ocEval']); r = run([D(1), P(2), P(2), D(3)]); C.ok('Power draws the kept curves again: only the marker is worked out', not bad(r) and len(DR['ocEval']) - n0 == 5, (bad(r), len(DR['ocEval']), n0))
print('2. Sampling plans')
B = [D(6), P(2)]; chart('the opening plan', run(B), Q(pl=((50, 2),))); chart('HP-65, a lot of 200', run([D(6), P(4), P(3), K(1)]), Q(lot=200, pl=((20, 0),))); chart('HP-65, a process', run([D(6), P(4), P(4), K(1)]), Q(pl=((200, 1),)))
chart('n = 5 beside n = 2,000', run(B + [D(2), F(5, 0, 2000, 1, 2000, 1000)]), Q(pl=((5, 0), (2000, 1), (2000, 1000)))); chart('a lot of 10: the curve ends inside the chart', run(B + [D(2), F(5, 0, 0, 0, 0, 0), D(1), P(1), F(10)]), Q(lot=10, pl=((5, 0),))); chart('and with a narrow chart', run(B + [D(2), F(5, 0, 0, 0, 0, 0), D(1), P(1), F(10), K(50), K(50)]), Q(lot=10, pl=((5, 0),)))
for i in range(10):
    pl = tuple((lambda n: (n, R.randint(0, min(n - 1, R.choice([0, 2, 9, 60])))))(R.choice([1, 2, 5, 13, 50, 125, 400, 2000])) for _ in range(R.choice([1, 2, 3]))); lot = R.choice([0, 0, 1]) and R.choice([2000, 5000, 50000]); r = run(B + [D(2), F(*(sum(pl, ()) + (0,) * (6 - 2 * len(pl))))] + ([D(1), P(1), F(lot)] if lot else []) + [K(8)] * R.randint(0, 5), tmax=60); chart('random plans %d: %s, lot %d' % (i + 1, pl, lot), r, Q(lot=lot, pl=pl))
tails('Tails of a plan', B, Q(pl=((50, 2),))); r = run(B + [D(2), F(50, 2, 0, 0, 0, 0), D(1), P(1), F(1000)]); C.ok('a lot says "Working" from the start', any('the chart' in a[0] for a in DR['ocBusy']), DR.get('ocBusy'))
print('3. The marker as typed')
for v, ev, t in ((104.25, [], '\u03bc = 104.25'), (100.123456, [], '\u03bc = 100.123456'), (.0125, B, 'p = 0.0125'), (.013, B, 'p = 0.013')): r = run(ev + [D(6), P(3), F(v)]); chart('typed %s stays %s' % (v, v), r, Q(pl=((50, 2),)) if ev else Q(), mk=t, curve=False); C.ok('and the marker is there', abs(r.G['OCMK'] - v) < 1e-12, r.G['OCMK'])
r = run(B + [D(1), P(1), F(1000), D(6), P(3), F(.0126)]); C.ok('in a lot of 1,000 the marker goes to 13 whole items', not bad(r) and abs(r.G['OCMK'] - .013) < 1e-12 and 'M = 13 defective' in last(r), last(r)[-12:]); r = run([TAP(250, 100), F(95)]); C.ok('a tap on the numbers asks for the marker', not bad(r) and r.G['OCMK'] == 95, bad(r)); r = run([TAP(100, 100)]); C.ok('a tap on the chart moves the marker', not bad(r) and r.G['OCMK'] != 110, bad(r))
print('4. Find n and Find')
def findn(name, ev, q, mu, pw):
    r = run(ev + [D(5), F(mu, pw), K(1)])
    if bad(r): return C.ok(name, False, bad(r))
    T = cl(page(r, 'the sample size for a test')); e = []; g = [s for s in T if s.startswith('the smallest n = ') or s.startswith('even n = 10,000')]
    for kn, s in zip((1, 0), g):
        f = lambda n: notrej(kn, q.side, q.al, q.M0, q.SD, n, mu); m = re.fullmatch(r'the smallest n = ([\d,]+): power (.*), \u03b2 = (.*)', s)
        if not m: e += [] if f(10000)[1] < pw else [s]; continue
        n = int(m[1].replace(',', '')); a, b = f(n)
        if b < pw - 1e-9 or (n > 2 and f(n - 1)[1] >= pw + 1e-9) or not near4(m[2], b) or not near4(m[3], a): e.append((s, a, b))
    return C.ok(name, len(g) == 2 and not e, (g, e))
findn('mean 130: n = 2 and 5', [], Q(), 130, .8); C.ok('the page says "the same n or more"', has(run([D(5), F(130, .8), K(1)]), 'The t-test needs the same n or more')); findn('mean 105, power 0.9', [], Q(), 105, .9); findn('upper tail, mean 103', [D(1), P(3), P(2)], Q(side=2), 103, .8); findn('lower tail, mean 90', [D(1), P(3), P(3)], Q(side=3), 90, .95); findn('mean 100.1: 10,000 is too few', [], Q(), 100.1, .8)
r = run([D(5), F(108, .8), K(30)]); T = last(r); C.ok('a sixth curve takes the place of the fifth, in words', not bad(r) and r.G['OCNS'][4] == 28 and len(r.G['OCNS']) == 5 and 'The curve for n = 28 took' in T, (bad(r), r.G['OCNS'], T[-4:]))
def findp(name, a, al, b, be):
    r = run(B + [D(5), F(a, al, b, be), K(1)])
    if r.err or r.left: return C.ok(name, False, bad(r))
    ref = None
    for c in range(0, 400):
        lo, hi = c + 1, 2000
        if plan(0, hi, c, b)[0] > be: break
        while lo < hi:
            m = (lo + hi) // 2
            if plan(0, m, c, b)[0] <= be: hi = m
            else: lo = m + 1
        if plan(0, lo, c, a)[1] <= al: ref = (lo, c); break
    if ref is None: return C.ok(name + ': none, in words', len(r.msgs) == 1 and 'No plan with a sample of 2,000 or fewer' in r.msgs[0], r.msgs)
    T = page(r, 'the smallest sampling plan'); w = ['n = %s, c = %d' % ('{:,}'.format(ref[0]), ref[1])] + ['accept %s   reject %s' % tuple(P4(x) for x in plan(0, *ref, p)) for p in (a, b)]; q = [x for x in w if x not in T]; return C.ok('%s: %s' % (name, w[0]), not q and not r.msgs, (q, T))
findp('p1 0.01, p2 0.06', .01, .05, .06, .1); findp('p1 0.02, p2 0.08', .02, .05, .08, .1); findp('p1 0.5, p2 0.9', .5, .001, .9, .001); findp('p1 0.01, p2 0.011', .01, .05, .011, .1); findp('p1 0.0001, p2 0.01', .0001, .2, .01, .5)
r = run(B + [D(2), F(10, 0, 20, 1, 30, 2), D(5), F(.01, .05, .06, .1), K(30)]); C.ok('a fourth plan takes the place of the third, in words', not bad(r) and r.G['OCPN'] == [10, 20, 110] and 'of the third one.' in last(r), (bad(r), r.G['OCPN'])); r = run(B + [D(2), F(5, 0, 0, 0, 0, 0), D(1), P(1), F(50), D(5), F(.01, .05, .06, .1), K(30)]); C.ok('a plan larger than the lot is not drawn, in words', len(r.msgs) == 1 and 'larger than the lot' in r.msgs[0] and not r.left, r.msgs)
print('5. Unusual entries')
def ref(name, open_, bad_, good, word): r = run(open_ + [F(*bad_), F(*good)] + ([K(1)] if 'worked out' in word else [])); x = run(open_ + [F(*bad_), CANCEL]); w = word.replace('worked out:', ''); C.ok(name + ': refused in words, and the form comes back', not r.err and not r.left and len(r.msgs) == 1 and w in cl(r.msgs)[0] and not x.err and not x.left and len(x.msgs) == 1, (r.err, r.left, r.msgs, x.err, x.left))
A = [D(1), P(1)]; G1 = (100, 15, .05)
for nm, b, w in (('mean 1E99', (1e99, 15, .05), '-10,000 to 10,000'), ('SD 0', (100, 0, .05), '0.0001 to 1,000'), ('SD -3', (100, -3, .05), '0.0001 to 1,000'), ('SD too small beside the mean', (9000, .001, .05), 'too small'), ('alpha 0', (100, 15, 0), '0.001 to 0.2'), ('alpha 5', (100, 15, 5), '0.001 to 0.2')): ref(nm, A, b, G1, w)
for nm, b, w in (('n = 1', (1, 0, 0, 0, 0), '2 to 10,000'), ('n = 2.5', (4, 2.5, 0, 0, 0), '2 to 10,000'), ('n = 10,001', (10001, 0, 0, 0, 0), '2 to 10,000'), ('no n at all', (0,) * 5, 'at least one')): ref(nm, [D(2)], b, (4, 9, 0, 0, 0), w)
for nm, b, w in (('plan n = 2,001', (2001, 0, 0, 0, 0, 0), '1 to 2,000'), ('c = n', (5, 5, 0, 0, 0, 0), 'plan 1'), ('c = 1.5', (5, 1, 9, 1.5, 0, 0), 'plan 2'), ('c = -1', (5, -1, 0, 0, 0, 0), 'plan 1'), ('no plan', (0,) * 6, 'at least one')): ref(nm, B + [D(2)], b, (5, 1, 0, 0, 0, 0), w)
for nm, b, w in (('lot 1', 1, '2 to 1,000,000'), ('lot 2.5', 2.5, '2 to 1,000,000'), ('lot 1E7', 1e7, '2 to 1,000,000'), ('lot 40, sample 50', 40, 'smaller than the sample')): ref(nm, B + [D(1), P(1)], (b,), (60,), w)
for nm, b, w in (('Find n: the mean of H0', (100, .8), 'no difference'), ('Find n: power 1', (110, 1), '0.5 to 0.999'), ('Find n: mean 20,000', (20000, .8), '-10,000 to 10,000')): ref(nm, [D(5)], b, (130, .8), 'worked out:' + w)
ref('Find n: the wrong side', [D(1), P(3), P(2), D(5)], (90, .8), (130, .8), 'worked out:cannot catch')
for nm, b, w in (('p1 = 0', (0, .05, .06, .1), '0.0001 to 0.5'), ('p2 below p1', (.1, .05, .06, .1), 'larger than p'), ('alpha 0.5', (.01, .5, .06, .1), '0.001 to 0.2'), ('beta 0', (.01, .05, .06, 0), '0.001 to 0.5')): ref('Find: ' + nm, B + [D(5)], b, (.01, .05, .06, .1), 'worked out:' + w)
ref('a marker off the chart', [D(6), P(3)], (500,), (105,), 'The chart runs from'); r = run([D(6), P(3), F([1, 2])]); C.ok('a list in a number field is not taken', not r.err and r.msgs[:1] == ['(field refused a list)'], (r.err, r.msgs))
for nm, ev in (('Setup', [D(1), P(0)]), ('the numbers', A + [CANCEL]), ('the kind', [D(1), P(2), P(0)]), ('the sides', [D(1), P(3), P(0)]), ('Sizes', [D(2), CANCEL]), ('Find n', [D(5), CANCEL]), ('the marker', [D(6), P(3), CANCEL]), ('the example', [D(6), P(4), P(0)]), ('the lot', B + [D(1), P(1), CANCEL]), ('the plans', B + [D(2), CANCEL]), ('Find', B + [D(5), CANCEL])): r = run(ev); C.ok('Esc or Cancel on ' + nm, not bad(r), bad(r))
r = run([K(50)] * 25, tmax=60); C.ok('the chart stops at its narrowest, in words', not bad(r), bad(r)); r = run([K(45)] * 12, tmax=60); C.ok('and at its widest', not bad(r) and 'any wider than this.' in last(r), (bad(r), last(r)[-3:]))
print('6. Help, keys and pages')
def hp(name, ev, p, n=0): r = run(ev + [K(4)] * (1 + n)); C.ok(name, not bad(r) and [a[0] for a in DR['ocHlpPg']] == [p], (bad(r), DR.get('ocHlpPg')))
hp('Help opens at what an OC curve is', [D(6), P(5)], 1); hp('for a plan, at sampling plans', B + [D(6), P(5)], 4); hp('Right on Tails opens its page', [D(4), RT], 5, 1); hp('Right on Find n', [D(5), F(130, .8), RT], 5, 1); hp('Right on Find', B + [D(5), F(.01, .05, .06, .1), RT], 5, 1)
r = run([D(6), P(5), K(7)] + [RT] * 6); C.ok('six pages, and left goes back', not bad(r) and [a[0] for a in DR['ocHlpPg']] == [1, 1, 2, 3, 4, 5, 6], (bad(r), DR['ocHlpPg'])); C.ok('help names the null hypothesis and z crit', has(r, 'H\u2080 is the null hypothesis', 'z crit (or t crit): how many standard errors'))
r = run([K(33), D(3), K(33), TAP(210, 10), K(2)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and len(DR['ocDraw']) == 2, (bad(r), len(DR['ocDraw']))); r = run([K(8), K(7), K(7)]); C.ok('Left and Right move the marker', not bad(r) and len(DR['ocDraw']) == 4 and r.G['OCMK'] < 110, (bad(r), r.G['OCMK']))
r = run([D(6), P(6)], end=()); C.ok('Quit returns a line in words', not bad(r) and r.ret == 'OCLab: two-sided z-test, 5 curves; OC_PA has the probability of not rejecting H\u2080 at the marker, one for each', r.ret); r = run(B + [D(6), P(6)], end=()); C.ok('and for a plan', r.ret == 'OCLab: sampling plans, 1 curve; OC_PA has the probability of accepting the lot at the marker, one for each', r.ret); T = txt(run([]), 0); C.ok('the opening page: the version and the first activity (help 1 names H\u2080 as the null hypothesis)', 'beta ver06' in T and 'How often will a test miss a change in the population' in T and 'ocLn("H\u2080 is the null hypothesis: the true mean is \u03bc\u2080, no difference."' in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'programs', 'OCLab_beta_ver06.txt'), encoding='utf-8').read(), T)
L.p.withstale = True; r = run([D(1), P(1), F(50, 5, .05), D(3)]); C.ok('keys still down after a form do no harm', not r.err and not r.left, (r.err, r.left)); L.p.withstale = False
print('Round 127: the small faults of the Virtual Calculator check')
r = run([D(5), F(200, .8), K(1)]); C.ok('Find n: "\u03b2 < 0.0001", without an equals sign before it', has(r, 'power > 0.9999, \u03b2 < 0.0001') and not has(r, '= <') and not has(r, '= >'), last(r))
r = run([D(6), P(5)] + [K(8)] * 5 + [K(4)]); H6 = [' '.join(txt(r, i)) for i in pages(r) if '/6, ' in ' '.join(txt(r, i))]; C.ok('the last help page offers no next page', H6 and '6/6, the last page.' in H6[-1] and all('next page' in h for h in H6 if '6/6' not in h) and 'next page' not in H6[-1], [h[-90:] for h in H6])
print("Round 129: HP's published examples")
own = "The data and the printed answer are Hewlett-Packard's."; H1 = [plan(200, 20, 0, i / 50)[0] for i in range(8)]; H2 = [plan(0, 200, 1, i / 100)[0] for i in range(5)]; R3 = {(n, x): notrej(1, 1, .05, *m, n, x)[1] for n, x, m in ((5, 113, (100, 15)), (16, 1.85875, (2, 1)), (100, 1.85875, (2, 1)), (400, 1.85875, (2, 1)))}
C.ok("HP's own numbers: both sampling plans, and the two values of z", [fx(p, 2) for p in H1] == ['1.00', '0.65', '0.42', '0.27', '0.17', '0.11', '0.07', '0.04'] and [fx(p, 2) for p in H2[:4]] + [fx(H2[4], 4)] == ['1.00', '0.40', '0.09', '0.02', '0.0027'] and round(13 / 15 * 5 ** .5, 4) == 1.9379 and abs(-.14125 * 4 + .565) < 1e-12, (H1, H2))
HPT = ((3, 'HP-65, a lot of 200', Q(lot=200, pl=((20, 0),)), 'p = 0.020', ('HP-65 Stat Pac 2 (1975), program 28 (type A), page 110;', '1.00, 0.65, 0.42, 0.27, 0.17, 0.11, 0.07, 0.04', ', '.join(fx(p, 3) for p in H1))),
       (4, 'HP-65, a process', Q(pl=((200, 1),)), 'p = 0.0100', ('HP-65 Stat Pac 2 (1975), program 29 (type B), page 113;', '1.00, 0.40, 0.09, 0.02, 0.0027', ', '.join(fx(p, 4) for p in H2))),
       (5, 'HP-75, five IQ scores', Q(kn=1, M0=100, SD=15, ns=(5, 10, 20)), '\u03bc = 113.0', ('part no. 00075-90076, page 2 (George and Richard Rankin).', '109, 115, 125, 113, 103: is their mean 100, when \u03c3 is 15?', 'z = 1.9379, mean = 113', 'z = 1.9379; H\u2080 is rejected beyond 1.960', 'if \u03bc is 113, P(reject H\u2080) = %s with n = 5' % P4(R3[5, 113]))),
       (6, 'HP-55, 16 values', Q(kn=1, M0=2, SD=1, ns=(16, 100, 400)), '\u03bc = 1.85875', ('page 95: 16 values with a mean of 1.85875.', 'z = -.57', 'z = -0.565; H\u2080 is rejected beyond 1.960', 'if \u03bc is 1.85875, P(reject H\u2080) = %s with n = 16' % P4(R3[16, 1.85875]), 'n = 400 find it with probability %s and %s.' % (P4(R3[100, 1.85875]), P4(R3[400, 1.85875])))))
for i, nm, q_, mk, says in HPT:
    r = run([D(6), P(4), P(i), K(1)]); q = [cl(txt(r, j)) for j in pages(r)]; c = [x for x in q if any(t.startswith("HP's example: ") for t in x)]
    C.ok("%s: the book, HP's answer and OCLab's stand on its page" % nm, not bad(r) and len(c) == 1 and all(w in c[0] for w in says + (own,)), (bad(r), [w for w in says if not c or w not in c[0]], c)); chart('  ' + nm, r, q_, mk=mk)
    r = run([D(6), P(4), P(i), K(1), D(3), D(4), RT, K(1), D(3), K(7), K(8)]); C.ok('  the keys after it', not bad(r), bad(r))
r = run([D(6), P(4), P(1)]); C.ok("HP's page stands in front of HP's examples only", not bad(r) and not any("HP's example: " in t for j in pages(r) for t in txt(r, j)), bad(r))
layout(L); C.end()
