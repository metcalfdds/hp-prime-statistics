# ChaosLab: notes for programmers

`extras/showcase/ChaosLab_beta_ver07.txt`. PPL only. One exported routine, `ChaosLab()`, and 43 private ones, all named `kg...`. A showcase program: it is in no student download.

## What it does

The chaos game. A point jumps part of the way toward a corner drawn at random, again and again, and every place where it lands is marked. A pattern appears: the Sierpinski triangle, a carpet, a fern. A finger drags a corner and the pattern follows. A second page shows, as bars, how the proportion of moves toward each corner settles near that corner's probability. Eight rules, one of them the student's own. The list `KG_VALS` stays in Home.

## How it is built

- **Two graphics, one copy to the screen.** The points are marked with `PIXON_P` in the graphic G2, which holds nothing else but the gray outline. A frame is G2 copied into G1, with the corners, the band of text, and the footer drawn on top; then G1 goes to the screen in one step. So the picture follows a finger without flicker, and the points never have to be drawn twice.
- **The page is drawn again after every 100 points,** so the pattern is seen growing and the bars are seen settling.
- **A corner is drawn with `RANDINT` when the chances are equal,** and with `RANDOM` and the summed chances when they are not.
- **The fern is four moves with their own chances** (0.01, 0.85, 0.07, 0.07), drawn lying on its side so that it fills the wide screen.
- **The program measures the angle unit** (`ASIN(1)` over a right angle in radians), so it draws the same in degrees.
- **The program is written by a build script from a template** (`verify/round77/make_chaoslab.py`). The build sets every help page by glyph widths measured on the Virtual Calculator, and stops when a line is too wide or a page too long.

## Decisions, and why

- **A short loop of its own for the plain cases.** A G1 takes about 0.17 ms for each PPL statement. The first build sent every point through two routines, 26 statements a point: 1,000 points took about 4.4 seconds by that count. The plain cases (equal chances, and the fern) now have a loop of 6 to 10 statements a point: about 1.0 second for the triangle. The verify script shows that the short loops mark the same pixels as the two routines.
- **20,000 points at most.** The note at the limit says so.
- **The first 10 points are gray,** because the point starts anywhere and needs a few moves to reach the pattern.
- **The helpers are FieldLab's, word for word but the prefix.** Numbers, waits, and pages work the same in all six showcase programs.
- **Sources that were not read are named as not read.** The header says so of Barnsley (1988) and Sierpinski (1915), and says where each fact was in fact read.

## What we learned

- **A build that measures finds a pixel.** One sentence was 313 pixels wide and the band holds 312. The build stopped; the sentence was shortened.
- **A label needs room for its widest case.** "100.0%" above a bar is 35 pixels and its place was 34.
- **A true sentence can be true only inside.** "A jump halfway toward corner A lands in the half-size triangle at A, wherever the point was" holds only for a point inside the big triangle, and the program starts the point anywhere. The verify script now checks both cases.
- **A check that nobody runs stops checking.** One check in the other showcase programs' scripts had failed for three rounds, because it read their comments too, and a header had credited another program's helpers. Nobody had run those scripts in the meantime.
- **A sentence must look at the settings.** "Each color is one of its four moves" stood on a fern whose points were all blue.
- **A menu item that clears the picture must say so.** Three did not.

## Limits, and what is not done

- Not run on a G1 or a G2. The times above are counts of statements, not measurements.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 9 December 2026, 14:15 (commit `b63bb32`, "Round 77, work in progress: ChaosLab's template, build script and first build; a rule on Roger's test results").
- **Now:** beta ver05, 1,162 lines, 45,774 characters, 44 PPL routines.
- **Changed on 4 days** (9 December, 13 December, 22 December, 23 December), in 10 commits that touch a file of its name.
- **5 notes of changes**, one for each version: `docs/changes/ChaosLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_ChaosLab.py`** (50 lines): 43 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 3 (`verify_ChaosLab_beta_ver01.py`, `verify_ChaosLab_beta_ver02.py`, `verify_ChaosLab_beta_ver03.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver05: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver04: 6 of 6 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
