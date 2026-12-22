# TrendTest_beta_ver04: changes (22 December 2026)

Round 125: found by looking for a fault of another program in this one too. Everything in `TrendTest_beta_ver03_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_TrendTest.py` builds this version from beta ver03.

## What changed

1. **The help line under the group sizes** was a little wider than what the calculator is known to show. It now says "People at this level: at most 99,999".

No number changed.

## For the book and the pages

- A picture of that form needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TrendTest.py`: 85 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: True speed was not tried.
