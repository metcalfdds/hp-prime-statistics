"""test_TwinPrimeLab.py -- the four-point standard (verify/standard/README.md) for TwinPrimeLab_Claude. Reference: primes, sums and long integrals in Python."""
from kit_number import *
import statistics as ST
L = Lab('math-theory-claude/TwinPrimeLab_Claude.txt', 'TWINPRIMELAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(6)]; s = sieve(100110); PR = primes(100000)
def hl(x, k=4000):
    if x <= 2: return 0.
    a, b = math.log(2), math.log(x); h = (b - a) / k; f = lambda u: math.exp(u) / u ** 2
    return 2 * .6601618158 * h / 3 * sum((1 if i in (0, k) else 4 if i % 2 else 2) * f(a + i * h) for i in range(k + 1))
for N in (10, 11, 13, 29, 37, 100, 101, 179, 1000, 9999, 100000):
    r = L.run(GO + [P(1), S(1), F(N), S(4), S(4), S(3), S(2), K(4), P(2), S(2), S(3), S(2), K(4), P(3), S(2), S(1)] + END, tmax=60); A = ' | '.join(' '.join(txt(r, i)) for i in pages(r)); Q = [p for p in PR if p <= N]; T_ = [p for p in Q if s[p + 2] and p + 2 <= N]
    C.ok('Twin Primes up to %s: %d primes, %d pairs, every pair' % (fx(N, 0), len(Q), len(T_)), not r.err and '%s primes and %s twin pairs up to %s.' % (fx(len(Q), 0), fx(len(T_), 0), fx(N, 0)) in A and [int(x) for x in r.G['TP_PAIRS']] == T_)
    e = hl(N); m = re.search(r'(\d[\d,]*) pairs found, about ([\d,.]+) predicted\. Found / predicted = (\d+\.\d+)', A); v = float(m[2].replace(',', '')) if m else 0
    C.ok('Count vs Prediction up to %s: %s predicted (%s); the ratio is the one that the two shown numbers give' % (fx(N, 0), m and m[2], fx(e, 3)), m and abs(v - e) < .002 + e * 2e-4 and abs(float(m[3]) - len(T_) / e) < .0011 and abs(len(T_) / v - float(m[3])) < .0011)
    G = [b - a for a, b in zip(Q[1:], Q[2:])]; c = {g: G.count(g) for g in set(G)}; top = max(c.values()); mo = sorted(g for g in c if c[g] == top); w = 'Most common gap%s: %s (%s)' % ('s' if len(mo) > 1 else '', ', '.join(map(str, mo[:-1])) + ' and %d' % mo[-1] if len(mo) > 1 else mo[0], fx(top, 0)); big = max(G)
    C.ok('Gaps up to %s: %s; mean %s, median %s, SD %s; the longest' % (fx(N, 0), w, fx(ST.mean(G), 1), fx(ST.median(G), 1), fx(ST.stdev(G), 1)), '%s gaps up to %s.  Mean %s  Median %s  SD %s' % (fx(len(G), 0), fx(N, 0), fx(ST.mean(G), 1), fx(ST.median(G), 1), fx(ST.stdev(G), 1)) in A and w in A and 'Longest gap: %d, after %s.' % (big, fx(Q[1:][G.index(big)], 0)) in A and all('%d: %s (%s%%)' % (g, fx(c.get(g, 0), 0), fx(100 * c.get(g, 0) / len(G), 1)) in A for g in range(2, big + 1, 2)), len(mo))
r = L.run(GO + [P(1), S(1), F(100000), S(4)] + END, tmax=60); C.ok('the last page of 100,000 ends with 99,989, 99,991', '99,989, 99,991' in last(r) and any('Page 38 of 38' in z for z in last(r)))
r = L.run(GO + [P(1), S(1), F(10000), K(12), K(8), K(2), K(7), K(4)] + END[1:]); C.ok('Down, Right, Up and Left stay on the pages', not r.err and any('Page 1 of 7' in z for z in last(r)))
C.ok('no ratio passes 1.5, the top of the Ratio picture, for x from 10 up', all(sum(1 for p in PR if p + 2 <= x and s[p + 2]) / hl(x, 200) < 1.5 for x in [10, 13, 14, 19, 20, 31, 43, 61, 73, 103, 200, 1000]))
for n in (1, 9, 10, 11, 100, 1101, 1151, 9999, 50000, 99901, 99999, 100000):
    r = L.run(GO + [P(4), S(1), F(n)] + END); g = min(99901, 10 * ((n - 1) // 10) + 1); q = [v for v in range(g, g + 100) if s[v]]; t2 = sum(s[v] and s[v + 2] for v in range(g, g + 98)); t = last(r); e = hl(g + 99) - hl(g - 1)
    C.ok('Number Grid for %s: %s to %s, %d primes, %d twin pair%s, about %s expected, and all 100 numbers' % (fx(n, 0), fx(g, 0), fx(g + 99, 0), len(q), t2, '' if t2 == 1 else 's', fx(e, 1)), not r.err and '%s to %s:  %d prime%s,  %d twin pair%s' % (fx(g, 0), fx(g + 99, 0), len(q), '' if len(q) == 1 else 's', t2, '' if t2 == 1 else 's') in t and any('about %s pairs here' % fx(e, 1) in z for z in t) and all((str(v) if v < 100000 else '100k') in t for v in range(g, g + 100)))
r = L.run(GO + [P(4), S(2), S(4), K(12), K(12), S(1), F(100000), S(3), S(4), K(2)] + END); C.ok('the grid stays from 1 to 100,000 whatever is pressed', not r.err and any(z.startswith('99,901 to 100,000') for z in last(r)))
for i, nm, k in ((1, 'Twin Primes up to N', 1), (2, 'Count vs Prediction', 1), (3, 'Gaps', 3)): asks(L, nm, GO + [P(i), S(k)], 10, 100000, ['whole number from 10 to 100,000'], END)
asks(L, 'Number Grid', GO + [P(4), S(1)], 1, 100000, ['whole number from 1 to 100,000'], END)
H = lambda i: L.run(GO + [P(i), S(5), K(4)] + END)
C.ok('the reasons are in the help: the limit of N, the gap from 2 to 3, the divisor of the SD, what the prediction is', has(H(1), '100,000: a list has no room for many more primes.') and has(H(2), 'It is not proven.') and has(H(3), 'The gap 2 to 3 is left out: all the others are even.', '(divisor: gaps - 1)'))
print('Round 127: the small faults of the Virtual Calculator check')
for g in (10001, 99901):
    r = L.run(GO + [P(4), S(1), F(g)] + END, tmax=60); V = r.screens[pages(r)[-1]][1]; N_ = [(i, z) for i, z in enumerate(V) if z[0] == 'T' and re.fullmatch(r'\d{5}', z[1])]
    q = [z[1] for i, z in N_ if any(b[0] == 'R' and b[1] < z[2] + tw(z[1], z[4]) - 1 and b[3] > z[2] and b[2] < z[3] + 9 and b[4] > z[3] + 2 for b in V[i + 1:])]; bg = lambda z: [b[6] for b in V if b[0] == 'R' and b[1] <= z[2] <= b[3] and b[2] <= z[3] <= b[4]][-1]
    C.ok('Number Grid from %d: no number loses its last digit to the next box, and the columns are shaded in turn' % g, len(N_) >= 99 and not q and all(bg(a[1]) != bg(b[1]) for a, b in zip(N_, N_[1:]) if a[1][3] == b[1][3]), (len(N_), q[:4]))
layout(L); C.end()
