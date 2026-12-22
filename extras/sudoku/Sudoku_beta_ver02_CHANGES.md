# Sudoku_beta_ver02: changes (22 December 2026)

Round 117: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `Sudoku_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round117/fix_Sudoku.py` builds this version from beta ver01.

## What changed

1. **"Tap New to play" is said while New is on the screen.** After Watch and after Solve the soft keys were still Watch, Solve, Type, Restart, Help and More, so the key that the panel named was not there.
2. **After a finished game Hint, Check, Solve and the pencil marks say that the puzzle is finished.** They did nothing and said nothing.
3. **Undo leaves a finished board whole.** It took digits out of a finished puzzle, and none could be put back.
4. **Hint says "an 8".** It said "only a 8" and "a 8 fits in only one square".
5. **Help while a puzzle is typed opens at "Your own puzzles",** page 6. It opened at page 1.
6. **A first page says what the program does and what to do first.** It shows once after the program was checked or sent. The version stands there, behind the first menu, and on the last help page.
7. **"Working ..." shows** while Hint works out a square, or all pencil marks are filled in (1.7 s and 1.9 s by the count of steps).
8. **A board full of pencil marks is drawn faster,** by the count of steps about 0.8 s where it was 1.1 s.
9. **A complex number in M9 is refused in words,** as a number that is not whole is.

The puzzles, the solver, My games and its line and r are the same as before.

## For the book and the pages

- The book no longer has a part on Sudoku.
- The Prime Loader and the starter pack hold the version before; `extras/sudoku/README.md` names beta 2a.
- The version number `beta ver01` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_Sudoku.py`: 72 checks, 0 failed. Its numbers are worked out apart from the program.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round117/calculator_check.md` has the steps.
- Limits: The 24 puzzles were checked for one answer each again. The times were worked out from the number of steps, not measured. `build/` still makes beta 2a.

## Choices that the screen explains

- The clock runs only while the board is on the screen: help page 8 says so.
- Solve and Watch are not kept in My games: help page 8 says why.
- The levels are the program's own: the last help page says so.
