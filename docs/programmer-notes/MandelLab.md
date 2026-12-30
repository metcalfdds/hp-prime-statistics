# MandelLab: notes for programmers

`extras/showcase/MandelLab_beta_ver05.txt`. PPL with a MicroPython block inside. One exported routine, `MandelLab()`. The mathematics showcase; it is in no student download. Help page 4 of the program tells how the picture is drawn.

## What it does

The Mandelbrot set in color. A tap zooms in 4 times about the place tapped, as deep as the calculator's numbers go. Six famous places are in the menu, with three sets of colors.

## How it is built

- **MicroPython draws the picture inside the PPL program.** PPL puts the middle, the width, the number of steps, and the palette into five exported variables. Python reads them with `hpprime.eval`, draws each block with `hpprime.fillrect`, and writes one number back: 1 when the picture is whole, 2 when a key or a finger stopped it.
- **Python's answer is checked by using it.** The output variable is set to -1 before Python runs, and only a 1 or a 2 counts. If Python does not answer, the PPL engine draws the same picture in the same way.
- **Four passes:** blocks of 8 by 8 pixels, then 4, 2, and 1, each point worked out once. The whole picture shows at once and then sharpens. A key or a finger stops it.
- **No steps are spent where a formula knows the answer:** the main cardioid and the disc of radius 1/4 about -1 are in the set.
- **32 colors from four key colors,** with 8 steps between each two; a point's color is its step count modulo 32.

## Decisions, and why

- **Why Python here.** The picture is 61,440 points with up to 1,024 steps each. On the Virtual Calculator MicroPython drew the whole set in 0.6 seconds and PPL in 3.6 seconds: six times as fast. And MicroPython carries 52 binary digits where PPL carries 12 decimal ones.
- **How deep a zoom may go is worked out, not guessed.** MicroPython stops at a width of 1E-10, PPL at 3E-7. A pixel is then still at least 700 times (Python) or 90 times (PPL) the step between two numbers that the engine can hold. The 52 digits were read on the Virtual Calculator by a small probe (`diagnostics/PyFloatProbe_beta1.txt`).
- **The middle is a PPL number,** of 12 digits, whichever engine draws. So the picture is also kept at least 640 times the step of the middle's twelfth digit wide. A tap then lands within a quarter of a pixel of the place tapped.
- **The PPL engine is guarded where it is called,** not where the view is chosen. A picture narrower than 3E-7 is widened before PPL draws it, however it came there.

## What we learned

- **A reviewer found a path that the tests did not walk.** Codex's review of the pull request found this: zoom with Python below 3E-7, choose "PPL only" in the menu, press Back. A narrower view came back and PPL drew it, below what its digits allow. That is why the guard sits at the call. The verify script now drives those steps.
- **"The whole set" was not whole.** At 3.2 wide, the 192 rows reach 0.96 up and down, and the set reaches about 1.12. The whole set is now 3.84 wide.
- **A whole number can lose 1 on its way to MicroPython.** `int()` cuts a number that arrives a hair below itself. The same fault as in StudRange's simulation.
- **A list of views must hold everything that makes a view.** Back returned to a place with the step count of another one, because the list held the middle and the width only.
- **Any press ended the drawing, and only a new view started another.** Help during the drawing left the picture unfinished for good.
- **The test tool ran out of memory.** The PC runner kept every shape ever drawn, and one picture is 61,440 of them. Ten pictures filled the memory. A stand-in for the Python engine now lets a large filled rectangle cover what is under it.
- **Rounding shows deep in.** With 512 steps near the edge, PPL's 12 digits put about 2 pixels in 100 off; MicroPython fewer than 1 in 200. The verify script measures this beside steps worked out in 34 digits.

## Limits, and what is not done

- The MicroPython part ran in Python on a PC, not in the calculator's MicroPython, except for what was seen on the Virtual Calculator.
- The speed on a G1 or a G2 was not measured.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 6 December 2026, 14:49 (commit `eb46734`, "Round 60: MandelLab beta ver01, the third showcase program").
- **Now:** beta ver03, 984 lines, 38,756 characters, 38 PPL routines, and 4 Python functions.
- **Changed on 6 days** (6 December, 7 December, 9 December, 13 December, 22 December, 23 December), in 12 commits that touch a file of its name.
- **3 notes of changes**, one for each version: `docs/changes/MandelLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_MandelLab.py`** (123 lines): 53 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_MandelLab_beta_ver01.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver03: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver02: 6 of 6 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
