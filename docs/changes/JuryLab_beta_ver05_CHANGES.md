# JuryLab_beta_ver05: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 13 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Tap for math` | `Tap here for math` |
| `Use Up or Down to change the count. Tap Deal to simulate.` | `Up and down arrow keys change the count. Tap Deal to simulate.` |
| `You can also use Left and Right.` | `You can also use the left and right arrow keys.` |
| `2. Change the observed count with Up and Down or tap the` | `2. The up and down arrow keys, or the minus and plus boxes,` |
| `minus or plus box.  Watch the probability change.` | `change the observed count.  Watch the probability change.` |
| `Choose Menu, Cases, Flowers and then Jury.  Only 1 of 12` | `Tap Menu, choose Cases, choose Flowers, and tap Jury.  Only 1` |
| `jurors was Black.  Drawing 12 at random from 26 gives 0 or 1` | `of 12 jurors was Black.  Drawing 12 at random from 26 gives` |
| `Black juror about 12% of the time.` | `0 or 1 Black juror about 12% of the time.` |
| `10/10  Tap or press Right to exit. Left goes back.` | `Page 10 of 10.  Tap the screen or press Esc to leave Help.` |
| `/10  Tap or press Right for next. Left goes back. Esc exits.` | `of 10.  Arrow keys turn the page.  Press Esc to leave Help.` |
| `Tap or press a key to see the numbers.` | `Tap the screen or press any key to see the numbers.` |
| `Tap or press a key to return.` | `Tap the screen or press any key to go back.` |
| `Tap or press a key to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_JuryLab.py`: 108 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver04 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
