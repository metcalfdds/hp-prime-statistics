"""test_GoldbachLab.py -- the four-point standard (verify/standard/README.md) for GoldbachLab_Claude. Reference: a sieve and long integrals in Python."""
from kit_number import *
L = Lab('math-theory-claude/GoldbachLab_Claude.txt', 'GOLDBACHLAB_CLAUDE'); s = sieve(20000); PR = primes(20000)
pairs = lambda n: [p for p in PR if p <= n // 2 and s[n - p]]
def fac(n):
    r = 1.
    for p in factor(n):
        if p > 2: r *= (p - 1) / (p - 2)
    return r
def integral(n, k=2000):
    a, b = math.log(2), math.log(n / 2)
    if b <= a: return 0
    h = (b - a) / k; return 2 * h / 3 * sum((1 if i in (0, k) else 4 if i % 2 else 2) * math.exp(a + i * h) / ((a + i * h) * math.log(n - math.exp(a + i * h))) for i in range(k + 1))
def est(n): return .660161815847 * fac(n) * integral(n)
GO = [K(30)]; END = [K(4), P(5)]
r = L.run(GO + [P(5)]); C.ok('the table of primes made at the first start: all 20,000 flags', [int(x) for x in r.G['GDBFLAG']] == [s[2 * k + 1] for k in range(10000)] and not r.err)
for k in ('GDBFLAG', 'GDBODD'): L.G0[k] = L.p.G[k]          # the table stays in the calculator after the first start, and here too
one = lambda n: L.run(GO + [P(1), S(1), F(n)] + END)
random.seed(5)
for n in [4, 6, 8, 10, 12, 128, 1890, 2048, 19998, 20000] + [2 * random.randint(50, 9999) for _ in range(12)]:
    r = one(n); q = pairs(n); t = last(r); e = est(n) if n > 4 else 0
    w = ['%s is a sum of two primes in %s way%s.' % (fx(n, 0), fx(len(q), 0), '' if len(q) == 1 else 's')]
    good = not r.err and w[0] in t and r.G['GL_COUNT'] == len(q) and [int(x) for x in r.G['GL_PAIRS']] == q and any('First: %s + %s' % (fx(q[0], 0), fx(n - q[0], 0)) in z for z in t)
    if n > 4:
        m = re.search(r'about ([\d.]+)\.  Found / expected = ([\d.]+)', ' '.join(t)); good = good and m and abs(float(m[1]) / e - 1) < 6e-4 and abs(float(m[2]) - len(q) / e) < .00501 and abs(len(q) / float(m[1]) - float(m[2])) < .0056
        w.append(m and m[0])
    else: good = good and any('starts at n = 6' in z for z in t)
    C.ok('One Even Number, %s: %d pairs, the first, the number expected, and the ratio that the two shown numbers give' % (fx(n, 0), len(q)), good, w)
asks(L, 'One Even Number', GO + [P(1), S(1)], 4, 20000, ['even number from 4 to 20,000'], END, True)
r = L.run(GO + [P(1), S(1), F(4), S(2), K(7), S(1), F(20000), S(3)] + END); C.ok('n-2 at 4 and n+2 at 20,000 stay at the ends', r.G['GL_N'] == 20000 and not r.err)
r = L.run(GO + [P(1), S(1), F(1890), S(4)] + [S(2)] * 5 + [S(1), S(6)] + END); got = [z for i in pages(r) for z in txt(r, i) if re.match(r'\d+\.  ', z)]; q = pairs(1890)
C.ok('Pairs of 1,890: all 91 are listed, right, on 4 pages', set(got) == {'%d.  %s + %s' % (i + 1, fx(p, 0), fx(1890 - p, 0)) for i, p in enumerate(q)} and has(r, 'page 4 of 4'))
for n in (4, 6, 100, 98):
    np_ = len([p for p in PR if p <= n // 2]); r = L.run(GO + [P(2), F(n)] + [S(1)] * np_ + END); t = last(r); q = pairs(n)
    C.ok('Try Each Prime, %d, one at a time: %d tries, %d pairs, and the first' % (n, np_, len(q)), not r.err and any('has %d Goldbach pair' % len(q) in z for z in t) and any('The first was %d + %d.' % (q[0], n - q[0]) in z for z in t) and any('Primes tried: %d of %d' % (np_, np_) in z for z in t), t[:3])
for n in (3000, 20000):
    r = L.run(GO + [P(2), F(n), S(2)] + END, tmax=100); 
    C.ok('Try Each Prime, %s, Run, then a key: it stops with no error' % fx(n, 0), not r.err)
asks(L, 'Try Each Prime', GO + [P(2)], 4, 20000, ['even number from 4 to 20,000'], [P(5)], True, END)
def comet(lo, hi): return L.run(GO + [P(3), F(lo, hi), S(2)] + END)
EST = {}
for lo, hi in ((4, 4), (4, 6), (6, 6), (6, 8), (100, 100), (4, 2000), (4998, 5000), (4, 5000), (1000, 3000)):
    r = comet(lo, hi); N = list(range(lo, hi + 1, 2)); c = {n: len(pairs(n)) for n in N}; a, b = txt(r, pages(r)[-2]), last(r); mx = max(c.values()); mn = min(c.values())
    at = next(n for n in N if c[n] == mx); la = [n for n in N if c[n] == mn][-1]; good = not r.err and [int(x) for x in r.G['GL_COUNTS']] == [c[n] for n in N]
    good = good and 'Most: %d pairs, at %s.  Fewest: %d, last at %s.' % (mx, fx(at, 0), mn, fx(la, 0)) in a
    R = [c[n] / est(n) for n in N if n >= 6 and n >= (lo + hi) / 2]
    if R: w = 'Found / expected, right half: mean %s (%s to %s)' % tuple(fx(x, 2) for x in (sum(R) / len(R), min(R), max(R)))
    else: w = 'The formula starts at n = 6.'
    C.ok('The Goldbach Comet, %s to %s: every count, the most, the fewest, and the ratios' % (fx(lo, 0), fx(hi, 0)), good and w in b, w)
C.ok('no ratio from 6 to 5,000 passes 1.6, the top of the Ratio picture', max(len(pairs(n)) / est(n) for n in range(6, 1200, 2)) < 1.6 and max(len(pairs(n)) / est(n) for n in range(1200, 5001, 22)) < 1.6)
for lo, hi in ((3, 100), (4, 5002), (100, 98), (4.5, 100), (4, 99), (-4, 100), (0, 0), (1E9, 1E10)):
    r = L.run(GO + [P(3), F(lo, hi), CANCEL, P(5)]); C.ok('The Comet from %s to %s: refused in words, and asked again' % (lo, hi), not r.err and len(r.msgs) == 1 and 'even numbers from 4 to 5,000, with From no larger than To' in r.msgs[0])
r = L.run(GO + [P(3), F(4, 100), S(3), CANCEL] + END); C.ok('Cancel at New keeps the comet that is there', not r.err and has(r, '4 to 100: all 49 even numbers have a pair.'))
r = L.run(GO + [P(1), S(5), K(4), K(4), P(2), F(100), S(5), K(4), K(4), P(3), F(4, 100), S(5), K(4), K(4), P(4), S(2), S(2), S(2), S(2), S(2), S(2), S(1), K(4), P(5)])
C.ok('the choices are explained in the help: why 20,000 and 5,000, why the right half, what Run skips', has(r, "The Lab's table of primes ends at 20,000.", 'New: a range from 4 to 5,000; more would be slow.', 'are for the right half: the formula is for large n.', 'For a large n, Run shows only some of its tries.') and not r.err)
C.ok('numbers quoted on the help and About pages: 100 has 6 pairs, 1,000 has 28, 126 has 10, 128 has 3, 210 has 19; only 4, 6, 8 and 12 have one pair up to 2,000; 91 at 1,890', [len(pairs(n)) for n in (100, 1000, 126, 128, 210, 1890)] == [6, 28, 10, 3, 19, 91] and [n for n in range(4, 2001, 2) if len(pairs(n)) == 1] == [4, 6, 8, 12])
layout(L); C.end()
