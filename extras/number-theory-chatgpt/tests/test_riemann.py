"""Run in the repository desktop harness. This checks PPL logic, not HP firmware."""
from pathlib import Path
from math import pi
from ppl_run_v3e import Harness, KEY

SOURCE = Path(__file__).resolve().parents[1] / "RiemannLab_ChatGPT.txt"
REFERENCE = (14.1347251417, 21.0220396388, 25.0108575801, 30.4248761259, 32.9350615877,
             37.5861781588, 40.9187190121, 43.3270732809, 48.0051508812, 49.7738324777)


def test_riemann():
    for angle in ("rad", "deg"):
        h = Harness(str(SOURCE), angle=angle, strict=True)
        cache = h.call("ntrzRLInit")
        for coord, label in ((14.134725, "14.134725"), (14.13, "14.13"), (.5, "0.50"), (2, "2")):
            assert h.call("ntrzRLCoord", coord) == label
        for value in (1e-8, 14.1347251417, 49.7738324777):
            assert float(h.call("ntrzRLCoord", value)) == value
        assert abs(h.call("ntrzRLZ", 2, 0, cache)[0] - pi*pi/6) < 1e-12
        assert abs(h.call("ntrzRLZ", .5, 14.13, cache)[2] - .0037463383557) < 1e-10
        h.answer([.5, 14.134725])
        h.press(KEY["Enter"])
        point = h.call("ntrzRLEvaluate", cache)
        assert abs(point[2] - 1.1241838e-7) < 1e-11
        assert h.pages[-1].has("Imaginary part (t): 14.134725")
        assert h.pages[-1].has("|zeta|: 1.12418E-7")
        print(angle, "point screen", h.pages[-1].lines()[1:6], flush=True)
        for sig, t, expected in ((.1,0,1), (.9,50,1), (1,1,0), (1.1,0,1), (3,50,1), (.5,51,0)):
            assert h.call("ntrzRLValid", sig, t) == expected
        if angle == "rad":
            h.answer([.5,14.134724,14.134726])
            h.press(KEY["Enter"])
            h.call("ntrzRLSinglePlot", cache)
            page = h.pages[-1]
            assert page.has("From 14.134724") and page.has("To 14.134726")
            assert "E-" in page.find("Top of scale").text
            print(angle, "narrow plot", page.lines(), flush=True)
        h.press(KEY["Enter"])
        values = h.call("ntrzRLCritical", cache)
        assert len(values) == len(REFERENCE)
        err = max(abs(row[0] - ref) for row, ref in zip(values, REFERENCE))
        assert err < 1e-7
        print(angle, "count", len(values), "largest absolute height error", err, flush=True)


if __name__ == "__main__":
    test_riemann()
