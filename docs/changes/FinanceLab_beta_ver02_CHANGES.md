# FinanceLab beta ver02 (6 December 2026, round 57)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 is described in [its change note](FinanceLab_beta_ver01_CHANGES.md); Roger merged it in pull request #80 on 6 December 2026 at 10:41. Beta ver02 changes it in three ways, and it has run in the PC harness and **on the Virtual Calculator** (2.4.2, build 2026-09-09). **It has not run on a G1 or a G2.**

## Why

1. **Roger's words for the top line.** At 10:01 he asked for "Adapted from the Classic 12C and HP 95/100/200 Financial Solver", which beta ver01 has; at 10:40 he wrote: "Aw, shoot--I should have said 95/100/200 LX Financial Solver".
2. **Codex's review of pull request #80.** An automatic review by Codex (OpenAI) of the pull request's first commit found four faults, each with an example. Each example was run in the PC harness before anything changed: three showed there, and the fourth needs the calculator's 12 digits.
3. **A fault that the Virtual Calculator showed** while the mends were toured: a rate written with digits that are not known (below).

## What changed

Beta ver02 is built from beta ver01 by `verify/round57/make_financelab_ver02.py`: 36 exact replacements, each matching once (`financelab_ver02_replacements.json`), which the verify script reads back (R1). Line numbers are beta ver02's.

- **The top line** (line 464) reads "Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver". At the smallest font it is 318 pixels wide, so it starts at x = 1 (it was at x = 6), and it showed whole on the Virtual Calculator. Help page 6 (line 1288) and the header's credits say the same.
- **C1, the factor (1 + i)^−N** (`fySgnF`, line 539; the factor at 549). The rate search took it as EXPM1 + 1, which rounds to 0 when the factor is tiny, so FV times it was lost beside a small PV: n 100, PV −0.000000001, PMT 0, FV 1,000,000,000 gave i = 45.397252%, and the answer is 51.356125%. The factor now comes from EXP, and is 0 below EXP(−1,140) (the Prime's smallest number is about EXP(−1,149)).
- **C2, n when the ratio is near 0** (`fySolveN`, lines 648 to 667). n was worked out from LNP1(u), where 1 + u is the ratio of the two sides; FV + PV, inside u, rounds a small FV away beside a large PV. With i −1%, PV 1,000,000,000, PMT 0 and FV −0.0001, FV + PV is exactly 1,000,000,000 in 12 digits, u was exactly −1, and the program refused a problem whose n is 2,978.3687. Below a ratio of 0.5 the ratio is now worked out directly and its own LN taken, with a bound worked out for that way.
- **C3, amounts that balance at every rate** (`fySolveI`, line 824). With one whole period and no odd one, the payment falls with PV in Begin mode and with FV in End mode; when it cancels that one and the other is 0, every rate balances the amounts, and the search had kept −99.99% as the answer. It is now refused with a sentence: "With one period, the payment cancels PV and nothing else is left, so every rate balances these amounts and i cannot be worked out.  Nothing was changed."
- **C4, two rates at the end of the grid** (`fySolveI`, line 863). 9,800% and 9,900% lie in the grid's last step, where the equation's size is smallest at the end of the grid itself; the search for dips looked only between the ends, missed them, and said that no rate works. Its two ends are now searched too.
- **A rate with the decimals that its bound decides** (`fyTrm`, line 712; `fyRtErr`, line 737; `fyRateE`, line 327; their callers at lines 363, 887 and in `fyDraw` and `fySolveI`; `fyRtE`, line 111). With C4 mended, the Virtual Calculator wrote "9,800.000001% a period (kept), or 9,899.999987%": where two rates nearly touch, the equation is flat at each, so its rounding moves the rate far. `fyRtErr` works out how far a rate may be from the exact one, as the equation's rounding (about 1E−11 times (|x N| + 10) times the sizes of its terms, which `fyTrm` adds up) over its slope, measured across a small step; `fyRateE` shows up to six decimals, each shown one decided as `fyHalf` decides money's. That problem now shows "9,800.0% a period (kept), or 9,900.0%", and an ordinary rate keeps its six decimals (the guide's 1.609139). A typed rate, or one from a yearly rate (`fyYear`, line 1002), has no bound and is shown as before.
- The label: "beta ver02" in the header's title line and on the opening page; a "beta ver02" paragraph in the header's "What changed".

Nothing else changed: the arithmetic of PV, PMT and FV, the money's digits, the pages and the menus are beta ver01's.

## Checks

**The gate** (`tools/ppl_gate_v1e.py`): PASS (`verify/round57/gate_FinanceLab_beta_ver02.txt`). `case_scan_v3 --strict`: nothing. `fleet_names_v2` over `programs/` and `candidates/`: 0 collisions.

**`verify/verify_FinanceLab_beta_ver02.py`**: 60 checks, 0 failed (`verify/verify_FinanceLab_beta_ver02_output.txt`). It is beta ver01's script with its names changed (S1 now reads the ver02 header and opening page, and B6 the new top line), and:
- **R1**: the 36 replacements, applied to beta ver01 as merged, give this file character for character.
- **C1 to C5**: Codex's four examples (51.356125%; n 2,978.3687, rounded up to 2,979; the refusal in Begin mode and in End mode, i unchanged; 9,800% and 9,900%, shown as "9,800.0" and "9,900.0", with bounds above 0.0001%), and an ordinary rate's six decimals (1.609139%, with a bound below 1E−8).
- **Z1**: `candidates/FinanceLab_beta_ver02_checked.zip` holds the file that the Virtual Calculator wrote back after Check, collected before anything ran.

**The monkey test** (`tools/monkey_v1b.py`, 1,000 runs of 120 events): 1,000 OK (`verify/round57/monkey_FinanceLab_beta_ver02.txt`).

**The Virtual Calculator** (`verify/round57/vc_record_FinanceLab_ver02.txt`, the captures in `verify/round57/vc_financelab_ver02/`). The mends were Checked and run there under beta ver01's name, as they were made: Codex's four examples, typed with the skin's +/− key, gave 51.356125%, n = 2,979 from 2,978.3687, the refusal in five lines, and the two rates, first as 9,800.000001 and 9,899.999987 and then, with `fyRateE`, as 9,800.0 and 9,900.0. Then beta ver02 itself was Checked ("No errors in the program") and run: the opening page says "beta ver02", the mortgage comes to 1,380.51, example 6 gives 10.00% and 20.00%, and the returned line shows whole in four lines of the Program Catalog's box.

## Device checklist

On the **Virtual Calculator**: done (above).

On a **G1 or a G2**, when Roger runs it: the opening page and the mortgage; the top line whole at the screen's edge; example 6; how long Solve for i takes (the grid of 301 rates, the halving, and now a slope at each rate found); whether a tap on a row and a soft key both register.

## Unresolved

- Not yet run on a G1 or a G2.
- The bound on a rate (`fyRtErr`) is worked out, not modelled: the model of the 12 digits (`verify/round56/digits12_model_v1.py`) covers PV, PMT and FV, and the Virtual Calculator ran the one problem with close rates. A model of Solve for i in 12 digits is for a later version.
- The credit to the HP 95LX, 100LX and 200LX is Roger's; nothing of those calculators' code or manuals was read for this version.
- Where FinanceLab's pages go in the book's Beyond the 12C section is ChatGPT's and Roger's to decide.
