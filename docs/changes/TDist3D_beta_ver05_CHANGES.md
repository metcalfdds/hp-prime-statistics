# TDist3D_beta_ver05: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `TDist3D_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_a.py` builds this version from beta ver04.

## What changed

1. **Fewer than 1 degree of freedom.** The program offers ν = 0.5 itself, and then stopped with "Error: Invalid input", because the calculator's STUDENT_CDF and STUDENT_ICDF take 1 or more. Below 1 the program works out both numbers itself.

From 1 degree of freedom up nothing changed.

## For the book and the pages

- `docs/tdist3d-guide.md` and the book may give values for ν below 1: t crit at 0.5 is 164.558, and the probability beyond ±2 is 0.4455.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TDist3D.py`: 81 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: R's pt and qt give the same numbers.
