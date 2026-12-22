# FDAES_beta_ver06: changes (22 December 2026)

Round 125: what the Virtual Calculator showed in beta ver05 (5 of 5 steps as listed, 22 Dec 2026). Everything in `FDAES_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_FDAES.py` builds this version from beta ver05.

## What changed

1. **The warning comes first.** After Exit the calculator shows the result in a box of five lines, and "THE METHODS DISAGREE" stood in the sixth. The text is now: "FDAES (teaching aid; not for legal use): THE METHODS DISAGREE; age 14.4 yr, 95% [13.0, 15.9]". The page of the pooled estimate and the report still give the SD and P(age ≥ 18).
2. **A high age could cut the text too.** Without the warning, "95% interval" there is now "95%", so P(age ≥ 18) always fits.
3. **One tooth, one SE** on the tooth chart too.

No mean, SD, weight, probability or cut-point changed.

## For the book and the pages

- A picture or a line that quotes what Home shows after FDAES needs the new words.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FDAES.py`: 105 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
