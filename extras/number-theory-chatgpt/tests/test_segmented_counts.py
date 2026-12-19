"""Independent trial-division checks of Python translations of three PPL routines.

Run with python test_segmented_counts.py. No dependencies or calculator needed.
These checks exercise the algorithms. They do not compile HP Prime PPL.
"""
from bisect import bisect_right
from math import isqrt, log


def segmented_primes(limit):
    primes = [2]
    low = 3
    while low <= limit:
        length = min(5000, 1 + (limit - low) // 2)
        high = low + 2 * (length - 1)
        flags = [1] * length
        d = 3
        while d*d <= high:
            m = max(d*d, d * (1 + (low-1)//d))
            if m % 2 == 0:
                m += d
            while m <= high:
                assert m >= low and (m-low) % 2 == 0
                flags[(m-low)//2] = 0
                m += 2*d
            d += 2
        for i, flag in enumerate(flags):
            if flag:
                primes.append(low+2*i)
        low = high+2
    return primes


def pairs(n, primes):
    left, right = 0, len(primes)-1
    result = []
    while left <= right:
        value = primes[left]+primes[right]
        if value == n:
            result.append((primes[left], primes[right]))
        if value <= n:
            left += 1
        if value >= n:
            right -= 1
    return result


def sampled_counts(limit, primes, twins):
    start = 1 if twins else 2
    rows = min(101, limit) if twins else min(201, limit-1)
    results, gaps, tw = [], [], []
    n = 0
    for j in range(rows):
        x = start + ((limit-start)*j)//(rows-1)
        while n < len(primes) and primes[n] <= x:
            if twins and n:
                gap = primes[n]-primes[n-1]
                gaps.append(gap)
                if gap == 2:
                    tw.append((primes[n-1], primes[n]))
            n += 1
        results.append((x, len(tw), n) if twins else (x, n, x/log(x)))
    return results, gaps, tw


def test_lab_counts():
    prime = [n for n in range(2, 50001)
             if all(n % d for d in range(2, isqrt(n)+1))]
    assert len(prime) == 5133
    ps = set(prime)
    twin_ends = [p for p in prime if p-2 in ps]
    assert len(twin_ends) == 705
    endpoints = set(range(3, 205))
    for boundary in range(10000, 50001, 10000):
        endpoints.update(range(boundary-2, min(50000, boundary+7)+1))
    endpoints.update([223**2-1, 223**2, 223**2+1])
    for n in sorted(endpoints):
        p = segmented_primes(n)
        assert p == prime[:bisect_right(prime, n)]
        for tw in (False, True):
            if not tw and n < 10:
                continue
            matrix, gaps, twins = sampled_counts(n, p, tw)
            xs = [row[0] for row in matrix]
            assert xs == sorted(set(xs))
            assert xs[0] == (1 if tw else 2) and xs[-1] == n
            assert len(xs) == (min(101, n) if tw else min(201, n-1))
            if tw:
                assert gaps == [b-a for a, b in zip(p, p[1:])]
                assert twins == [(b-2, b) for b in twin_ends if b <= n]
            for x, a, b in matrix:
                assert (b if tw else a) == bisect_right(prime, x)
                if tw:
                    assert a == bisect_right(twin_ends, x)
        if n in (3,10,10000,10001,10002,50000):
            print('N',n,'primes',len(p),'twins',len(twins),'largest gap',
                  max(gaps),'after',p[gaps.index(max(gaps))])
    checked = 0
    for low, high in [(4,1002),(9002,10000),(10000,10998),
                      (19502,20500),(49002,50000)]:
        p = segmented_primes(high)
        for n in range(low, high+1, 2):
            ref = [(k,n-k) for k in range(2, n//2+1)
                   if k in ps and n-k in ps]
            assert pairs(n, p) == ref
            if n in (4,6,100,1000,10000,10002,20000,50000):
                assert pairs(n, segmented_primes(n)) == ref
                print('Goldbach',n,len(ref))
            checked += 1
    print('PASS',len(endpoints),'sieve endpoints and',checked,'batch entries')


if __name__ == '__main__':
    test_lab_counts()
