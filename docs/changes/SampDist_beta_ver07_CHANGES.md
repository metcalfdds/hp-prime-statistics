# SampDist_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 15 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Enter = more, help` | `Press Enter for the menu. … Drag either red line. … Drag the red line.` |
| `any key or tap = skip` | `Press any key or tap the screen to skip this.` |
| `drag = cursor, tap a curve = pick, any key = menu` | `Drag the cursor.  Tap a curve to pick it.  Press Esc for the menu.` |
| `any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `any key or tap = next, Esc = leave` | `Tap the screen for the next page, or press Esc to go back.` |
| `Soft keys` | `Buttons` |
| `n− n+  step n through 1, 2, 4 ... 400` | `n− and n+  step n through 1, 2, 4 ... 400` |
| `drag in the plot: the nearer bound moves` | `Drag in the plot: the nearer bound moves with your finger.` |
| `⇆ nudge it, ⇅ the other bound, +/- = n, Ent = more, Esc = menu` | `Arrow keys: left and right nudge it, up and down the other bound.` |
| `drag = a cursor with P(` | `Drag a cursor to see P(` |
| `< x) for each n; tap a curve to pick it.` | `< x) for each n.  Tap a curve to pick it.` |
| `any key or tap = back     SampDist beta ver06` | `Press any key or tap the screen to go back.   SampDist beta ver06` |
| `Use population mean 100 and standard deviation 15. … Compare sample sizes 10, 40 and 160.` | `Choose Compare sample sizes, and tap OK to keep the … example: a mean of 100, a standard deviation of 15, … and samples of 10, 40 and 160.` |
| `any key or tap = start     SampDist beta ver06, December 2026` | `Press any key or tap the screen to start.   SampDist beta ver06` |

## Checks

- `verify/standard/tests/test_SampDist.py`: 254 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
