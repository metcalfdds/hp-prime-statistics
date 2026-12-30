# TDist3D_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 21 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Drag the picture to turn it.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/6, tap or key = next page, Esc = back` | `Page 1 of 6.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/6, tap or key = next page, Esc = back` | `Page 2 of 6.  Tap the screen for page 3.  Press Esc to go back.` |
| `For a value in between, use Menu > Set` | `For a value in between, choose Set` |
| `exactly.` | `exactly in the menu.` |
| `3/6, tap or key = next page, Esc = back` | `Page 3 of 6.  Tap the screen for page 4.  Press Esc to go back.` |
| `Arrows: Left and Right turn it; Up and Down look from higher or` | `The left and right arrow keys turn it; up and down look from` |
| `lower; 10` | `higher or lower, 10` |
| (new) | `and` |
| `+ (or the` | `+, or the` |
| `and + keys): the next` | `and + keys, go to the next` |
| `In Curves, Up and Down move the slice, and tapping a curve` | `In Curves, up and down keys move the slice.  A tap on a curve` |
| `Menu (Enter): set` | `Tap Menu or press Enter to set` |
| `exactly, the views, the slice, reset, the grid` | `exactly, and for the views,` |
| `while dragging, frame timing, help, quit.  Esc = quit.` | `the slice, the grid, timing, help, and Quit.  Esc quits too.` |
| `4/6, tap or key = next page, Esc = back` | `Page 4 of 6.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/6, tap or key = next page, Esc = back` | `Page 5 of 6.  Tap the screen for page 6.  Press Esc to go back.` |
| `6/6, tap or key = back to the surface` | `Page 6 of 6.  Tap the screen to go back to the surface.` |
| `Move the red slice with the degrees-of-freedom keys.` | `Tap the ν− or the ν+ button to move the red slice.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_TDist3D.py`: 81 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
