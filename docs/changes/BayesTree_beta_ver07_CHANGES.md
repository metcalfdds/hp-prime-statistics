# BayesTree_beta_ver07: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver06 (6 of 6 steps as listed, 22 Dec 2026). Everything in `BayesTree_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_BayesTree.py` builds this version from beta ver06.

## What changed

1. **Exact answers with two tests: the last sentence is there.** The page can have 16 or 17 lines and showed 15. The lines now stand a little closer when there are more than 15.
2. **"< 0.001 of N".** A box of the tree read "< 0.001" and its own page "(0.000 of N)". Both now read "< 0.001".

No number changed.

## For the book and the pages

- A picture of Exact answers with two tests needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BayesTree.py`: 185 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: The exact fractions come from the calculator's algebra system, which does not run on the PC.
