# LorenzLab_beta_ver03: changes (22 December 2026)

Round 120: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `LorenzLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round120/fix_LorenzLab.py` builds this version from beta ver02.

## What changed

1. **Help page 3 gives the size of the cloud at the start:** "20 points, each less than 0.002 from the first." It said within 0.001 of one another, and the page showed "widest gap now 0.0016".
2. **The page of the gap names its magenta line only where it is drawn.** With one path, and with rho = 14, it explained a line that was not there. For rho = 14 it says "The gap shrinks.  Below 0.0001 the line stays at the bottom."
3. **Help opens at the page about the screen in sight:** page 2 from the gap, page 3 with the cloud, page 4 with rho = 14; the left key goes back.
4. **The opening page says what to do first,** and a key without a job draws nothing.

The three rules, the steps, the paths and the gap are worked out as before.

## For the book and the pages

- Where the text says that the 20 points start within 0.001 of one another, it is less than 0.002 from the first.
- A picture of the opening page, of the page of the gap or of help page 3 needs a new capture.
- The version number stands in `extras/showcase/README.md`.
- The checked zip in `extras/showcase/` is still beta ver02's.

## Checks

- `verify/standard/tests/test_LorenzLab.py`: 30 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round120/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round120/calculator_check.md` has the steps.
- Limits: Lorenz's paper and book were not read.

## Choices that the screen explains

- Steps of 0.01 by the Runge-Kutta rule, and 12 digits: help pages 4 and 5 say so, and that the path after about 20 units of time is not the one that more digits would give.
