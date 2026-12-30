# LorenzLab_beta_ver06: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 16 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `The paths are running: any key or tap stops them` | `The paths are running.  Press any key or tap the screen to stop.` |
| `Tap the picture = start there, Ent = menu, Esc = quit` | `Tap the picture to start the paths there.  Press Enter for the menu.` |
| `Up one line = 10 times wider.  Across: time.` | `One line higher is a gap 10 times wider.  Across: time.` |
| `Magenta line: 10 times wider every 2.5 of time.  Esc = quit` | `Magenta line: 10 times wider every 2.5 of time.` |
| `Ent = menu, Esc = quit` | `Press Enter for the menu, or press Esc to quit.` |
| `Soft key Go lets the paths run, and any key or tap stops them.` | `Tap Go to let the paths run, and press any key to stop them.` |
| `Soft key +10 moves them 10 units of time at once. A tap on the` | `Tap +10 to move them 10 units of time at once. A tap on the` |
| `wings, and from then on one says nothing about the other. Soft` | `wings, and from then on one says nothing about the other. Tap` |
| `key Gap plots the gap.` | `Gap to plot the gap.` |
| `Menu, A cloud of 20 paths starts 20 points, each under 0.002` | `A cloud of 20 paths, in the menu, starts 20, each under 0.002` |
| `Menu, rho = 14 makes the heating weaker. Now each path` | `Choose rho = 14 in the menu for weaker heating. Now each path` |
| `/5, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 5.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Start two simulated paths almost at the same point.` | `Tap the Go button to start two simulated paths almost … at the same point.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |
| `The run has ended at t = 60.  Soft key New starts another.` | `The run has ended at t = 60.  Tap New to start another.` |

## Checks

- `verify/standard/tests/test_LorenzLab.py`: 30 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver05 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver05 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
