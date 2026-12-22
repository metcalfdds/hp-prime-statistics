# RankLab_beta_ver06: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver05 (7 of 7 steps as listed, 22 Dec 2026). Everything in `RankLab_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_RankLab.py` builds this version from beta ver05.

## What changed

1. **Twelve treatments: the mean ranks can be read.** With 10 to 12 treatments the numbers under the Friedman grid ran together. Rank sums and mean ranks now stand on two lines each, under seven rows of blocks.
2. **Whole names.** Names over the grid are cut by their width, not by their count of letters, so "Written rulings" and "Oral rulings" are whole.
3. **The red label.** The label of the observed statistic has a white ground, so it can be read where it lies on the bars.
4. **The χ² curve with 2 df** starts at its true height. Its top was cut flat.

No statistic, p-value or key changed.

## For the book and the pages

- A picture of the Friedman grid for the draft example, or of a null distribution, needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RankLab.py`: 51 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
