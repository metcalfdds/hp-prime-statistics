# DNAMixLR_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 29 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `= its place in the list, 0 = not there` | `is its place in the list, 0 if not there` |
| `Typed persons (1 = yes, 0 = no)` | `Typed persons: 1 for yes, 0 for no` |
| `1 = yes, 0 = no` | `Type 1 for yes or 0 for no` |
| `0 to 4 unknown people` | `From 0 to 4 unknown people` |
| `0 = product rule; 0.01 usual; 0.03 conservative` | `0 is the product rule, 0.01 usual, 0.03 cautious` |
| `Ent = more` | `Press Enter for more.` |
| `tap bar = numbers, + = waterfall, Esc = menu` | `Tap a bar for its numbers.  Press the + key for a waterfall plot.` |
| `tap bar = numbers, + = bars, Esc = menu` | `Tap a bar for its numbers.  Press the + key for the plain bars.` |
| `drag or Left/Right =` | `Drag, or press an arrow key, to move` |
| `, Ent = adopt, Esc = menu` | `.  Enter keeps it.` |
| `is off the plot: drag` | `is off the plot.  Drag to change it.` |
| `tap row/Ent = drop, Esc = menu` | `Tap a row to drop that locus.` |
| `tap here/- = picture, arrows = locus, Esc = menu` | `Tap here for the picture.  An arrow key shows another locus.` |
| `tap here/- = formula, + = Hp/Hd, arrows = locus` | `Tap here for the formula.  An arrow key shows another locus.` |
| `any key = skip to the end` | `Press any key to skip to the end.` |
| `tap or Ent = replay, Esc = menu` | `Tap the screen to see it again, or press Esc for the menu.` |
| `tap a number or Up/Down = prior, Esc = menu` | `Tap a number to set the prior.  Press Esc for the menu.` |
| `Soft keys: Locus, Theta, Table, Ladder, Help, Menu.  Esc always` | `Buttons: Locus, Theta, Table, Ladder, Help, Menu.  Esc always` |
| `LOCUS PLOT: tap a bar (or Left/Right) for its numbers; again (or … Ent) for the locus page. … + or a tap on the title: the waterfall. … THETA PLOT: drag across it (or Left/Right); the LR and the Ladder … view change with  … .  Ent keeps that` | `LOCUS PLOT: tap a bar for its numbers, and tap it again (or press … Enter) for the locus page.  Arrow keys go from bar to bar. … Press the + key, or tap the title, for the waterfall plot. … THETA PLOT: drag across it, or press the left or right arrow key; … the LR and the Ladder follow.  Enter keeps that` |
| `TABLE: tap a row (or Up/Down, Ent) to drop that locus -- as if` | `TABLE: tap a row to drop that locus, as if it had` |
| `not typed; tap to restore.` | `not been typed.  Tap it again to put it back.` |
| `LOCUS PAGE: tap the boxes (or +) for Hp / Hd:` | `LOCUS PAGE: tap the boxes, or press the + key, for Hp or Hd:` |
| `supply.  arrows: loci, -: formula.` | `supply.  The arrow keys change the locus; the − key, the formula.` |
| `tap or Ent = next page, Esc = menu` | `Tap the screen for the next page, or press Esc for the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |
| `Results (tap a row to drop)` | `Results: drop a locus` |
| `Plot: LR by locus (tap a bar)` | `Plot: LR by locus` |
| `(drag)` | (new) |

## Checks

- `verify/round105/test/test_DNAMixLR.py`: 18 checks, 0 failed.
- `verify/standard/tests/test_DNAMixLR.py`: 162 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
