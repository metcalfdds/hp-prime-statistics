# TTestLabG_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 13 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Esc = quit` | `Esc quits.` |
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Tap Yes or No (or the soft keys); Run = run the test` | `Tap Yes or No to answer.  Then tap Run to run the test.` |
| `any key or tap = the five steps` | `Press any key or tap the screen to see the five steps.` |
| `Any key or tap = Help pages` | `Press any key or tap the screen for more help.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |
| `TTestLabG help 1/4: Keys` | `TTestLabG help 1/4: Buttons and keys` |
| `SOFT KEYS: the five steps, 1 H (the hypotheses), 2 df, 3 crit` | `BUTTONS: the five steps, 1 H (the hypotheses), 2 df, 3 crit` |
| `(t crit), 4 t (t obt), 5 end (the decision);  Menu = the menu` | `(t crit), 4 t (t obt), 5 end (the decision), and Menu` |
| `Left / Right = the step before / the next step` | `The left and right arrow keys go to the step before or the next.` |
| `Enter = menu,  Esc = quit` | `Press Enter for the menu, or press Esc to quit.` |
| `The flowchart: tap Yes or No; Run = run the test` | `The flowchart: tap Yes or No.  Then tap Run to run the test.` |
| `any key or tap = next page` | `Press any key or tap the screen for the next page.` |

## Checks

- `verify/round105/test/test_TTestLabG.py`: 36 checks, 0 failed.
- `verify/standard/tests/test_TTestLabG.py`: 53 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
