# SpatterLab_beta_ver03: changes (22 December 2026)

Round 121: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `SpatterLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round121/fix_SpatterLab.py` builds this version from beta ver02.

## What changed

1. **A hidden source stays hidden:** leaving the program printed "source 40 cm up", and SX_VALS held its place and height. While it is hidden the sentence says "source hidden" and SX_VALS holds −1 for its three numbers. A note says that soft key New puts it in a new place.
2. **"Lines cross at (80.0, 50.0), source at (80.0, 50.0) cm."** The line had no unit.
3. **The two pages say when gravity or measuring error is on.** Only the menu told it, by offering to turn it off.
4. **Help page 4 says that a stain is drawn 48 pixels long at most,** so very long stains are drawn too short.
5. **The page of one stain has a Help key,** and help page 2 names the + and - keys that tilt the path.
6. **Help opens at the page about the picture in sight,** page 3 from the side, page 2 from one stain, and the left key goes back.
7. **A key or a tap without a job draws nothing.** The page was worked out and drawn again.

The stains, the lines, the crossing, the strings and their heights are the same as before.

## For the book and the pages

- Where the text quotes "the source is at", the line reads otherwise now.
- A picture of the floor or side page with gravity or error on, of the page of one stain, or of help pages 2 or 4 needs a new capture.
- The checked zip in `extras/showcase/` is still beta ver02's.

## Checks

- `verify/standard/tests/test_SpatterLab.py`: 27 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round121/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round121/calculator_check.md` has the steps.
- Limits: Balthazard and others (1939) was not read, and the study of 2015 was not opened again. The pictures inside the program are not drawn in the simulation.

## Choices that the screen explains

- No line for a stain whose W / L is above 0.95: help page 2 says so.
- The air is left out: help page 3 says so.
- The stains are drawn much bigger than real stains: help page 1 says so.
