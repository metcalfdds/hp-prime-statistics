# TippettLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 18 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). A button, Type an LR, stands under the numbers of both charts; a tap on it opens the form that a tap on LR = opened, which still works. The routines tpFrHelp and tpFrNote are now tpLrFrHelp and tpLrFrNote, because the Math Lab TwinPrimeLab_Claude has routines of the old names. The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Type an LR … Type an LR` |
| `in it.  Drag the red line, or Left, Right.` | `in it.  Drag the red line to move it.` |
| `Drag the red line, or press Left and` | `Drag the red line, or press the left or right` |
| `Right.  Tap LR = to type an LR.` | `arrow key, to move it.` |
| `its cost.  Drag the red line.` | `its cost.  Drag the red line to move it.` |
| `An LR from` | `Type an LR from` |
| `The red line` | `An LR for the red line` |
| `1/2, tap or key = next page, Esc = back` | `Page 1 of 2.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/2, tap or key = back to the chart` | `Page 2 of 2.  Tap the screen to go back to the chart.` |
| `Drag the red line, or press Left and Right (0.1) or Up and` | `Drag the red line to move it, and read both proportions at the` |
| `Down (1), and read both proportions at the right.  A tap on` | `right.  The left and right arrow keys move it 0.1, up and down 1.` |
| `LR = at the right opens a form to type an LR for the line.` | `To choose an LR yourself, tap the button Type an LR.` |
| `The soft key Style switches between the two ways, and the` | `The button Style switches between the two ways, and the` |
| `The soft key Bars draws the two kinds of LRs as bars` | `The button Bars draws the two kinds of LRs as bars` |
| `/8, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 8.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Use the validation data and move the likelihood-ratio … threshold.` | `A practice set opens first. Drag the red line to move the … likelihood-ratio threshold, and read how many pairs … of each kind lie above it.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_TippettLab.py`: 85 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
