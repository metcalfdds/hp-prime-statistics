# NetworkLab_beta_ver06: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 11 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `and a second person for a tie.` | `and a second person to tie them.` |
| `Tap two people for a tie.  Tap empty space for a person.` | `Tap two people to tie them.  Tap an empty place to add a person.` |
| `Menu, Delete every tie, then build your own.  A star: one` | `To build your own, choose Delete every tie in the menu.  In a` |
| `person tied to all the others is between 100% of the pairs.` | `star, the person in the middle is between 100% of the pairs.` |
| `A ring: everyone has 2 ties, and nobody is more of a` | `In a ring, everyone has 2 ties, and nobody is more of a` |
| `/4, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 4.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Every tie was removed.  Tap two people for a tie.` | `Every tie was removed.  Tap two people to tie them.` |
| `Look at the example network, then tap E and I to` | `Look at the example network.  Tap the squares` |
| `change the tie between them.` | `E and I to change the tie between them.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_NetworkLab.py`: 79 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver05 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver05 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
