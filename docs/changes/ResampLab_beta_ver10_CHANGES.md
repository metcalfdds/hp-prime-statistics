# ResampLab_beta_ver10: changes (25 December 2026)

Round 141: the same warning on every first screen. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round141/build.py` builds this version from beta ver09; `verify/round141/edits.json` holds every changed line.

## Why

40 of the 65 programs said on their first screens that they are teaching aids, in 18 different wordings, and 25 did not say it there (`verify/round141/first_screens_before.json`, `edits.json`). On 24 December 2026 ChatGPT, who writes the project's prose, posted in the project's work log that Roger approved one opening wording for all programs: "Teaching aid only. Not validated for clinical, forensic or legal use." Every program now shows these words on its first screen, and a caution that belongs to one program alone stays beside them.

## What changed

A line of the first screen was replaced by the approved line. The first screen says "Teaching aid only. Not validated for clinical, forensic or legal use.", where it said "DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.".  Kept beside it: "Do not rely on its results for legal purposes.".  A STOP MENDED: with values as small as 0.00000000000000000002 the axis under the picture asked ROUND for 21 decimals. The Prime takes 12 at most and answers "Error: Invalid input" (tools/prime_facts_v1.py, fact 24), so the program stopped before it could say that the values are too close together to show. The axis now asks for 12 at most; for all other data it shows what it showed.

Every text that is new or was changed, measured in the calculator's letter widths (the screen is 320 pixels wide):

| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |
|---|---|---|---|---|---|

No calculation, key or other page was changed. Help's pages were not changed.

## Checks

- `verify/round141/opening_check.py` (the PC runner): the line is on the first screen in full, "Teaching aid only. Not validated for" at (12, 80) in font 1; "clinical, forensic or legal use. Do not rely" at (12, 92) in font 1; nothing on the screen lies on another text or runs past the edge; a key leads on (`opening_check_output.txt`).
- `verify/round105/test/test_ResampLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- Every saved test: 127 tests, 11,809 checks, 0 failed (`verify/round141/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round141/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps: the new file and beta ver09 end every session the same way (`verify/round141/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program"; the first screen was photographed, and the line on it is "Teaching aid only. Not validated for" from dot 12.0 to 174.0 (the runner: 12 to 174); "clinical, forensic or legal use. Do not rely" from dot 13.0 to 201.0 (the runner: 12 to 201) (`verify/round141/calculator_check.md`, `pictures.json`). Not tried on a G1 or a G2.
