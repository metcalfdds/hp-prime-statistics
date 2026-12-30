# BurrLab_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 21 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `(Esc stops)` | `.  Press Esc to stop.` |
| `any key or tap = the results` | `Press any key or tap the screen to see the results.` |
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Enter = fit the Burr and rivals, Esc = back` | `Press Enter to fit the Burr and its rivals, or Esc to go back.` |
| `chosen: arrows/drag. +/- x` | `Drag on the plot, or press an arrow key, to change` |
| `, 0 next, Ent` | `.` |
| `tap: set C, K` | `Tap to set C, K.` |
| `L/R = C, U/D = K, +/- = S, Ent = menu, Esc` | `The arrow keys change C and K.  The + and − keys change S.` |
| `soft keys = pictures, Ent = menu, Esc = back` | `Tap a button for another picture.  Press Esc to go back.` |
| `+/- = linear/log x, other key or tap = back` | `Press the + or − key for a linear or log x-axis.  Tap to go back.` |
| `on the line = fit; a tail bending UP = heavier` | `Dots on the line: a good fit.  A tail that bends up is heavier.` |
| `tap a point or L/R = read it, Esc = back` | `Tap a point, or press the left or right arrow key, to read it.` |
| `0 = fresh numbers; 1 to 9,999 repeats a run` | `0 makes new numbers; 1 to 9,999 repeats a run` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Explore: soft keys choose C, K, S or x` | `Explore: the buttons choose C, K, S or x` |
| `; arrows step it; drag sideways in the plot to slide it; tap to put x` | `; the arrow keys change it; drag sideways in the plot to slide it; tap to put x` |
| `Keys everywhere: arrows, +/-, 0 = next, Enter = a menu of every soft-key action, Esc = back. On Quit the fitted C, K, S, ln L and AIC are BU_C, BU_K, BU_S, BU_LL, BU_AIC in Home.` | `The arrow keys, + and − change the numbers, 0 picks the next one, Enter opens the menu, and Esc goes back. On Quit, Home has C, K, S, ln L and AIC in BU_C, BU_K, BU_S, BU_LL, BU_AIC.` |
| `Right/tap = next page, Esc = back` | `Tap the screen for the next page, or press Esc to go back.` |
| `How can a few unusually large measurements affect the shape of a distribution? Choose Explore the Burr XII. Change one shape setting and watch the right tail.` | `How can a few unusually large measurements affect the shape of a distribution? Choose Explore the Burr XII. Drag on the plot to change the shape setting C, and watch the right tail.` |
| `Touch: drag, tap, soft keys. Keys: arrows, +/-, 0, Enter = menu, Esc = back.` | `Drag on a plot, tap it, or tap a button at the bottom. Press Enter for the menu, or press Esc to go back.` |
| `any key or tap = the menu` | `Press any key or tap the screen to see the menu.` |

## Checks

- `verify/round105/test/test_BurrLab.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_BurrLab.py`: 81 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
