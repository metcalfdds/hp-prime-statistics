# RankLab_beta_ver07: changes (22 December 2026)

Round 125: what the Virtual Calculator showed in beta ver06 (4 of 4 steps as listed, 22 Dec 2026). Everything in `RankLab_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_RankLab.py` builds this version from beta ver06.

## What changed

1. **A shorter text after Quit.** For the rank correlation it took six lines, and the calculator shows five, so "(two-sided)" was cut. It no longer says "rank correlation": rs and tau-b say it.
2. **The red line of the null distribution** no longer runs through its own label.
3. **The title of the Friedman grid** says "the values" when the grid shows the values.
4. **"purposes." on the opening page** stands inside its box.

No statistic, p-value or key changed.

## For the book and the pages

- A line that quotes what Home shows after a rank correlation needs the new words.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RankLab.py`: 54 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
