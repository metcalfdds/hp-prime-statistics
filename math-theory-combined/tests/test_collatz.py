"""Execute the Collatz PPL with the project desktop harness.

The harness records drawing commands. Check the actual colors and text on a Prime.
"""
from math import isclose
from pathlib import Path
from ppl_run_v3e import Harness, KEY
from first_pages_off import Harness      # round 133: the two new pages off (test_first_pages.py runs them on)
import prime_facts_v1

prime_facts_v1.apply()

SOURCE = Path(__file__).resolve().parents[1] / "programs" / "CollatzLab_Combined.txt"


def test_workflow():
    h = Harness(str(SOURCE), angle="deg", strict=True, stale_keys=True, idle_key=KEY["Esc"])
    h.choose(1, 7)
    h.tap(170, 230)  # Log
    h.tap(220, 230)  # List
    h.press(KEY["Esc"], KEY["Right"], KEY["Esc"])
    h.call("CollatzLab_Combined")
    assert h.globals_["HAngle"] == 1
    assert h.screens[0].has("Peak 9,232 at step 77") and h.screens[0].has("Odd 41")
    assert h.screens[1].has("log scale") and h.screens[2].has("Path of 27")
    for page in h.screens[:2]:
        assert any(s.cmd == "RECT_P" and s.args[1] == 56 and s.args[3] == 60
                   for s in page.shapes)
    assert h.globals_["jcl_CL2Result"] == [18, 52, 7, 1, 1]
    assert not any(h.leftover())
    print("Path, peak marker, log scale, list, neighbor 28 and restored angle passed")
    h.choose(2, 7)
    h.answer([6])
    h.press(*([KEY["Enter"]]*8), KEY["Esc"])
    h.call("CollatzLab_Combined")
    assert h.screens[-1].has("Reached 1 after 8 steps")
    assert h.globals_["jcl_CL2Trace"] == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    h.choose(2, 7)
    h.answer([33554431])
    h.press(*([KEY["Enter"]]*46), KEY["Esc"])
    h.call("CollatzLab_Combined")
    assert h.screens[-1].has("Precision limit after 46 steps")
    assert not any(h.leftover())
    print("Guided stepping passed for both a completed path and a guarded stop")
    h.choose(3, 1, 1, 2, 1, 1, 3, 1, 1, 6, 4, 5, 6, 7)
    h.answer([316, 320], [318])
    h.call("CollatzLab_Combined")
    assert [row[1] for row in h.globals_["jcl_CL2Data"].rows] == [37, 37, 55, 55, 11]
    assert any({"39.0000", "37.0000"}.issubset(p.lines()) for p in h.screens)
    assert any(p.has("Histogram") for p in h.screens)
    assert any(p.has("Scatterplot") for p in h.screens)
    assert all(not p.has("skewed right") for p in h.screens)
    assert h.globals_["jcl_CL2Trace"][0] == 318 and h.globals_["jcl_CL2Rows"] == 5
    assert not any(h.leftover())
    h.choose(3, 1, 1, 6, 7)
    h.answer([1, 1])
    h.call("CollatzLab_Combined")
    assert h.screens[-1].has("N/A") and h.globals_["jcl_CL2Rows"] == 1
    assert not any(h.leftover())
    h.choose(5, 6, 7)
    h.press(*([KEY["Right"]]*7), KEY["Esc"])
    h.call("CollatzLab_Combined")
    assert h.screens[-2].has("Reading the Survival Plot")
    assert h.screens[-1].has("jcl_CL2Result")
    assert not any(h.leftover())
    print("Saved range, summaries, plots, inspection, one-row SD, lessons and exports passed")


def test_collatz():
    h = Harness(str(SOURCE), strict=True, stale_keys=True, idle_key=KEY["Enter"])
    assert h.call("jcl_ntclCL2Run", 1, 1) == [0, 1, 0, 1, 1]
    assert h.call("jcl_ntclCL2Run", 27, 1) == [111, 9232, 77, 1, 1]
    trace = h.globals_["jcl_CL2Trace"]
    assert len(trace) == 112 and trace[77] == 9232 and trace[-1] == 1
    assert h.call("jcl_ntclCL2Run", 33554431, 0) == [46, 753145430614, 45, 376572715307, 3]
    h.answer([33554430, 33554431])
    assert h.call("jcl_ntclCL2Batch") == 1
    h.choose(1)
    assert h.call("jcl_ntclCL2Describe") == 1
    page = h.screens[-1]
    assert page.has("Complete n: 1") and page.has("Excluded: 1") and page.has("N/A")
    print("Trajectory and precision guard passed, including incomplete-path exclusion")

    h.answer([1, 300])
    assert h.call("jcl_ntclCL2Batch") == 1
    h.choose(1)
    assert h.call("jcl_ntclCL2Describe") == 1
    assert {"47.2233", "29.0000", "38.9541"}.issubset(h.screens[-1].lines())
    for kind, n, c, k, scale, ll in (
        (1, 300, 1.0603443883, 0.5760730170, 253.94951275, -2611.51305960),
        (2, 248, 1.2670847001, 0.4583406533, 1.7650632051, -979.68847704),
    ):
        h.choose(kind)
        assert h.call("jcl_ntclCL2Burr") == 1
        fit = h.globals_["jcl_CL2Fit"]
        assert len(fit) == 7 and fit[:2] == [kind, n] and fit[-1] == 0
        assert all(isclose(got, ref, rel_tol=1e-7)
                   for got, ref in zip(fit[2:6], (c, k, scale, ll)))
        shapes = h.screens[-1].shapes
        points = [i for i, s in enumerate(shapes) if s.cmd == "PIXON_P"]
        curve = [i for i, s in enumerate(shapes) if s.cmd == "LINE_P" and s.args[-1] == 0xD47726]
        assert curve and points and max(curve) < min(points)
        print("Burr XII fit and survival drawing order passed", fit)

    for size, labels in ((1000, ["4", "11", "1", "2"]), (5000, ["8", "23", "1", "1"])):
        h.answer([1, size])
        assert h.call("jcl_ntclCL2Batch") == 1
        matrix = h.globals_["jcl_CL2Data"]
        assert matrix.dim() == (size, 7) and h.globals_["jcl_CL2Fit"] == []
        assert all(row[5] == 1 for row in matrix.rows)
        h.choose(2, 1)  # raw peak, linear scale
        assert h.call("jcl_ntclCL2Hist") == 1
        hist = h.screens[-1]
        bars = [s for s in hist.shapes if s.cmd == "LINE_P" and s.args[-1] == 0x007E87]
        assert len(bars) == len(labels)
        assert all(s.args[1] == s.args[3] == 181 for s in bars)
        assert [t.text for t in hist.text_at(166)] == labels
        print("Histogram passed", size, "starts, sparse bin labels", labels)
    assert not any(h.leftover())


if __name__ == "__main__":
    test_workflow()
    test_collatz()
