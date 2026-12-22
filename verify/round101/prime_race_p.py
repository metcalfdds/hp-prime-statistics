#!/usr/bin/env python3
"""prime_race_p.py -- round 101 (21 Dec 2026): is there an N, from 100 to 100,000 (the range PrimeRaceLab_Claude takes),
for which its Last-Digit Test (primes ending in 1, 3, 7 and 9, df 3) or its Test Mod 4 (odd primes, 4k+1 and 4k+3, df 1)
gives p < 0.05, so that the screen would show the red line "p < 0.05: evidence against equal proportions."?
It prints the first five such N for each test (none), and the counts at 100,000, which are the screen's.
  python3 verify/round101/prime_race_p.py   (needs SciPy)
"""
from scipy.stats import chi2
M = 100000
sieve = bytearray([1]) * (M + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(M ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
c10 = {1: 0, 3: 0, 7: 0, 9: 0}
c4 = {1: 0, 3: 0}
hits10, hits4 = [], []
for n in range(2, M + 1):
    if sieve[n]:
        if n % 10 in c10:
            c10[n % 10] += 1
        if n > 2:
            c4[n % 4] += 1
    if n >= 100:
        t = sum(c10.values()); e = t / 4
        x = sum((v - e) ** 2 / e for v in c10.values()); p = chi2.sf(x, 3)
        if p < 0.05 and len(hits10) < 5:
            hits10.append((n, dict(c10), round(x, 3), round(p, 4)))
        t4 = sum(c4.values()); e4 = t4 / 2
        x4 = sum((v - e4) ** 2 / e4 for v in c4.values()); p4 = chi2.sf(x4, 1)
        if p4 < 0.05 and len(hits4) < 5:
            hits4.append((n, dict(c4), round(x4, 3), round(p4, 4)))
print('last digit:', hits10)
print('mod 4:', hits4)
print('at 100,000:', c10, c4)
