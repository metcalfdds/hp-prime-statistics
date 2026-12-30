# FishLab_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 10 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Tap or key = back` | `Press any key or tap the screen to go back.` |
| `soft key, at each step.` | `button, at each step.` |
| `Settings, in Menu: the largest pond (250, 500 or 1,000 fish),` | `Choose Settings in the menu to set the largest pond (250, 500` |
| `the two nets (10 to 50 fish each), and a seed from 0 to` | `or 1,000 fish), the two nets (10 to 50 fish each), and a seed` |
| `9,999, which gives the same ponds every time; 0 gives new` | `from 0 to 9,999.  A seed gives the same ponds every time, and` |
| `ones.  New settings start a new game.` | `0 gives new ones.  New settings start a new game.` |
| `/6, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 6.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `.  Esc stops.` | `.  Press Esc to stop.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_FishLab.py`: 53 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
