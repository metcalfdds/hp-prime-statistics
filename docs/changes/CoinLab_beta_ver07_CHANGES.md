# CoinLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 13 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Tap or key = back` | `Press any key or tap the screen to go back.` |
| `Set (the soft key) changes the flips in each list, from 20` | `The button Set changes the flips in each list, from 20` |
| `Settings, in Menu: how often the made-up list switches` | `Choose Settings in the menu to set how often the made-up` |
| `sides (7, 6 or 5 times in 10), and a seed from 0 to 9,999.` | `list switches sides (7, 6 or 5 times in 10), and a seed from` |
| `A seed gives the same rounds every time, so that a class can` | `0 to 9,999.  A seed gives the same rounds every time, so a` |
| `play the same game; 0 gives new lists.  New settings start` | `class can play the same game; 0 gives new lists.  New` |
| `a new game.` | `settings start a new game.` |
| `/7, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 7.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `.  Esc stops.` | `.  Press Esc to stop.` |
| `Both lists are supplied.` | `One list comes from a coin, and the other is made up.` |
| `Pick A or B.` | `Tap the A real or the B real button to choose.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_CoinLab.py`: 75 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
