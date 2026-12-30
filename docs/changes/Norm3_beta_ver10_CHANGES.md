# Norm3_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 12 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Any key or tap = Help pages` | `Press any key or tap the screen for more help.` |
| `deviation 15. Enter Norm3(100,15,115). What fraction … of scores would exceed 115?` | `deviation 15. What fraction of scores would exceed … 115? …  … In Home, type Norm3(100,15,115) and press Enter.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |
| `Press on the green dotted μ line: drag the mean.` | `Press on the green dotted μ line and drag it to move the mean.` |
| `KEYS` | `BUTTONS AND KEYS` |
| `Soft keys: μ− μ+ σ− σ+, View (4 views), Quit` | `Buttons at the bottom: μ− μ+ σ− σ+, View (4 views) and Quit.` |
| `⇆ = μ, ⇅ = σ (animated), +/- = x₀, 0 = fit window, Ent = menu,` | `Left and right arrow keys change μ, up and down σ, + and − x₀.` |
| `Esc = quit` | `0 fits the window.  Enter opens the menu.  Press Esc to quit.` |
| `tap or press any key for page 2` | `Press any key or tap the screen for page 2.` |
| `tap or press any key to return` | `Press any key or tap the screen to go back.` |
| `0 = fit window` | `Press 0 to fit the plot. … Press Enter for the menu.` |
| `Ent = menu` | (new) |

## Checks

- `verify/round105/test/test_Norm3.py`: 15 checks, 0 failed.
- `verify/standard/tests/test_Norm3.py`: 112 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
