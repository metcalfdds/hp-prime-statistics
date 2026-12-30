# NetLab_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 17 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Left and Right choose a box; Up or Down, its upper or lower state.` | `The left and right arrow keys pick a box; up and down, a state.` |
| `: tap what is known` | `.  Tap what is known.` |
| `tap or key = back to the network` | `Press any key or tap the screen to go back to the network.` |
| `Tap a table to change it; any key = back` | `Tap a table to change it, or press any key to go back.` |
| `/ … , tap or key = next page, Esc = back` | `Page  …  of  … .  Tap the screen for the next, or press Esc.` |
| `/ … , tap or key = back to the network` | `Page  …  of  … .  Tap the screen to go back to the network.` |
| `it.  Forget, the first soft key, forgets everything.` | `it.  Forget, the first button, forgets everything.` |
| `With the keys: Left and Right choose a box, which then has a red` | `Or use the arrow keys: left and right pick a box, which has a red` |
| `frame.  Up makes its upper state known and Down its lower` | `frame.  Up makes its upper state known, and down its lower` |
| `its numbers.  Every: each row and each sum.  Menu: the other` | `its numbers.  Every: each row and each sum.  The menu has the` |
| `network, a row of Table 13.8, help, and Quit.` | `other network, a row of Table 13.8, help, and Quit.` |
| `/10, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 10.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `In the cab example, tap blue under the eyewitness` | `In the cab example, tap blue in the box named Eye` |
| `report.` | `witness says.` |
| `Read the updated probabilities.` | `Then read the updated probabilities in the other boxes.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_NetLab.py`: 59 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
