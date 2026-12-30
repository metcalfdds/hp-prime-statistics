# DrugSampLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 28 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Esc = stop. A large N or strong prior` | `Press Esc to stop.  A large N or prior` |
| `0.1 to 100: 1 = uniform, 0.5 = Jeffreys` | `From 0.1 to 100: 1 = uniform, 0.5 = Jeffreys` |
| `+/ …  = n, Left/Right = x, Enter = menu and help` | `Tap a button below to change n or x.  Tap a bar to read it.` |
| `Up/Down = neg allowed, Left/Right = N, Enter = menu` | `Tap Neg to allow more or fewer negatives, or N to change N.` |
| `+/ …  = n, Left/Right = x, Enter = menu and help` | `Tap a button below to change n or x.  Tap a curve to read it.` |
| `+/ …  = n, Left/Right =  … , Up/Down = neg, Enter = menu` | `Drag the red knob to change n, or the red line to change  … .` |
| `orange = CI, red = at least this, Enter = menu` | `Orange is the CI.  Red says at least this much.` |
| `Enter = menu` | `Tap Type to type your own weights.` |
| `Esc = stop` | `Press Esc to stop.` |
| `Left/Right = table or plot, Enter = menu` | `Tap Plot, or press the left or right arrow key, to see the plot.` |
| `How many items would you need to test to support a claim about … the fraction that test positive? Start with the total number of items … and the target fraction.` | `How many items would you test to support a claim about the … fraction that test positive? Choose Set up to type the number of … items (N) and the fraction (p₀), and then choose Hypergeometric: n … to test.` |
| `Enter on a page has its menu and its help.` | `On each page, press Enter for its menu and its help.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |
| `Press N` | `Tap the button N` |
| `On every page: Enter or Menu = the page's menu, with its help.` | `On every page, Enter or Menu opens that page's menu, with help.` |
| `Esc = back to the main menu. Tap a bar or a curve to read it.` | `Press Esc for the main menu. Tap a bar or a curve to read it.` |
| `= n, Up/Down = n by 10,` | `change n by 1, the up and down` |
| `Left/Right = x (the positives).` | `arrow keys by 10, and the left and right arrow keys change x.` |
| `= n, Left/Right = x.` | `change n, left and right arrow keys x.` |
| `Binomial: Up/Down = negatives allowed, Left/Right = N.` | `Binomial: up and down change the negatives; left and right, N.` |
| `= n, Left/Right =` | `change n; left, right,` |
| `, Up/Down = negatives.` | `; up, down, negatives.` |
| `Tables: Left/Right = table or plot.` | `Tables: the left and right arrow keys switch table and plot.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Any key or tap = page` | `Tap the screen for page` |
| `, Esc = back` | `, or press Esc to go back.` |
| `Any key or tap = back` | `Press any key or tap the screen to go back.` |
| `OC curve: drag n` | `OC curve` |

## Checks

- `verify/standard/tests/test_DrugSampLab.py`: 152 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
