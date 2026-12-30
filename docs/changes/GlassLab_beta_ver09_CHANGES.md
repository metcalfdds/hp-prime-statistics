# GlassLab_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 25 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Drag across the rows to change k, or press Left and Right.` | `Drag across the rows, or press the left or right arrow key, for k.` |
| `Drag the red line, or press Left and Right. Set: other numbers.` | `Drag the red line, or press the left or right arrow key, to move it.` |
| `1/2, tap or key = next page, Esc = back` | `Page 1 of 2.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/2, tap or key = back to the chart` | `Page 2 of 2.  Tap the screen to go back to the chart.` |
| `tap or key = back to the chart` | `Press any key or tap the screen to go back to the chart.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/10, tap or key = next page, Esc = back` | `Page 1 of 10.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/10, tap or key = next page, Esc = back` | `Page 2 of 10.  Tap the screen for page 3.  Press Esc to go back.` |
| `from the middle line, the larger k.  Left and Right change` | `from the middle line, the larger k.  The left and right` |
| `k by 0.1, and Up and Down by 1.  The soft key k, or a tap` | `keys change k by 0.1, up and down by 1.  The button k, or a tap` |
| `3/10, tap or key = next page, Esc = back` | `Page 3 of 10.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/10, tap or key = next page, Esc = back` | `Page 4 of 10.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/10, tap or key = next page, Esc = back` | `Page 5 of 10.  Tap the screen for page 6.  Press Esc to go back.` |
| `6/10, tap or key = next page, Esc = back` | `Page 6 of 10.  Tap the screen for page 7.  Press Esc to go back.` |
| `Window, Found = type the means; Width = type` | `Window and Found let you type the means, and Width` |
| `;` | `.` |
| `Data = other windows, or measurements in two lists.` | `Data has other windows, or measurements in two lists.` |
| `7/10, tap or key = next page, Esc = back` | `Page 7 of 10.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/10, tap or key = next page, Esc = back` | `Page 8 of 10.  Tap the screen for page 9.  Press Esc to go back.` |
| `9/10, tap or key = next page, Esc = back` | `Page 9 of 10.  Tap the screen for page 10.  Press Esc to go back.` |
| `10/10, tap or key = back to the chart` | `Page 10 of 10.  Tap the screen to go back to the chart.` |
| `Use the example fragments.` | `The example fragments open first, with the` |
| `Compare the match-interval result with the likelihood` | `match-interval result. Then tap Menu, and choose` |
| `ratio.` | `Refractive index: the LR to read the likelihood ratio.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_GlassLab.py`: 178 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
