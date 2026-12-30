# LRLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 21 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first example's note takes the place of the instruction under the chart, so "Drag the red line to change x." now stands at the right while a note is shown. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Drag the red line … to change x.` |
| `the Left and Right keys.` | `the left or right arrow key.` |
| `or press Up and Down` | `or press an arrow key` |
| `Press Up and Down` | `Press an arrow key` |
| `tap or key = back` | `Press any key or tap the screen to go back.` |
| `tap or key = back to the chart` | `Press any key or tap the screen to go back to the chart.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/9, tap or key = next page, Esc = back` | `Page 1 of 9.  Tap the screen for page 2.  Press Esc to go back.` |
| `Hp, Hd = type a curve's mean and SD (standard deviation)` | `Hp and Hd: type a curve's mean and SD (standard deviation).` |
| `Value (or a tap on the numbers) = type the value seen` | `Value, or a tap on the numbers, lets you type the value seen.` |
| `Left, Right = move the red line; Up, Down = ten steps` | `Arrow keys move the red line; up and down go ten steps.` |
| `Menu (or Enter) = examples, counted evidence, help` | `Menu, or the Enter key, has examples, evidence and help.` |
| `2/9, tap or key = next page, Esc = back` | `Page 2 of 9.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/9, tap or key = next page, Esc = back` | `Page 3 of 9.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/9, tap or key = next page, Esc = back` | `Page 4 of 9.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/9, tap or key = next page, Esc = back` | `Page 5 of 9.  Tap the screen for page 6.  Press Esc to go back.` |
| `6/9, tap or key = next page, Esc = back` | `Page 6 of 9.  Tap the screen for page 7.  Press Esc to go back.` |
| `7/9, tap or key = next page, Esc = back` | `Page 7 of 9.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/9, tap or key = next page, Esc = back` | `Page 8 of 9.  Tap the screen for page 9.  Press Esc to go back.` |
| `9/9, tap or key = back to the chart` | `Page 9 of 9.  Tap the screen to go back to the chart.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_LRLab.py`: 118 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
