# Blackjack_beta_ver06: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 22 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Your turn: Hit, Stand or Double.` | `Your turn: tap Hit, Stand or Double.` |
| `: Menu, then Start a new game.` | `.  Tap Menu, and choose Start a new game.` |
| `The bet is more than your chips: tap Bet.` | `The bet is more than your chips.  Tap Bet to change it.` |
| `99,999 hands: Menu, then Start a new game.` | `99,999 hands.  Tap Menu, and choose Start a new game.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/9, tap or key = next page, Esc = back` | `Page 1 of 9.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/9, tap or key = next page, Esc = back` | `Page 2 of 9.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/9, tap or key = next page, Esc = back` | `Page 3 of 9.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/9, tap or key = next page, Esc = back` | `Page 4 of 9.  Tap the screen for page 5.  Press Esc to go back.` |
| `5/9, tap or key = next page, Esc = back` | `Page 5 of 9.  Tap the screen for page 6.  Press Esc to go back.` |
| `6/9, tap or key = next page, Esc = back` | `Page 6 of 9.  Tap the screen for page 7.  Press Esc to go back.` |
| `7/9, tap or key = next page, Esc = back` | `Page 7 of 9.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/9, tap or key = next page, Esc = back` | `Page 8 of 9.  Tap the screen for page 9.  Press Esc to go back.` |
| `9/9, tap or key = back to the game` | `Page 9 of 9.  Tap the screen to go back to the game.` |
| `is playing.  Esc stops.` | `is playing.  Press Esc to stop.` |
| `Help pages 2 to 4 say more; tap or key = back` | `Help pages 2 to 4 say more.  Tap the screen to go back.` |
| `Finish this hand first: Hit, Stand or Double.` | `Finish this hand first: tap Hit, Stand or Double.` |
| `Play one simulated hand.` | `Tap the Deal button to play one simulated hand.` |
| `Compare your card total with the dealer's total, then` | `Compare your card total with the dealer's total, and` |
| `check the change in your chip balance.` | `then check the change in your chips.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |
| `Esc again to leave; this hand will not count.` | `Press Esc again to leave.  This hand will not count.` |

## Checks

- `verify/round105/test/test_Blackjack.py`: 4 checks, 0 failed.
- `verify/standard/tests/test_Blackjack.py`: 103 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver05 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver05 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
