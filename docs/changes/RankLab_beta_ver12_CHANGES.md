# RankLab_beta_ver12: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver11 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 30 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Esc = stop (back to the menu)` | `Press Esc to stop and go back to the menu.` |
| `Esc = stop (no estimate)` | `Press Esc to stop.  There is then no estimate.` |
| `Esc = stop (the normal approximation stays)` | `Press Esc to stop.  The normal approximation stays.` |
| `Esc = stop (the t approximation stays)` | `Press Esc to stop.  The t approximation stays.` |
| `= page, Ent = menu, 0 = help, Esc = back` | `Up and down arrow keys turn the page.  Press Enter for the menu.` |
| `tap a dot,  …  = pick,  …  = page, Esc = back` | `Tap a dot to read it.  The up and down arrow keys turn the page.` |
| `tap a group,  …  = pick, + = scale, Esc = back` | `Tap a group to read it.  Press the + key for the other scale.` |
| `tap a pair,  …  = pick,  …  = page, Esc = back` | `Tap a pair to read it.  The up and down arrow keys turn the page.` |
| `tap a cell,  …  = pick, + = values, Esc = back` | `Tap a cell to read it.  Press the + key for ranks or values.` |
| `tap a point,  …  = pick,  …  = page, Esc = back` | `Tap a point to read it.  The up and down arrow keys turn the page.` |
| `tap the chart,  …  = pick,  …  = page, Esc = back` | `Tap the chart to read it.  The up and down arrow keys turn the page.` |
| `tap a square,  …  = pick,  …  = page, Esc = back` | `Tap a square to read it.  The up and down arrow keys turn the page.` |
| `= page, Ent = menu, Esc = back` | `Up and down arrow keys turn the page.  Press Enter for the menu.` |
| `tap the plot to read a probability` | `Tap the plot to read a probability.` |
| `tap the plot,  …  = move,  …  = page, Esc = back` | `Tap the plot to read it.  The up and down arrow keys turn the page.` |
| `any key or tap = the results` | `Press any key or tap the screen to see the results.` |
| `/11: key = next,  …  = back, Esc = leave` | `of 11.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Each test opens on its Result page.   …  turn the pages: Result, a` | `Each test opens on its Result page.  The arrow keys turn to a` |
| `Wallis).  Soft keys: Result, Plot, Null, the 4th key (Exact/Normal,` | `Wallis).  Buttons: Result, Plot, Null, the 4th (Exact/Normal,` |
| `Up / Down = the previous / next page` | `Up and down arrow keys go to the page before or the next one.` |
| `Left / Right = pick the next dot, group, cell, point or pair` | `Left and right pick the next dot, group, cell, point or pair` |
| `+ = the 4th soft key (Exact/Normal, ranks/values, rs/tau-b)` | `+ does what the 4th button does (Exact/Normal, ranks/values).` |
| `- = Tails: two-sided, lower, upper (Page's L: rising, falling)` | `− changes the tails: two-sided, lower, upper (or rising, falling).` |
| `0 = this help;  Enter = a menu of every action` | `0 opens this help, and Enter a menu of every action.` |
| `Esc = back to the main menu (Quit is there)` | `Press Esc to go back to the main menu, where Quit is.` |
| `*tie which ranks were averaged.  The 4th soft key's label shows` | `*tie which ranks were averaged.  The 4th button's label shows` |
| `The 5th soft key (or -) switches Rising and Falling.  Choose the` | `The 5th button (or the − key) switches Rising and Falling.  Set the` |
| `comparisons? Load Darwin's plant example. Inspect the … difference within each pair before reading the rank test.` | `comparisons? Choose Load a preset, then Darwin: Zea … mays pairs. Look at the difference within each pair … before the rank test.` |
| `Any key or tap = menu` | `Press any key or tap the screen for the menu.` |

## Checks

- `verify/round105/test/test_RankLab.py`: 16 checks, 0 failed.
- `verify/standard/tests/test_RankLab.py`: 65 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver11 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
