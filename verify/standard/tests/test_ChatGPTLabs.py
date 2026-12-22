"""test_ChatGPTLabs.py -- ChatGPT's 8 Labs (extras/number-theory-chatgpt/), tested and listed, not changed: they are another author's work. Every number is worked out again here without the programs; every form gets the unusual entries of verify/standard/README.md. A fault that is known and stays is not a FAIL here: the last section keeps an eye on it, so that the table can be put right when a new version mends it."""
import cmath
from kit_number import *
DIR = 'extras/number-theory-chatgpt/'; OK_ = K(30)
def lab(n): L = Lab(DIR + n + '_ChatGPT.txt', n.upper() + '_CHATGPT'); return L
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
def text(r): return ' | '.join(' '.join(txt(r, i)) for i in pages(r))
def right(L, name, ev, want, **k): r = L.run(ev, tmax=60, **k); t = re.sub(' +', ' ', text(r)); C.ok(name, not bad(r) and all(w in t for w in want), bad(r) or [w for w in want if w not in t] or ''); return r
def refused(L, name, open_, base, bads, words, back, go=(OK_,)):
    "each unusual number in one field: refused with a sentence, and the program goes on"
    q = []
    for f, vals in bads.items():
        for v in vals: e = list(base); e[f] = v; r = L.run(open_ + [F(*e)] + back, tmax=20); q += [] if not r.err and not r.left and len(r.msgs) == 1 and any(w in r.msgs[0] for w in words) and 'stopped on' not in r.msgs[0] else [(f, v, r.msgs, r.err, r.left)]
    for f in range(len(base)): e = [None] * len(base); e[f] = [1, 2]; r = L.run(open_ + [('form', e)] + list(go) + back, tmax=60); q += [] if r.msgs[:1] == ['(field refused a list)'] else [(f, 'list', r.msgs, r.err)]
    r = L.run(open_ + [CANCEL] + back, tmax=20); q += [bad(r)] if bad(r) else []; C.ok(name + ': %d unusual numbers are refused in a sentence, a list is not taken, Cancel goes back' % sum(map(len, bads.values())), not q, q[:2])
W = lambda lo, hi: [lo - 1, hi + 1, lo + .5, -7, 1E99]; PR = primes(50000); PS = set(PR)
print('1. EllipticLab'); L = lab('EllipticLab')
for p, a, b in ((97, 2, 3), (199, -1, 1), (5, 1, 1), (7, -100, 100), (101, 0, 7)): N = 1 + sum((y * y - x ** 3 - a * x - b) % p == 0 for x in range(p) for y in range(p)); h = 2 * p ** .5; r = right(L, 'p = %d, a = %d, b = %d: %d points, counted one by one, and the bound of Hasse' % (p, a, b, N), [F(p, a, b), OK_], ['#E=%d including infinity' % N, 'Hasse bound: %d to %d' % (math.ceil(p + 1 - h), math.floor(p + 1 + h))])
refused(L, 'the form', [], (97, 2, 3), {0: W(5, 199) + [6, 187], 1: [-101, 101, .5], 2: [-101, 101, .5]}, ['from 5 to 199', 'must be prime'], []); r = L.run([F(97, 0, 0)]); C.ok('a singular curve is refused', len(r.msgs) == 1 and 'Singular' in r.msgs[0])
print('2. EuclidLab'); L = lab('EuclidLab')
def steps(a, b):
    n = 0
    while b: a, b = b, a % b; n += 1
    return n
