# EpiStats_beta_ver06: changes (22 December 2026)

Round 125: one point that the Virtual Calculator showed in beta ver05 (22 December 2026). Everything in `EpiStats_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_EpiStats.py` builds this version from beta ver05.

## What changed

1. **The help line of the form for one cell** read "Exposed+ and Outcome+: a whole number, 0 to 10" on the calculator, where 100,000 was meant. It now says "Exposed+ and Outcome+: 0 to 100,000", whole.

No number changed.

## For the book and the pages

- A picture of that form needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_EpiStats.py`: 54 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
