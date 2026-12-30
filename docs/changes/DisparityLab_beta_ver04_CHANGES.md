# DisparityLab_beta_ver04: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver03 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 18 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Up, Down` | `Up or down … arrow key` |
| `Left, Right` | `Left or right arrow key` |
| `Tap for details` | `Tap a check to see its details.` |
| `2. Press Right to make the groups larger.  The rates stay the` | `2. Press the right arrow key for larger groups.  The rates stay the` |
| `3. Press Up or Down to change the number picked in group 2` | `3. The up and down arrow keys change the number for group 2` |
| `ver03, December 2026.  Roger D. Metcalf.` | `ver04, December 2026.  Roger D. Metcalf.` |
| `11/11  Tap or press Right to exit. Left goes back.` | `Page 11 of 11.  Tap the screen or press Esc to leave Help.` |
| `/11  Tap or press Right for next. Left goes back. Esc exits.` | `of 11.  Arrow keys turn the page.  Press Esc to leave Help.` |
| `Press Right a few times.  The rates stay at 50% and 35%.  When` | `Press the right arrow key a few times.  The rates stay the same.` |
| `do the other checks flag the gap?` | `When do the other checks flag the gap?` |
| `Press Up once.  If one more woman gets a job, which group` | `Press the up arrow key once.  If one more woman gets a job,` |
| `now has the higher hiring rate?` | `which group now has the higher hiring rate?` |
| `Press Up twice.  If two more Black candidates pass, does the` | `Press the up arrow key twice.  If two more Black candidates` |
| `gap still exceed 2 SDs?` | `pass, does the gap still exceed 2 SDs?` |
| `Tap or press a key to see the numbers.` | `Tap the screen or press any key to see the numbers.` |
| `Tap or press a key to return.` | `Tap the screen or press any key to go back.` |
| `Press Right to try larger groups at the same rates.` | `Press the right arrow key to try larger groups at the same rates.` |
| `Tap or press a key to begin` | `Press any key or tap the screen to begin.` |

## Checks

- `verify/standard/tests/test_DisparityLab.py`: 78 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver03 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver03 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
