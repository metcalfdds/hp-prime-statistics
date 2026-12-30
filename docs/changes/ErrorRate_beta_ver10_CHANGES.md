# ErrorRate_beta_ver10: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 17 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Drag on the plot to change the rate.  Drag on the scale n to change n.` |
| `+/- or  …  = n, other keys = back` | `Press the + or − key to change n, or any other key to go back.` |
| `0.5 to 100, in steps of 0.5 (prior errors)` | `From 0.5 to 100, in steps of 0.5 (prior errors)` |
| `0.5 to 100, in steps of 0.5 (prior passes)` | `From 0.5 to 100, in steps of 0.5 (prior passes)` |
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `any key or tap = next page, Esc = done` | `Tap the screen for the next page, or press Esc to go back.` |
| `Drag along the plot (or  … ) = the rate. … Drag the right edge = n ( …  = n + or - 1, +/- = n up or down … a step). … Log y (soft key, page 2): on a log scale the k = 0 curve is a` | `Drag along the plot to change the rate. … Drag the right edge to change n.  The up and down arrow keys … change n by 1, and the + and − keys by a step. … Log y (a button under More): on a log scale the k = 0 curve is a` |
| `Why 3 (soft key) shows the CAS algebra.` | `The button Why 3 shows the CAS algebra.` |
| `with the n, k soft key.` | `with the button n, k.` |
| `Page 1: n, k = set n, k and` | `Buttons: n, k sets n, k and` |
| `; Rate = type a true rate; Why 3 = the` | `; Rate, a true rate; Why 3 has the` |
| `Bayes = the posterior; Sim = simulate. … Page 2: Trawl = database search; Log y; … Help; Menu; Quit.  More shows the other set of … soft keys. … Drag the plot = rate; drag right edge = n. …  = rate,  …  = n + or - 1, +/- = n step, Ent = menu, Esc = quit. … Bayes: Unif, Jeff, a, b; drag = rate. Help = this page's own help. … Sim: Again, Rate-, Rate+.  Trawl: RMP, N, Exact; drag or  …  = N.` | `Bayes has the posterior; Sim simulates. … More shows the other buttons: Trawl (a database search), Log y, … Help, Menu and Quit.  Tap More again for the … first buttons. … Drag the plot to change the rate; drag its right edge to change n. … Left and right arrow keys change the rate; up, down, + and −, n. … Press Enter for the menu, or press Esc to quit. … Bayes, Sim and Trawl have buttons and help of their own.` |
| `Menu, Engines checks that the CAS and Python are working, and` | `Choose Engines in the menu to check that the CAS and Python` |
| `says which one ran last.` | `are working, and to see which one ran last.` |
| `Start with that example and increase the number of` | `Start with that example. Then drag up on the scale … named n, at the right edge, to increase the number of` |
| `Any key or tap to start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 95 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
