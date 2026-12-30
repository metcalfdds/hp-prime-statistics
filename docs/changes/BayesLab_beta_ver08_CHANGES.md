# BayesLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 18 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `No data yet: press Data and` | `No data yet: tap Data and` |
| `Enter = what these numbers are, tap or any key = back` | `Press Enter for help on this page, or tap the screen to go back.` |
| `0.0001 to 1,000, and at least mean/100,000` | `From 0.0001 (or mean/100,000) to 1,000` |
| `any key or tap = the chart` | `Press any key or tap the screen to see the chart.` |
| `Prior, Data = choose the prior, type the data` | `Prior lets you choose the prior; Data, type the data.` |
| `Level = 90%, 95% or 99% for the two intervals` | `Level changes the two intervals: 90%, 95% or 99%.` |
| `Closer, Wider (or the + and` | `Closer and Wider, or the + and` |
| `keys) = zoom at the marker` | `keys, zoom at the marker.` |
| `+ Success, + Failure (or Up, Down keys) = add one case` | `+ Success and + Failure, or up and down arrow keys, add a case.` |
| `Reset = clear the data and keep the prior` | `Reset clears the data and keeps the prior.` |
| `Left, Right keys = move the marker one step` | `The left and right arrow keys move the marker one step.` |
| `Menu (or Enter) = the other studies, examples, help` | `Menu, or the Enter key, has other studies, examples and help.` |
| `Esc = leave BayesLab` | `Press Esc to leave BayesLab.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Tap or key = next page, Esc = back` | `Tap the screen for the next page, or press Esc to go back.` |
| `Tap or key = back` | `Press any key or tap the screen to go back.` |
| `Enter: the menu, with help and examples, four of them HP's.` | `Press Enter for a menu of help and examples, four from HP.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_BayesLab.py`: 124 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
