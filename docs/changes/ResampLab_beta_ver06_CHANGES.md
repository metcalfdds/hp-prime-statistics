# ResampLab_beta_ver06: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `ResampLab_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver05.

## What changed

1. **The page "BCa details"** stopped the program every time with "Error: Invalid input", and the run was lost. The calculator's INSTRING refuses an empty first text, and the text was empty whenever the jackknife had not been stopped. The program looks at its length first now.

No number changed.

## For the book and the pages

- A page that tells students to open "BCa details" is right again.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ResampLab.py`: 52 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: True speed was not tried.
