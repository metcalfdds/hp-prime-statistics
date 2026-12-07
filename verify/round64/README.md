# Round 64: FinanceLab beta ver06, forecasting, the order size and break-even (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 6 December 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". Round 61 added Bonds, Cash flows and Amortization, round 63 Interest rates and Depreciation, and Roger merged round 63 (pull request #86) that evening. This round adds the last three pages of the plan, each with plots: **Forecasting** (the curve fit of the 17BII and 19BII, their FRCST menu: LIN, LOG, EXP and PWR, M, B and CORR, y from x or x from y, the HP 10bII+'s best fit, and a plot of the pairs and the curve along which a finger moves x), **Order size** (the economic order quantity, a Solver example of the 19BII: any one of its five values worked out from the other four, with plots of the costs against the order size and of the stock over a year) and **Break-even** (the HP 10bII+'s break-even keys: any one of UNITS, PRICE, COST, FIXED and PROFIT worked out from the others, with the break-even chart). The change note, [`docs/changes/FinanceLab_beta_ver06_CHANGES.md`](../../docs/changes/FinanceLab_beta_ver06_CHANGES.md), says what changed, line by line.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver06.txt` | the program, built from beta ver05 by `make_financelab_ver06.py` |
| `make_financelab_ver06.py`, `financelab_ver06_replacements.json`, `financelab_ver06_block.txt`, `make_replacements_v1.py` | the build: 21 exact replacements, each matching once, applied to beta ver05 (from `candidates/` while it is there, else from git at 60ac3f6); one of them puts in the block of the three new pages; `make_replacements_v1.py` wrote the JSON |
| `fcst_eoq_brev_reference_v1.py`, `fcst_eoq_brev_reference_output.txt` | the three pages at 50 digits (mpmath); they reproduce the 26 answers that the 17BII and 19BII manuals, the 12c guide and the 10bII+ guide print for them (26 checks, 0 failed) |
| `fcst12_model_v1.py`, `fcst12_model_output.txt` | a model of the Prime's 12 digits for the three pages' arithmetic, step by step in the program's order, and how the program chooses the digits it shows; its sweep of 4,000 sets of pairs: 50,167 values within their bounds (the largest error 0.071 of it), 0 texts wrong |
| `verify_n6_part.py` | part N6 of the verify script, as it was written before it went in |
| `../../candidates/FinanceLab_beta_ver06_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_FinanceLab_beta_ver06.py`, `../verify_FinanceLab_beta_ver06_output.txt` | the verify script and its output: 152 checks, 0 failed |
| `gate_FinanceLab_beta_ver06.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver06.txt` | the monkey test: 1,000 runs, 999 OK, and 1 stopped by the harness, whose doubles cannot hold e^966, which the Prime holds |
| `vc_record_FinanceLab_ver06.txt`, `vc_financelab_ver06/`, `read_tour.py`, `read_tour_output.txt` | the Check and the tour of the new pages on the Virtual Calculator (2.4.2, build 2026-09-09), its captures and tour script, and the reader that compares every number on them with the references: 35 readings, 0 failed |

Beta ver05's files stay where round 63 left them: its source and checked file are in git (`git show 60ac3f6:candidates/FinanceLab_beta_ver05.txt`), and its verify script, `../verify_FinanceLab_beta_ver05.py`, runs again with that file put back in `candidates/`.

## What was found

- **Two different x can have the same ln in 12 digits.** LN(100,000,000) and LN(100,000,000.001) are both 18.4206807440, so a LOG or PWR fit through them divided by 0 in the model of the 12 digits before any calculator ran it. The page now refuses such pairs for LOG and PWR, with a sentence.
- **A bound has to count each rounding where it happens.** The fit's first bound counted only the rounding of its sums; the model found errors up to 3.5E10 times it where the ln of x crowded close together were rounded by more than their spread. Counting every x as rounded then hid two decimals of ordinary LIN forecasts. The bound now counts a ln's rounding and not a typed value's, and a LOG or PWR fit whose ln x are spread over less than a millionth of their size is refused.
- **The mean of crowded values is rounded by more than their spread.** Sales of 39,363,395 give or take 0.3 lost the fit's CORR in the model (0.9401519 for 0.9401520); the fit now works from the differences from the first pair, which subtract exactly.
- **The books' 3,357.38 is 3,357.375 exactly.** Two decimals cannot be decided in 12 digits at an exact half, so the page shows 3,357.375; every value shows the decimals that its bound decides, up to four.
- **Eleven menu items would not stay in sight.** The three new pages went under FinanceLab's item 7, Help became item 8, and Quit gave way to Cancel, which the menu's title names.
- **The verify script's widest values** found the forecasting plot's x labels overlapping (the grid now takes fewer ticks), four texts too wide and four form titles too long.
- **The Virtual Calculator** showed the order-size plot's red point over the EOQ's green one, which the text calls green; the green point is now drawn last. It also chose three decimals for the 12C's 28,818.926, as the model of the 12 digits had.
- **The PC harness cannot hold e^b above 1.8E308** (the Prime holds it up to 1E499), and it holds a typed decimal only nearly, in binary; its part of the checks leaves the first out and compares with the exact fit of the binary values.

[Lessons Learned v7zzzf](../../docs/lessons-learned_v7zzzf.md) (rules 120 to 124) has them.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either.
- The 10bII+'s two other models (b m^x, the same fit as EXP, and m / x + b).
