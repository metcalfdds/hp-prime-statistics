# Norm3_beta_ver09: changes (29 December 2026)

Round 146: the first page of Help. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round146/build.py` builds this version from beta ver08; `verify/round146/edits.json` holds every changed line.

## Why

The first page of Help ("Help: reading the result") began "Red shows the share of scores above x₀." In the picture that area is light red, RGB(255, 235, 235), beside a red line at x₀. The note of beta ver08 put the question to ChatGPT, who writes the project's prose, and ChatGPT answered on 28 December 2026 with "Light red". Roger, 29 December 2026, when asked whether this fix should be started: "Yes please do the fix".

Four of the page's nine lines, ChatGPT's among them, said "share". Roger's rule for the screens since round 81 is "proportion", and round 142 had missed it, so this version has it in all four.

## What changed

| Line | Beta ver08 | Beta ver09 | Pixels | Ends at |
|---|---|---|---|---|
| 1 | `Red shows the share of scores above x₀.` | `Light red shows the proportion of scores above x₀.` | 268 | 282 |
| 2 | `Blue shows the share at or below x₀.` | `Blue shows the proportion at or below x₀.` | 221 | 235 |
| 4 | `Change x₀ and the two shares change, too.` | `Change x₀ and the two proportions change, too.` | 254 | 268 |
| 9 | `curve height. The S-curve shows the share ≤ x.` | `curve height. The S-curve shows the proportion ≤ x.` | 277 | 291 |

The pixels are those of beta ver09 in the calculator's letter widths, as the PC runner has them; the page's frame is at 315. No calculation, key, picture, other line of text or value that comes back to Home was changed.

## Checks

- `verify/round146/help_check.py` (the PC runner, this file beside beta ver08): 11 checks, 0 failed. In 36 sessions that start with numbers, in a start with three zeros and in 7 refused calls the two files show and return the same, but for these four lines; the page shows its title, the nine lines in their order and its last line, and the area above x₀ is drawn in light red.
- `verify/round105/test/test_Norm3.py`: 15 checks, 0 failed. `verify/standard/tests/test_Norm3.py`: 112 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round146/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round146/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps from each of two starts, `Norm3(0,0,0)` and `Norm3(100,15,115)`: all 120 sessions end well, and this file and beta ver08 end every one the same way (`verify/round146/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `Norm3(100,15,115)` was typed in Home, and the picture and the first page of Help were photographed, again after x₀ had moved from 115 to 124. `verify/round146/read_pictures.py` measures the photographs: the four lines end at dots 281, 234, 267, 290, and the page differs from the photograph of beta ver08 in that line alone (`verify/round146/calculator_check.md`).

**Not run on a G1, a G2, an iPhone or an iPad.**
