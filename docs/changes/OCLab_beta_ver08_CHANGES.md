# OCLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Left and Right keys.` | `left or right arrow key.` |
| `Right = help on this page; tap or any other key = back` | `Tap the screen to go back, or press the right arrow key for help.` |
| `Enter = draw this n's curve, Right = help, tap = back` | `Press Enter to draw this n's curve, or tap the screen to go back.` |
| `Enter = draw this plan, Right = help, tap = back` | `Press Enter to draw this plan, or tap the screen to go back.` |
| `probability drastically: press Plans, and add n = 200 with` | `probability drastically: tap Plans, and add n = 200 with` |
| `any key or tap = the chart` | `Press any key or tap the screen to see the chart.` |
| `Left and Right keys = move the marker one step` | `The left and right arrow keys move the marker one step.` |
| `+ key = a narrower chart;  − key = a wider chart` | `The + key makes the chart narrower, and the − key wider.` |
| `Setup = the numbers of the test, or the lot` | `Setup has the numbers of the test, or of the lot.` |
| `Sizes (or Plans) = the sample size of each curve` | `Sizes (or Plans) sets the sample size of each curve.` |
| `Power (or OC) = turn the chart upside down` | `Power (or OC) turns the chart upside down.` |
| `Tails = every area side by side, for every curve` | `Tails shows every area side by side, for every curve.` |
| `Find n (or Find) = the smallest sample that will do` | `Find n (or Find) finds the smallest sample that will do.` |
| `Menu (or Enter) = the other mode, examples, help` | `Menu, or the Enter key, has the other mode, examples and help.` |
| `Esc = leave OCLab` | `Press Esc to leave OCLab.` |
| `Their two worked examples are under Menu, Load an` | `Choose Load an example in the menu for their two worked` |
| `example, with two more from HP's old books.  Each opens` | `examples, and for two from HP's old books.  Each opens` |
| `6/6, the last page.  Left = the one before, any other key = back` | `Page` |
| `/6, right or tap = next page, left = the one before, Esc = back` | `of 6.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Drag the marker to a true mean and compare the` | `Drag the marker on the plot to a true mean, and` |
| `curves for the sample sizes shown.` | `compare the curves for the sample sizes shown.` |
| `Enter: the menu, with examples and six pages of help.` | `Press Enter for the menu, with examples and six help pages.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_OCLab.py`: 139 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
