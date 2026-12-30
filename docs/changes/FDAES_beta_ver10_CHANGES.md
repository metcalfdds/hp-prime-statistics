# FDAES_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 22 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `any key or tap = next` | `Press any key or tap the screen for the next page.` |
| `Any key or tap = Help pages` | `Press any key or tap the screen for more help.` |
| `of tooth development? Use the setup choices for the … reference example before selecting tooth stages. … Any key or tap = start` | `of tooth development? …  … Choose Setup: sex & ancestry first. Then choose … Willems 2001, and tap each tooth to set its stage. … Press any key or tap the screen to start.` |
| `Tap a tooth, then its stage. Help: main menu.` | `Tap a tooth, and then tap its stage. The main menu has Help.` |
| `Keys: arrows pick a tooth, Up/Down its stage,` | `Or use the arrow keys: left and right pick a tooth, up and down` |
| `Enter = stage menu, + = Done, Esc = Cancel.` | `its stage.  Tap Done when every tooth has its stage.` |
| `drag or  …  = line (0.5 yr), Ent = more, Esc = done` | `Drag the red line, or press the left or right arrow key, to move it.` |
| `any key or tap = details` | `Press any key or tap the screen to see the details.` |
| `any key or tap = go on` | `Press any key or tap the screen to go on.` |
| `any key or tap = main menu` | `Press any key or tap the screen for the main menu.` |
| `Help: main menu > How to use.` | `Help: How to use, in the main menu.` |
| `0 to 3 in 0.5 steps` | `From 0 to 3 in 0.5 steps` |
| `0 to 3 in 0.5 steps  [best predictor]` | `From 0 to 3 in 0.5 steps  [best predictor]` |
| `Instructions and assumptions: main` | `For instructions, choose How to use` |
| `menu > How to use / assumptions.` | `/ assumptions in the main menu.` |
| `Table = numbers, Age = type t.` | `Tap Table for numbers, Age for t.` |
| `Keys work everywhere: arrows move,` | `Keys work everywhere: the arrow` |
| `Enter opens a menu, Esc cancels.` | `keys move, Enter opens a menu.` |
| `Odontogram: Up/Down step a stage;` | `Odontogram: up and down arrow keys` |
| `tap a stage again to clear it.` | `change a stage; tap it to clear it.` |
| `any key or tap = done` | `Press any key or tap the screen to close this page.` |

## Checks

- `verify/round105/test/test_FDAES.py`: 33 checks, 0 failed.
- `verify/standard/tests/test_FDAES.py`: 105 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
