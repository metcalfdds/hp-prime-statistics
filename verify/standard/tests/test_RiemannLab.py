"""test_RiemannLab.py -- the four-point standard (verify/standard/README.md) for RiemannLab_Claude. Reference: zeta by Euler-Maclaurin sums, li and R by their own series in 40 digits, long integrals, a sieve."""
from kit_number import *
import cmath, statistics as ST
from decimal import Decimal as D, getcontext
getcontext().prec = 40
L = Lab('math-theory-claude/RiemannLab_Claude.txt', 'RIEMANNLAB_CLAUDE', quiet=('RLScan', 'RLAddZeros')); GO = [K(30)]; END = [K(4), P(5)]; pi = math.pi
def zeta(s, N=None):
    N = N or int(abs(s.imag) / 2) + 20; v = sum(n ** -s for n in range(1, N)) + N ** (1 - s) / (s - 1) + N ** -s / 2; t = s * N ** (-s - 1); B = (1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6); f = 1.
    for k, b in enumerate(B, 1): f *= (2 * k - 1) * (2 * k); v += b / f * t; t *= (s + 2 * k - 1) * (s + 2 * k) / N ** 2
    return v
def theta(t):        # the argument of Gamma(1/4 + it/2), by recurrence and Stirling
    z = complex(.25, t / 2); a = 0.
    for _ in range(12): a -= cmath.phase(z); z += 1
    w = (z - .5) * cmath.log(z) - z + 1 / (12 * z) - 1 / (360 * z ** 3) + 1 / (1260 * z ** 5); return a + w.imag - t / 2 * math.log(pi)
Z = lambda t: (cmath.exp(1j * theta(t)) * zeta(complex(.5, t))).real
def ready(prec=False): L.fresh(); L.p.G['HANGLE'] = 0; L.p.prec = prec
ready(True); ts = [10 + i * .77 for i in range(0, 130)] + [111.1 + 7.3 * i for i in range(120)] + [999.9, 1000]; d = max((abs(L.f('RLZ', t) - Z(t)), t) for t in ts)
C.ok('Z(t) at %d places from 10 to 1,000, with 12 digits: largest difference from zeta itself, 0.00002 allowed' % len(ts), d[0] < 2e-5, d)
C.ok('the size of Z is the size of zeta', max(abs(abs(Z(t)) - abs(zeta(complex(.5, t)))) for t in ts[::9]) < 1e-9)
def zeros(a, b, h=.02):
    o = []; t = a; z = Z(t)
    while t < b:
        u = min(b, t + h); y = Z(u)
        if z * y < 0:
            p, q, zp = t, u, z
            for _ in range(45):
                m = (p + q) / 2; zm = Z(m)
                if zm * zp > 0: p, zp = m, zm
                else: q = m
            o.append((p + q) / 2)
        t, z = u, y
    return o
ZR = zeros(10, 300, .05); r = L.run(GO + [P(2), F(300), S(1)] + [S(2)] * 9 + [K(4), S(2), K(4), S(3), K(4)] + END, tmax=60); G = [float(v) for v in r.G['RL_ZEROS']]
C.ok('Find the Zeros to 300: %d zeros, each within 0.000003 of the reference' % len(ZR), not r.err and len(G) == len(ZR) == 138 and max(abs(a - b) for a, b in zip(G, ZR)) < 3.5e-6, r.err or max(abs(a - b) for a, b in zip(G, ZR)))
A = ' | '.join(' '.join(txt(r, i)) for i in pages(r)); C.ok('  the list names them all with 5 decimals, and the known 50 with 6', all(fx(v, 5) in A for v in G) and all(fx(v, 6) in A for v in ZR[:50]))
NT = lambda t: theta(t) / pi + 1; g = [(b - a) * math.log((a + b) / 4 / pi) / 2 / pi for a, b in zip(ZR, ZR[1:])]
C.ok('  count, estimate %s, "no zero was missed"; gaps: mean, SD, none under 0.25' % fx(NT(300), 2), any('to 300.0: 138' in t for i in pages(r) for t in txt(r, i)) and 'estimate of the count: ' + fx(NT(300), 2) in A and 'no zero was missed' in A and '137 gaps.  Mean %s  SD %s  Under 0.25: 0' % (fx(ST.mean(g), 3), fx(ST.stdev(g), 3)) in A)
S_ = [k + 1 - NT(z) for k, z in enumerate(ZR)]; C.ok('to T = 300 a count without two of its zeros is always 0.99 or more below the estimate, so a missed pair always shows', max(S_) - 2 < -.99, round(max(S_) - 2, 4))
for T in (15, 22, 50.5, 99.9): 
    r = L.run(GO + [P(2), F(T), S(2), S(5), K(4), K(4)] + ([S(3), K(4)] if T > 25 else [S(3)]) + END); n = sum(z <= T for z in ZR); A = ' | '.join(' '.join(txt(r, i)) for i in pages(r)); C.ok('T = %s: %d zeros' % (T, n), not r.err and 'to %s: %d' % (fx(T, 1), n) in A and 'no zero was missed' in A and (T > 25 or len(r.msgs) == 1 and 'at least 3 zeros' in r.msgs[0]), r.err or r.msgs)
