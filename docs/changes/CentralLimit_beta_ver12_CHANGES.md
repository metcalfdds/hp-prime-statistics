# CentralLimit_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 22 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Esc = stop` | `Press Esc to stop.` |
| `Esc = quit` | `Press Esc to quit.` |
| `curve off: tap here` | `Tap here for the curve.` |
| `...  Esc = stop` | `...  Press Esc to stop.` |
| `Esc = back` | `Press Esc to go back.` |
| `Any key or tap to go back` | `Press any key or tap the screen to go back.` |
| `Any key or tap: next page` | `Press any key or tap the screen for the next page.` |
| `Try a mean wait of 5 minutes.` | `Tap OK to keep the mean wait of 5 minutes.` |
| `Dashboard: Menu (or Enter) for settings,` | `On the dashboard, tap Menu for settings,` |
| `plots and Help; Esc to leave the program.` | `plots and Help.  Press Esc to leave.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |
| `Any key or tap: the buttons and gestures` | `Press any key or tap the screen to read about the buttons.` |
| `1 sample (or Up): watch one sample appear in red.` | `1 sample (or the up arrow key): watch one sample appear in red.` |
| `Its mean goes in the lower graph. Tap or press a key to skip.` | `Its mean goes in the lower graph. Tap the screen to skip ahead.` |
| `+1 (or Down): add a sample mean without the animation.` | `+1 (or the down arrow key): add a sample mean, no animation.` |
| `n− n+ (or − +): change n (1, 4, 16, 64, 100), new samples.` | `n− and n+, or the − and + keys, change n (1, 4, 16, 64, 100).` |
| `Menu (or Enter): settings, the CAS (computer algebra) pages, Help.` | `Tap Menu (or press Enter) for settings, CAS (algebra) pages, Help.` |
| `drag; lift your finger to draw the samples. Left/Right: n step.` | `drag.  Lift your finger to draw.  Left and right arrow keys step n.` |
| `Any key or tap: the exact curve and the MGF` | `Press any key or tap the screen for the exact curve and the MGF.` |
| `Menu, Exact curve: the CAS's polynomial and its` | `Choose Exact curve in the menu for the CAS's` |
| `peak as an exact fraction, for your n.` | `polynomial and its exact peak, for your n.` |
| `Menu, Why the bell?: coin flips, cosh(t/√n)^n, and its limit` | `Choose Why the bell? there for coin flips, cosh(t/√n)^n, its limit` |

## Checks

- `verify/round105/test/test_CentralLimit.py`: 14 checks, 0 failed.
- `verify/standard/tests/test_CentralLimit.py`: 176 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
