"""Run the combined TwinPrime PPL in the desktop harness with device facts.

Compare the sieve output with independent trial division. Run this module
directly with HPKIT set and the project's tools directory on PYTHONPATH.
"""
from bisect import bisect_right
from collections import Counter
from math import isqrt, isclose
from pathlib import Path

from ppl_run_v3e import Harness, KEY, CANCEL
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)
import prime_facts_v1

prime_facts_v1.apply()
PROGRAM = Path(__file__).resolve().parents[1] / "programs" / "TwinPrimeLab_Combined.txt"
PRIMES = [n for n in range(2, 100001) if all(n % d for d in range(2, isqrt(n)+1))]
PRIME_SET = set(PRIMES)
ENDS = [v for v in PRIMES if v-2 in PRIME_SET]


def setup():
    return Harness(str(PROGRAM), strict=True, stale_keys=True, angle="deg", stall_limit=70)


def run_menu(h):
    result = h.call("TwinPrimeLab_Combined")
    assert not any(h.leftover()), h.leftover()
    assert not h.stale_skips and not h.cut_titles
    assert h.globals_["HAngle"] == 1
    return result


def test_exports():
    h = setup()
    for n in (3, 4, 5, 7, 10, 13, 100, 101, 102, 10000, 10001, 10002, 10007, 20003, 99991, 100000):
        h.call("jtp_TPSieve", n)
        primes = PRIMES[:bisect_right(PRIMES, n)]
        gaps = [b-a for a, b in zip(primes, primes[1:])]
        pairs = [[v-2, v] for v in ENDS if v <= n]
        freq = Counter(gaps[1:])
        assert h.execute("jtp_TP_N") == n
        assert h.execute("jtp_TP_Count") == len(pairs)
        assert h.execute("jtp_TP_Primes") == len(primes)
        assert h.execute("jtp_TP_MaxGap") == max(gaps)
        assert h.execute("jtp_TP_MaxAt") == primes[gaps.index(max(gaps))]
        assert h.execute("jtp_TP_Pairs") == pairs
        assert h.execute("jtp_TP_Gaps") == gaps
        hist = h.execute("jtp_TP_Hist")
        assert hist == [freq[k] for k in range(2, max(gaps)+1, 2)]
        assert sum(hist) == len(primes)-2
        mat = h.execute("jtp_TP_Data").rows
        assert len(mat) == min(101, n)
        xs = [row[0] for row in mat]
        assert xs == sorted(set(xs)) and xs[0] == 1 and xs[-1] == n
        for x, count, pc in mat:
            assert count == bisect_right(ENDS, x) and pc == bisect_right(PRIMES, x)
        for scale in (0, 1):
            assert h.call("jtp_TPChartX", n, scale, 77, 77) == n
    assert pairs[-1] == [99989, 99991]
    assert (len(primes), len(pairs), len(gaps), sum(hist)) == (9592, 1224, 9591, 9590)
    assert isclose(h.call("jtp_TPHL", 100000), 1248.7311757024224, rel_tol=1e-10)
    h.choose(3, 6)
    h.tap(65, 225)
    h.press(KEY["Esc"])
    assert run_menu(h) == 1224
    assert any(p.has("n=9,590  Mean 10.4  Median 8.0  Sample SD 8.0") and
               p.has("Largest 72 after 31,397") and p.has("Mode 6 (1,940)") for p in h.pages)
    assert any(p.has("2: 1,224 (12.8%)") for p in h.pages)
    print("16 bounds, all nine exports and each cumulative row passed. N=100,000 gives",
          len(primes), "primes,", len(pairs), "pairs,", len(gaps), "raw and", sum(hist), "odd gaps.")


def test_views():
    h = setup()
    h.choose(1, 2, 3, 5, 6)
    h.answer([13], [3], [5])
    h.tap(225, 230)   # Last page at 10,000
    h.tap(10, 230)    # New N = 13
    h.press(KEY["Esc"])
    h.tap(65, 230)    # Log
    h.tap(120, 230)   # Ratio
    h.press(KEY["Esc"])
    h.tap(120, 230)   # New N = 3
    h.tap(120, 230)   # New N = 5
    h.press(KEY["Esc"])
    h.press(*([KEY["Right"]]*6), KEY["Esc"])
    assert run_menu(h) == 1
    assert not h.msgboxes
    for text in ("Primes: 1,229    Twin pairs: 205", "Page 7 of 7", "11, 13",
                 "N = 13   Pairs: 3", "to 13, log scale", "Actual count / predicted count",
                 "No odd-prime gaps through 3", "Sample SD n/a", "jtp_TP_Data columns", "Things to Try"):
        assert any(p.has(text) for p in h.pages), text
    print("Paged list, exact endpoint 13, log and ratio switches, n=0 and n=1 gap views and all seven help pages passed.")


def test_grid():
    h = setup()
    h.call("jtp_TPSieve", 13)
    h.choose(4, 6)
    starts = (100, 13, 99901)
    for start in starts:
        h.answer([start])
        h.tap(10, 230)
    h.press(KEY["Esc"])
    assert run_menu(h) == 3
    assert h.execute("jtp_TP_N") == 13
    for start in (1,)+starts:
        primes = {p for p in PRIMES if start <= p < start+100}
        ends = {p for p in primes if p-2 in primes}
        reds = ends | {p-2 for p in ends}
        expected = f"{start:,} to {start+99:,}   Primes: {len(primes)}   Pairs: {len(ends)}"
        page = next(p for p in h.pages if p.has(expected))
        assert {int(t.text) for t in page.texts if t.color == h.execute("RGB(190,0,0)")} == reds
        assert {int(t.text) for t in page.texts if t.color == h.execute("RGB(0,60,190)")} == primes-reds
    print("Four exact grid starts passed, including every highlighted prime and pair boundary.")


def test_rejections():
    h = setup()
    h.call("jtp_TPSieve", 13)
    h.choose(1, 4, 6)
    for vals in (([2], [3.5], [100001], CANCEL), ([0], [1.5], [99902], CANCEL)):
        for val in vals:
            h.answer(val)
            h.tap(15, 230)
        h.press(KEY["Esc"])
    assert run_menu(h) == 3
    assert h.execute("jtp_TP_N") == 13 and len(h.msgboxes) == 6
    assert all("whole number" in m.text for m in h.msgboxes)
    print("Invalid bounds, fractions, both Cancel paths and angle restoration passed.")


if __name__ == "__main__":
    test_exports()
    test_views()
    test_grid()
    test_rejections()
