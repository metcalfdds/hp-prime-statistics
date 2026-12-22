# GlassLab_beta_ver05: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver04 (8 of 10 steps as listed, 22 Dec 2026). Everything in `GlassLab_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_GlassLab.py` builds this version from beta ver04.

## What changed

1. **The sum of the bumps with narrow bumps.** The blue curve is drawn through 95 points at most. From about λ = 0.02 down the bumps are narrower than the space between two points, so whole spikes were missed, and the highest spike drawn was the wrong one. The height above each value is now worked out too, and the nearest point takes it.
2. **Width, then OK without a change.** Both lines jumped to wrong places, because the axis had moved and the picture had not. The picture is now drawn again.
3. **The value that is far from the data is named.** "No window lies within 4 bump widths of ȳ" when only the glass found is far off, and "of them" only when both are.
4. **One sign, not two.** "LR < 1E−999", where it read "LR = < 1E−999".
5. **Large concentrations on Every number.** From 1,000,000 up the columns show a power of ten. They ran into each other.
6. **Help page 10.** The first line is whole.

No LR, Z, coincidence probability, interval or proportion changed.

## For the book and the pages

- A picture of the refractive index page with λ of 0.02 or less needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GlassLab.py`: 167 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: How long a chart takes was worked out from the number of steps, not measured.
