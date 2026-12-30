# ScatterLab_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 34 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Tap the plot to add points, or Data = example.` | `Tap the plot to add points, or tap Data for an example.` |
| `Del: tap a point to remove it.` | `Tap a point to remove it.` |
| `Tap = new point; press a point, drag = move.` | `Tap the plot to add a point.  Drag a point to move it.` |
| `= handle,  …  = move, Ent = reveal, Esc = done` | `When your line is ready, press Enter to see the best line.` |
| `+/- = pick,  …  = move, Ent = menu, Esc = quit … +/- = pick, Ent = menu, Esc = back to Add` | `The + and − keys pick a point, and the arrow keys move it. … Press Esc to go back to adding points.` |
| `Point 1 selected; +/- picks another.` | `Point 1 is selected.  Press the + or − key to pick another.` |
| `any key or tap = back to the plot` | `Press any key or tap the screen to go back to the plot.` |
| `can change r a lot (Menu > far-out point).` | `can change r a lot.  The menu can add one.` |
| `Menu > Inference: a 95% interval for the population's r (` | `Choose Inference in the menu for a 95% interval for` |
| `),` | `, the` |
| `by Fisher's z: close when x and y vary normally together.` | `population's r (Fisher's z; close when x and y vary normally).` |
| `Menu > Least squares as calculus: the derivation.` | `Choose Least squares as calculus in the menu for the derivation.` |
| `Menu > far-out point puts one on the line, 3 SDs right of` | `Choose Add a far-out point in the menu: it goes 3 SDs right of` |
| `Add: tap the plot = new point (40 at most);` | `Add: tap the plot to add a point (40 at most).` |
| `press a point and drag = move it.` | `Press on a point and drag to move it.` |
| `Del: tap a point.  Resid: residuals.` | `Del: tap a point to delete it.  Resid shows the residuals.` |
| `Guess: your line.  Any key ends a drag.` | `Guess: drag a line of your own.  Any key ends a drag.` |
| `+/- pick a point, arrows move it one tick,` | `The + and − keys pick a point; the arrow keys move it one tick.` |
| `0 = fit window, Ent = menu, Esc = quit (it asks before it` | `0 fits the window.  Enter opens the menu.  Esc quits (it asks first` |
| `drops points of yours that are not saved).` | `when points of yours are not saved).` |
| `Data > Save puts x in C1 and y in C2.  Then open` | `Tap Data, then Save, to put x in C1 and y in C2.  Then open` |
| `Tap the equation: least squares as calculus.` | `Tap the equation to see least squares as calculus.` |
| `this far from 0?  Menu > Inference answers with a t-test:` | `this far from 0?  Inference in the menu answers with a t-test:` |
| `Menu > Bands draws two 95% bands around the line:` | `Bands in the menu draws two 95% bands around the line:` |
| `Data > Anscombe's quartet: four sets of points` | `Tap Data, and choose Anscombe's quartet: four sets` |
| `with nearly the same r and line, and four very` | `with nearly the same r and line, and with very` |
| `/` | `Page` |
| (new) | `of` |
| `or tap = page, Esc = plot` | `.  Arrow keys turn the page, Esc goes back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Tap Data and choose Poverty vs crime (SYNTHETIC). … Each point is one of 16 counties. Move one point. How … much does the fitted line for all 16 counties change? … Any key or tap = start` | `Tap the Data button, and choose Poverty vs crime … (SYNTHETIC). Each point is one of 16 counties. …  … Drag one point. How much does the fitted line for all … 16 counties change? … Press any key or tap the screen to start.` |
| `No point selected: +/- picks one.` | `No point is selected.  Press the + or − key to pick one.` |
| `.  Add = back to adding.` | `.  Tap Add to go back to adding points.` |
| `Data > Save keeps your points in C1 and C2.` | `Tap Data and choose Save to keep your points in C1 and C2.` |

## Checks

- `verify/round105/test/test_ScatterLab.py`: 29 checks, 0 failed.
- `verify/standard/tests/test_ScatterLab.py`: 184 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
