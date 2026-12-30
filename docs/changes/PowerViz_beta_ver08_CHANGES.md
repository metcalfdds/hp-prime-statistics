# PowerViz_beta_ver08: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 39 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `, lift = use this n` | `.  Lift your finger to use this n.` |
| `, touch = pick n, key = back` | `.  Drag to pick n.  Press a key to go back.` |
| `, key or tap = back` | `.  Tap the screen to go back.` |
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `Levene's test compares σ₁ with σ₂: choose the test 'Two Means, unequal σ & n' first (Menu, Change test).` | `Levene's test compares σ₁ with σ₂, so first choose Change test in the menu, and then Two Means, unequal σ & n.` |
| `To see a Levene F worked out from data, use` | `To see a Levene F worked out from data, choose` |
| `Menu > Two samples: data (built-in examples,` | `Two samples: data in the menu (it has examples,` |
| `or a short list of your own in D1 and D2).` | `or takes a short list of your own in D1 and D2).` |
| `any key or tap = go on` | `Press any key or tap the screen to go on.` |
| `Esc = stop early (fewer pairs, a wider ± band)` | `Press Esc to stop early (fewer pairs, a wider ± band).` |
| `any key or tap = what it means` | `Press any key or tap the screen to see what it means.` |
| `they are equal (Menu, Would Levene notice?).` | `they are equal. See Would Levene notice? in the menu.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `PowerViz help 1/9: Keys` | `PowerViz help 1/9: Buttons` |
| `SOFT KEYS (the strip along the bottom):` | `THE BUTTONS (along the bottom of the screen):` |
| `Edit = all values,  Tails = 1- or 2-sided` | `Edit types all the values.  Tails: 1- or 2-sided.` |
| `α− / α+ = step α through .001 .005 .01 .02 .05 .10 .20` | `α− and α+ step α through .001 .005 .01 .02 .05 .10 .20.` |
| `Pow-n = power vs n (touch the curve to pick n)` | `Pow-n draws power against n (drag on the curve to pick n).` |
| `Menu = effect-size view, n formula, test, help` | `Menu has the effect-size view, the n formula, a test and help.` |
| `any key or tap = next page, Esc = leave` | `Tap the screen for the next page, or press Esc to go back.` |
| `KEYS ON THE PLOT:` | `THE CALCULATOR'S KEYS ON THE PLOT:` |
| `LEFT/RIGHT = effect size,  UP/DOWN = n` | `Left and right arrow keys change the effect size, up and down n.` |
| `+/- = step α through those values,  0 = redraw the plot to fit` | `The + and − keys step α through those values.  0 redraws the plot.` |
| `Enter = menu,  Esc = quit; the results stay in Home (EP_PWR` | `Enter opens the menu.  Esc quits; Home keeps the results (EP_PWR` |
| `sideways near H₁ = move the alternative` | `Drag sideways near H₁ to move the alternative.` |
| `the dashed red line = set α by hand; when you lift your` | `Drag the dashed red line to set α; when you lift your` |
| `up or down = change n (one step for every 12 pixels)` | `Drag up or down to change n (one step for every 12 pixels).` |
| `n = type n;  μ, p, d or h = type the effect … any key or tap = next page, Esc = leave` | `Tap the number after n = to type another n. … Tap the number after μ, p, d or h to type another effect. … Tap the screen for the next page, or press Esc to go back.` |
| `Tap that line (or Menu, Sample-size formula):` | `Tap that line, or choose Sample-size formula in the menu:` |
| `UP/DOWN, a drag and Pow-n change n₁; n₂ keeps the ratio n₂/n₁` | `The arrow keys, a drag and Pow-n change n₁; n₂ keeps the ratio` |
| `you typed (Edit, or tap n =)` | `n₂/n₁ that you typed (Edit, or tap n =).` |
| `MENU, Would Levene notice? (unequal σ test):` | `In the menu, Would Levene notice? (unequal σ test):` |
| `MENU, Two samples: data:` | `In the menu, Two samples: data:` |
| `any key or tap = back       PowerViz beta ver07, December 2026` | `Press any key or tap the screen to go back.   PowerViz beta ver07` |
| `Try the one-mean example with means 100 and 105 … and a standard deviation of 15.` | `Choose One-Sample Mean (z), and tap OK to keep the … example: means of 100 and 105, and a standard … deviation of 15.` |
| `any key or tap = start      PowerViz beta ver07, December 2026` | `Press any key or tap the screen to start.   PowerViz beta ver07` |
| `: drag up = larger n` | `.  Drag up for a larger n.` |
| `: drag up = larger n₁ (n₂ follows)` | `.  Drag up for a larger n₁ (n₂ follows).` |
| `Drag H₁, the dashed line (α), or up/down (n)` | `Drag H₁, or the dashed line (α), or drag up or down for n.` |

## Checks

- `verify/standard/tests/test_PowerViz.py`: 111 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
