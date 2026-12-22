# FitCheck_beta_ver07: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `FitCheck_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver06.

## What changed

1. **Merged bins of a normal fit** read "62.5-67.5", as if these were the limits. They are the middles of the first and the last bin, and the label says so: "middles 62.5 to 67.5".
2. **The Why pages** no longer part a sum or a sentence of up to five lines at the turn of a page.

No number changed.

## For the book and the pages

- A picture of a merged bin needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FitCheck.py`: 300 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
