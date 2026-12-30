# Sudoku_beta_ver05: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 21 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Notes, Undo and Check` | `Notes, Undo, and Check` |
| `Fill the grid so that every row, every column` | `Fill the grid so that every row, every column,` |
| `the 0 key and Del. The arrow keys move the` | `the 0 key, and Del. The arrow keys move the` |
| `The row, column and box of the chosen square` | `The row, column, and box of the chosen square` |
| `yours that repeats one in its row, column or` | `yours that repeats one in its row, column, or` |
| `a row, column or box flashes gold when you` | `a row, column, or box flashes gold when you` |
| `column and box. The Enter menu can also fill in` | `column, and box. The Enter menu can also fill in` |
| `the square, because its row, column and box` | `the square, because its row, column, and box` |
| `or a row, column or box has only one square` | `or a row, column, or box has only one square` |
| `column or box light green.` | `column, or box light green.` |
| `fits (green), or a row, column or box where a` | `fits (green), or a row, column, or box where a` |
| `screen, so the menus, questions and help pages` | `screen, so the menus, questions, and help pages` |
| `Expert, 5 typed), the Hints to C4 and the` | `Expert, 5 typed), the Hints to C4, and the` |
| `(2024) and HPleak's (2023).` | `(2024), and HPleak's (2023).` |
| `typed), C4 the Hints and C5 the Checks.` | `typed), C4 the Hints, and C5 the Checks.` |
| `Notes, Hint and` | `Notes, Hint, and` |
| `(Erase, 0 or Del)` | `(Erase, 0, or Del)` |
| `its row, column` | `its row, column,` |
| `repeats a clue in its row, column or box, so one of the two is mistyped.` | `repeats a clue in its row, column, or box, so one of the two is mistyped.` |
| `entries already in its row, column and box. A hint` | `entries already in its row, column, and box. A hint` |
| `the right. Try to give each row, column and 3-by-3 box` | `the right. Try to give each row, column, and 3-by-3 box` |

## Checks

- `verify/standard/tests/test_Sudoku.py`: 72 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver04 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
