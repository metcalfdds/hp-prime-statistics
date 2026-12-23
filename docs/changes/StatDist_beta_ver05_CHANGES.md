# StatDist_beta_ver05: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `StatDist_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver04.

## What changed

1. **Student's t with fewer than 1 degree of freedom** stopped the program with "Error: Invalid input". The program works these out itself now.
2. **A value far from the curve.** With x = −10,000 for a standard normal the plot was empty, because the window was stretched to show x. The plot now stays on the curve and says "<< x is off the plot". The probability was right and is unchanged.

No other number changed.

## For the book and the pages

- No place in the book was found that shows either case.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 315 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: R's pt gives the same numbers.
