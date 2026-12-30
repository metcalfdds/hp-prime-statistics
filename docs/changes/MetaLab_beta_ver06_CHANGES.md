# MetaLab_beta_ver06: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 17 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Tap a study to read it.` |
| `Enter = help on this page; tap or any other key = back` | `Press Enter for help on this page, or tap the screen to go back.` |
| `/ … , tap or key = next page, Enter = help, Esc = back` | `Page  …  of  … .  Tap the screen for the next.  Press Enter for help.` |
| `/ … , tap or key = back, Enter = help` | `Page  …  of  … .  Tap the screen to go back.  Press Enter for help.` |
| `Tap or key = back, Enter = help` | `Tap the screen to go back, or press Enter for help on this page.` |
| `Tap a study, or press Up or Down, to see its numbers on the` | `Tap a study, or press an arrow key, to see its numbers on the` |
| `last line.  Drop (the soft key, or the minus key) leaves the` | `last line.  Drop (the button, or the minus key) leaves the` |
| `key) puts it back.  Tap Fixed or Random, or press Model, to` | `key) puts it back.  Tap Fixed or Random, or tap Model, to` |
| `are three effects, and Effect (the soft key) steps through them.` | `are three effects, and the button Effect steps through them.` |
| `Table (the soft key) lists each study's effect, 95% CI, and` | `The button Table lists each study's effect, 95% CI, and` |
| `Funnel (the soft key) plots each study's effect across and its` | `The button Funnel plots each study's effect across and its` |
| `/13, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 13.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Tap a study in the forest plot and use Drop.` | `Tap a study in the forest plot, and then tap the Drop` |
| `Compare the combined result before and after leaving` | `button to leave it out.` |
| `it out.` | `Compare the combined result before and after.` |
| `Any key or tap to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_MetaLab.py`: 282 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver05 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver05 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
