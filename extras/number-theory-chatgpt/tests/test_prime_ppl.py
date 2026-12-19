"""Check actual PPL source in the repository's desktop harness.

Set HPKIT to the hp-prime-kit checkout and PYTHONPATH to the directory
containing ppl_run_v3e.py. Assumes ../*.txt relative to this file.
"""
from bisect import bisect_right
from math import isclose, isqrt, log
from pathlib import Path

from ppl_run_v3e import Harness, KEY


SOURCE = Path(__file__).resolve().parents[1]
REFERENCE = [n for n in range(2, 50001)
             if all(n % d for d in range(2, isqrt(n)+1))]
PRIME_SET = set(REFERENCE)
TWIN_ENDS = [p for p in REFERENCE if p-2 in PRIME_SET]


def goldbach(n):
    return [[p, n-p] for p in range(2, n//2+1)
            if p in PRIME_SET and n-p in PRIME_SET]


def setup(name):
    return Harness(str(SOURCE / (name + "Lab_ChatGPT.txt")), strict=True)


def test_sieves():
    for name,prefix in [("Goldbach","ntgbGB"),("TwinPrime","nttwTP"),("Prime","ntprPL")]:
        h = setup(name)
        for n in (10, 10000, 10001, 10002, 10007, 20003, 50000):
            primes = h.execute(f"{prefix}Sieve({n})")
            assert primes == REFERENCE[:bisect_right(REFERENCE, n)], (name, n)
        print(name, "passed seven direct sieve checks")


def test_sampled_counts():
    for name in ("Prime", "TwinPrime"):
        twin = name == "TwinPrime"
        for n in ((3,10,100,102,10001,50000) if twin else (10,201,202,10000,10001,50000)):
            h = setup(name)
            h.answer([n])
            h.press(KEY['Enter'])
            h.call(name+"Lab_ChatGPT")
            mat = h.execute("TPData" if twin else "PLData").rows
            xs = [row[0] for row in mat]
            assert len(xs) == (min(n,101) if twin else min(n-1,201))
            assert sorted(set(xs)) == xs and xs[0] == (1 if twin else 2) and xs[-1] == n
            for x, a, b in mat:
                assert (b if twin else a) == bisect_right(REFERENCE, x)
                if twin:
                    assert a == bisect_right(TWIN_ENDS, x)
                else:
                    assert isclose(b, x/log(x), rel_tol=1e-10)
            primes = REFERENCE[:bisect_right(REFERENCE,n)]
            if twin:
                assert h.execute("TPPairs") == [[v-2, v] for v in TWIN_ENDS if v<=n]
                assert h.execute("TPGaps") == [b-a for a,b in zip(primes,primes[1:])]
            else:
                assert h.execute("PLPrimes") == primes
            print(name, n, len(mat), "rows verified", mat[-1])


def test_goldbach():
    for n in (4,6,100,10000,10002,50000):
        h = setup("Goldbach")
        h.choose(1,3)
        h.answer([n])
        h.press(KEY['Enter'])
        h.call("GoldbachLab_ChatGPT")
        assert h.execute("GBPairs") == goldbach(n)
        print("Goldbach", n, len(h.execute("GBPairs")), "verified")
    for lo, hi in ((4,1002),(9998,10008),(49996,50000)):
        h = setup("Goldbach")
        h.choose(2,3)
        h.answer([lo,hi])
        h.press(KEY['Enter'])
        h.call("GoldbachLab_ChatGPT")
        assert h.execute("GBData").rows == [[n,len(goldbach(n))] for n in range(lo,hi+1,2)]
        print("Goldbach batch", lo, hi, "verified")


if __name__ == "__main__":
    test_sieves()
    test_sampled_counts()
    test_goldbach()
