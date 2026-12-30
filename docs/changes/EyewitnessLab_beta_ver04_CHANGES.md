# EyewitnessLab_beta_ver04: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver03 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 17 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Up, Down` | `Press the up or down arrow key.` |
| `Left, Right` | `Left or right arrow key` |
| `1. How sure was the witness right after choosing?  Press Left or` | `1. How sure was the witness right after choosing?  Press the left` |
| `Right to change the confidence level.` | `or right arrow key to change the confidence level.` |
| `lineup?  Press Up or Down.` | `lineup?  Press the up or down arrow key.` |
| `one adds no information.  Up and Down change the probability` | `one adds no information.  The up and down arrow keys set` |
| `before the lineup.` | `the probability before the lineup.` |
| `12/12  Tap or press Right to exit. Left goes back.` | `Page 12 of 12.  Tap the screen or press Esc to leave Help.` |
| `/12  Tap or press Right for next. Left goes back. Esc exits.` | `of 12.  Arrow keys turn the page.  Press Esc to leave Help.` |
| `Tap or press a key to return.` | `Tap the screen or press any key to go back.` |
| `Tap a study or use Up or Down.` | `Tap a study to choose it.` |
| `Left, Right` | `Left or right … arrow key` |
| `No one changed their answer, so the words carry the same weight. Press Right to change the percentage.` | `No one changed their answer, so the words carry the same weight. Press the right arrow key to change the percentage.` |
| `Drag the red line or press Left or Right.` | `Drag the red line, or press the left or right arrow key.` |
| `Press Left to try a less confident witness.` | `Press the left arrow key to try a less confident witness.` |
| `Press Down to lower the probability before the lineup.` | `Press the down arrow key to lower the starting probability.` |
| `Tap or press a key to begin.` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_EyewitnessLab.py`: 66 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver03 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver03 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
