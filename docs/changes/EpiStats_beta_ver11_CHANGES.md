# EpiStats_beta_ver11: changes (28 December 2026)

Round 142: the warning on a call from Home. Everything in the note of beta ver10 still holds, except where a line here says otherwise. `python3 verify/round142/build.py` builds this version from beta ver10; `verify/round142/edits.json` holds every changed line.

## Why

Round 141 put the same warning on every program's first screen: "Teaching aid only. Not validated for clinical, forensic or legal use." `EpiStats2x2(20,80,10,90)`, typed in Home with its four counts, goes straight to the results. It shows no first screen, and so it showed no warning. On 28 December 2026 Gemini, who arbitrates between the project's assistants, recorded Roger's decision in the project's work log: "Add the approved opening warning ("Teaching aid only. Not validated for clinical, forensic or legal use.") even when called directly from Home with arguments."

## What changed

**A call with counts opens with the warning in a message box.** `EpiStats2x2(20,80,10,90)` in Home: the four counts are looked at first, as before; if they are accepted, a message box says "Teaching aid only. Not validated for clinical, forensic or legal use.", one key closes it, and the seven pages of results follow as they always did. The box holds the line in two rows, "Teaching aid only. Not validated" and "for clinical, forensic or legal use.", 203 and 210 pixels wide in the calculator's letter widths; a row of a message box holds 225, and a box shows five rows.

- A call that is refused (something that is not a number, a count above 100,000 or below 0, a count that is not a whole number, four zeros) shows its refusal in a box and gives -1 back to Home, as before, with no second box.
- `EpiStats` itself, started from the Program Catalog or typed without counts, still opens with the page "try this first". That page carries the line, so no box comes.
- The box comes once for each call.

No calculation, key, page or value that comes back to Home was changed, and no text that the program draws on its pages.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver10): in 18 sessions that start with counts (6 tables, 3 runs of keys each) this version opens with one box that holds the line and beta ver10 with none, and every page and the value that comes back are the same; 5 refused calls show the refusal alone and give -1 back; `EpiStats` itself shows no box, and its first page carries the line (`home_call_check_output.txt`: 15 checks, 0 failed).
- `verify/round105/test/test_EpiStats.py`: 43 checks, 0 failed.
- `verify/standard/tests/test_EpiStats.py`: 74 checks, 0 failed.
- Every saved test: 132 tests, 12,257 checks, 0 failed (`verify/round142/all_tests_output.txt`).
- `verify/round142/opening_check.py`: the first screen of each of the 65 programs still carries the approved line in full, and each of the two calls with numbers opens with one message box that holds it (`opening_check_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver10 (`verify/round142/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps from each of two starts. From `EpiStats2x2(20,80,10,90)` all 60 end well. From `EpiStats()` 56 end well and 4 stop where the PC runner cannot go on (the program asks the calculator's CAS for a value, and the runner on this PC has no CAS); beta ver10 stops in the same 4 sessions at the same places. This file and beta ver10 end all 120 sessions the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `EpiStats2x2(20,80,10,90)` was typed in Home: the box with the line in two rows, which is the same picture as Norm3's box, dot for dot; page 1 of 7 with a = 20, b = 80, c = 10, d = 90, RR = 2.000 and OR = 2.250; pages 2 and 3; Esc, and Home shows the value that comes back, 7.34275898972E-2 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, five pictures in `verify/round142/calculator/`). **Not tried on a G1 or a G2.**
