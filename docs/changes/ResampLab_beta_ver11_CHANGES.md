# ResampLab_beta_ver11: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver10 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 18 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `+ = Once, Enter = actions, Esc = back` | `Tap Once to shuffle once.  Press Enter for a menu.` |
| `Esc = stop (then the count is not used)` | `Press Esc to stop.  The count is then not used.` |
| `Esc = stop; what is done is kept` | `Press Esc to stop.  What is done so far is kept.` |
| `Esc = stop (then no BCa)` | `Press Esc to stop.  There is then no BCa.` |
| `Any key = page 2` | `Press any key or tap the screen for page 2.` |
| `Any key = back` | `Press any key or tap the screen to go back.` |
| `Any key or tap = Help pages` | `Press any key or tap the screen for more help.` |
| `Any key = page 3` | `Press any key or tap the screen for page 3.` |
| `Any key = page 4` | `Press any key or tap the screen for page 4.` |
| `Soft keys: Once, x10, x100, x1000, Reset, More.  More: Ha, Stat, Exact, Info, CIs, BCa, Level (90/95/99%), Help.  Keys: + = Once, Enter = a menu of every action, Esc = back (it also stops a long run).` | `Buttons: Once, x10, x100, x1000, Reset, More.  More shows Ha, Stat, Exact, Info, CIs, BCa, Level (90/95/99%) and Help.  The + key does what Once does, Enter opens the menu, and Esc goes back or stops a long run.` |
| `Any key = page 5` | `Press any key or tap the screen for page 5.` |
| `Any key = page 6` | `Press any key or tap the screen for page 6.` |
| `Any key = continue` | `Press any key or tap the screen to go on.` |
| `0 = fresh; 1 to 9,999 repeats a run` | `0 makes new numbers; 1 to 9,999 repeats a run` |
| `0.5 to 0.999 (0.95 = 95%)` | `From 0.5 to 0.999; 0.95 means 95%` |
| `The level must be between 0.5 and 0.999 (0.95 = 95%).` | `The level must be from 0.5 to 0.999, where 0.95 means 95%.` |
| `Could random reassignment of the photo labels produce this difference in mean prison sentences? Use the mock-jury example and tap Once, then x1000.` | `Could random reassignment of the photo labels produce this difference in mean prison sentences? Choose Load a preset, and then MockJury: Unattr. v Beaut. Tap the Once button, and then tap x1000.` |
| `Any key = menu` | `Press any key or tap the screen for the menu.` |

## Checks

- `verify/round105/test/test_ResampLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver10 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver10 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
