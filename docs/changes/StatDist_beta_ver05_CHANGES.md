# StatDist_beta_ver05: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_StatDist.py` builds this version from beta ver04.

## What changed

1. **Student's t with a df below 1 stopped the program** with "Error: Invalid input". The form takes every df above 0, but the calculator's STUDENT_CDF refuses fewer than 1. Below 1 the area now comes from the program's own incomplete beta function.
2. **An x, a or b very far from the curve made the picture empty:** the plot stretched to reach it, until the curve was thinner than a pixel. A value more than 10 windows away no longer stretches the plot. The probability was right and is unchanged.

From df 1 on nothing changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 311 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 8 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Student t with df 0.5 and 0.9 gives its probabilities (also df 0.01, 0.1, 0.2 and 0.99, and Between), and the Normal curve is whole with x = 10,000 and with a = −10,000. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
