# StatDist_beta_ver06: changes (22 December 2026)

Pull request 133. Beta ver05 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver04, by `fix_StatDist.py` and `fix2_StatDist.py` in `verify/round126b/`. The list below is everything that changed since beta ver04. The change notes up to beta ver04 still hold, except where a line here says otherwise.

## What changed since beta ver04

1. **Student's t with a df below 1 stopped the program** with "Error: Invalid input". The form takes every df above 0, but the calculator's STUDENT_CDF refuses fewer than 1. Below 1 the area now comes from the program's own incomplete beta function.
2. **An x, a or b very far from the curve made the picture empty:** the plot stretched to reach it, until the curve was thinner than a pixel. A value more than 5 windows away no longer stretches the plot. The probability was right and is unchanged.
3. The plot says when x, a or b lies off it: "<< x is off the plot" or "x is off the plot >>". The arrows and the zoom stay with the curve then.

From df 1 on no probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 314 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 8 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Normal with x = −10,000: "<< x is off the plot", also after the Right arrow, Zoom+, Zoom− and 0. With a = −9,000 and b = 9,000 both are named. x = 60 and x = 1.96 are right, and Student t with df 0.5 and 0.9 opens and agrees with SciPy. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
