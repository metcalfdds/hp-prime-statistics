# AgreeLab_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 23 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Any key or tap = next,  …  = back, Esc = leave` | `Arrow keys turn the page.  Press Esc to leave Help.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `tap a tile, then` | `tap a tile.  Then` |
| `+ adds 1 to it.` | `press the + key.` |
| `k = thousands, M = millions; tap a tile for its count` | `k means thousands, M millions.  Tap a tile to see its full count.` |
| `+/- = count, drag = move, Ent = menu, Esc = back` | `Tap a tile, then press the + or − key.  Drag to move a count.` |
| `Ent = menu, Esc = back,  …  = pages` | `Press the left or right arrow key for another page, or Esc to go back.` |
| `tap = what is this, Ent = menu, Esc = back` | `Tap a number to see what it means.  Press Esc to go back.` |
| `+/- = linear/quadratic, Ent = menu, Esc = back` | `Press the + or − key for linear or quadratic weights.` |
| `Cleared: tap a tile, + adds 1, tap again to type.` | `Cleared.  Tap a tile.  Press the + key, or tap it to type a count.` |
| `Ent = menu, Esc = back` | `Press Enter for the menu, or press Esc to go back.` |
| `Tap a bar (or +/-): that category's kappa.` | `Tap a bar, or press the + or − key, to see that category's kappa.` |
| `+/- = category, Ent = menu, Esc = back` | `Press Enter for the menu, or press Esc to go back.` |
| `Tap a subject (or +/-): its counts and agreement.` | `Tap a subject, or press the + or − key, to see its counts.` |
| `+/- = subject, Ent = menu, Esc = back` | `Press Enter for the menu, or press Esc to go back.` |
| `blue = one rating, magenta = mean of k; tap a row` | `Blue is one rating, and magenta is the mean of k ratings.` |
| `tap = what it asks, Ent = menu, Esc = back` | `Tap a row to see what it asks.  Press Esc to go back.` |
| `tap = read a point, Ent = menu, Esc = back` | `Tap the plot to read a point.  Press Esc to go back.` |
| `+/- = pair, Ent = menu, Esc = back` | `Press the + or − key for another pair.  Press Esc to go back.` |
| `+/- = pair, tap = read, Ent = menu, Esc = back` | `Tap the plot to read a point.  The + and − keys show another pair.` |
| `2 to 6; then fill the tiles` | `From 2 to 6; then fill the tiles` |
| `Tap a tile, + adds 1, tap it again to type.` | `Tap a tile.  Press the + key to add 1, or tap it to type a count.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_AgreeLab.py`: 141 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
