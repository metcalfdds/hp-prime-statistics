# DamagesLab_beta_ver04: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver03 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 14 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Up, Down` | `Press the up or down arrow key.` |
| `Left, Right` | `Press the left or right arrow key.` |
| `Full bar = lost pay. Green = value today. Tap a bar.` | `Full bar = lost pay. Green = value today. Tap a bar to read it.` |
| `1. Press Up or Down to change pay growth.  Press Left or Right` | `1. The up and down arrow keys change pay growth.  The left and` |
| `to change the discount rate.  You can also tap the minus or` | `right arrow keys change the discount rate.  Or tap the minus or` |
| `plus box.  Tap Case to enter your own figures.` | `plus box.  Tap Case to type your own figures.` |
| `10/10  Tap or press Right to exit. Left goes back.` | `Page 10 of 10.  Tap the screen or press Esc to leave Help.` |
| `/10  Tap or press Right for next. Left goes back. Esc exits.` | `of 10.  Arrow keys turn the page.  Press Esc to leave Help.` |
| `Bars show balances. Tap a bar or press Left or Right.` | `Bars show balances. Tap a bar, or press the left or right arrow key.` |
| `. Tap the graph, or use arrows.` | `. Tap the graph to read it.` |
| `Tap a row or use Up or Down. Blue marks your choice.` | `Tap a row to choose it. Blue marks your choice.` |
| `Tap or press a key to return.` | `Tap the screen or press any key to go back.` |
| `Use Up or Down for pay growth and Left or Right` | `Use the up and down arrow keys for pay growth, left and right` |
| `Tap or press a key to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_DamagesLab.py`: 113 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver03 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver03 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
