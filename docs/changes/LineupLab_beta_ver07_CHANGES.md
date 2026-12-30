# LineupLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Press Left or Right, or tap a point, to choose the confidence.` | `Tap a point, or press an arrow key, to choose a level of confidence.` |
| `Left and Right choose a group; Up and Down, the guilty suspects.` | `Press the left or right arrow key for another group of witnesses.` |
| `1/` | `Page 1 of` |
| `, tap or key = next page, Esc = back` | `.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/2, tap or key = back to the chart` | `Page 2 of 2.  Tap the screen to go back to the chart.` |
| `2/3, tap or key = next page, Esc = back` | `Page 2 of 3.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/3, tap or key = back to the chart` | `Page 3 of 3.  Tap the screen to go back to the chart.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/9, tap or key = next page, Esc = back` | `Page 1 of 9.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/9, tap or key = next page, Esc = back` | `Page 2 of 9.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/9, tap or key = next page, Esc = back` | `Page 3 of 9.  Tap the screen for page 4.  Press Esc to go back.` |
| `Press Left or Right, or tap a point.  The panel gives both rates` | `Tap a point, or press an arrow key.  The panel gives both rates` |
| `4/9, tap or key = next page, Esc = back` | `Page 4 of 9.  Tap the screen for page 5.  Press Esc to go back.` |
| `can be luck.  Area (soft key 3) turns the shading off and on.` | `can be luck.  The button Area turns the shading off and on.` |
| `5/9, tap or key = next page, Esc = back` | `Page 5 of 9.  Tap the screen for page 6.  Press Esc to go back.` |
| `Sure (soft key 2) shows, of the witnesses who chose the` | `The button Sure shows, of the witnesses who chose the` |
| `90 to 100, or at each level (Each, soft key 3).  Each point` | `90 to 100, or at each level (the button Each).  Each point` |
| `6/9, tap or key = next page, Esc = back` | `Page 6 of 9.  Tap the screen for page 7.  Press Esc to go back.` |
| `Guilty (soft key 4), or Up and Down, sets that proportion, p.` | `The button Guilty sets that proportion, p.` |
| `7/9, tap or key = next page, Esc = back` | `Page 7 of 9.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/9, tap or key = next page, Esc = back` | `Page 8 of 9.  Tap the screen for page 9.  Press Esc to go back.` |
| `9/9, tap or key = back to the chart` | `Page 9 of 9.  Tap the screen to go back to the chart.` |
| `Use the study data supplied and compare the results … across confidence levels.` | `The study data are supplied. Tap a point on a curve, or … press the left or right arrow key, to compare the … results across confidence levels.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_LineupLab.py`: 107 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
