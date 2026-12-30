# CICatcher_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 23 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `the first sample ...` | `Drawing the first sample ...` |
| `no intervals yet: tap +1, +10 or +50` | `No intervals yet.  Tap +1, +10 or +50 to draw samples.` |
| `Tap a line: its sample.  Drag the right edge: the level.` | `Tap a line to see its sample.  Drag the right edge to change the level.` |
| `Whole,` | `A whole number,` |
| `0.50 to 0.999 (or 95 for 95 %)` | `From 0.50 to 0.999, or type 95 for 95 %` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `any key or tap = next page, Esc = done` | `Tap the screen for the next page, or press Esc to go back.` |
| `Drag the right edge (or  … ): a higher level uses a bigger critical` | `Drag the right edge: a higher level uses a bigger critical` |
| `+1 = one new sample, animated: its values,` | `+1 draws one new sample, animated: its values,` |
| `its estimate, then its interval (key: -)` | `its estimate, then its interval (or press the − key).` |
| `+10, +50 = more samples at once (+10 key: +)` | `+10 and +50 draw more at once (the + key draws 10).` |
| `Conf = 80, 90, 95 or 99 %` | `Conf changes the level: 80, 90, 95 or 99 %.` |
| `drag the right edge = any level, 50 to 99.9 %` | `Drag the right edge for any level, 50 to 99.9 %.` |
| `= the level up or down, 1 % at a time` | `The up and down arrow keys change the level by 1 %.` |
| `tap a line = its sample in the bottom panel;` | `Tap a line to see its sample in the bottom panel.` |
| `slide up and down the stack to browse,` | `Slide up and down the stack to browse.  The left and` |
| `= the next line; tap it again to close` | `right arrow keys do it too.  Tap the line again to close.` |
| `n = sample size (starts a fresh run)` | `n changes the sample size (and starts a fresh run).` |
| `Menu = new setup, reset counts, help, quit` | `Menu has a new setup, reset counts, help and quit.` |
| `Ent = menu, Esc = quit` | `Press Enter for the menu, or press Esc to quit.` |
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Use the sample-mean example. … Tap +50 to draw 50 samples.` | `Choose Mean, σ known (z), and tap OK to keep the … example numbers. Then tap the +50 button to draw 50 … samples.` |
| `Any key or tap to set up` | `Press any key or tap the screen to set up.` |

## Checks

- `verify/standard/tests/test_CICatcher.py`: 108 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
