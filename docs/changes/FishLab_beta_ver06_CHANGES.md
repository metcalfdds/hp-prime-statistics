# FishLab_beta_ver06: changes (22 December 2026)

Round 124: one point from ChatGPT's review of the book. Everything in `FishLab_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_FishLab.py` builds this version from beta ver05.

## What changed

1. **No tag in the second net** does not mean a big pond. The page said "So the tagged fish are rare, and the pond must be big." But two nets of 10 in a pond of 100 come back without a tag with a probability of 0.33. It now says: "Small nets can miss the tagged fish, even in a small pond."

No number changed.

## For the book and the pages

- Where the text or a picture says "the pond must be big", it needs the new sentence.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FishLab.py`: 53 checks, 0 failed. Each point above has its own check there now.
- 4,737 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: True speed was not tried.