for a, b in ((10, 50), (10, 11), (10, 60), (740, 790), (950, 1000), (995.5, 1000), (100, 101.5)):
    r = L.run(GO + [P(1), S(1), F(a, b), S(3), S(3), S(4), K(4), S(5), K(4)] + END, tmax=60); q = zeros(a, b, .02); v = [float(x) for x in r.G['RL_ZEROS']]; h = pages(r)[2]; t = txt(r, h)
    C.ok('window %s to %s: %d zeros, the first at %s' % (a, b, len(q), fx(q[0], 4) if q else 'none'), not r.err and len(v) == len(q) and all(abs(x - y) < 1e-5 for x, y in zip(v, q)) and any(z.startswith('Zeros here: %d' % len(q)) for z in t) and (not q or any('First at t = ' + fx(v[0], 4) in z for z in t)), r.err or (len(v), len(q)))
    n = max(155, min(309, 1 + round(8 * (NT(b) - NT(a))))); C.ok('  the picture has %.1f points for each zero' % (n / max(1, len(q))), n / max(1, len(q)) >= 7)
r = L.run(GO + [P(1), S(2), S(2), K(7), K(8), K(7), K(7), K(7), K(7)] + END); C.ok('>> and the arrow keys: the window stays from 10', not r.err and any('t from 10.0 to 50.0' in z for z in last(r)), last(r)[1:2])
r = L.run(GO + [P(1), S(1), F(960, 1000), S(2), S(2)] + END); C.ok('  and to 1,000', not r.err and any('t from 960.0 to 1,000.0' in z for z in last(r)))
# primes
def li(x):
    y = D(x).ln(); s = D('0.5772156649015328606065120900824024310421') + y.ln(); t = D(1)
    for k in range(1, 260): t = t * y / k; s += t / k
    return s
def zs(k): return D(1) + sum(D(n) ** -k for n in range(2, 30)) + D(30) ** (1 - k) / (k - 1) + D(30) ** -k / 2 + k * D(30) ** (-k - 1) / 12 - D(k * (k + 1) * (k + 2)) * D(30) ** (-k - 3) / 720 + D(k * (k + 1) * (k + 2) * (k + 3) * (k + 4)) * D(30) ** (-k - 5) / 30240
ZE = [None] + [zs(k + 1) for k in range(1, 170)]
def R(x):
    y = D(x).ln(); s = D(1); t = D(1)
    for k in range(1, 170): t = t * y / k; s += t / (k * ZE[k])
    return s
PI = [4, 25, 168, 1229, 9592, 78498, 664579, 5761455, 50847534, 455052511, 4118054813, 37607912018]
r = L.run(GO + [P(3), S(4), S(5), K(4), K(4), S(4), K(4)] + END, prec=True); t = next(txt(r, i) for i in pages(r) if any('Exact and Estimated' in z for z in txt(r, i))); bad = []
for k in range(1, 13):
    j = t.index('10^%d' % k); w = [fx(PI[k - 1], 0), fx(float(li(10 ** k) - PI[k - 1]), 1), fx(float(R(10 ** k) - PI[k - 1]), 1)]
    if [mi(z) for z in t[j + 1:j + 4]] != w: bad.append((k, t[j + 1:j + 4], w))
C.ok('the table to 10^12, with 12 digits: li(x) and R(x) less the primes', not bad, bad[:3]); C.ok('  li is too high and R closer, in every row', all(li(10 ** k) > PI[k - 1] and abs(R(10 ** k) - PI[k - 1]) < li(10 ** k) - PI[k - 1] for k in range(1, 13)))
def wave(x, g, n=4000, top=40.):
    z = complex(.5, g) * math.log(x); h = top / n; f = lambda u: cmath.exp(z - u) / (z - u); return 2 * (h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * h) for i in range(n + 1))).real
