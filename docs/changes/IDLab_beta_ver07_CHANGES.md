# IDLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 19 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Tap a row to read it.` |
| `Tap or key = back` | `Press any key or tap the screen to go back.` |
| `Tap or drag: length.  Left/Right: 1 mm.  Up/Down: 10 mm.` | `Drag, or press an arrow key, to change the length of the femur.` |
| `The case found 0.  Left and Right try other numbers.` | `The case found 0.  You can try other numbers of matches.` |
| `Left/Right: 1 match fewer or more.  Up/Down: 10.` | `Press the left or right arrow key for 1 match fewer or more.` |
| `Up/Down or a tap: the group to compare with.` | `Tap a group to compare with it, or press an arrow key.` |
| `Tap or Left/Right: N.  Up/Down: 2, 40,479 or 105,847 missing.` | `Tap the chart, or press an arrow key, to change N.` |
| `Tap a row, or press Up or Down, to see its numbers on the` | `Tap a row, or press an arrow key, to see its numbers on the` |
| `second line under the chart.  Drop (the soft key, or the minus` | `second line under the chart.  Drop (the button, or the minus` |
| `numbers.  The title then says 'your numbers'.  Menu, W.` | `numbers.  The title then says 'your numbers'.  To get the` |
| `Johnson's case brings back the paper's numbers and N.` | `paper's numbers back, choose W. Johnson's case in the menu.` |
| `LR is 29,153.  On its page Left and Right try other numbers of` | `LR is 29,153.  On its page the arrow keys try other numbers of` |
| `its page Up and Down choose the group.` | `its page the up and down arrow keys choose the group.` |
| `/12, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 12.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Start with the case supplied.` | `Start with the case supplied. Tap a finding's row to read` |
| `Inspect one finding's likelihood ratio, then look at the` | `its likelihood ratio, and then read the combined result` |
| `combined result.` | `in the row named Product.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_IDLab.py`: 133 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
