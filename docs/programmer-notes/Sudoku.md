# Sudoku: notes for programmers

`extras/sudoku/Sudoku_beta_ver05.txt`. PPL only. One exported routine, `Sudoku`, and 68 private ones, all named `su...`. A bonus, just for fun.

`docs/book/Appendix_F_For_HP_programmers_Draft105.md` is an older, longer account of how this program works inside, written for the book when the book still had it. `extras/sudoku/README.md` tells how to load it and how it was tested.

## What it does

A Sudoku game: 24 puzzles in four levels, each shown in a new disguise every time. It has Hint, Check, Undo, pencil marks, Watch (the solver at work, step by step), and Solve. It takes a puzzle typed in from a newspaper or from matrix M9, and keeps every puzzle a student finishes in "My games", with a plot of minutes against the number of clues.

## How it is built

- **The solver is a depth-first search that takes the tightest spot first.** Before every move it looks for an empty square with the fewest digits that fit, or a row, column, or box whose missing digit fits in the fewest squares. One choice: the move is forced. None: an earlier guess was wrong, so it backs up and tries that guess's next digit.
- **The counts are kept up to date, not counted again.** As a digit goes in or comes out (`suEPut`, `suETake`), the counts that the search needs are changed in place. A step costs a few hundred statements instead of thousands.
- **Pencil marks are bits.** Digit d is bit d of a square's number, so a square's marks are one number.
- **Esc stops a long search.** The search looks for Esc every 250 steps and shows a step count, so that a long search shows that it is working.
- **One solver, four jobs:** Watch, Solve, the hints, and the check that a typed puzzle has exactly one answer.
- **Every table is written into the program by a build script** (`extras/sudoku/build/`): the 27 rows, columns, and boxes, each square's 20 neighbors, the 24 puzzles and their answers, the pencil-mark strokes, and the help pages.
- **The puzzles were made on a PC** by a generator that uses a line-for-line Python copy of the program's own solver (`su_engine.py`).
- **A disguise is cheap and exact.** The digits are renamed at random, the rows and columns shuffled within their bands and stacks, and half the time the grid is turned over on its diagonal. No two games look alike, and each still has one answer.

## Decisions, and why

- **Watch shows how each square was filled:** the only digit for that square, the only square for that digit, or a guess (in orange, with a red flash when a guess is taken back).
- **The clock runs only while the board is on the screen.** Help page 8 says so.
- **Solve and Watch are not kept in My games;** help page 8 says why. My games is the data for an experiment that Roger wanted: "we could do an experiment to see how long it takes people to solve a puzzle compared to the number of initial clues".
- **The levels are the program's own.** The last help page says so.
- **Ideas from three other Sudoku programs are credited, and none of their code is used.** The header names each program and the idea taken from it.

## What we learned

- **Soft keys that turn over must turn back.** After Watch or Solve the panel said "Tap New", and New was not on the screen: the second set of soft keys had stayed.
- **A finished game is a state of its own.** Undo made a hole in a finished puzzle that could not be filled again. Hint and Check were silent after a finished game, because they only asked whether a game was on.

## Limits, and what is not done

- Beta 2a ran on the Virtual Calculator on 26 November 2026; not yet on a G1 or a G2. The times in the notes are counts of steps.
- `extras/sudoku/build/` still makes beta 2a; the later versions were made from it by the rounds' own scripts.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 26 November 2026, 10:14 (commit `c615046`, "The bonus, Sudoku beta 2a: starter pack v26 and the Prime Loader v2p").
- **Now:** beta ver03, 2,112 lines, 104,394 characters, 69 PPL routines.
- **Changed on 4 days** (26 November, 28 November, 22 December, 23 December), in 4 commits that touch a file of its name.
- **6 notes of changes**, one for each version: `extras/sudoku/Sudoku_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_Sudoku.py`** (153 lines): 72 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_Sudoku_beta2a.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver03: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver02: 7 of 7 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