ready(True); d = [abs(L.f('RLZeroTerm', x, g) - wave(x, g)) for x in (30, 97.3, 300, 1000) for g in (ZR[0], ZR[9], ZR[49])]; C.ok('the wave of a zero, x from 30, against a long integral: largest difference', max(d) < 2e-5, max(d))
ready(); d = [abs(L.f('RLZeroTerm', x, g) - wave(x, g)) for x in (2, 3, 5, 10) for g in (ZR[0], ZR[49])]; C.ok('  from x = 2 on it is less than a tenth of a dot off in the picture', max(d) < .01, max(d))
s = sieve(1000)
for x in (30, 31, 100, 997, 1000):
    r = L.run(GO + [P(3), S(1), F(x), S(3), S(3), S(3), S(3), S(2), S(2), S(2), S(2), S(2), S(2), S(3)] + END, tmax=60); T = {}; n = sum(s[:x + 1]); bad = []
    for i in pages(r)[2:]:
        t = txt(r, i); m = next((re.search(r'formula with (\d+) zeros gives (\S+) at x', z) for z in t if 'zeros gives' in z), None)
        if m: T.setdefault(int(m[1]), set()).add(m[2])
        if 'x = %s:  \u03c0(x) = %d   li(x) = %s   R(x) = %s' % (fx(x, 0), n, fx(float(li(x)), 1), fx(float(R(x)), 1)) not in t: bad.append(t[1])
    base = float(R(x)) - 1 / math.log(x) + math.atan(pi / math.log(x)) / pi
    for k, v in T.items():
        w = base - sum(wave(x, g) for g in ZR[:k])
        if any(abs(float(q) - w) > .0051 for q in v) or len(v) != 1: bad.append((k, v, w))
    C.ok('Counting Primes to %s: %d primes, li, R, and the formula with 5, 10, 20, 30, 50 zeros, on the way up and on the way down' % (fx(x, 0), n), not r.err and not bad and sorted(T) == [5, 10, 20, 30, 50], bad[:2] or r.err or '')
for q in ((9.9, 40), (10, 10.5), (10, 61), (960, 1001), (50, 40), (-5, 20), (1e99, 1e99)):
    r = L.run(GO + [P(1), S(1), F(*q), CANCEL] + END); C.ok('window %s to %s: refused in words, the old one stays' % q, not r.err and not r.left and len(r.msgs) == 1 and 'at most 50 more' in r.msgs[0] and any('t from 10.0 to 50.0' in z for z in last(r)), r.err or '')
for v in (14.9, 301, -5, 0, 1e99): r = L.run(GO + [P(2), F(50), S(4), F(v), CANCEL] + END); C.ok('T = %s: refused in words, the old zeros stay' % v, not r.err and not r.left and len(r.msgs) == 1 and '15 to 300' in r.msgs[0] and any('to 50.0: 10' in z for z in last(r)), r.err or '')
for v in (29, 1001, 50.5, -1): r = L.run(GO + [P(3), S(1), F(v), CANCEL] + END); C.ok('x = %s: refused in words, the old picture stays' % v, not r.err and not r.left and len(r.msgs) == 1 and '30 to 1,000' in r.msgs[0] and any(z.startswith('x = 100:') for z in last(r)), r.err or '')
for i, ev in ((1, [S(1), F([1, 2], 40)]), (2, [F([1, 2])]), (3, [S(1), F([1, 2])])): r = L.run(GO + [P(i)] + ev + END); C.ok('screen %d: a list is not taken' % i, not r.err and r.msgs == ['(field refused a list)'], r.err or r.msgs)
for i, ev in ((1, []), (2, [F(100)]), (3, [])): r = L.run(GO + [P(i)] + ev + [P(5)], esc=2); C.ok('screen %d: Esc stops the work and goes to the menu' % i, not r.err and not r.left, r.err or r.left)
G0 = copy.deepcopy(L.G0)
for k, v in (('RL_T', 5), ('RL_T', 'x'), ('RL_X', 2), ('RL_X', 40.5), ('RL_X', [1]), ('RL_K', 'a'), ('RL_K', 7)): L.G0[k] = v; r = L.run(GO + [P(3), K(4), P(2), CANCEL, P(5)]); C.ok('%s set to %s from Home: the Lab still runs' % (k, v), not r.err, r.err or ''); L.G0 = copy.deepcopy(G0)
H = lambda i, *f: L.run(GO + [P(i)] + list(f) + [S(5), K(4)] + END); C.ok('the reasons are in the help', has(H(1), 'each zero has room. The formula is good from t = 10.') and has(H(2, F(20)), 'at least 0.99 below the', 'higher would take minutes') and has(H(3), 'K is at most 50: the Lab has the first 50 zeros.'))
r = L.run(GO + [P(4)] + [S(2)] * 6 + [S(1), K(4), P(5)]); C.ok('About: six pages', not r.err and has(r, 'T = 100 finds 29 zeros', 'also keep apart.')); C.ok('  zeta(2) = 1.6449, and 29.0 at T = 100', abs(pi ** 2 / 6 - 1.6449) < 5e-5 and fx(NT(100), 1) == '29.0' and sum(z < 100 for z in ZR) == 29)
layout(L); C.end()
