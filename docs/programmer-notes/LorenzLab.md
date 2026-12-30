# LorenzLab: notes for programmers

`extras/showcase/LorenzLab_beta_ver07.txt`. PPL only. One exported routine, `LorenzLab()`, and 30 private ones. A showcase program; it is in no student download.

## What it does

The Lorenz attractor. Three short rules with nothing random in them move a point, and its path draws two wings. A twin path that starts 0.001 away goes to the other wing after about 10 units of time: the butterfly effect. A second page plots the gap between the twins against time on a scale of powers of 10. A cloud of 20 points that start together spreads over both wings. A tap starts the paths at the place touched.

## How it is built

- **Classical Runge-Kutta of four stages (RK4),** in steps of 0.01: the rates at the start of the step, twice at its middle, and once at its end, and a move by their weighted mean. A run is 6,000 steps, to t = 60.
- **All paths move at once, as lists.** x, y, and z are lists with one number for each path, and the Prime does arithmetic on lists element by element. So one step is 24 PPL statements for 1 path or for 20. The cloud of 20 points costs hardly more than one point.
- **Two graphics, one copy to the screen,** as in ChaosLab. The paths are drawn with `LINE_P` in G2; a frame is G2 copied into G1 with the rings, the band, and the footer on top, and G1 goes to the screen in one step.
- **A frame is 10 steps.** The program looks for a key or a finger once in each frame, and any key or tap stops the run.
- **The gap is kept every 0.1 of time** for the second page's plot. For the cloud it is the widest distance from path 1 to any other.

## Decisions, and why

- **Lists, not loops.** A loop over 20 paths would be 20 times the statements. Before relying on it, a small probe (ListMath) checked on the Virtual Calculator that list arithmetic works element by element in the way the program needs.
- **Only path 1 of the cloud leaves a line,** in a soft gray. Twenty lines would hide the points.
- **The calculator's rounding is named as a butterfly too.** The Prime keeps 12 digits, and after about 20 units of time its path is not the path that more digits would give. Both are true paths of the wings. Help says so instead of hiding it.
- **The growth rate is measured, not quoted.** "About 10 times in every 2.5 units of time" comes from the verify script, which measures the rate over many pairs of twins.

## What we learned

- **How to test a program whose point is that small differences grow.** The PC runner has 16 digits and the Prime 12. The test makes the same steps again in NumPy, finds the true path with steps 20 times as small, and measures the gap's growth over many pairs of twins.
- **0.001 for each of x, y, and z is not 0.001 of distance.** Help gave the cloud half its true size.
- **A line of text about a line that was not drawn.** The sentence about the magenta line did not ask whether the line was on the screen.

## Limits, and what is not done

- Not run on a G1 or a G2.
- Lorenz's paper and book were not read; the header says where each fact was read.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 9 December 2026, 15:01 (commit `63373e6`, "Round 78, work in progress: LorenzLab's template, build script and first build (runs in the harness; no verify script yet, not yet Checked)").
- **Now:** beta ver05, 844 lines, 34,348 characters, 31 PPL routines.
- **Changed on 4 days** (9 December, 13 December, 22 December, 23 December), in 11 commits that touch a file of its name.
- **5 notes of changes**, one for each version: `docs/changes/LorenzLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_LorenzLab.py`** (53 lines): 30 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 2 (`verify_LorenzLab_beta_ver01.py`, `verify_LorenzLab_beta_ver02.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver05: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver04: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
