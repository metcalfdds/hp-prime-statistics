# TrussLab_beta_ver02: changes (22 December 2026)

Round 120: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TrussLab_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round120/fix_TrussLab.py` builds this version from beta ver01.

## What changed

1. **Help page 2 says what the Pratt shows:** "now the four inner ones are stretched, and two of the uprights are squeezed." It said that the diagonals are stretched and the uprights squeezed; with the load in the middle the two leaning end bars are red and three uprights have no force.
2. **The scale of the plot shows only what occurs.** A red "−72.2" stood beside a bar that is never squeezed.
3. **The two supports add up to the load:** 28.75 and 31.25 kN for 60 kN. They stood as 28.8 and 31.3.
4. **The line over the bridge says what to do:** "Drag the load, or tap a bar.  Blue = stretched, red = squeezed." The words tension and compression stand in the line of the picked bar and on help page 1.
5. **"Half a meter",** spelled as the rest of the program.
6. **Help opens at page 2 with the Pratt and the Howe,** and the left key goes back. A key or a tap without a job draws nothing.
7. **The opening page says what to do first,** and that the program is not for the design of any structure.

Every force, the colors, the widths and the plot are worked out as before.

## For the book and the pages

- Where the text quotes help page 2 on the Pratt, it reads otherwise now.
- A picture of the page, of the opening page or of help pages 2 and 3 needs a new capture.
- The version number stands in `extras/showcase/README.md`.
- The checked zip in `extras/showcase/` is still beta ver01's.

## Checks

- `verify/standard/tests/test_TrussLab.py`: 27 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round120/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round120/calculator_check.md` has the steps.
- Limits: The history on help page 2 was not looked up again.

## Choices that the screen explains

- The bars weigh nothing, and the load stands on the bottom joints by the lever rule: help page 4 says how the forces are worked out.
