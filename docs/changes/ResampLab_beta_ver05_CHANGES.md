# ResampLab_beta_ver05: changes (22 December 2026)

Round 125: found by looking for a fault of another program in this one too. Everything in `ResampLab_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_ResampLab.py` builds this version from beta ver04.

## What changed

1. **A shorter text after Quit.** With an exact p, or a long statistic, it took six or seven lines, and the calculator shows five, so the end was cut: the exact p or the interval. It now has short names, the exact p in place of the plus-one p when both are there, and the interval as "95% CI".

No p-value, interval or random number changed.

## For the book and the pages

- A line that quotes what Home shows after ResampLab needs the new words.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ResampLab.py`: 52 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
