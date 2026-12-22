# GlassLab_beta_ver06: changes (22 December 2026)

Round 125: what the Virtual Calculator showed in beta ver05 (6 of 6 steps as listed, 22 Dec 2026). Everything in `GlassLab_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round125/fix_GlassLab.py` builds this version from beta ver05.

## What changed

1. **The valleys of narrow bumps.** Beta ver05 found every spike of the sum of bumps, but it joined their tops with a line. At λ = 0.01 the true curve falls almost to 0 between two values and rises again, dozens of times. Now every pixel column goes from the lowest to the highest point of the curve inside it.
2. **Every number, with small or very large concentrations.** Values below 0.01, and from 1E10 up, ran into the next column. They have a power of ten now, and never more than 8 characters.

No LR, Z, coincidence probability, interval or proportion changed.

## For the book and the pages

- A picture of the refractive index page with λ below 0.05 needs a new capture.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GlassLab.py`: 178 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round125/calculator_check.md` has the steps.
- Limits: How long a chart takes was worked out from the number of steps: about as long as before.
