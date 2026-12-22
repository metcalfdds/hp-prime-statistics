"""kit_number.py -- what the standard tests of the Math Labs share: number theory worked out apart from the programs, and one runner call."""
from kit_lab import *
import random
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\0\0'
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return s
def primes(n): return [i for i, f in enumerate(sieve(n)) if f]
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divs(n): return sorted({d for i in range(1, int(n ** .5) + 1) if n % i == 0 for d in (i, n // i)})
def has(r, *w): t = ' | '.join(' '.join(txt(r, i)) for i in pages(r)); return all(x in t for x in w)
def page(r, w): return next((txt(r, i) for i in pages(r) if any(w in t for t in txt(r, i))), [])
NUMS = lambda lo, hi: [lo - 1, hi + 1, -5, .5, lo + .5, 1e7, 1E99, 0 if lo > 0 else -1]
def asks(L, name, open_, lo, hi, words, back, even=False, taken=None):
    "one field for a whole number from lo to hi: every unusual number is refused in words and asked again; the ends are taken"
    bad = NUMS(lo, hi) + ([lo + 1, hi - 1] if even else [])
    for v in [x for x in bad if x != int(x) or x < lo or x > hi or (even and x % 2)]:
        r = L.run(open_ + [F(v), CANCEL] + back, tmax=20); C.ok('%s: %s is refused in words, and asked again' % (name, '{:,}'.format(v)), not r.err and not r.left and len(r.msgs) == 1 and all(w in r.msgs[0] for w in words), (r.msgs or [r.err])[0])
    r = L.run(open_ + [F([4, 6])] + (taken or back), tmax=20); C.ok('%s: a list is not taken by the number field' % name, not r.err and r.msgs[:1] == ['(field refused a list)'], r.err or '')
def layout(L):
    C.ok('no text past an edge or on another text in %d sessions' % L.n, not L.lay, dict(list(L.lay.items())[:3]))
