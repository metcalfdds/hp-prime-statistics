# BayesTree_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 33 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `any key or tap = back` | `Press any key or tap the screen to go back.` |
| `tap/drag = prior,  …  = prior, Esc = back` | `Drag, or press the left or right arrow key, to change the prior.` |
| `test 2: its prior is test 1's PPV, Esc = back` | `Test 2 starts from test 1's PPV.  Press Esc to go back.` |
| `tap/drag curve or  …  = threshold, Esc = back` | `Drag along the curve to move the threshold.  Press Esc to go back.` |
| `drag left axis, +/- = prior, Esc = back` | `Drag the left axis to change the prior.  Press Esc to go back.` |
| `any key or tap = Bayes' formula, Esc = back` | `Tap the screen for Bayes' formula, or press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `have the condition? Open Values, use the example … settings, and follow the positive branches. … Any key or tap = start` | `have the condition? …  … Choose Enter values, and tap OK to keep the example … settings. Then follow the branches from D+ and D− to … the two T+ boxes. … Press any key or tap the screen to start.` |
| `Tap a box: what that count is, and its formula.` | `Tap a box to see what that count is, and its formula.` |
| `Tap a branch number: what that probability is.` | `Tap a branch number to see what that probability is.` |
| `Tap the mosaic: the same test at three priors.` | `Tap the mosaic to see the same test at three priors.` |
| `Soft keys: More (the 6th key) shows the next set of keys:` | `Tap More, the last button at the bottom, for the next buttons:` |
| `⇆ = spec, ⇅ = sens, +/- = prior, Ent = menu,` | `Left and right arrow keys change spec, up and down sens.  + and` |
| `Esc quits BayesTree.` | `− change the prior.  Enter opens the menu.  Esc quits BayesTree.` |
| `threshold trade-off); ⇆ too.  It assumes that both groups'` | `threshold trade-off).  It assumes that both groups'` |
| `PPV vs prevalence: tap or drag = the prior.` | `PPV vs prevalence: tap or drag to change the prior.` |
| `Tap the fractions or soft key Exact (page 3): natural frequencies,` | `Tap the fractions, or the button Exact, for natural frequencies,` |
| `any key or tap = next page, Esc = done` | `Tap the screen for the next page, or press Esc to go back.` |
| `any key or tap = done` | `Press any key or tap the screen to close this page.` |
| `P(D+), in (0,1)` | `Proportion with the condition, 0 to 1` |
| `P(T+…D+)` | `Sensitivity: P(T+…D+), from 0 to 1` |
| `P(T−…D−)` | `Specificity: P(T−…D−), from 0 to 1` |
| `true positives` | `How many true positives` |
| `false negatives` | `How many false negatives` |
| `false positives` | `How many false positives` |
| `true negatives` | `How many true negatives` |
| `P(T+…D+) of test 2` | `Sensitivity of test 2, from 0 to 1` |
| `P(T−…D−) of test 2` | `Specificity of test 2, from 0 to 1` |
| `decimal, tap` | `Tap for fractions.` |
| `exact (CAS), tap` | `Tap here for more.` |
| `exact: on lift` | `Lift for fractions.` |
| `tap for exact` | `Tap for fractions.` |
| `⇆ = spec, ⇅ = sens, +/- = prior` | `Drag the red knob.  Tap a box to read it.` |

## Checks

- `verify/round105/test/test_BayesTree.py`: 25 checks, 0 failed.
- `verify/standard/tests/test_BayesTree.py`: 187 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
