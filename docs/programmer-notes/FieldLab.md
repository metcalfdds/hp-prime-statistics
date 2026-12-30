# FieldLab: notes for programmers

`extras/showcase/FieldLab_beta_ver06.txt`. PPL only. One exported routine, `FieldLab()`, and 63 private ones. The first of the six showcase programs (physics); it is in no student download. Help page 4 of the program itself tells how the picture is drawn.

## What it does

The electric field of up to six charges: field lines from the + charges to the - charges, colored rings of equal voltage, charges that a finger drags, and a probe that gives the field and the voltage at a point.

## How it is built

- **Field lines are followed step by step** with the midpoint method (a Runge-Kutta method of order 2): take the field's direction where the line is, go half a step, take the direction there, and make the whole step in that second direction. A step is 1.5 to 6 pixels, a quarter of the distance to the nearest charge, so the steps are short where the field bends hard.
- **12 lines start from each + charge for each nC,** at equal angles. A line stops on a - charge, far off the screen, where the field is 0, or after 400 steps.
- **Then each - charge gets the lines it is still short of.** They start in the widest gaps between the lines that reached it and are followed against the field. Without this, a strong - charge beside a weak + charge would look too weak.
- **The rings are marching squares.** The voltage is worked out at 1,066 points (41 by 26, 8 pixels apart). Each square of four points is crossed by the rings whose voltage lies between its corners' voltages.
- **The crossing is interpolated in a logarithm, not in volts.** T = LN(1 + V/150) follows 1/r near a charge far better than V does, so the rings come out round with a coarse grid.
- **A saddle is settled by the middle.** When a square has four crossings, the voltage at its middle decides which corners the ring goes around.
- **Everything is drawn in the graphic G2 and copied to the screen after every line.** A key or a finger stops the drawing at once.

## Decisions, and why

- **Only arrows while a finger drags.** Lines and rings take too long to follow a finger. During a drag the page shows arrows on a grid of 8 by 5 points; the full picture is drawn when the finger lifts.
- **Discs are polygons of 16 corners,** drawn with `FILLPOLY_P`. `ARC_P` leaves holes (Lessons Learned).
- **12 lines for each nC is a picture's choice.** The header says so, and the lines are not counted on the screen.
- **Rings only up to 750 volts.** Closer to a charge they would lie on each other. Help page 3 says so.
- **A source is cited only as far as it was read.** Of Faraday's paper of 1838, the title page and contents were read, and the header says exactly that.

## What we learned

- **A fixed step can jump over the point it is looking for.** Field lines ran past the place where the field is 0 and shook there: one step of up to 6 pixels jumped over the point, and the next jumped back.
- **A key press without a job must be thrown away.** Any key during the drawing started the whole picture again, because every press was kept for the main loop.
- **A sentence written for the opening picture.** Help said that each line starts on a + charge. With the extra lines of the - charges that is false.
- **The angle unit again.** The program measures it, as BiNorm3D does, so it draws the same in degrees.

## Limits, and what is not done

- Not run on a G1 or a G2. The times in the notes were worked out from the number of steps.
- Whether an arrowhead points the right way in every case with 12 digits was seen on the PC only.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 6 December 2026, 12:37 (commit `568d370`, "Round 58: FieldLab beta ver01, the first showcase program for the programmers' section").
- **The commit before it** (merges not counted) was 1 h 24 min earlier ("FinanceLab beta ver02: reasonable numbers only (Roger, 11:01)"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.
- **Now:** beta ver04, 1,462 lines, 55,912 characters, 64 PPL routines.
- **Changed on 6 days** (6 December, 7 December, 9 December, 13 December, 22 December, 23 December), in 15 commits that touch a file of its name.
- **4 notes of changes**, one for each version: `docs/changes/FieldLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_FieldLab.py`** (106 lines): 73 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_FieldLab_beta_ver01.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver04: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver03: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
