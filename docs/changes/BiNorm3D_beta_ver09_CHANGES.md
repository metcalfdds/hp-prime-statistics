# BiNorm3D_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 27 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Drag the picture to turn it.` |
| `Shots, or a tap on` | `Tap Shots or the plot` |
| `the plot: 50 more` | `to fire 50 shots.` |
| `any key or tap = the picture` | `Press any key or tap the screen to see the picture.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/8, tap or key = next page, Esc = back` | `Page 1 of 8.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/8, tap or key = next page, Esc = back` | `Page 2 of 8.  Tap the screen for page 3.  Press Esc to go back.` |
| `Drag the red line, or use Left and Right.` | `Drag the red line, or press the left or right arrow key.` |
| `3/8, tap or key = next page, Esc = back` | `Page 3 of 8.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/8, tap or key = next page, Esc = back` | `Page 4 of 8.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/8, tap or key = next page, Esc = back` | `Page 5 of 8.  Tap the screen for page 6.  Press Esc to go back.` |
| `higher up. Arrows do the same, 10` | `higher up. The arrow keys do the same, 10` |
| (new) | `and` |
| `+ (or the` | `+, or the` |
| `and + keys):` | `and + keys, change` |
| `Slice: on or off. From above, tap or drag the plot (or Left, Right)` | `Slice: on or off. From above, drag the plot or press an arrow key` |
| `Menu (Enter): set` | `Tap Menu or press Enter to set` |
| `exactly, the views, the slice, reset, the grid` | `exactly, and for the views,` |
| `while dragging, timing, HP's examples, help, quit. Esc = quit.` | `the grid, timing, HP's examples, help, and Quit. Esc quits too.` |
| `6/8, tap or key = next page, Esc = back` | `Page 6 of 8.  Tap the screen for page 7.  Press Esc to go back.` |
| `7/8, tap or key = next page, Esc = back` | `Page 7 of 8.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/8, tap or key = back to the picture` | `Page 8 of 8.  Tap the screen to go back to the picture.` |
| `Use the example surface.` | `Start with the example surface. Tap the ρ− or the ρ+` |
| `Change the correlation, then select Cont to see it from` | `button to change the correlation.` |
| `above.` | `Then tap Cont to see the surface from above.` |
| `Enter: the menu. Help there has 8 pages.` | `Press Enter for the menu. Help there has 8 pages.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_BiNorm3D.py`: 164 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
