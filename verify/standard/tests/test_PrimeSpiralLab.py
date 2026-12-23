"""test_PrimeSpiralLab.py -- the four-point standard (verify/standard/README.md) for PrimeSpiralLab_Claude. Reference: primes, sums, products and a spiral walked cell by cell in Python."""
from kit_number import *
import statistics as ST
L = Lab('math-theory-claude/PrimeSpiralLab_Claude.txt', 'PRIMESPIRALLAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(5)]; s = sieve(1050000); B = primes(10000)
def isp(n):
    if n < 2: return False
    if n < len(s): return bool(s[n])
    return all(n % p for p in B if p * p <= n)
START = lambda v: [S(1), P(1), F(v)]
def zoom(k): return [S(2)] * k
SIDE = {0: 99, 1: 49, 2: 7, 3: 199}
for st in (1, 2, 3, 41, 1000, 19610, 999999, 1000000):
    for z in (0, 1, 2, 3):
        r = L.run(GO + [P(1)] + START(st) + zoom(z) + [S(3)] + END, tmax=40); n = SIDE[z]; q = sum(isp(v) for v in range(st, st + n * n)); dg = sum(isp(st + k * k + k) for k in range(n)); t = ' '.join(last(r)); G = r.G
        ok = not r.err and (G['PS_START'], G['PS_SIDE'], G['PS_COUNT'], G['PS_DIAG']) == (st, n, q, dg)
        if n != 7: od = sum(isp(v) for v in range(st, st + n * n) if v % 2); on = sum(1 for v in range(st, st + n * n) if v % 2); ok = ok and all(w in t for w in ('%s dots' % fx(q, 0), fx(100 * q / n / n, 1) + '% of all', fx(100 * od / on, 1) + '% of the odd', '%d of %d have a dot' % (dg, n)))
        else: ok = ok and 'among the 7 red ones: %d' % dg in t and all(str(v) in t for v in range(st, st + 49))
        if z == 0 or not ok: C.ok('Ulam Spiral from %s, %d x %d (and the other three sizes): %d primes, %d on the diagonal' % (fx(st, 0), n, n, q, dg), ok, '' if ok else (z, G['PS_COUNT'], q, G['PS_DIAG'], dg))
        else: C.ok('  the same start, %d x %d' % (n, n), ok)
r = L.run(GO + [P(1)] + START(1) + [K(7), K(12)] + START(1000000) + [K(8), K(2)] + END, tmax=40); C.ok('Left at 1 and Right at 1,000,000 stay at the ends', r.G['PS_START'] == 1000000 and not r.err)
asks(L, 'Ulam Spiral', GO + [P(1), S(1), P(1)], 1, 1000000, ['whole number from 1 to 1,000,000'], END)
for m in (1, 2):
    x = [L.run(GO + [P(1)] + START(1000) + [S(4)] * m + END, seed=i).G['PS_COUNT'] for i in range(1, 31)]; q = sum(isp(v) for v in range(1000, 1000 + 99 * 99)); C.ok('random dots, kind %d: about as many as the primes, 30 pictures (mean %.0f for %d)' % (m, ST.mean(x), q), abs(ST.mean(x) - q) < 4 * ST.stdev(x) / 30 ** .5 + 1)
# ---- formulas ----
def leg(d, p): return 1 if pow(d, (p - 1) // 2, p) == 1 else -1
B2 = [p for p in B if p <= 2000]
def con(a, b, c):
    r = 1.
    for p in B2: w = sum((a * n * n + b * n + c) % p == 0 for n in range(p)); r *= (1 - w / p) / (1 - 1 / p)
    return r
FO = [((1, 1, 41), 1), ((2, 0, 29), 2), ((1, 0, 1), 3), ((4, 170, 1847), 4), ((1, 1, 17), 5), ((1, 0, 0), 6), ((100, 0, 1), 6), ((1, -10000, 41), 6), ((3, -1, -1000), 6), ((1, 0, -1000000), 6), ((2, 2, 2), 6), ((100, 10000, 1000000), 6)]
FO += [((1, 2, 1), 6), ((1, -1, -30), 6), ((4, 4, 1), 6), ((2, 0, -2), 6), ((6, 1, -1), 6), ((1, 1, 0), 6), ((1, 0, -1), 6), ((2, 7, 3), 6), ((6, -5, 1), 6), ((1, 3, 1), 6)]        # round 126: these factor, but for the last
for (a, b, c), k in FO:
    sq = b * b - 4 * a * c; sq = sq >= 0 and math.isqrt(sq) ** 2 == sq        # a product of two linear formulas: no prediction
    for kN in ((10, 500, 1000) if (a, b, c) in ((1, 1, 41), (3, -1, -1000)) else (500,)):
        ev = GO + [P(2), S(2), F(kN), S(1), P(k)] + ([F(a, b, c)] if k == 6 else []) + END; r = L.run(ev, tmax=60); V = [a * n * n + b * n + c for n in range(kN)]; ob = sum(map(isp, V)); e = sum(min(1, 1 / math.log(v)) for v in V if v > 1); h = con(a, b, c); va = sum(1 / math.log(v) * (1 - 1 / math.log(v)) for v in V if v > 2); t = ' '.join(last(r)); m = re.search(r'about ([\d,.]+)\.  Found / that = ([\d.]+)', t)
        ok = not r.err and '%s of the %s values are prime (%s%%).' % (fx(ob, 0), fx(kN, 0), fx(100 * ob / kN, 1)) in t and tuple(r.G['PS_POLY']) == (a, b, c) and abs(r.G['PS_HLC'] - (0 if sq else h)) < 1e-8
        if sq: C.ok('%d n^2 + %d n + %d factors: %d primes, 4 at most, and no prediction' % (a, b, c, ob), ok and ob <= 4 and ('It factors: 4 primes at most, no prediction.' in t and 'predicts' not in t and 'Green' not in t or 'none can be prime' in t), t[:330]); continue
        if e > 0: v = float(m[1].replace(',', '')); ok = ok and abs(v - e) < .051 and abs(float(m[2]) - ob / e) < .00501 and abs(ob / v - float(m[2])) < .0056 and 'predicts about %s%s.' % (fx(h * e, 1), ' (n too small)' if h * e > kN else '') in t
        else: ok = ok and 'none can be prime' in t
        C.ok('%d n^2 + %d n + %d, %d values: %d primes, %s expected, constant %.4f, and a ratio that the shown numbers give' % (a, b, c, kN, ob, m and m[1], h), ok, '' if ok else (t[:330], r.G['PS_HLC'], ob, e))
r = L.run(GO + [P(2), S(2), F(1000), S(1), P(6), F(100, 10000, 1000000), S(3)] + [S(4)] * 3 + END, tmax=60); C.ok('a formula whose answers would pass 100,000,000 gets fewer values, and a box says so', len(r.msgs) == 1 and 'this formula gets 947 values, not 1,000' in r.msgs[0] and not r.err and 100 * 946 ** 2 + 10000 * 946 + 10 ** 6 < 10 ** 8 <= 100 * 947 ** 2 + 10000 * 947 + 10 ** 6, r.msgs)
r = L.run(GO + [P(2), S(1), P(6), F(100, 10000, 1000000), S(2), F(1000)] + END, tmax=60); C.ok('Values past that limit: refused, with the most it takes', any('For this formula use at most 947 values' in m for m in r.msgs), r.msgs)
asks(L, 'Values', GO + [P(2), S(2)], 10, 1000, ['whole number from 10 to 1,000'], END)
for f in ((0, 1, 1), (101, 1, 1), (1.5, 1, 1), (1, 10001, 1), (1, .5, 1), (1, -10001, 0), (1, 1, 1000001), (1, 1, -1000001), (-1, 1, 41)):
    r = L.run(GO + [P(2), S(1), P(6), F(*f), CANCEL] + END); C.ok('Your own formula %s: refused in words, and asked again' % (f,), not r.err and len(r.msgs) == 1 and 'a 1 to 100, b -10,000 to 10,000, c -1,000,000 to 1,000,000' in r.msgs[0] and tuple(r.G['PS_POLY']) == (1, 1, 41))
r = L.run(GO + [P(2), S(1), P(6), F(1, -1, -30), S(2), F(60), S(3), S(4)] + END); A = {z for i in pages(r)[-2:] for z in txt(r, i)}; good = True
for n in range(60):
    v = n * n - n - 30; f = min(factor(v)) if v > 1 else 0; w = '%d: %s%s' % (n, ('-' if v < 0 else '') + fx(abs(v), 0), '' if v < 2 or f == v else ' (%d)' % f); good = good and w in A
C.ok('the list of n^2 - n - 30: 60 values, below 0 too, each with the smallest number that divides it', good and not r.err)
# ---- the test ----
def chi(st, n):
    x = y = 0; d = [(1, 0), (0, 1), (-1, 0), (0, -1)]; k = run = 1; cells = {(0, 0): st}; v = st; di = 0
    while v < st + n * n - 1:
        for _ in range(2):
            for _ in range(run):
                if v == st + n * n - 1: break
                v += 1; x += d[di][0]; y += d[di][1]; cells[x, y] = v
            di = (di + 1) % 4
        run += 1
    odd = {k: v for k, v in cells.items() if v % 2}; pr = {k for k, v in odd.items() if isp(v)}; de = len(pr) / len(odd); tot = 0
    for g in (lambda c: c[0] - c[1], lambda c: c[0] + c[1]):
        a = {}; b = {}
        for c in odd: a[g(c)] = a.get(g(c), 0) + 1
        for c in pr: b[g(c)] = b.get(g(c), 0) + 1
        tot += sum((b.get(i, 0) - de * a[i]) ** 2 / (de * a[i]) for i in a)
    return len(pr), tot
for st, n, rp in ((1, 49, 10), (1, 49, 25), (2, 49, 25), (41, 49, 25), (19610, 49, 25), (1000000, 49, 11), (1, 99, 10)):
    r = L.run(GO + [P(1)] + START(st) + [K(4), P(3), S(3), F(rp)] + ([S(4)] if n == 99 else []) + [S(1)] + END, tmax=60); k, x = chi(st, n); t = ' '.join(last(r)); Z = r.G['PS_SIMS']; hi = sum(z >= r.G['PS_CHI'] for z in Z); w = 'with %s odd primes. Chi-square: real %s.  Random: mean %s, SD %s As uneven as the real one: %d of %d random spirals (p = %s).' % (fx(k, 0), fx(x, 1), fx(ST.mean(Z), 1), fx(ST.stdev(Z), 1), hi, rp, fx((hi + 1) / (rp + 1), 3))
    C.ok('Real vs Random from %s, %d x %d, %d random spirals: chi-square %s against a walk of every cell; the mean, SD, count and p' % (fx(st, 0), n, n, rp, fx(x, 1)), not r.err and w in t and len(Z) == rp and abs(r.G['PS_CHI'] - x) < 1e-6 * x, '' if w in t else (w, t[:300]))
asks(L, 'Real vs Random, Reps', GO + [P(3), S(3)], 10, 200, ['whole number from 10 to 200'], END); asks(L, 'Real vs Random, Start', GO + [P(3), S(2)], 1, 1000000, ['whole number from 1 to 1,000,000'], END)
H = lambda i: L.run(GO + [P(i), S(5), K(4)] + END)
C.ok('the reasons are in the help: the primes used, values below 2, the limit of the answers, z, p', has(H(2), 'with the primes below 2,000. A value below 2 is no prime.', 'stay below 100,000,000 (larger ones take too long).', 'seldom gives more than 2') and has(H(3), 'uneven + 1) / (all of them + 1)') and has(L.run(GO + [P(3)] + END), 'More random spirals, or 99 x 99, take longer.'))
layout(L); C.end()
