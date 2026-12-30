# SampleLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 21 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| (new) | `Tap Draw for a new sample.  Tap a row to read it. … Tap Draw for a new sample.  Tap a square to read it.` |
| (new) | `Tap  … 100 for 100 more samples.  Tap  … a row … a square …  to read it.` |
| (new) | `Tap  … 100 for 100 more re-runs.  Tap View to see the men.` |
| (new) | `Tap Draw to assign the men again.  Tap a square to read it.` |
| (new) | `Tap Draw to assign them again.  Tap a square to read it.` |
| (new) | `Tap  … 100 for 100 more samples.  Tap a row to read it.` |
| (new) | `Tap Draw for a new sample.  Tap a home to read it.` |
| (new) | `Tap Draw for a new sample.  Tap a bar to read it.` |
| `In every lab, Enter or the key Draw draws again, Help` | `In every lab, Enter or the button Draw draws again, Help` |
| `Draw = a new sample.  Size = N and n.  Order = the order` | `Draw takes a new sample.  Size sets N and n.  Order: the order` |
| `100 = 100 more samples, counted: a darker square was` | `100 takes 100 more samples.  A darker square was` |
| `Draw = a new assignment.  Size = how many subjects and` | `Draw makes a new assignment.  Size: how many subjects and` |
| `View = the men, or the re-runs.  Own = your own subjects.` | `View: the men, or the re-runs.  Own: your own subjects.` |
| `Model = the model and its numbers.  n = how many values.` | `Model sets the model and its numbers, and n how many values.` |
| `Store = into D1 to D9, for the Statistics 1Var app and the` | `Store: into D1 to D9, for the Statistics 1Var app and the` |
| `other Statisticles.  SMP_X keeps the data.  Tap a bar.` | `other Statisticles.  SMP_X keeps them.  Tap a bar to read it.` |
| `/9, tap or key = back … /9, tap or key = next page, Esc = back` | `Page  …  of 9.  Press any key or tap the screen to go back. … Page  …  of 9.  Tap the screen to go on.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `0 = new numbers each time, or 1 to 9,999` | `0 makes new samples; 1 to 9,999 repeats them` |
| `settings, and press Draw several times.` | `settings, and tap Draw several times.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_SampleLab.py`: 175 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
