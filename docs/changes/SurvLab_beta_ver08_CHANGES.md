# SurvLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `steps ... (Esc = no band)` | `steps.  Press Esc for no band.` |
| `Band skipped (Esc): Band key to draw it` | `The band was skipped.  Tap Band to draw it.` |
| `= event, tap plot = read, Ent = menu, help; Esc = back` | `Tap the plot, or press the left or right arrow key, to read a week.` |
| `Try a smaller % (soft keys), or report S at the end.` | `Tap a smaller %, or report S at the end.` |
| `= %, CI = log-log/linear, Ent = menu, help; Esc = back` | `Tap a percent below for its quantile.  Tap CI to change the interval.` |
| `1/3, tap a bar = what it is, Ent = menu, Esc = back` | `Page 1 of 3.  Tap a bar to see what it is.  Tap Next for page 2.` |
| `2/3, Ent = menu, Esc = back` | `Page 2 of 3.  Tap Next for page 3.  Press Enter for the menu.` |
| `2/3, tap a line = what it is, Ent = menu, Esc = back` | `Page 2 of 3.  Tap a line to see what it is.  Tap Next for page 3.` |
| `3/3, tap = what it is, Ent = menu, Esc = back` | `Page 3 of 3.  Tap a line to see what it is.  Press Esc to go back.` |
| `= scroll, tap row = info, Ent = menu, help; Esc = back` | `Tap a row to read it.  The up and down arrow keys show more rows.` |
| `Tap a bar (or  … ) to read its interval` | `Tap a bar, or press the left or right arrow key, for its interval.` |
| `= interval, Ent = menu, Esc = back` | `Press Enter for the menu, or press Esc to go back.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Page 1/7, any key = next, Esc = leave` | `Page 1 of 7.  Tap the screen for page 2.  Press Esc to go back.` |
| `Page 2/7, any key = next, Esc = leave` | `Page 2 of 7.  Tap the screen for page 3.  Press Esc to go back.` |
| `Linear (soft key CI): S` | `Linear (the button CI): S` |
| `Page 3/7, any key = next, Esc = leave` | `Page 3 of 7.  Tap the screen for page 4.  Press Esc to go back.` |
| `Page 4/7, any key = next, Esc = leave` | `Page 4 of 7.  Tap the screen for page 5.  Press Esc to go back.` |
| `Page 5/7, any key = next, Esc = leave` | `Page 5 of 7.  Tap the screen for page 6.  Press Esc to go back.` |
| `KM plot: tap or drag on it = a red cursor that … reads S(t), its CI and n at risk;  …  = event … to event.  Soft keys: CI, Band, Zoom, H(t); More: … Pool, Median, Test, Life, Help.  Ent = all as a menu.` | `KM plot: tap it, or drag on it, for a red cursor that … reads S(t), its CI and n at risk.  Arrow keys go from event … to event.  Buttons: CI, Band, Zoom, H(t); under More: … Pool, Median, Test, Life, Help.  Enter has them as a menu.` |
| `Page 6/7, any key = next, Esc = leave` | `Page 6 of 7.  Tap the screen for page 7.  Press Esc to go back.` |
| `Page 7/7, any key = leave` | `Page 7 of 7.  Press any key or tap the screen to go back.` |
| `What fraction of participants have gone this long without … a recorded re-arrest? … Choose Kaplan-Meier plot for the example data. … Follow the steps from left to right.` | `What fraction of participants have gone this long … without a recorded re-arrest? … Choose Kaplan-Meier plot for the example data. Tap the … plot, or press the right arrow key, to follow the steps … from left to right.` |

## Checks

- `verify/standard/tests/test_SurvLab.py`: 62 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
