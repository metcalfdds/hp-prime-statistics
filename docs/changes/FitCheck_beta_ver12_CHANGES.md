# FitCheck_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `, Esc = stop` | `.  Press Esc to stop.` |
| `E < 5: tap Merge` | `E < 5.  Tap Merge.` |
| `cells` | `Cells` |
| `,  …  = page, tap = pick` | `.  The down arrow key shows more.` |
| `page` | `Page` |
| `,  …  or tap = page` | `.  Tap the screen to turn the page.` |
| `of 19, Esc = stop` | `of 19.  Press Esc to stop.` |
| `tap a plot = pick it, Show = reveal, Esc = back` | `Tap the plot that you think is your data.  Then tap Show.` |
| `New = a new lineup, Why = what it means, Esc = back` | `Tap New for a new lineup, or tap Why to see what this one means.` |
| `any key or tap = back to the lineup` | `Press any key or tap the screen to go back to the lineup.` |
| `any key or tap = next page, Esc = back` | `Tap the screen for the next page, or press Esc to go back.` |
| `;  tap a bar for P(X = k)` | `.  Tap a bar for P(X = k).` |
| `soft key asks the same question as a two-category` | `button asks the same question as a two-category` |
| `Any key or tap = the pictures` | `Press any key or tap the screen to see the pictures.` |
| `Exact binomial test; Why = the Court's SD reasoning;` | `Exact binomial test; Why shows the Court's SD reasoning, and` |
| `= the two-category test.` | `the two-category test.` |
| `The success probability under  … , 0 < p …  < 1` | `The probability if  …  is true, between 0 and 1` |
| `The proportion under  … : 0 < p …  < 1` | `The proportion if  …  is true, between 0 and 1` |
| `, any key or tap = next, Esc = menu` | `.  Tap the screen to go on.  Press Esc for the menu.` |
| `, any key or tap = menu` | `.  Press any key or tap the screen for the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `KEYS.  Soft keys move between the pages of a result (Bars, Table, Curve, Test; Q-Q, ECDF, Tests, Bins, Outlier, More, Lineup; Plot, Why,  … ).  Tap a bar, a row or a point to read it;  …  move  … the choice;  …  turn text pages.  Esc or Enter = menu.` | `KEYS.  The buttons move between the pages of a result (Bars, Table, Curve, Test; Q-Q, ECDF, Tests, Bins, Outlier, More, Lineup; Plot, Why,  … ).  Tap a bar, a row or a point to read it.  The left and right arrow keys move  … the choice, and the up and down arrow keys turn text pages.  Press Esc or Enter for the menu.` |
| `Do the first digits of the check amounts follow … Benford's pattern? … Load the check preset.` | `Do the first digits of the check amounts follow Benford's … pattern? … Choose Load a preset, and then Arizona v. Nelson: … Benford.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |

## Checks

- `verify/round105/test/test_FitCheck.py`: 30 checks, 0 failed.
- `verify/standard/tests/test_FitCheck.py`: 300 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
