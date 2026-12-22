# NormExplorer_beta_ver03: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `NormExplorer_beta_ver02_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver02.

## What changed

1. **The power picture.** The red line ran through the first digit of x₀, so 124.67 read as 24.67, and three lines of numbers lay on the second curve. The numbers stand above the plot now, and every number beside the curves has a white ground.
2. **The normal probability plot.** The program stayed open over the Statistics app, and its menu took the keys. The program now ends when it opens the app, and the message says so.
3. **Samples start from the clock.** The first sample after the calculator was started was always the same (x̄ = 99.91, s = 15.16).

No area, x-value, d or power changed.

## For the book and the pages

- A picture of the power page needs a new capture.
- `docs/normexplorer-guide.md` says now that the program ends when it opens the Statistics app.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 90 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other (but for the one under Limits).
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: At the ends of the sliders of the Explorer two labels can still come within 8 pixels of each other.
