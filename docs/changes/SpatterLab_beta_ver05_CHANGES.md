# SpatterLab_beta_ver05: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 17 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The scene had no instruction, and now says "Drag the red ring to move the source." The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `From the side.  Soft key Lines draws the strings.` | `From the side.  Tap Lines to draw the strings.` |
| `The source is hidden.  Soft key Lines draws the lines.` | `The source is hidden.  Tap Lines to draw the lines.` |
| `cm up.  Touch the floor to move it.` | `cm up.  Tap the floor to move it.` |
| (new) | `Drag the red ring to move the source.` |
| `stain. At 30 degrees the stain is twice as long as it is wide. Soft` | `stain. At 30 degrees the stain is twice as long as it is wide. Tap` |
| `key Stain shows one stain; a finger, or + and -, tilts the path.` | `Stain to see one stain; a finger, or the + or - key, tilts the path.` |
| `where the strings meet is called the area of origin. Soft key Side` | `where the strings meet is called the area of origin.  Button Side` |
| `angle, and its string passes above the source. Menu, Paths: add` | `angle, and its string passes above the source. To see it, choose` |
| `gravity shows this. With no measuring error, each string is too` | `Paths: add gravity in the menu. With no measuring error, each` |
| `high by the distance that gravity pulled its drop down, 1/2 g t^2` | `string is too high by the distance that gravity pulled its drop` |
| `for a flight of t seconds.` | `down, 1/2 g t^2 for a flight of t seconds.` |
| `/5, right or tap = next page, left = the one before, Esc = back` | `Page  …  of 5.  Arrow keys turn the page.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `The source is hidden.  Soft key New puts it in a new place.` | `The source is hidden.  Tap New to put it in a new place.` |
| `Move the starting point in the simulated scene and` | `Drag the red ring, the starting point of the drops, and` |
| `watch the marks change.` | `watch the simulated marks change.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_SpatterLab.py`: 27 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver04 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
