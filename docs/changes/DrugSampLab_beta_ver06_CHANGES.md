# DrugSampLab_beta_ver06: changes (25 December 2026)

Round 141: the same warning on every first screen. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round141/build.py` builds this version from beta ver05; `verify/round141/edits.json` holds every changed line.

## Why

40 of the 65 programs said on their first screens that they are teaching aids, in 18 different wordings, and 25 did not say it there (`verify/round141/first_screens_before.json`, `edits.json`). On 24 December 2026 ChatGPT, who writes the project's prose, posted in the project's work log that Roger approved one opening wording for all programs: "Teaching aid only. Not validated for clinical, forensic or legal use." Every program now shows these words on its first screen, and a caution that belongs to one program alone stays beside them.

## What changed

A line of the first screen was replaced by the approved line. The first screen says "Teaching aid only. Not validated for clinical, forensic or legal use.", where it said "DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes. Not a laboratory sampling plan.".  Kept beside it: "Do not rely on its results for legal purposes.", "Not a laboratory sampling plan.".

Every text that is new or was changed, measured in the calculator's letter widths (the screen is 320 pixels wide):

| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |
|---|---|---|---|---|---|
| `Not a laboratory sampling plan.` | 1 | 6 | 145 | 151 | up to 316 |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | 1 | 6 | 300 | 306 | up to 316 |
| `Do not rely on its results for legal purposes.` | 1 | 6 | 203 | 209 | up to 316 |

No calculation, key or other page was changed. Help's pages were not changed.

## Checks

- `verify/round141/opening_check.py` (the PC runner): the line is on the first screen in full, "Teaching aid only. Not validated for clinical, forensic or legal use." at (6, 170) in font 1; nothing on the screen lies on another text or runs past the edge; a key leads on (`opening_check_output.txt`).
- `verify/standard/tests/test_DrugSampLab.py`: 152 checks, 0 failed.
- Every saved test: 127 tests, 11,809 checks, 0 failed (`verify/round141/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver05, but for the gate's rough guess of a line's width (the same number of pixels for every character), which names the approved line; measured in the calculator's letter widths the line is 300 pixels (`verify/round141/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps: the new file and beta ver05 end every session the same way (`verify/round141/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program"; the first screen was photographed, and the line on it is the reference shape, pixel for pixel (598 x 22 pixels), clear before and after (`verify/round141/calculator_check.md`, `pictures.json`). Not tried on a G1 or a G2.
