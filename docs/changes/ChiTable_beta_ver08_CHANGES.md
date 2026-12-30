# ChiTable_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 27 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Any key = page 6, Esc = leave` | `Tap the screen for page 6, or press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Any key = page 2, Esc = leave` | `Tap the screen for page 2, or press Esc to go back.` |
| `Any key = page 3, Esc = leave` | `Tap the screen for page 3, or press Esc to go back.` |
| `ChiTable help 3/8: Touch, soft keys and plots` | `ChiTable help 3/8: Buttons, touch and plots` |
| `Soft keys on the results pages and plots: Prev and Next turn the` | `The buttons on results pages and plots: Prev and Next turn the` |
| `page (or go to the next plot);` | `page, or go to the next plot.  Bars, Mosaic, Curve open a plot.` |
| `Bars, Mosaic, Curve jump there.  Menu:` | `Menu has` |
| `and p follow; Up / Down do it too.` | `and p follow.  The up and down arrow keys do it too.` |
| `Mosaic: Morph (or +) changes the observed counts, step by` | `Mosaic: Morph or the + key moves the observed counts, step by` |
| `Any key = page 4, Esc = leave` | `Tap the screen for page 4, or press Esc to go back.` |
| `.05 .10 .20 it jumps to the nearest one;  …   …  step through those … values; Reset = 0.05.` | `.05 .10 .20 it jumps there, and the left and right arrow keys step … through them.  Reset goes back to 0.05.` |
| `Any key = page 5, Esc = leave` | `Tap the screen for page 5, or press Esc to go back.` |
| `Any key = page 7, Esc = leave` | `Tap the screen for page 7, or press Esc to go back.` |
| `Any key = page 8, Esc = leave` | `Tap the screen for page 8, or press Esc to go back.` |
| `Any key = back          ChiTable beta ver07, December 2026` | `Press any key or tap the screen to go back.   ChiTable beta ver07` |
| `Load a two-way table from Examples. … Each cell counts people with both its row and column … labels. … Open the observed-versus-expected plot.` | `Choose Examples, and then choose one of the two-way … tables. Each cell counts people with both its row and … column labels. … Tap the Bars button to see each observed count beside … its expected count.` |
| `Any key or tap = start     ChiTable beta ver07, December 2026` | `Press any key or tap the screen to start.   ChiTable beta ver07` |
| `Tap a cell to type its count.  Run: the test.` | `Tap a cell to type its count.  Then tap Run to do the test.` |
| `Tap a cell: how its E is made.  Red frame: E < 5.` | `Tap a cell to see how its E is made.  A red frame means E < 5.` |
| `A row or column would add to 0: lift = refused` | `A row or column would add to 0, so it is refused` |
| `drag a solid bar` | `Drag a solid bar.` |
| `of the gray 'all' bar; O becomes E.  Tap = stop` | `of the gray 'all' bar; O becomes E.  Tap the screen to stop.` |
| `of the gray 'all' bar; tiles hold E.  Tap = back` | `of the gray 'all' bar; tiles hold E.  Tap the screen to go back.` |
| `drag` | `Drag this line.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |

## Checks

- `verify/standard/tests/test_ChiTable.py`: 105 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
