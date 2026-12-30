# TrendTest_beta_ver09: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 24 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `any key or tap = the results` | `Press any key or tap the screen to see the results.` |
| `1/4, ⇆ or tap = page, Esc = menu` | `Page 1 of 4.  Tap the screen to turn the page, or press Esc.` |
| `2/4, ⇆ or tap = page, Esc = menu` | `Page 2 of 4.  Tap the screen to turn the page, or press Esc.` |
| `3/4, ⇆ or tap = page, Esc = menu` | `Page 3 of 4.  Tap the screen to turn the page, or press Esc.` |
| `4/4, ⇆ or tap = page, Esc = menu` | `Page 4 of 4.  Tap the screen to turn the page, or press Esc.` |
| `drag a dot or ⇅ = cases, ⇆ = level, Esc = menu` | `Drag a dot up or down to change its cases.  Press Esc for the menu.` |
| `⇆ or tap = level, Esc = menu` | `Tap a level, or press the left or right arrow key, to read it.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `any key = page 2, Esc = menu` | `Tap the screen for page 2, or press Esc for the menu.` |
| `Drag a dot up or down (or Up/Down) to change its cases: the` | `Drag a dot up or down to change its cases: the` |
| `any key = page 3, Esc = menu` | `Tap the screen for page 3, or press Esc for the menu.` |
| `TrendTest help 3/6: Keys; the same test elsewhere` | `TrendTest help 3/6: Buttons, keys; elsewhere` |
| `Soft keys: Prop and OR = the two plots;` | `Buttons: Prop and OR show the two plots.` |
| `Scores = 1,2,3 / as entered / midranks; Data = type new counts;` | `Scores: 1,2,3, as entered, or midranks.  Data: type new counts.` |
| `Restore = the counts and the scores as you entered them;` | `Restore: the counts and the scores as you entered them.` |
| `Menu = back.  Keys: ⇆ = choose a level, ⇅ = change its` | `Arrow keys: left and right choose a level, up and down change its` |
| `cases, + = Scores, 0 = Restore, - = other plot, Esc = menu.  The` | `cases.  + is Scores, 0 Restore, − the other plot.  The` |
| `results run to 4 pages; turn them with ⇆ or a tap.` | `results run to 4 pages; tap the screen to turn them.` |
| `any key = page 4, Esc = menu` | `Tap the screen for page 4, or press Esc for the menu.` |
| `any key = page 5, Esc = menu` | `Tap the screen for page 5, or press Esc for the menu.` |
| `any key = page 6, Esc = menu` | `Tap the screen for page 6, or press Esc for the menu.` |
| `any key = menu` | `Press any key or tap the screen for the menu.` |
| `Choose a built-in example.` | `Choose Examples, and then choose one of them.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_TrendTest.py`: 105 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
