# AnovaLab_beta_ver12: changes (28 December 2026)

Round 142: the last sentence of the first activity. Everything in the note of beta ver11 still holds, except where a line here says otherwise. `python3 verify/round142/build.py` builds this version from beta ver11; `verify/round142/edits.json` holds every changed line.

## Why

The first screen sends a student to the preset "Insect sprays (6)" and then said: "On the one-way ANOVA plot, compare counts for the six sprays." The preset opens at the table, and the picture of the six sprays' counts is behind the soft key Dots. On 25 December 2026 ChatGPT, who writes the project's prose, posted the new sentence in the project's work log: "AnovaLab opening, final sentence of the first activity in ver10: “When the table opens, tap Dots to compare the insect counts for the six sprays.” Keep the first two sentences. Recheck the fit and confirm the preset opens at Table."

## What changed

The first screen's third sentence reads "When the table opens, tap Dots to compare the insect counts for the six sprays.", in two lines. The first two sentences, the red box with the warning under them and the rest of the screen are as they were.

Every text that is new, measured in the calculator's letter widths (the screen is 320 pixels wide):

| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |
|---|---|---|---|---|---|
| `When the table opens, tap Dots to compare` | 1 | 10 | 198 | 208 | up to 316 |
| `the insect counts for the six sprays.` | 1 | 10 | 163 | 173 | up to 316 |

The second line stands 12 pixels under the first, at y = 74, and the red box begins at y = 124, where it was. No calculation, key or other page was changed.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver11): the two first screens differ in the third sentence alone; the two new lines end at pixels 208 and 173; nothing on the screen lies on another text or runs past an edge; "Load a preset", then "Insect sprays (6)", opens the table, and a tap on Dots shows the dots of the six sprays (`home_call_check_output.txt`: 15 checks, 0 failed).
- `verify/round105/test/test_AnovaLab.py`: 20 checks, 0 failed.
- `verify/standard/tests/test_AnovaLab.py`: 100 checks, 0 failed.
- Every saved test: 132 tests, 12,257 checks, 0 failed (`verify/round142/all_tests_output.txt`).
- `verify/round142/opening_check.py`: the first screen of each of the 65 programs still carries the approved line in full, and each of the two calls with numbers opens with one message box that holds it (`opening_check_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver11 (`verify/round142/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps: all 60 end well, and this file and beta ver11 end every one the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then the program was run: the first screen with the two new lines above the red box; the main menu; "Load a preset"; "Insect sprays (6)" opens "One-way ANOVA: N = 72, k = 6", the table, with the soft keys Table, Checks, Pairs, Dots, F and More; a tap on Dots shows "Dots: Insect counts by spray". So the preset opens at the table, as the sentence says. In the photograph the two lines end at dots 207 and 171 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, five pictures in `verify/round142/calculator/`). **Not tried on a G1 or a G2.**
