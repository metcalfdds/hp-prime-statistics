"""Exercise the two PPL sources directly in the project's desktop harness.

Set HPKIT and put the folder containing ppl_run_v3e.py on PYTHONPATH.
The optional PPL_DIR environment variable points to the program folder.
"""
import os
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from ppl_run_v3e import Harness, KEY


ROOT = Path(os.environ.get("PPL_DIR", Path(__file__).resolve().parents[1]))


def lab(name, values, keys):
    h = Harness(str(ROOT / (name + "Lab_ChatGPT.txt")), strict=True, stale_keys=True)
    h.answer(values)
    for key in keys:
        h.press(KEY[key])
    return h


def test_euclid():
    for a, b in [(1, 1), (1000000, 1), (240, 46), (1071, 462), (462, 1071),
                 (89, 55), (514229, 832040), (832040, 514229)]:
        rows = []
        x, y = a, b
        while y:
            q, r = divmod(x, y)
            rows.append([x, y, q, r])
            x, y = y, r
        pages = [rows[i:i+6] for i in range(0, len(rows), 6)]
        keys = ["Right"] * (len(pages)-1) + ["Left"] * (len(pages)-1) + ["Esc"]
        h = lab("Euclid", [a, b], keys)
        g, s, t = h.call("nteuEUGCD")
        assert g == gcd(a, b) == a*s + b*t
        assert h.globals_["EUSteps"] == rows
        want_pages = pages + pages[-2::-1]
        assert len(h.pages) == len(want_pages)
        for screen, expected in zip(h.pages, want_pages):
            cells = [int(t.text) for t in screen.texts if 111 <= t.y <= 186]
            assert cells == [v for row in expected for v in row]
        if b == 1:
            assert h.pages[0].has("Modulo 1, every remainder is 0.")


def proper(n):
    return sum({k for i in range(1, isqrt(n)+1) if n % i == 0 for k in (i, n//i)}) - n


def test_classify():
    for n in [1, 6, 12, 28, 220, 284, 2097152, 33550336, 1000000000]:
        h = lab("Perfect", [n], ["Esc"])
        total = proper(n)
        assert h.call("ntpfPFSingle") == [n, total]
        text = [t.text for t in h.pages[-1].texts]
        kind = "Abundant" if total > n else "Deficient" if total < n else "Perfect"
        assert "Classification: " + kind in text
        assert "Exact gap  s(n) - n = " + str(total-n) in text
        if n == 2097152:
            assert "s(n)/n (rounded) = 1.000000" in text


def test_odd_scan():
    for lo, hi in [(3, 5), (1, 999), (1, 9999), (999901, 999999)]:
        h = lab("Perfect", [lo, hi], ["Esc"])
        assert h.call("ntpfPFOddScan") == 0
        sums = [(n, proper(n)) for n in range(lo, hi + 1, 2)]
        gaps = [(abs(total - n), n) for n, total in sums]
        gap, first = min(gaps)
        _, relative = min((Fraction(g, n), n) for g, n in gaps)
        assert h.pages[-1].has(f"Smallest: {gap} at n = {first}")
        assert h.pages[-1].has(f"Smallest gap/n at n = {relative}")
        assert h.globals_["PFData"].rows == [[n, s, s-n] for n, s in sums]


if __name__ == "__main__":
    test_euclid()
    test_classify()
    test_odd_scan()
    print("Euclid and Perfect PPL checks passed (8 GCD, 9 classification, 4 odd scans).")
