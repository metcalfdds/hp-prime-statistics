# TrussLab: notes for programmers

`extras/showcase/TrussLab_beta_ver05.txt`. PPL only. One exported routine, `TrussLab()`, and 42 private ones, all named `jw...`. The engineering showcase; it is in no student download. Help page 4 of the program tells how the forces are worked out.

## What it does

A truss bridge (Warren, Pratt, or Howe), 24 m long in 6 panels, with a load that a finger drags across. Each bar is blue when stretched and red when squeezed, and thicker for a bigger force. A plot under the bridge shows the picked bar's force for every place of the load: its influence line.

## How it is built

- **The method of joints.** Each joint stands still, so the forces on it add up to nothing, across and up. Two equations for each joint give as many equations as unknowns (the bars and the three support forces): 26 for the Warren, 24 for the other two.
- **Gaussian elimination with partial pivoting, written in PPL** (`jwSolve`), where a reader of the program can follow it.
- **The system is solved five times, once only.** One solution for a load of 1 at each of the five bottom joints between the supports, for each truss; `jwSetType` keeps the answers.
- **Any load at any place is a mix of two kept answers** (`jwForce`). The deck hands a load between two joints to those two joints by the lever rule, and the forces are linear in the load. So a drag needs no solving at all.

## Decisions, and why

- **Solve once, mix afterwards.** That is why the page keeps up with a finger. The same kept answers give the plot under the bridge.
- **The bars weigh nothing,** and the load stands on the bottom joints. Help page 4 says so.
- **A force smaller than a billionth of the load is set to 0,** so that a bar that carries nothing is drawn thin and gray.
- **A half is rounded as on paper.** A force is shown with one decimal after 0.0000001 is added, so that a force exactly half-way between two tenths rounds up on 12 digits as it does by hand.

## What we learned

- **A sentence that held for the inner bars only.** Help described the Pratt's forces, and the page showed others for the end bars.
- **The largest size printed with both signs.** The scale of the plot showed a force of a sign that the bar never takes.
- **Both faults were in words and labels, not in the forces.** The test works every force out again with `numpy.linalg.solve`, from equations written apart from the program: 325 forces.

## Limits, and what is not done

- Not run on a G1 or a G2.
- The history on help page 2 was not looked up again after the first version.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 6 December 2026, 12:52 (commit `f6ea3cf`, "Round 59: TrussLab beta ver01, the second showcase program (the bridge truss)").
- **Now:** beta ver04, 1,011 lines, 40,177 characters, 43 PPL routines.
- **Changed on 6 days** (6 December, 7 December, 9 December, 13 December, 22 December, 23 December), in 13 commits that touch a file of its name.
- **4 notes of changes**, one for each version: `docs/changes/TrussLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_TrussLab.py`** (58 lines): 27 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_TrussLab_beta_ver01.py`).
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver04: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver03: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
