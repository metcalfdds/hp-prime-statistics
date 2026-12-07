# Round 66: FinanceLab beta ver08, a finger drags the PRICE on the break-even chart (7 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 7 December 2026, 06:12: "Yes add drag the price". On the break-even chart of beta ver07, a finger moved only the number of units sold. In beta ver08, the soft keys Units and Price choose what a finger moves. With Price, the blue line of the revenue swings about 0 to pass under the finger. Up and Down step the PRICE, the chart's top line gives it, and a break-even point off the chart is named and not drawn. What changed, and why, is in [the change note](../../docs/changes/FinanceLab_beta_ver08_CHANGES.md).

This round is built on round 65 (beta ver07, the branch `claude/round65-financelab-ver07`), which another chat had pushed and not yet put in a pull request. This chat had first built the same change on beta ver06 and called it beta ver07, at the same time; it was built again on round 65's beta ver07, so that FinanceLab keeps one line of versions.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver08.txt` | the program, built from beta ver07 by `make_financelab_ver08.py` |
| `make_financelab_ver08.py` | the build: 15 exact replacements, each matching once, applied to beta ver07 (from `candidates/` while it is there, else from git at bdc9092) |
| `../../candidates/FinanceLab_beta_ver08_checked.zip` | the file that the Virtual Calculator wrote back after Check (08:34 Central, after the mend of Codex's review), collected before anything ran |
| `../verify_FinanceLab_beta_ver08.py`, `../verify_FinanceLab_beta_ver08_output.txt` | the verify script and its output: 165 checks, 0 failed |
| `gate_FinanceLab_beta_ver08.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver08.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab_ver08.txt`, `vc_financelab_ver08/` | the Check and the tour on the Virtual Calculator (2.4.2, build 2026-09-09), with 11 captures |
| `vc_financelab_ver08b/` | the second tour, of Codex's case, after the mend (`tour_codex.py` and 9 captures) |

## What was found

- **The monkey test of the first file** (built on beta ver06) found a run that never ended (seed 1000918): FIXED had been worked out below 0, then PROFIT worked out from it, and the chart drew the break-even point's dashed line from millions of rows away. Beta ver06 does the same with that seed. Round 65 had found the same fault from Codex's review and draws the point only inside the chart. This round's sentence for that case is "No break-even: FIXED is below 0" (verify script, NE8).
- **Codex's review of pull request #88** found that a step of the chart could be smaller than 0.0001, which the rounding of each value to four decimals undid. With UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0, the step of the PRICE was 0.00002, so Up and Down changed nothing. Every step is now at least 0.0001, and the keys and the rounding take it from one routine for each, `fyBeChSp` for the PRICE and `fyBeChSu` for the units (verify script, NE9). On the Virtual Calculator, that case now steps 0.001, 0.0011, 0.0012, 0.0011, 0.001 and 0.0009, with profits of 10.00 to 12.00 and back to 9.00.
- **On the Virtual Calculator**, every number of the tour's charts and pages was worked again by hand from its own PRICE, UNITS, COST and FIXED, and agreed.

## Not yet done

- **A G1 and a G2.** Beta ver08 has not run on either. The device checklist is in the change note.
