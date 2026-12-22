"""test_PerfectNumberLab.py -- the four-point standard (verify/standard/README.md) for PerfectNumberLab_Claude. Reference: divisors and sums in Python."""
from kit_number import *
import statistics as ST
L = Lab('math-theory-claude/PerfectNumberLab_Claude.txt', 'PERFECTNUMBERLAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(7)]
sg = lambda n: sum(divs(n)); S_ = [0] + [sg(n) for n in range(1, 10001)]
random.seed(7)
for n in [1, 2, 3, 6, 12, 28, 945, 496, 8128, 5040, 8192, 65536, 67108864, 99999989, 33550336, 73513440, 99999999, 100000000] + [random.randint(2, 10 ** 8) for _ in range(6)]:
    D = divs(n); r = L.run(GO + [P(1), S(1), F(n)] + END, tmax=30); t = last(r); a = sum(D) - n; T_ = ' '.join(t); kind = 'PERFECT' if a == n else 'ABUNDANT' if a > n else 'DEFICIENT'; m = re.search(r'add up to ([\d,]+) \((.+?)\)', T_)
    q = sum(D) / n; z = round(q); w = fx(q, 3) + ' times n' if q == z or half(q, 3) != z else 'just %s %sn' % ('under' if q < z else 'over', '' if z == 1 else z)
    good = not r.err and kind in t and [int(x) for x in r.G['PN_DIVS']] == D and m and m[1] == fx(sum(D), 0) and m[2] == w
    if a != n and n > 1: good = good and 'add up to %s %s than n.' % (fx(abs(a - n), 0), 'more' if a > n else 'less') in T_
    C.ok('One Number, %s: %d divisors, their sum, %s, and a ratio that says the same' % (fx(n, 0), len(D), kind.lower()), good, m and m[0])
r = L.run(GO + [P(1), S(1), F(5040), K(2), K(12), K(12)] + END); got = {z for i in pages(r)[2:] for z in txt(r, i)}; C.ok('5,040: all 59 smaller divisors are on its two pages, turned by Up and Down', all(fx(d, 0) in got for d in divs(5040)[:-1]) and any('page 2 of 2' in z for z in got))
r = L.run(GO + [P(1), S(1), F(1), S(2), S(1), F(100000000), S(3), S(4)] + END, tmax=30); C.ok('n-1 at 1 and n+1 at 100,000,000 stay; Perfect there says that the next one is past the limit', not r.err and any('8,589,869,056' in m for m in r.msgs) and r.G['PN_N'] == 100000000)
r = L.run(GO + [P(1), S(1), F(1)] + [S(4)] * 5 + END, tmax=30); C.ok('Perfect goes to 6, 28, 496, 8,128 and 33,550,336', [x for x in (6, 28, 496, 8128, 33550336) if any('One Number: n = ' + fx(x, 0) in txt(r, i) for i in pages(r))] == [6, 28, 496, 8128, 33550336])
asks(L, 'One Number', GO + [P(1), S(1)], 1, 100000000, ['whole number from 1 to 100,000,000'], END)
for N in (10, 11, 100, 945, 5000, 10000):
    r = L.run(GO + [P(2), S(4), F(N), S(2), S(3)] + END, tmax=60); pg = pages(r); A = [' '.join(txt(r, i)) for i in pg][-3:]; ab = [n for n in range(1, N + 1) if S_[n] > 2 * n]; pf = [n for n in range(1, N + 1) if S_[n] == 2 * n]; R = [S_[n] / n for n in range(1, N + 1)]
    w = ['%s deficient, %d perfect, %s abundant.' % (fx(N - len(ab) - len(pf), 0), len(pf), fx(len(ab), 0)), 'Mean %s  Median %s  SD %s' % (fx(ST.mean(R), 3), fx(ST.median(R), 3), fx(ST.stdev(R), 3)), 'Up to %s: %s%% abundant.' % (fx(N, 0), fx(100 * len(ab) / N, 1))]
    odd = [n for n in ab if n % 2]; w0 = 'Odd abundant: %d (the first is 945).' % len(odd) if odd else 'No odd abundant numbers yet (the first is 945).'
    C.ok('Classify 1 to %s: the three counts, the perfect numbers, the odd ones, the mean, median and SD, the proportion' % fx(N, 0), not r.err and w[0] in A[0] and w0 in A[0] and ', '.join(fx(x, 0) for x in pf) in A[0] and w[1] in A[1] and w[2] in A[2], (w, A[1][:90]))
asks(L, 'Classify', GO + [P(2), S(4)], 10, 10000, ['whole number from 10 to 10,000'], END)
r = L.run(GO + [P(3), S(2)] + END); A = ' '.join(' '.join(txt(r, i)) for i in pages(r)); good = not r.err
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    m = 2 ** p - 1; f = min(factor(m)); good = good and fx(m, 0) in A and (f < m and 'No: %s x %s' % (fx(f, 0), fx(m // f, 0)) in A or f == m and (fx(2 ** (p - 1) * m, 0) in A or 'about %.3f x 10^%d' % (2 ** (p - 1) * m / 10 ** (len(str(2 ** (p - 1) * m)) - 1), len(str(2 ** (p - 1) * m)) - 1) in A))
C.ok('Euclid and Mersenne: all 11 rows, the factors, and the perfect numbers', good)
C.ok('the pattern page: 28 = 1 + 27, 496 and 8,128 as sums of odd cubes, and the binary forms', [bin(n)[2:] in A for n in (6, 28, 496, 8128)] == [True] * 4 and [sum((2 * i + 1) ** 3 for i in range(k)) for k in (2, 4, 8)] == [28, 496, 8128])
am = [(a, S_[a] - a) for a in range(2, 10001) if S_[a] - a > a and sg(S_[a] - a) - (S_[a] - a) == a]
for N in (10, 219, 220, 1184, 5000, 6232, 10000):
    r = L.run(GO + [P(4), S(1), F(N)] + END, tmax=60); q = [x for x in am if x[0] <= N]; t = ' '.join(last(r))
    C.ok('Amicable Pairs up to %s: %d' % (fx(N, 0), len(q)), not r.err and 'Pairs found: %d' % len(q) in t and all('%s and %s' % (fx(a, 0), fx(b, 0)) in t for a, b in q) and (q != [] or 'None up to' in t))
asks(L, 'Amicable Pairs', GO + [P(4), S(1)], 10, 10000, ['whole number from 10 to 10,000'], END)
def chain(n):
    c = [n]
    while 1:
        if c[-1] == 1: return c, 1, 0
        x = sg(c[-1]) - c[-1]; h = x in c and c.index(x) + 1; c.append(x)
        if h: return c, 2, len(c) - h
        if x > 10 ** 9: return c, 3, 0
        if len(c) > 80: return c, 4, 0
for n in (2, 4, 6, 25, 95, 220, 284, 562, 12496, 14316, 276, 138, 30, 1000000, 999983, 562, 9999):
    c, o, y = chain(n); r = L.run(GO + [P(5), S(1), F(n), S(2)] + END, tmax=60); t = ' '.join(last(r)); st = lambda k: '%d step%s' % (k, '' if k == 1 else 's')
    w = {1: 'Reaches 1 after %s.' % st(len(c) - 1), 3: 'Passed 1,000,000,000 at step %d. Stopped.' % (len(c) - 1), 4: 'Still going after 80 steps. Stopped.'}.get(o) or (y == 1 and (len(c) == 2 and '%s is perfect, so it makes itself.' % fx(n, 0) or 'Reaches the perfect number %s in %s.' % (fx(c[-1], 0), st(len(c) - 2))) or y == 2 and 'Joins the amicable pair ' or 'Goes around in a loop of %d numbers.' % y)
    C.ok('Aliquot chain from %s: %d numbers, "%s"' % (fx(n, 0), len(c), w), not r.err and [int(x) for x in r.G['PN_CHAIN']] == c and w in t, t[:120])
asks(L, 'Aliquot Chains', GO + [P(5), S(1)], 2, 1000000, ['whole number from 2 to 1,000,000'], END)
H = lambda i: L.run(GO + [P(i), S(5), K(4)] + END, tmax=60)
C.ok('the reasons for the limits are in the help of the screen where they act', has(H(1), 'n stops at 100,000,000: a larger one takes too long.') and has(H(2), 'A list on the calculator holds 10,000 numbers at most.', 'it divides by N - 1') and has(H(5), '1,000,000,000, or after 80 steps: more would be slow.'))
r = L.run(GO + [P(6)] + [S(2)] * 8 + END); R = [S_[n] / n for n in range(1, 10001)]; C.ok('the numbers quoted in About: 7,508, 4, 2,488 (24.9%), 23 odd, mean 1.644, median 1.527, SD 0.545', not r.err and has(r, '7,508 deficient', '2,488 abundant (24.9%)', '23 up to', 'mean 1.644', 'median 1.527, SD 0.545') and (fx(ST.mean(R), 3), fx(ST.median(R), 3), fx(ST.stdev(R), 3)) == ('1.644', '1.527', '0.545') and sum(S_[n] > 2 * n for n in range(1, 10001)) == 2488)
layout(L); C.end()
