# NormExplorer_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 23 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The Explorer had no instruction when it opened, and now has one line under its title: the left or right arrow key moves μ, up or down changes σ. The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Any key or tap: see it on the curve` | `Press any key or tap the screen to see it on the curve.` |
| `Any key or tap: back to the menu` | `Press any key or tap the screen to go back to the menu.` |
| `arrows move: lower bound … arrows move: upper bound … arrows move:` | `The left and right arrow keys move the lower bound. … The left and right arrow keys move the upper bound. … The left and right arrow keys move  … .` |
| `arrows move:  …  ( …  narrower,  …  wider)` | `The left arrow key makes  …  narrower, the right one wider.` |
| `Hist: tap a bar for its counts, Hist again = done` | `Tap a bar for its counts.  Tap Hist again when you are done.` |
| `Dragging` | `Lift your finger, and` |
| `: lift to snap to a round value` | `moves to a round value.` |
| `Dragging  … : outward widens, lift to snap` | `Drag outward to widen the curve.  Lift your finger for a round  … . … Press the left or right arrow key to move  … , up or down to change  … .` |
| `Same shape. The axis now counts SDs. Any key or tap = menu` | `Same shape. The axis now counts SDs. Tap to go to the menu.` |
| `Start with the standard normal curve. … Set the bounds to one standard deviation below and … above its mean.` | `Start with the standard normal curve. Choose … Probability from x, and then P(a < X < b). Type −1 for a … and 1 for b: one standard deviation below and above … the mean.` |
| `Any key or tap = start     NormExplorer beta ver07, Dec 2026` | `Press any key or tap the screen to start.   beta ver07` |
| `any key or tap = leave the help` | `Press any key or tap the screen to leave Help.` |
| `any key or tap = next page, Esc = leave the help` | `Tap the screen for the next page, or press Esc to leave Help.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `sentence. Any key or tap then shows it on the curve.` | `sentence. Press any key or tap to see it on the curve.` |
| `Explorer soft keys` | `The Explorer's buttons` |
| `the next row of soft keys` | `the next row of buttons` |
| `Second row: what the left and right arrows move` | `Second row: what the left and right arrow keys move` |
| `Tap the same key again to go back to the usual arrows:` | `Tap the same button again to go back to the usual keys:` |
| `left and right move μ, up and down change σ.` | `left and right arrow keys move μ, up and down change σ.` |
| `tap bar = counts, tap plot = explore, any key = menu` | `Tap a bar for its counts.  Tap the plot to explore it.` |
| `tap plot = explore, any key = menu` | `Tap the plot to explore it.  Press any key for the menu.` |
| `any key or tap = skip` | `Press any key or tap the screen to skip this.` |

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 92 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
