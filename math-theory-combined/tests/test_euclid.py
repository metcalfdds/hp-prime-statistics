"""Exercise the combined Euclid PPL with scripted menus, key presses and taps."""
from pathlib import Path
from math import gcd, isclose
from ppl_run_v3e import Harness, KEY, CANCEL
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)
import prime_facts_v1

prime_facts_v1.apply()
SOURCE = Path(__file__).resolve().parents[1] / "programs" / "EuclidLab_Combined.txt"


def lab(*choices):
    h = Harness(str(SOURCE), angle="deg", strict=True, stale_keys=True, idle_key=KEY["Esc"])
    h.choose(*choices, 7)
    return h


def run(h):
    h.call("EuclidLab_Combined")
    assert not any(h.leftover()) and h.globals_["HAngle"] == 1
    assert not h.msgboxes, h.msgboxes
    return {name[7:]: value for name, value in h.globals_.items() if name.startswith("jeu_EL_")}


def test_steps():
    for a, b in [(1071, 462), (2, 4), (3, 7), (89, 55), (1000000, 1), (1, 1),
                 (240, 46), (956722026041, 591286729879), (999999999999, 999999999998)]:
        u, v = max(a, b), min(a, b)
        rows = []
        while v:
            q, r = divmod(u, v)
            rows.append([u, v, q, r])
            u, v = v, r
        h = lab(1).answer([a, b])
        for _ in range((len(rows)-1)//11):
            h.tap(180, 229)
        h.tap(80, 229).tap(125, 229).press(KEY["Esc"])
        data = run(h)
        assert data["GCD"] == gcd(a, b)
        assert data["Rows"] == rows and data["Steps"] == len(rows)
        aa, bb, x, y, g = map(int, data["Bezout"])
        assert (aa, bb) == (a, b) and a*x + b*y == g == gcd(a, b)
        assert data["Inverse"] == ([pow(a, -1, b)] if g == 1 and b > 1 else [])
        assert any(t.text.startswith("Remainder 0:") for t in h.texts)
        assert h.screens[-1].has(f"a/b = {a//g:,}/{b//g:,} in lowest terms")
    print("Nine pairs passed, including reversed inputs, equal inputs, 57 rows and modulo 1.")


def test_fibonacci_and_help():
    h = lab(2, 6)
    h.press(*([KEY["Right"]]*5)).tap(72, 230).press(KEY["Esc"])
    h.press(*([KEY["Right"]]*6), KEY["Esc"])
    run(h)
    words = [t.text for t in h.texts]
    assert "956722026041" in words and "591286729879" in words
    assert any(s.startswith("Page 6 of 6") for s in words)
    assert any("million unit squares" in s for s in words)
    print("All Fibonacci and About pages, including the 57th row, passed.")


def test_reuse():
    h = lab(1, 5).answer([3, 7], [7, 560, 561], [None, 5, None])
    h.press(KEY["Esc"]).tap(19, 228).press(KEY["Esc"])
    data = run(h)
    assert data["Power"] == [3, 5, 7, 5, 4]
    assert data["Inverse"] == [5] and [t.text for t in h.texts].count("Remainder = 1") == 1
    for a, b, m in [(7, 560, 561), (9, 0, 10), (1000000, 1000000000, 999983)]:
        h = lab(5).answer([a, b, m]).press(KEY["Esc"])
        assert run(h)["Power"][:4] == [a, b, m, pow(a, b, m)]
    print("Input reuse from Step to Modular Powers, default, zero and maximum exponents passed.")


def test_random():
    for hits in (0, 2, 10):
        h = lab(3).answer([10, 10]).tap(80, 228).press(KEY["Esc"])
        # Reproducible draws for testing zero hits, two hits and all hits.
        values = iter([2, 3]*hits + [2, 4]*(10-hits))
        h.rng.randint = lambda low, high: next(values)
        data = run(h)
        assert data["Trials"] == [10, 10, hits]
        low, high = data["Wilson"]
        assert 0 <= low < high <= 1 and low <= hits/10 <= high
        assert h.screens[-1].has("Too few expected outcomes for the z test.")
        assert any("grid p = 0.6300" in t.text for t in h.texts)
        if hits == 0:
            assert data["PiHat"] == [] and low == 0
            assert any("unbounded" in t.text for t in h.texts)
            assert any("undefined" in t.text for t in h.texts)
        if hits == 2:
            assert isclose(low, .05668, abs_tol=.00001)
            assert isclose(high, .50984, abs_tol=.00001)
            assert isclose(data["PiHat"][0], 30**.5)
    h = lab(3).answer([30, 1000000]).tap(80, 228).tap(125, 228).tap(181, 228).press(KEY["Esc"])
    data = run(h)
    assert data["Trials"][:2] == [1000000, 60] and sum(data["StepCounts"]) == 60
    assert any("Two-sided z test against limit" in t.text for t in h.texts)
    print("Wilson intervals at 0, 2 and 10 successes, small-sample warning, More and histogram passed.")


def test_grid_and_cancel():
    h = lab(4, 1).answer([10], CANCEL).press(KEY["Esc"])
    data = run(h)
    assert data["Grid"] == [10, 63, 100] and data["GridShare"] == .63
    for m in (10, 100, 180):
        exact = sum(gcd(a,b)==1 for a in range(1,m+1) for b in range(1,m+1))
        assert isclose(h.call("jeu_ELFinite", m), exact/(m*m))
    print("Grid, cancelled entry, exact proportion cross-checks for 10, 100 and 180 passed.")


if __name__ == "__main__":
    test_steps()
    test_fibonacci_and_help()
    test_reuse()
    test_random()
    test_grid_and_cancel()
