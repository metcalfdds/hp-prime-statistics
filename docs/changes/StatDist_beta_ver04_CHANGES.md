# StatDist_beta_ver04: changes (22 December 2026)

Round 124: one point from ChatGPT's review of the book. Everything in `StatDist_beta_ver03_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_StatDist.py` builds this version from beta ver03.

## What changed

1. **The Poisson form** is titled "Poisson". It said "Poisson: calls per shift", which confused a student who counts something else.

No number changed.

## For the book and the pages

- A picture of the Poisson form needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 311 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
