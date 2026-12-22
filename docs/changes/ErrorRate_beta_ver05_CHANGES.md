# ErrorRate_beta_ver05: changes (22 December 2026)

Round 126: found by looking for a fault of another program in this one too. Everything in `ErrorRate_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver04.

## What changed

1. **The simulation starts from the clock.** The calculator's MicroPython starts with the same random numbers each time the calculator is switched on, so a class could all get the same examiners.
2. **The word "density"** is left out where it lay under the label of the bound.

No formula changed.

## For the book and the pages

- Nothing in the book was found that this changes.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 95 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other (but for the one under Limits).
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: "your rate" can still come within 8 pixels of the label of the bound.
