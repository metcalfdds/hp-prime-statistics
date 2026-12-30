# PhotoGramLab_beta_ver04: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver03 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 13 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Arrows: 1 pixel` | `Arrow keys move the … mark 1 pixel at a time.` |
| `Drag the magenta mark onto the photo; Mark goes to the next one.` | `Drag the magenta mark onto the photo. Tap Mark for the next.` |
| `The green lines are at the right rows.  New: the next photo.` | `The green lines are at the right rows.  Tap New for more.` |
| `14/14, tap or key = back … /14, tap or key = next page, Esc = back` | `Page 14 of 14.  Press any key or tap the screen to go back. … Page  …  of 14.  Arrow keys turn the page.  Press Esc to go back.` |
| `Tap or key = back` | `Press any key or tap the screen to go back.` |
| `Drag the person nearer or farther, or use the up and down arrows.` | `Drag the person nearer or farther, or press an arrow key.` |
| `Its row` | `The row of the other point` |
| `Drag a marker, use the arrows, or Type what the tapes say.` | `Drag a marker, or tap Type to type what the tapes say.` |
| `One marker to begin with: drag it or Type its numbers.` | `One marker to begin with: drag it, or tap Type for its numbers.` |
| `is new: drag it or Type its numbers.` | `is new: drag it, or tap Type for its numbers.` |
| `Close: a few steps with the arrows would do it.` | `Close: a few presses of the arrow keys would do it.` |
| `0 to 9,999; 0 gives new people every time` | `From 0 to 9,999; 0 gives new people every time` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_PhotoGramLab.py`: 232 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver03 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver03 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
