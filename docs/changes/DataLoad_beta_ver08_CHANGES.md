# DataLoad_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 8 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Menu: Columns, or Scores by group, puts` | `In the menu, choose Columns or Scores by group, to put` |
| `any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `tap a row = its histogram, Esc or Enter = menu` | `Tap a row to see its histogram.  Press Enter for the menu.` |
| `any key or tap = back to the lists` | `Press any key or tap the screen to go back to the lists.` |
| `Any key or tap = Help pages` | `Press any key or tap the screen for more help.` |
| `Have columns of data in matrix M1? Open Statistics … 1Var once. Run DataLoad. Select M1 and Lists: D, then … Columns. Check which lists will be replaced before you … confirm. … Any key or tap = start` | `Do you have columns of data in matrix M1? …  … Open the Statistics 1Var app once, and then run … DataLoad. Choose M1, choose Lists: D, and then … choose Columns. Check which lists will be replaced … before you confirm. … Press any key or tap the screen to start.` |
| `Then the lists: tap a row for its histogram.` | `Then come the lists: tap a row to see its histogram.` |
| `any key or tap = next page` | `Press any key or tap the screen for the next page.` |

## Checks

- `verify/round105/test/test_DataLoad.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_DataLoad.py`: 115 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
