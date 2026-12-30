# BenfordLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 21 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The line under the title ends with "Tap a bar." when a caution takes the place of the instruction at the bottom. The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `0 to 9,999; 0 gives new amounts every time` | `From 0 to 9,999; 0 gives new amounts` |
| (new) | `Tap a bar. …   Tap a bar.` |
| `Tap a bar, or press Left or Right, to see its numbers.` | `Tap a bar, or press the left or right arrow key, to see its count.` |
| `tap or drag the track = factor, Left/Right = step, Esc = back` | `Drag the red mark to change the factor.  Press Esc to go back.` |
| `Left/Right = page, tap = next page, Esc = back` | `Tap the screen for the next page, or press Esc to go back.` |
| `tap or key = back` | `Press any key or tap the screen to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `1/8, tap or key = next page, Esc = back` | `Page 1 of 8.  Tap the screen for page 2.  Press Esc to go back.` |
| `2/8, tap or key = next page, Esc = back` | `Page 2 of 8.  Tap the screen for page 3.  Press Esc to go back.` |
| `3/8, tap or key = next page, Esc = back` | `Page 3 of 8.  Tap the screen for page 4.  Press Esc to go back.` |
| `4/8, tap or key = next page, Esc = back` | `Page 4 of 8.  Tap the screen for page 5.  Press Esc to go back.` |
| `Tap a bar, or press Left or Right, to see that digit's count,` | `Tap a bar, or press the left or right arrow key, to see its count,` |
| `digit at most about 5% of the time.  Every (the soft key) lists` | `digit at most about 5% of the time.  The button Every lists` |
| `5/8, tap or key = next page, Esc = back` | `Page 5 of 8.  Tap the screen for page 6.  Press Esc to go back.` |
| `2nd (the soft key) tests the second digit, from 0 to 9.  The` | `The button 2nd tests the second digit, from 0 to 9.  The` |
| `Units (the soft key) multiplies every value by a factor from` | `The button Units multiplies every value by a factor from` |
| `6/8, tap or key = next page, Esc = back` | `Page 6 of 8.  Tap the screen for page 7.  Press Esc to go back.` |
| `7/8, tap or key = next page, Esc = back` | `Page 7 of 8.  Tap the screen for page 8.  Press Esc to go back.` |
| `8/8, tap or key = back` | `Page 8 of 8.  Press any key or tap the screen to go back.` |
| `Open the Arizona checks example and compare the … observed first-digit counts with the Benford counts.` | `The Arizona checks open first. Tap a digit's bar, and … compare it with the dot, which is what Benford's law … expects.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/round105/test/test_BenfordLab.py`: 17 checks, 0 failed.
- `verify/standard/tests/test_BenfordLab.py`: 117 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
