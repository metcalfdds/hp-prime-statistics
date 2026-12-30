# BetaDistLab_beta_ver03: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver02 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 12 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Model estimates, not norms. Arrows move the cutoff.` | `Model estimates, not norms. The arrow keys move the cutoff.` |
| `Tap or press a key to return.` | `Tap the screen or press any key to go back.` |
| `Before rounding, t = a + b. Tap or press a key to return.` | `Before rounding, t = a + b.  Tap or press any key to go back.` |
| `p is the probability of a correct answer. Tap a bar.` | `p is the probability of a correct answer. Tap a bar to read it.` |
| `Left and Right move one step. Up and Down move five.` | `The left and right arrow keys move one step, up and down five.` |
| `Choose Menu, then Percentiles. Each row gives two` | `Tap Menu, and choose Percentiles. Each row gives two` |
| `Tap a bar or use Left or Right to move the cutoff.` | `Tap a bar, or press the left or right arrow key, to move the cutoff.` |
| `Choose Menu, Your own scores, then Data.` | `Tap Menu, choose Your own scores, and then choose Data.` |
| `11/11   Tap or press a key to return.` | `Page 11 of 11.  Tap the screen or press any key to go back.` |
| `/11   Tap or press a key to continue. Esc goes back.` | `Page  …  of 11.  Tap for the next page.  Press Esc to go back.` |
| `Move the cutoff with the arrows. Compare the two rows.` | `Move the cutoff with the arrow keys. Compare the two rows.` |
| `Tap or press any key to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_BetaDistLab.py`: 178 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver02 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver02 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
