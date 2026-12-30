# RiskLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Rossi's fit takes 6 steps and a last look.  Esc = stop` | `Rossi's fit takes 6 steps and a last look.  Press Esc to stop.` |
| `Esc = stop` | `Press Esc to stop.` |
| `tap a row = meaning, Ent = menu, Esc = back` | `Tap a row to see what it means.  Press Enter for the menu.` |
| `= move, tap = read, Ent = menu, Esc = back` | `Tap the plot to read it, or press the left or right arrow key.` |
| `lowers the cut-off,  …  raises it … , +/-: ten steps …  … , Ent = menu` | `Drag, or press an arrow key; the + and − keys move ten steps. … Drag, or press the left or right arrow key, to move the cut-off.` |
| `tap a dot or row = read, Ent = menu, Esc = back` | `Tap a dot or a row to read it.  Press Enter for the menu.` |
| `= score, tap = read, Ent = menu, Esc = back` | `Tap the chart, or press the left or right arrow key, for a score.` |
| `raises the cut-off,  …  lowers it, +/-: ten steps, Ent = menu` | `Left, right arrow keys move the cut-off; + and − move it ten steps.` |
| `raises the cut-off,  …  lowers it, Ent = menu, Esc = back` | `The right arrow key raises the cut-off, the left one lowers it.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Page 1/10, any key = next, Esc = leave` | `Page 1 of 10.  Tap the screen for page 2.  Press Esc to go back.` |
| `Page 2/10, any key = next, Esc = leave` | `Page 2 of 10.  Tap the screen for page 3.  Press Esc to go back.` |
| `shows it; Esc stops it).` | `shows it; press Esc to stop it).` |
| `Page 3/10, any key = next, Esc = leave` | `Page 3 of 10.  Tap the screen for page 4.  Press Esc to go back.` |
| `Page 4/10, any key = next, Esc = leave` | `Page 4 of 10.  Tap the screen for page 5.  Press Esc to go back.` |
| `Page 5/10, any key = next, Esc = leave` | `Page 5 of 10.  Tap the screen for page 6.  Press Esc to go back.` |
| `Page 6/10, any key = next, Esc = leave` | `Page 6 of 10.  Tap the screen for page 7.  Press Esc to go back.` |
| `Page 7/10, any key = next, Esc = leave` | `Page 7 of 10.  Tap the screen for page 8.  Press Esc to go back.` |
| `Page 8/10, any key = next, Esc = leave` | `Page 8 of 10.  Tap the screen for page 9.  Press Esc to go back.` |
| `Every view: Ent = go to another view, Esc = … back.  ROC: drag along the curve, or  … , to … move the cut-off. Fairness:  …  raises it.  Tap a` | `In every view, press Enter for another view, or Esc to go … back.  ROC: drag along the curve, or press an arrow key, to … move the cut-off. Fairness: the right arrow raises it.  Tap a` |
| `Page 9/10, any key = next, Esc = leave` | `Page 9 of 10.  Tap the screen for page 10.  Press Esc to go back.` |
| `Page 10/10, any key = leave` | `Page 10 of 10.  Press any key or tap the screen to go back.` |
| `distinguish people who were re-arrested from those who … were not? … Open the example and choose ROC and cut-off.` | `distinguish people who were re-arrested from those … who were not? The example is already loaded. Choose … ROC and cut-off, and drag along the curve to move the … cut-off.` |

## Checks

- `verify/standard/tests/test_RiskLab.py`: 82 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
