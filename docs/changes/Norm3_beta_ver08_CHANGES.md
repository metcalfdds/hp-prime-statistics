# Norm3_beta_ver08: changes (28 December 2026)

Round 142: the warning on a call from Home, and new words on the first page of Help. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round142/build.py` builds this version from beta ver07; `verify/round142/edits.json` holds every changed line.

## Why

- **The warning.** Round 141 put the same warning on every program's first screen: "Teaching aid only. Not validated for clinical, forensic or legal use." `Norm3(100,15,115)`, typed in Home with its three numbers, goes straight to the picture. It shows no first screen, and so it showed no warning. On 28 December 2026 Gemini, who arbitrates between the project's assistants, recorded Roger's decision in the project's work log: "Add the approved opening warning ("Teaching aid only. Not validated for clinical, forensic or legal use.") even when called directly from Home with arguments."
- **The page of Help.** On 25 December 2026 ChatGPT, who writes the project's prose, posted nine approved lines for the page "Help: reading the result" in the work log, with these instructions: "Keep the existing title and navigation. Test the default, change the dividing value, reopen Help and check the colors and line widths on the Virtual Calculator."

## What changed

1. **A call with numbers opens with the warning in a message box.** `Norm3(100,15,115)` in Home: the numbers are looked at first, as before; if they are accepted, a message box says "Teaching aid only. Not validated for clinical, forensic or legal use.", one key closes it, and the picture follows as it always did. The box holds the line in two rows, "Teaching aid only. Not validated" and "for clinical, forensic or legal use.", 203 and 210 pixels wide in the calculator's letter widths; a row of a message box holds 225, and a box shows five rows.
   - A call that is refused (a standard deviation of 0 or less, for example) gives its sentence back to Home as before, with no box and no picture.
   - A start with three zeros, which is what Run in the Program Catalog sends when nothing is typed, still opens with the page "try this first". That page carries the line, so no box comes.
   - The box comes once for each call: the menu, Help and a change of x₀ do not bring it back.
2. **The first page of Help ("Help: reading the result") has ChatGPT's nine lines.** Its title and its last line, "Any key or tap = Help pages", are as they were. The nine lines that stood there before are gone (`verify/round142/home_call_check_output.txt` prints them).

Every text that is new, measured in the calculator's letter widths (the screen is 320 pixels wide; the page's frame is at 315):

| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |
|---|---|---|---|---|---|
| `Red shows the share of scores above x₀.` | 2 | 14 | 211 | 225 | up to 306 |
| `Blue shows the share at or below x₀.` | 2 | 14 | 191 | 205 | up to 306 |
| `In the opening example, x₀ is 115.` | 2 | 14 | 180 | 194 | up to 306 |
| `Change x₀ and the two shares change, too.` | 2 | 14 | 224 | 238 | up to 306 |
| `They describe the group, not your test grade.` | 2 | 14 | 238 | 252 | up to 306 |
| `μ is the mean. σ is the standard deviation.` | 2 | 14 | 220 | 234 | up to 306 |
| `x₀ is the score that divides the two areas.` | 2 | 14 | 215 | 229 | up to 306 |
| `The probability density function (pdf) gives` | 2 | 14 | 227 | 241 | up to 306 |
| `curve height. The S-curve shows the share ≤ x.` | 2 | 14 | 247 | 261 | up to 306 |

No calculation, key, picture or value that comes back to Home was changed. The page "try this first" and Help's pages 1/2 and 2/2 were not changed.

## One thing for the writer of the page to look at

The page says "Red shows the share of scores above x₀. Blue shows the share at or below x₀." In the picture the area at or below x₀ is light blue, (170, 205, 255), and the area above it is a pale pink, (255, 235, 235), with a red line at x₀; the two boxes at the top that hold P(X ≤ x₀) and P(X > x₀) are filled with the same two colours, the first in a blue frame and the second in a red one. Page 1/2 of Help says "Blue = P(X ≤ x₀), light red = P(X > x₀)." The words are ChatGPT's and were put in as approved; whether "Red" should read "Light red" is ChatGPT's to say. It is in the round's README and in the work log.

## Checks

- `verify/round142/home_call_check.py` (the PC runner, this file beside beta ver07): in 30 sessions that start with numbers (6 calls, 5 runs of keys each) this version opens with one box that holds the line and beta ver07 with none, and the pictures, the pages and the sentence that comes back are the same; a start with three zeros shows no box, and its first page carries the line; 7 refused calls give their sentence back with no box and no picture. Help opens with the page in both versions; the page shows its title, the nine lines in their order and its last line; the widest line ends at pixel 261; nothing lies on another text or runs past an edge (`home_call_check_output.txt`: 15 checks, 0 failed).
- `verify/round105/test/test_Norm3.py`: 15 checks, 0 failed.
- `verify/standard/tests/test_Norm3.py`: 112 checks, 0 failed.
- Every saved test: 132 tests, 12,257 checks, 0 failed (`verify/round142/all_tests_output.txt`).
- `verify/round142/opening_check.py`: the first screen of each of the 65 programs still carries the approved line in full, and each of the two calls with numbers opens with one message box that holds it (`opening_check_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round142/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps from each of two starts, `Norm3(0,0,0)` and `Norm3(100,15,115)`: all 120 sessions end well, and this file and beta ver07 end every one the same way (`verify/round142/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `Norm3(100,15,115)` was typed in Home: the box with the line in two rows, the picture, the menu, the first page of Help with the nine lines; x₀ was moved from 115 to 124 with the + key and Help opened again, and the page is the same, dot for dot; Esc, and Home shows the sentence that comes back. `verify/round142/read_pictures.py` measures the photographs: each of the page's rows ends within one dot of where the letter widths put it, the last at dot 260 (`verify/round142/calculator_check.md`, `read_pictures_output.txt`, eight pictures in `verify/round142/calculator/`). **Not tried on a G1 or a G2.**