for a, b in ((240, 46), (832040, 514229), (1, 1), (1000000, 999999), (17, 1), (6, 35), (12, 12)):
    g = math.gcd(a, b); n = steps(a, b); r = L.run([P(1), F(a, b)] + ([OK_] if n <= 6 else [K(8)] * ((n - 1) // 6) + [K(4)]) + [P(3)]); t = text(r); m = re.search(r's=(\S+)\s+t=(\S+)', t); s, u = (int(x.replace('\u2212', '-')) for x in m.groups()); inv = 'Modulo 1, every remainder is 0.' if b == 1 else 'Inverse of a mod b: %d' % pow(a, -1, b) if g == 1 else 'No modular inverse (gcd > 1)'
    C.ok('gcd(%d, %d) = %d, a*s + b*t gives it, %d rows, the inverse' % (a, b, g, n), not bad(r) and ('gcd(%d, %d) = %d' % (a, b, g)) in t and a * s + b * u == g and 'of %d' % n in t and inv in t, bad(r) or t[-200:])
for a, e, m in ((7, 560, 561), (1000000, 1000000000, 999983), (0, 0, 2), (0, 5, 7), (999999, 1, 1000000), (2, 340, 341)): right(L, '%d^%d mod %d' % (a, e, m), [P(2), F(a, e, m), OK_, P(3)], ['Remainder: %d' % pow(a, e, m), 'Modular multiplications: %d' % (bin(e).count('1') + max(0, e.bit_length() - 1))])
refused(L, 'gcd', [P(1)], (240, 46), {0: W(1, 1000000) + [0], 1: W(1, 1000000) + [0]}, ['positive integers up to 1000000'], [P(3)]); refused(L, 'power', [P(2)], (7, 560, 561), {0: [-1, 1000001, .5], 1: [-1, 1E9 + 1, .5], 2: [1, 1000001, 2.5]}, ['outside allowed range'], [P(3)])
print('3. GoldbachLab'); L = lab('GoldbachLab'); GB = lambda n: [(p, n - p) for p in PR if 2 * p <= n and n - p in PS]
for n in (4, 6, 100, 200, 9998): right(L, '%d has %d pairs' % (n, len(GB(n))), [P(1), F(n), OK_, P(3)], ['Unordered prime pairs: %d' % len(GB(n))] + ['%d + %d' % x for x in GB(n)[:8]])
for a, b in ((4, 200), (4, 6), (990, 1200)): c = [len(GB(n)) for n in range(a, b + 1, 2)]; right(L, '%d to %d: least, most and where' % (a, b), [P(2), F(a, b), OK_, P(3)], ['Tested: %d No pairs: 0' % len(c), 'Min: %d Max: %d at %d' % (min(c), max(c), a + 2 * c.index(max(c)))])
refused(L, 'one number', [P(1)], (100,), {0: W(4, 50000) + [101]}, ['from 4 to 50000', 'must be even'], [P(3)]); refused(L, 'batch', [P(2)], (4, 200), {0: W(4, 50000) + [5, 200, 300], 1: W(4, 50000) + [201, 1004]}, ['4 to 50000', '2 to 500 ascending'], [P(3)])
print('4. PerfectLab'); L = lab('PerfectLab'); s_ = lambda n: sum(divs(n)) - n if n < 1e6 else __import__('functools').reduce(lambda v, k: v * ((k[0] ** (k[1] + 1) - 1) // (k[0] - 1)), factor(n).items(), 1) - n
for n in (1, 2, 28, 315, 992145, 496, 12, 1000000, 9973): s = s_(n); right(L, 'n = %d: s(n) = %d' % (n, s), [P(1), F(n), OK_, P(4)], ['n: %d' % n, 'Classification: ' + ('Perfect' if s == n else 'Abundant' if s > n else 'Deficient')] + ([str(s)] if s else []))
o = [(n, s_(n) - n) for n in range(3, 1000, 2)]; mi = min(o, key=lambda z: abs(z[1])); rl = min(o, key=lambda z: abs(z[1]) / z[0]); right(L, 'odd numbers 3 to 999: the smallest gap and the smallest gap/n', [P(2), F(3, 999), OK_, P(4)], ['Odd integers tested: 499', 'Perfect numbers found: 0', 'Smallest: %d at n = %d' % (abs(mi[1]), mi[0]), 'Smallest gap/n at n = %d' % rl[0]]); right(L, 'even perfect numbers up to p = 19', [P(3), OK_, P(4)], [str(2 ** (p - 1) * (2 ** p - 1)) for p in (2, 3, 5, 7, 13, 17, 19)])
refused(L, 'one number', [P(1)], (28,), {0: W(1, 10 ** 9)}, ['1 to 1 billion'], [P(4)]); refused(L, 'range', [P(2)], (3, 99), {0: W(1, 1000000) + [4, 99, 101], 1: W(1, 1000000) + [98, 10003]}, ['1 to 1000000', '2 to 5000 ascending'], [P(4)])
print('5. PrimeLab'); L = lab('PrimeLab')
for x in (10, 11, 100, 10000, 12345): n = sum(p <= x for p in PR); e = x / math.log(x); right(L, 'pi(%d) = %d, x/ln x and the ratio' % (x, n), [F(x), OK_], ['pi(%d) = %d' % (x, n), 'x/ln(x) = %.2f' % (math.floor(e * 100 + .5) / 100), 'Ratio: %.4f' % (n / e)])
refused(L, 'the form', [], (100,), {0: W(10, 50000)}, ['10 to 50000'], [])
print('6. TwinPrimeLab'); L = lab('TwinPrimeLab')
for x in (3, 5, 7, 100, 9973, 10000): q = [p for p in PR if p <= x]; g = [b - a for a, b in zip(q, q[1:])]; right(L, 'up to %d: primes, twin pairs, the largest gap' % x, [F(x), OK_], ['Primes <= %d: %d' % (x, len(q)), 'Twin pairs: %d' % g.count(2), 'Largest gap: %d after %d' % (max(g), q[g.index(max(g))])])
refused(L, 'the form', [], (100,), {0: W(3, 50000)}, ['3 to 50000'], [])
print('7. RiemannLab'); L = lab('RiemannLab')
def zeta(s, N=60, M=12):                         # Euler and Maclaurin's sum
    B = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330, 854513 / 138, -236364091 / 2730]; v = sum(n ** -s for n in range(1, N)) + N ** (1 - s) / (s - 1) + N ** -s / 2; t = s * N ** (-s - 1)
    for k in range(1, M + 1): v += B[k - 1] / math.factorial(2 * k) * t; t *= (s + 2 * k - 1) * (s + 2 * k) * N ** -2.
    return v
for a, t in ((.5, 0), (.5, 14.134725), (.1, 50), (3, 0), (.9, 0), (1.1, 25), (2, 0), (.5, 50)):
    r = L.run([P(1), F(a, t), OK_, P(5)]); z = zeta(complex(a, t)); m = [float(x.replace('\u2212', '-')) for x in re.findall(r'(?:Re\(zeta\)|Im\(zeta\)|\|zeta\|): (\S+)', text(r))]; C.ok('zeta(%s + %si)' % (a, t), not bad(r) and len(m) == 3 and all(abs(x - y) < 2e-5 * max(1, abs(z)) for x, y in zip(m, (z.real, z.imag, abs(z)))), (m, z) if len(m) != 3 or abs(m[2] - abs(z)) > 1e-4 else bad(r) or '')
refused(L, 'one value', [P(1)], (.5, 14), {0: [0, .05, .95, 1, 1.05, 3.1, -1], 1: [-1, 51, 1E99]}, ['supported domain'], [P(5)]); refused(L, 'plot', [P(2)], (.5, 10, 11), {0: [1, 0], 1: [-1, 11, 12], 2: [51, 9]}, ['Invalid range'], [P(5)])
print('8. CollatzLab'); L = lab('CollatzLab')
def path(n):
    o = [n]
    while n > 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; o.append(n)
    return o
r = L.run([P(1), F(27), P(1), OK_, P(8)], tmax=60); C.ok('27: 111 steps, the peak 9,232', '111' in text(r) and '9232' in text(r), (r.err, r.left, r.msgs, text(r)[:200]))
r = L.run([P(2), F(1, 100), OK_, P(8)], tmax=60); M_ = r.G['CL2DATA']; q = [n for n in range(1, 101) if [int(x) for x in M_[n - 1][:3]] != [n, len(path(n)) - 1, max(path(n))]]; C.ok('seeds 1 to 100: steps and peaks, and all reach 1', not q and 'Reached 1: 100' in text(r), q[:5] or (r.err, r.left, r.msgs))
refused(L, 'one path', [P(1)], (27,), {0: W(1, 10 ** 9)}, ['from 1 to 1000000000'], [P(8)], (P(1), OK_)); refused(L, 'batch', [P(2)], (1, 10), {0: W(1, 10 ** 9) + [10, 11], 1: W(1, 10 ** 9) + [5001]}, ['1 to 1 billion', '2 to 5000 seeds'], [P(8)])
print('9. Known faults that stay, for the table'); L.fresh(); C.ok('CollatzLab still writes 999,995,001 as 10.000E8 (it is 1.000E9)', L.f('ntclCL2Fmt', 999995001) == '10.000E8', L.f('ntclCL2Fmt', 999995001))
C.end()
