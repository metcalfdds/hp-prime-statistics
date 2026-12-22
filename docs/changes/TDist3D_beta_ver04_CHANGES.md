# TDist3D_beta_ver04: changes (22 December 2026)

Round 124: one point from ChatGPT's review of the book. Everything in `TDist3D_beta_ver03_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_TDist3D.py` builds this version from beta ver03.

## What changed

1. **A number of degrees of freedom above 1,000** was refused with "past 1,000 it is the normal curve to three decimals". That is not so: at 1,001 the two-sided 5% cut-off is 1.962, and the normal one is 1.960. The message now says: "Enter ν from 0.5 to 1,000. Below 0.5 the curve is all tail. Past 1,000 it looks like the normal curve."

No number changed.

## For the book and the pages

- Nothing that a reader could see in a picture of the usual path changed.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TDist3D.py`: 76 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: True speed was not tried.
