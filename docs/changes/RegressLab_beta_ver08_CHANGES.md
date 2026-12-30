# RegressLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 37 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Tap a point, or press the Left` | `Tap a point, or press the left or` |
| `and Right keys to step through.` | `right arrow key, to read it.` |
| `tap a degree to use it; any key = back` | `Tap a degree to use it, or press any key to go back.` |
| `out of the model: tap to put it in` | `Not in the model.  Tap it to put it in.` |
| `tap one to put it in or out; any key = back` | `Tap one to put it in or take it out.  Press any key to go back.` |
| `tap or key = back to the chart` | `Press any key or tap the screen to go back to the chart.` |
| `not show that depth does (p = 0.1510): Model, tap depth.` | `not show that depth does (p = 0.1510): tap Model, then depth.` |
| `tap or key = the chart` | `Press any key or tap the screen to see the chart.` |
| `HP's example, with HP's fit.  Model` | `HP's example, with HP's fit.  Tap` |
| `shows which terms earn their place.` | `Model: which terms earn a place?` |
| `Galileo's ramp.  Press + to add a` | `Galileo's ramp.  Press the + key for` |
| `term; Model tests each degree.` | `another term.  Tap Model for tests.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/7, tap or key = next page, Esc = back` | `Page 1 of 7.  Tap the screen for page 2.  Press Esc to go back.` |
| `Data = your own lists, C0-C9 or D0-D9, or an example` | `Data: your own lists, C0-C9 or D0-D9, or an example.` |
| `Model = which degree, or which predictors, earn a place` | `Model: which degree, or which predictors, earn a place.` |
| `Coefs = each coefficient, its SE and its interval` | `Coefs: each coefficient, its SE and its interval.` |
| `Tails = every test, with the probability below and above it` | `Tails: every test, with the probability below and above it.` |
| `View = the fit, or the residuals` | `View: the fit, or the residuals.` |
| `Menu (or Enter) = a curve or several, level, every number` | `Menu has a curve, several predictors, the level, every number.` |
| `+ and` | `The + and` |
| `keys = one degree more or less, for a curve` | `keys give a curve one degree more or less.` |
| `Left, Right keys = the marker, or the next point` | `Left and right arrow keys move the marker, or pick a point.` |
| `Esc = leave RegressLab` | `Press Esc to leave RegressLab.` |
| `2/7, tap or key = next page, Esc = back` | `Page 2 of 7.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/7, tap or key = next page, Esc = back` | `Page 3 of 7.  Tap the screen for page 4.  Press Esc to go back.` |
| `under Menu, Level of the intervals.` | `with Level of the intervals in the menu.` |
| `4/7, tap or key = next page, Esc = back` | `Page 4 of 7.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/7, tap or key = next page, Esc = back` | `Page 5 of 7.  Tap the screen for page 6.  Press Esc to go back.` |
| `6/7, tap or key = next page, Esc = back` | `Page 6 of 7.  Tap the screen for page 7.  Press Esc to go back.` |
| `under Menu, Load an example, and each one opens on a page` | `under Load an example in the menu, and each opens on a page` |
| `7/7, tap or key = back to the chart` | `Page 7 of 7.  Tap the screen to go back to the chart.` |
| `Choose an example and drag the red marker along the` | `Drag the red marker along the example's fitted curve,` |
| `fitted curve.` | `and read the prediction at that position.` |
| `Read the prediction at that position.` | `Tap the Data button for other examples.` |
| `Enter: the menu.  Esc: leave RegressLab.` | `Press Enter for the menu, or press Esc to leave RegressLab.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/round105/test/test_RegressLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_RegressLab.py`: 206 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
