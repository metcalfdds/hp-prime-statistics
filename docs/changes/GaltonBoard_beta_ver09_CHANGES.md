# GaltonBoard_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 28 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `⇆ = p, ⇅ = rows (clear), tap bar = info, Esc = quit` | `Tap Drop.  Drag over the pegs to change p.  Tap a bar to read it.` |
| `5,000 balls: the board is full (Menu, Reset)` | `5,000 balls: the board is full. Choose Reset in the menu.` |
| `pouring: n =` | `Pouring: n =` |
| `, lift your finger = stop` | `.  Lift your finger to stop.` |
| `, tap, 0 or Esc = stop` | `.  Tap the screen to stop.` |
| `dropping` | `Dropping` |
| `, the last balls are landing` | `.  The last balls are landing.` |
| `3 to 12 rows; the bins are 0 .. R right bounces` | `How many rows of pegs, from 3 to 12` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `any key = page 2, Esc = back` | `Tap the screen for page 2, or press Esc to go back.` |
| `Menu, Overlay: once more adds the normal curve, in green.` | `Choose Overlay in the menu again for the normal curve, in green.` |
| `Try it: Up for 12 rows; then Left a few times, and watch the` | `Try it: press the up arrow key for 12 rows, then the left one, and` |
| `shape lean to one side.` | `watch the shape lean to one side.` |
| `any key = page 3, Esc = back` | `Tap the screen for page 3, or press Esc to go back.` |
| `Drop: one ball, and you watch it fall. The - key does the same.` | `Drop: one ball, and you watch it fall. The − key does the same.` |
| `Rows: how many rows. Menu: everything else; so does Enter.` | `Rows changes the number of rows. Tap Menu for the rest.` |
| `Tap a bar: its numbers. Tap it again: the paths that lead there.` | `Tap a bar for its numbers. Tap it again for the paths to it.` |
| `⇆ change p by 0.05, ⇅ change the rows by 1. A new p or R` | `Left and right arrow keys change p, up and down the rows. This` |
| `any key = page 4, Esc = back` | `Tap the screen for page 4, or press Esc to go back.` |
| `any key = page 5, Esc = back` | `Tap the screen for page 5, or press Esc to go back.` |
| `Tap a bar, or press ⇆, to pick another k. The four numbers` | `Tap a bar, or press an arrow key, for another k. The four numbers` |
| `any key = page 6, Esc = back` | `Tap the screen for page 6, or press Esc to go back.` |
| `any key = back` | `Press any key or tap the screen to go back.` |
| `, any key = back` | `.  Press any key to go back.` |
| `tap this bar again = its paths, another bar = its numbers` | `Tap this bar again for its paths, or another bar for its numbers.` |
| `Drop balls through the pegs.` | `Tap Drop to drop one ball, or tap ×100 to drop 100 balls.` |
| `Menu, Help has six pages.` | `Choose Help in the menu for six pages of help.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_GaltonBoard.py`: 83 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
