# DiceLab_beta_ver07: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver06 (5 of 5 steps as listed, 22 Dec 2026). Everything in `DiceLab_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_DiceLab.py` builds this version from beta ver06.

## What changed

1. **A call without a roll.** After Fair or Loaded without any roll the page still said "No rolls yet. Tap Roll or Roll 10.", though the case was decided and those keys were gone. It now says "You made this call without a roll."

No number changed.

## For the book and the pages

- Nothing in a usual picture changed.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DiceLab.py`: 115 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: True speed was not tried.
