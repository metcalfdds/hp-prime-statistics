# SpatterLab: notes for programmers

`extras/showcase/SpatterLab_beta_ver05.txt`. PPL only, with six pictures inside the file. One exported routine, `SpatterLab()`, and 35 private ones. A showcase program; it is in no student download.

## What it does

Bloodstains on a floor, seen from above. Each stain is an oval whose shape gives the angle at which its drop hit. A finger moves the source of the blood, and every stain changes with it. Lines drawn back along the long stains cross under the source. A second page shows, from the side, the strings that rise from the stains, with each drop's true path. With gravity turned on, every string passes above the source by exactly the distance that its drop fell. A third page shows one stain and the angle that makes it, with a painted stain beside it.

## How it is built

- **The geometry is closed form.** With straight paths, tan A = h/d. With gravity, the launch angle and the angle of impact have formulas too (the header gives them), so no path is followed step by step.
- **The crossing of the lines is least squares:** the point with the smallest sum of squared distances to the lines drawn back along the long stains.
- **Each stain is a polygon of 12 corners** (`FILLPOLY_P`), turned to its direction with a table of 12 cosines and sines. `ARC_P` leaves holes.
- **The whole frame is drawn in the graphic G1 and copied to the screen in one step,** so the picture follows a finger without flicker.
- **Six pictures are inside the program text.** Each painted stain is a PNG file of 120 by 54 pixels, written as hexadecimal digits in a line that begins with `ICON`. `BLIT_P` with the picture's name in quotation marks draws it.
- **The pictures are painted by a script** (`verify/round75/make_pictures.py`, with NumPy). They are not photographs.

## Decisions, and why

- **No line for a stain that is nearly round** (W/L above 0.95). Its direction cannot be read. Help page 2 says so.
- **The air is left out,** and Help page 3 says so.
- **The stains are drawn much bigger than real stains.** Help page 1 says so.
- **Measuring error is drawn at random once for each stain:** up to 4 degrees of direction and 4 percent of W/L.

## What we learned

- **The Prime reads a PNG's alpha the other way round.** A PNG file says 0 for see-through and 255 for solid. The Prime draws a pixel of an `ICON` picture only where the alpha is 0. So an ordinary PNG passes Check and then draws nothing. Each picture in the file has a `tRNS` chunk of zeros. A probe program (IconProbe) found this on the Virtual Calculator.
- **The PC runner cannot show the pictures.** They are not drawn in the simulation, so only the Virtual Calculator or a calculator proves them.
- **A hidden answer was printed on the way out.** The program can hide the source so that a student finds it from the stains. The last sentence and the list left in Home gave it away, because they did not look at whether it was hidden.
- **Gravity's error has an exact size.** Each string passes above the source by one half g t squared for a flight of t seconds: the distance that gravity pulled the drop down from a straight path. The second page shows it.

## Limits, and what is not done

- Not run on a G1 or a G2.
- Balthazard and others (1939) was not read, and the header says so.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 9 December 2026, 12:27 (commit `686747e`, "Round 74: SpatterLab beta ver01, a fourth showcase program, and a picture inside a program").
- **The commit before it** (merges not counted) was 2 h 12 min earlier ("Round 73: the Prime Loader v3b, whose Sample 5 carries TTestLabG"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.
- **Now:** beta ver04, 1,205 lines, 89,170 characters, 36 PPL routines.
- **Changed on 4 days** (9 December, 13 December, 22 December, 23 December), in 9 commits that touch a file of its name.
- **4 notes of changes**, one for each version: `docs/changes/SpatterLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_SpatterLab.py`** (55 lines): 27 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 2 (`verify_SpatterLab_beta_ver01.py`, `verify_SpatterLab_beta_ver02.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver04: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver03: 7 of 7 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
