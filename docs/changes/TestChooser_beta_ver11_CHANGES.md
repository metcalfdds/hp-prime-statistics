# TestChooser_beta_ver11: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver10 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `tap or any key = back, Quit = leave` | `Press any key or tap the screen to go back.  Or tap Quit.` |
| `tap = pick, ⇆⇅ = move, Ent = pick, Back = menu` | `Tap the answer that fits your study.  Tap Back for the menu.` |
| `tap = up` | `Tap to go up.` |
| `not on the Prime, tap or Ent = details` | `Not on the Prime.  Tap here for the details.` |
| `tap here or Ent = all the details` | `Tap here, or press Enter, for all the details.` |
| `tap the test or Ent = details, Back = up` | `Tap the test for its details.  Tap Back to go up one level.` |
| `tap = pick, ⇆⇅ = move, Ent = pick, Back = up` | `Tap the answer that fits.  Tap Back to go up one level.` |
| `tap twice or Ent = details, +/- = row/col` | `Tap a test twice for details.  The + key shows its row, − its column.` |
| `tap the test, ⇆⇅ + Ent = answer, Back = menu` | `Tap the test that fits the case.  Tap Back for the menu.` |
| `tap green = its details, Ent or tap = next` | `Tap the green test for its details, or tap elsewhere for the next case.` |
| `Right!  Any key or tap = its details, Back = menu` | `Right!  Tap the screen for its details.  Tap Back for the menu.` |
| `Ent or tap = new round, Back = menu` | `Tap the screen for a new round.  Tap Back for the menu.` |
| `tap or Ent = page 2, Back = menu` | `Tap the screen for page 2.  Tap Back for the menu.` |
| `tap or Ent = menu, Left = page 1` | `Tap the screen for the menu.  Left arrow key: page 1.` |
| `test.  Tap the test (or Ent) for its details page. Back = up a level;` | `test.  Tap the test for its details page.  Back goes up a level.` |
| `⇆⇅ and Ent work too.` | `The arrow keys and Enter work too.` |
| `Table: tap a cell to select it, tap it again (or Ent) for the details.` | `Table: tap a cell to select it.  Tap it again for the details.` |
| `Tap a row name or a column heading to highlight it (or + for` | `Tap a row name or a column heading to highlight it (or the + key` |
| `the row, - for the column).  The box in the top-left corner` | `for the row, − for the column).  The box in the top-left corner` |
| `switches to the one-sample column (so does Left from the` | `switches to the one-sample column.` |
| `first column).` | (new) |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Which test fits your study? Start with what you … recorded for each person, then say whether the` | `Which test fits your study? …  … Choose Guide me: the flowchart. Tap what you … recorded for each person, and then tap whether the` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/round105/test/test_TestChooser.py`: 17 checks, 0 failed.
- `verify/standard/tests/test_TestChooser.py`: 53 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver10 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver10 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
