# ChaosLab_beta_ver06: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 12 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `+ = 100 points, - = clear, Ent = menu, Esc = quit` | `The + key adds 100 points and - clears.  Press Enter for the menu.` |
| `+ = 100 points, - = clear, drag a corner, Ent = menu, Esc = quit` | `Drag a corner.  Press the + key for 100 points, Enter for the menu.` |
| `.  Soft key Step makes one move.` | `.  Tap Step to make one move.` |
| `The fern has no corners to drag.  Soft key Rule has the other rules.` | `The fern has no corners to drag.  Tap Rule for the other rules.` |
| `Soft key Step makes one move and shows it: the black dot is` | `Tap Step to make one move and see it: the black dot is` |
| `Soft key +1,000 makes 1,000 moves, and the + key makes 100.` | `Tap +1,000 to make 1,000 moves.  The + key makes 100.` |
| `after thousands of moves each is close to 1/3. Soft key Bars` | `after thousands of moves each is close to 1/3. The button Bars` |
| `Menu, Probabilities: load corner A gives A the probability 1/2.` | `Choose Probabilities: load corner A in the menu, and A gets 1/2.` |
| `/5, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 5.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `chosen corner. Drag a corner and see which parts of … the pattern move.` | `chosen corner. … Tap the +1,000 button to add 1,000 points. Then drag … a corner, and see which parts of the pattern move.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_ChaosLab.py`: 43 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver05 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver05 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
