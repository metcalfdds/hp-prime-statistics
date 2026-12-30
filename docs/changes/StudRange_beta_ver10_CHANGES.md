# StudRange_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 26 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `df below 3 is not supported: using df = 3. … (PPL engine: MicroPython did not answer)` | `This answer is for df = 3, because the calculator's Python did not start, and without it the program works from df = 3 up.` |
| `a minute or more; Esc = stop` | `a minute or more.  Press Esc to stop.` |
| `any key or tap = back to the plot` | `Press any key or tap the screen to go back to the plot.` |
| `df error, 1 to 1,000 (0 = ∞; PPL: 3+)` | `Error df, 1 to 1,000, or type 0 for infinity` |
| `any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `any key or tap = the HSD page` | `Press any key or tap the screen to see the HSD page.` |
| `df error, 1 to 1,000 (0 = auto: k(m-1))` | `Error df, 1 to 1,000, or type 0 to use k(m-1)` |
| `df must be a whole number from 1 to 1,000, or 0 for auto: k(m-1).` | `df must be a whole number from 1 to 1,000, or 0 to use k(m-1).` |
| `Ent or tap = yardstick, Esc = menu` | `Tap the screen to compare two means.` |
| `tap a mean, ⇆ = move, Ent = pick, Esc = back` | `Tap one mean, and then tap a second one.  Press Esc to go back.` |
| `Number of means (2-20)` | `Number of means, from 2 to 20` |
| `Observed q, 0 to 60 (0 = none)` | `Observed q, 0 to 60, or 0 for none` |
| `tap box: q to q crit` | `Tap this box for q = q crit.` |
| `Drag in the plot: q obs (p sweeps)` | `Drag in the plot to change q obs.` |
| `Drag the right edge: α (CDF height)` | `Drag the right edge to change α.` |
| `Tap the q crit box: q obs = q crit` | `The 0 key, or a tap on q crit, sets q obs = q crit.` |
| `⇆ = q   ⇅ = α   +/− = k   0 = q crit` | `Arrow keys change q and α; + and − change k.` |
| `Soft keys: α− α+ k− k+ df Menu` | `Buttons: α− α+ k− k+ df Menu` |
| `Ent = plot menu, Esc = leave` | `Press Enter for the plot menu, Esc to leave.` |
| `k from 2 to 20` | `How many group means, from 2 to 20` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `comparison? Choose Tukey HSD calculator and enter … the requested group and error information. … Any key or tap = start` | `comparison? …  … Choose Tukey HSD calculator. Tap OK to keep its … example of 4 groups of 8, or type the numbers of your … own study. … Press any key or tap the screen to start.` |
| `any key or tap = next, Esc = menu` | `Tap the screen for the next page.  Press Esc for the menu.` |
| `Drag in the plot: move q obs (p changes as` | `Drag in the plot to move q obs (p changes as` |
| `Drag the right edge: set α, 0.001 to 0.2 (as` | `Drag the right edge to set α, 0.001 to 0.2 (as` |
| `Ent = plot menu: H0 sim, k = 2 curve` | `Press Enter for the plot menu.` |

## Checks

- `verify/round105/test/test_StudRange.py`: 27 checks, 0 failed.
- `verify/standard/tests/test_StudRange.py`: 261 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
