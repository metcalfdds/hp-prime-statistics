# BiNorm3D: notes for programmers

`programs/BiNorm3D_beta_ver07.txt`. PPL only. One exported routine, `BiNorm3D()`, and 45 private ones, all named `bn...`.

`docs/binorm3d-guide.md` is the user's guide, and its part "The arithmetic" gives every formula. This page is about how the program is made.

## What it does

BiNorm3D draws the bivariate normal surface as a wire mesh that a finger turns. It has three views: the surface in 3-D, the contours from above with a slice that shows regression to the mean, and a target view with the CEP circle. It leaves `BN_RHO` and `BN_CEP` in Home.

## How it is built

- **A wire mesh, drawn with `LINE_P` alone.** The rotation and the projection are the program's own arithmetic (`bnPrjX`, `bnPrjY`): an orthographic projection with two angles. No 3-D command of the Prime is used.
- **A cache for everything that depends on rho alone** (`bnCache`). Heights, colours, ellipses, and the slice shape are worked out once when rho changes, and never during a drag. A drag only projects and draws.
- **A coarse grid while the finger moves.** A full frame is 426 lines, and 485 with the slice. That is more than a G1 can draw in a live drag, by the project's own budget of about 450 segments. So the surface is drawn on an 11 by 11 grid (226 lines) while it turns, and at 15 by 15 when the finger lifts.
- **The program measures the angle unit; it never changes it.** `ASIN(1)` is a right angle in whatever unit the calculator is set to, so `ASIN(1)/(pi/2)` converts at each `SIN` and `COS`.
- **The drawing and the touch code share one geometry,** so a tap in the contour view lands on the x that was drawn.

## Decisions, and why

- **Wireframe, not a shaded surface.** When the first version was written, `TRIANGLE_P` in 3-D, `FILLPOLY_P`, and alpha had not been seen working on a calculator. A probe program (GfxProbe) was written to test them. The mesh needs only what was known to work.
- **The peak at rho = 0 is 77 pixels tall.** That is about the tallest that keeps the peak at rho = 0.9 (2.29 times taller) on the screen at every tilt, with room for the sentence below.
- **Rho stops at 0.9 and -0.9.** At 1 the bell collapses onto a line. The refusal and Help say so.
- **Special characters are built in one place.** Rho, theta, phi, and the degree sign are set in `bnInit`. If one showed as a box on a calculator, one line would change.
- **Frame timing is a menu item.** The program can time its own frames at both grids on the calculator it runs on, because no PC can say how fast a G1 draws.

## What we learned

- **A sentence written for one case stands for every case.** At rho = 0 the screen said that the regression line is flatter than the ridge, and that the ellipse covers less area than the circle. Both are false at 0: it is the circle. They were written with a rho above 0 in mind.
- **A tool that changes the picture must put it back.** Frame timing turned the surface to time it and left it turned, without a word.
- **Signs get lost in sentences.** With a negative rho the line under the slice said "average y only 1.13" under a top at y = -1.13.
- **"On average" matters.** "Will score closer to the average" was said of single people. Regression to the mean is about the average of a group.
- **A touch test on a PC is a test of the arithmetic of touch.** The PC runner moves a finger by numbers. It cannot say how a real screen feels, and the notes say so.

## Limits, and what is not done

- How long a frame takes has not been measured on a G1 or a G2. On the Virtual Calculator a frame takes a few milliseconds, which says nothing about a calculator.
- Beta 1 ran on the Virtual Calculator in October; later versions have run in the PC runner, with the Check and first pages seen on the Virtual Calculator.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 17 October 2026, 10:56 (commit `7e3c4e6`, "Touch, graphics and CAS versions, checked on the Virtual Calculator; Lessons Learned v7h").
- **Now:** beta ver07, 1,897 lines, 87,864 characters, 46 PPL routines.
- **Changed on 17 days** (17 October, 19 October, 21 October, 2 November, 5 November, 9 November, 15 November, 16 November, 17 November, 22 November, 23 November, 28 November, 29 November, 7 December, 13 December, 22 December, 23 December), in 26 commits that touch a file of its name.
- **16 notes of changes**, one for each version: `docs/changes/BiNorm3D_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_BiNorm3D.py`** (121 lines): 164 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 4 (`verify_BiNorm3D_beta1a.py`, `verify_BiNorm3D_beta1c.py`, `verify_BiNorm3D_beta1g.py`, the newest three).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 2.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver07: Check, the first page, and the page after it, 23 Dec 2026 (beta ver06: Check, and all 3 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
