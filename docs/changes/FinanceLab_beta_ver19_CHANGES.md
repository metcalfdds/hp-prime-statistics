# FinanceLab_beta_ver19: changes (25 December 2026)

Round 141: the same warning on every first screen. Everything in the note of beta ver18 still holds, except where a line here says otherwise. `python3 verify/round141/build.py` builds this version from beta ver18; `verify/round141/edits.json` holds every changed line.

## Why

40 of the 65 programs said on their first screens that they are teaching aids, in 18 different wordings, and 25 did not say it there (`verify/round141/first_screens_before.json`, `edits.json`). On 24 December 2026 ChatGPT, who writes the project's prose, posted in the project's work log that Roger approved one opening wording for all programs: "Teaching aid only. Not validated for clinical, forensic or legal use." Every program now shows these words on its first screen, and a caution that belongs to one program alone stays beside them.

## What changed

The first screen had no such line; it has one now. The first screen says "Teaching aid only. Not validated for clinical, forensic or legal use."; it had no such line.  Under it the page also says "Not financial advice.".  The page was full: its 13 lines of text now stand 12 dots apart (they stood 13 to 16 apart) and its last line stands 3 dots lower, to make room for the two.  The message for a number of periods that cannot be found said "the payment is below the interest"; it comes when the payment equals the interest too, so it now says "the payment is not above the interest" (with the rate written to six decimals the message still takes the five lines that a message box shows).

Every text that is new or was changed, measured in the calculator's letter widths (the screen is 320 pixels wide):

| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |
|---|---|---|---|---|---|
| `Any key or tap to begin` | 2 | 14 | 122 | 136 | up to 306 |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | 1 | 10 | 300 | 310 | up to 314 |
| `Not financial advice.` | 1 | 10 | 93 | 103 | up to 302 |
| `and Esc goes back to FinanceLab's menu, where Esc quits.` | 1 | 14 | 266 | 280 | up to 306 |
| `(from HP's own books, and our own for linear programming),` | 1 | 14 | 282 | 296 | up to 306 |
| `On each page, Ent opens its menu, with help and examples` | 1 | 14 | 269 | 283 | up to 306 |
| `Order size, break-even, and linear programming, with plots` | 1 | 14 | 272 | 286 | up to 306 |
| `Forecasting: a line or a curve through pairs of numbers` | 1 | 14 | 253 | 267 | up to 306 |
| `Depreciation: three methods, year by year` | 1 | 14 | 191 | 205 | up to 306 |
| `Interest rates: nominal and effective, with two plots` | 1 | 14 | 233 | 247 | up to 306 |
| `Amortization: where each payment of a loan goes` | 1 | 14 | 224 | 238 | up to 306 |
| `Cash flows: find rates that make net present value zero.` | 1 | 14 | 251 | 265 | up to 306 |
| `Bonds: the price and the yield, with their curve` | 1 | 14 | 214 | 228 | up to 306 |
| `Classic 12C: the five numbers of a loan or savings` | 1 | 14 | 229 | 243 | up to 306 |
| `Ten pages, most of them from HP's business calculators:` | 1 | 14 | 261 | 275 | up to 306 |
| `Beyond the Iconic 12C: Doing Business with the Prime` | 1 | 14 | 249 | 263 | up to 306 |

No calculation or key was changed. Help's pages were not changed.

## Checks

- `verify/round141/opening_check.py` (the PC runner): the line is on the first screen in full, "Teaching aid only. Not validated for clinical, forensic or legal use." at (10, 191) in font 1; nothing on the screen lies on another text or runs past the edge; a key leads on (`opening_check_output.txt`).
- `verify/round105/test/test_FinanceLab.py`: 32 checks, 0 failed.
- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed.
- Every saved test: 127 tests, 11,809 checks, 0 failed (`verify/round141/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver18, but for the gate's rough guess of a line's width (the same number of pixels for every character), which names the approved line; measured in the calculator's letter widths the line is 300 pixels (`verify/round141/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps: the new file and beta ver18 end every session the same way (`verify/round141/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program"; the first screen was photographed, and the line on it is the reference shape, pixel for pixel (598 x 22 pixels), clear before and after (`verify/round141/calculator_check.md`, `pictures.json`). Not tried on a G1 or a G2.
