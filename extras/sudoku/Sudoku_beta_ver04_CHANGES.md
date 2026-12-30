# Sudoku_beta_ver04: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver03 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 14 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Notes on (the soft key, or the Notes button),` | `Tap Notes on, or the Notes button on the pad,` |
| `Press Hint again and the digit is filled in for` | `Tap Hint again and the digit is filled in for` |
| `Watch (after More) shows how a computer solves` | `Tap More, then Watch, to see a computer solve` |
| `Type (after More) lets you enter a puzzle from` | `Tap More, then Type, to enter a puzzle from` |
| `or press Undo.` | `or tap Undo.` |
| `Press Hint again` | `Tap Hint again` |
| `press Undo.` | `tap Undo.` |
| `Press a key or tap to go on.` | `Press any key or tap the screen to go on.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `A key or a tap: next    Left: back    Esc: done` | `Tap the screen for the next page.  Press Esc to go back.` |
| `Tap an empty square and select a digit. Try to give each` | `Tap an empty square, and then tap a digit on the pad at` |
| `row, column and 3-by-3 box one copy of every digit` | `the right. Try to give each row, column and 3-by-3 box` |
| `from 1 to 9.` | `one copy of every digit from 1 to 9.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_Sudoku.py`: 72 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver03 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver03 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
