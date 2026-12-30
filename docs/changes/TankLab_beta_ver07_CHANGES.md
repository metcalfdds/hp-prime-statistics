# TankLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 19 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Left of N = too low, tap or key = back` | `Left of N is too low.  Press any key or tap the screen to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/7, tap or key = next page, Esc = back` | `Page 1 of 7.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/7, tap or key = next page, Esc = back` | `Page 2 of 7.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/7, tap or key = next page, Esc = back` | `Page 3 of 7.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/7, tap or key = next page, Esc = back` | `Page 4 of 7.  Tap the screen for page 5.  Press Esc to go back.` |
| `Many (the soft key) plays many rounds at once with an N` | `The button Many plays many rounds at once with an N` |
| `5/7, tap or key = next page, Esc = back` | `Page 5 of 7.  Tap the screen for page 6.  Press Esc to go back.` |
| `Rounds (the soft key) shows how far off you, m, and the rule` | `The button Rounds shows how far off you, m, and the rule` |
| `Settings, in Menu: the tanks seen each round, k, from 2 to` | `Choose Settings in the menu to set the tanks seen each round` |
| `10; the least and the most that N can be, from 10 to 10,000;` | `(k, from 2 to 10), the least and the most that N can be (from` |
| `and a seed from 0 to 9,999.  A seed gives the same rounds` | `10 to 10,000), and a seed from 0 to 9,999.  A seed gives the` |
| `every time, so that a class can play the same game; a seed` | `same rounds every time, so a class can play the same game; a` |
| `of 0 gives new rounds.  New settings start a new game.` | `seed of 0 gives new rounds.  New settings start a new game.` |
| `6/7, tap or key = next page, Esc = back` | `Page 6 of 7.  Tap the screen for page 7.  Press Esc to go back.` |
| `7/7, tap or key = back` | `Page 7 of 7.  Press any key or tap the screen to go back.` |
| `.  Esc stops.` | `.  Press Esc to stop.` |
| `Read the serial numbers from the captured tanks, tap … Guess, and enter your estimate of the total produced.` | `Read the serial numbers of the captured tanks. Then … tap the Guess button, and type your estimate of the … total number of tanks.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/round105/test/test_TankLab.py`: 11 checks, 0 failed.
- `verify/standard/tests/test_TankLab.py`: 127 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
