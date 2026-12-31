# CICatcher_beta_ver10: changes (31 December 2026)

Round 153: the batting average. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round153/build.py` builds this version from beta ver09, and `verify/round153/lines.json` holds every changed text.

## Why

The project decided on 25 December 2026 to "Use "batting average" throughout the series in place of "promise" when explaining confidence levels." Roger, 26 December 2026: "I don't like the 'promise' in the CICatcher... we're supposed to change that to the batting average analogy instead", and: "I don't care for "catches the truth" even though it's called CICatcher....say "capture" or something else." The slides of the lesson have had the new words since then. Roger, 31 December 2026, when he was asked whether this wording should go into the program while the programs are held: "Yes change Disparity Lab footer and CICatcher wording".

## What changed

A blue line is a hit, and a red line is a miss. The level is the method's batting average: the proportion of its intervals that capture the true value in the long run. No calculation and no key was changed.

| Where | What the screen said | What it says now |
|---|---|---|
| First line of the screen | `caught 47 of 50 (94.0 %),` | `hits: 47 of 50 (94.0 %),` |
| Under the chart, a mean | `Promise: in the long run about 95 of 100 lines catch μ (blue).` | `Batting average: in the long run, about 95 hits (blue) in 100.` |
| Under the chart, Wald | `Promise: about 95 of 100 lines catch p; Wald often catches fewer.` | `Target batting average: 95 hits in 100, but Wald often falls short.` |
| Under the chart, Wilson | `Promise: about 95 of 100 lines catch p, on average over p.` | `Batting average: about 95 hits in 100, averaged over every p.` |
| Under the chart, Exact | `Promise: 95 of 100 lines catch p, or more (Exact).` | `Batting average: at least 95 hits (blue) in 100, whatever p is.` |
| Under the chart, a tolerance interval | `Promise: in the long run about 95 of 100 lines hold 90 % (blue).` | `Batting average: about 95 hits in 100. A hit holds 90 % or more.` |
| A line that was tapped | `..., caught` | `..., a hit` |
| The line that comes back to Home | `CICatcher: 47 of 50 caught the truth (94.0 %) at 95 %, ...` | `CICatcher: 47 of 50 lines were hits (94.0 %) at 95 %, ...` |
| Help 1/8 | `The green line is the truth (μ or p): the method never sees it. A blue line caught it (the interval contains it); a red line missed it.` | `The green line is the true value (μ or p). The method never sees it. A blue line captured it. A red line missed it.` |
| Help 1/8 | `The 95 % is the proportion of intervals the METHOD catches in the long run, not a property of any one interval.` | `The 95 % is the METHOD's batting average: the proportion of its intervals that capture the true value in the long run. It is not a property of any one interval.` |
| Help 1/8 | `Keep adding samples: the 'all' rate at the top of the screen settles near the confidence level.` | `Keep adding samples: the 'all' rate at the top of the screen is the batting average so far. It settles near the confidence level.` |
| Help 1/8 | `Any one interval either caught μ or missed it.` | `Any one interval is a hit or a miss: it captured μ, or it missed it.` |
| Help 2/8 | `red lines turn blue, and the proportion caught rises. 99 % catches more,` | `red lines turn blue, and the batting average rises. 99 % captures more,` |
| Help 5/8 | `The level is the proportion of samples whose line holds its 90 %: the 'all' rate at the top settles near it.` | `The level is the batting average: the proportion of samples whose line holds its 90 %. The 'all' rate at the top settles near it.` |
| Help 1/8 to 6/8, every other place | `the truth`, `catch`, `catches`, `caught` | `the true value`, `capture`, `captures`, `captured` |

A tolerance interval's first line ("47 of 50 hold it") and its line that comes back to Home did not change, and neither did a tapped line that missed ("missed by 2.0").

The line that comes back to Home says "lines were hits", and not "captured the true value", because the Program Catalog shows it in a box of five rows, and the longer words would need more (`verify/round153/README.md`).

## Checks

- `verify/standard/tests/test_CICatcher.py`, with eleven of its lines changed to the new words (`verify/round153/update_tests.py`): 108 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round153/all_tests_output.txt`).
- `verify/round153/build.py` measured every new text in the calculator's letter widths, with its widest numbers: each fits its place.
- `verify/round153/same_keys.py` ran this file beside beta ver09 in the PC runner with the same keys, taps, and random numbers, in 308 sessions: the two show and return the same, but for the new words (11 checks, 0 failed).
- The gate, the case scan, and the screen-text check give this file what they gave beta ver09 (`verify/round153/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round153/random_use_output.txt`).
- The Virtual Calculator, on a factory-clean calculator: Check says "No errors in the program". On a second clean calculator the program was taken through every screen whose words changed, in 201 steps, and 49 photographs were looked at. The 22 that show a changed text are in `verify/round153/calculator/`, and `verify/round153/read_pictures.py` measured where the new lines end in them: 7 checks, 0 failed (`verify/round153/calculator_check.md`).

**Not run on a G1, a G2, an iPhone, or an iPad.**

## To try on a calculator

1. Start CICatcher from the Program Catalog, keep the example numbers, and tap +50. The first line should begin "hits:", and the line under the chart should begin "Batting average:".
2. Tap a blue line and then a red one. The panel should end ", a hit" for the blue line and ", missed by" with a number for the red one.
3. Open Menu, then Help, and read pages 1 to 6. No line should run past the frame, and no word should stand alone on a line.
4. Quit from the menu. The box in the Program Catalog should end `see CQ_COVER"`.
