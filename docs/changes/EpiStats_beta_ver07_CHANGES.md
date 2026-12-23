# EpiStats_beta_ver07: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `EpiStats_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver06.

## What changed

1. **The forest plot.** The name of the axis and "M-H OR = ..." lay on each other. They stand 12 pixels apart now.
2. **Fisher's exact test.** The box with the picked table covered the student's own red bar. It goes to the side where it covers least, and never over the red bar.
3. **The worked arithmetic of an odds ratio.** With large counts its last line touched "any key or tap = close". The whole text stands 8 pixels higher.

No number changed.

## For the book and the pages

- A picture of the forest plot needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_EpiStats.py`: 57 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
