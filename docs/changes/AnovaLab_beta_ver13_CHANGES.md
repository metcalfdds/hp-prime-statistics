# AnovaLab_beta_ver13: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver12 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 26 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Esc stops.` | `Press Esc to stop.` |
| `Esc stops (read every few moments).` | `Press Esc to stop (it is read every few moments).` |
| `= page, Ent = menu, Esc = main menu` | `Press the left or right arrow key for another page, Esc for the menu.` |
| `More > Tukey p (or Menu) computes it.` | `To compute it, tap More, and then Tukey p.` |
| `+/- = method,  …  = move, tap a pair = plot` | `Tap a pair to plot it.  Press the + or − key for another method.` |
| `No q crit yet: Menu > Tukey p for this pair` | `No q crit yet: tap More, and then Tukey p.` |
| `Tap two groups (or  … ) to compare a pair.` | `Tap two groups to compare them, or press the right arrow key.` |
| `(+/- or the Pairs tabs)` | `.  Press the + or − key for another.` |
| `tap 2 groups,  …  = next pair, +/- = method` | `Tap More for more buttons, or press Esc for the menu.` |
| `Menu > Dunnett computes it.  The p-values stand.` | `Press Enter and choose Dunnett to compute it.  The p-values stand.` |
| `= page,  …  = a group, Ent = menu, Esc = main menu` | `Up or down arrow key: another group.  Left or right: another page.` |
| `;  no CI without d crit (Menu > Dunnett)` | `;  no CI until Dunnett is computed` |
| `Tap a row, or  … , to read a group's numbers.` | `Tap a row, or press the up or down arrow key, to read a group.` |
| `= page,  …  or a tap = a group, Ent = menu` | `Press the left or right arrow key for another page, Esc for the menu.` |
| `Pairs page: +/- or a tab = method; tap a pair. … Dots page: tap two groups, or  …  for the next pair. … More > Tukey p: every pair's Tukey p.` | `Pairs page: a tab, or the + or − key, picks a method.  Tap a pair. … Dots page: tap two groups, or press the right arrow key. … Tap More, and then Tukey p, for every pair's Tukey p.` |
| `Enter > Dunnett: pick the control.  It asks before it runs` | `Press Enter, choose Dunnett and the control.  It asks before it runs` |
| `Soft keys: More shows the next set of soft keys (one-way). … Enter = a menu of every action; Esc = back. … Every tap has a key:  …   …  +/- Enter Esc.` | `Tap More to see the next set of buttons (one-way). … Press Enter for a menu of every action.  Press Esc to go back. … The arrow keys, the + and − keys and Enter can do all a tap does.` |
| `Any key or tap = next,  …  = back, Esc = leave` | `Arrow keys turn the page.  Press Esc to leave Help.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `0.001 to 0.2, up to 4 decimals; 0.05 is usual` | `From 0.001 to 0.2, 4 decimals; 0.05 is usual` |
| `tap a cell,  …   …  = move, Ent = menu` | `Tap a cell, or press an arrow key, to read its numbers.` |
| `tap a point,  …   …  = move, Swap = turn` | `Tap a point, or press an arrow key, to read it.  Swap turns the plot.` |
| `+/- or tap the title = effect, Ent = menu` | `Tap the title, or press the + or − key, to see another effect.` |
| `tap a treatment,  …  = move, Ent = menu` | `Tap a treatment, or press the left or right arrow key, to read it.` |
| `any key or tap = the results` | `Press any key or tap the screen to see the results.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |

## Checks

- `verify/round105/test/test_AnovaLab.py`: 20 checks, 0 failed.
- `verify/standard/tests/test_AnovaLab.py`: 100 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver12 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver12 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
