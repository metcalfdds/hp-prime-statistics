# Round 57: FinanceLab beta ver02 (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger merged FinanceLab beta ver01 (round 56, pull request #80) on 6 December 2026 at 10:41. Before that, Codex's automatic review of the pull request had found four faults, each with an example; while their mends were run on the Virtual Calculator, it showed a fifth; at 10:40 Roger wrote: "Aw, shoot--I should have said 95/100/200 LX Financial Solver"; and at 11:01, after Codex's findings: "WEll, again, you need to limit the input to reasonable numbers". Beta ver02 has all of these: n from 0 to 36,500 periods, i from −10% to 100% a period, and money of 0 or from 0.01 to 999,999,999.99, typed or worked out. What changed, and why, is in [the change note](../../docs/changes/FinanceLab_beta_ver02_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver02.txt` | the program, built from beta ver01 by `make_financelab_ver02.py` |
| `make_financelab_ver02.py`, `financelab_ver02_replacements.json` | the build: 49 exact replacements, each matching once, applied to beta ver01 as merged (from `candidates/` while it is there, else from git at bf3f2eb) |
| `../../candidates/FinanceLab_beta_ver02_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_FinanceLab_beta_ver02.py`, `../verify_FinanceLab_beta_ver02_output.txt` | the verify script and its output: 60 checks, 0 failed (beta ver01's checks with the names changed, R1 the build read back, C1 to C5 Codex's examples and an ordinary rate, Z1 the checked file) |
| `gate_FinanceLab_beta_ver02.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver02.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab_ver02.txt`, `vc_financelab_ver02/` | the Checks and runs on the Virtual Calculator (2.4.2, build 2026-09-09) and their captures, with every number read |

Beta ver01's files stay where round 56 left them: its source and checked file are in git (`git show bf3f2eb:candidates/FinanceLab_beta_ver01.txt`), and its verify script, `../verify_FinanceLab_beta_ver01.py`, runs again with that file put back in `candidates/`.

## What was found

- **C1**: the rate search's factor (1 + i)^−N, worked out as EXPM1 + 1, rounded to 0 when tiny: 45.397252% for 51.356125%.
- **C2**: n from LNP1(u), with a small FV rounded away inside u beside a large PV: in 12 digits the problem whose n is 2,978.3687 was refused.
- **C3**: one period whose payment cancels PV or FV balances at every rate, and the search kept −99.99%.
- **C4**: two rates in the grid's last step, 9,800% and 9,900%, were missed.
- **The Virtual Calculator then wrote 9,899.999987 for 9,900**: where two rates nearly touch, few of their digits are known. A rate is now shown with the decimals that a bound on its error decides.
- **Each of Codex's examples needed numbers that no loan has**, because beta ver01's ranges were what its arithmetic could hold. Roger asked for reasonable numbers, and has asked before (round 6, "Sensible ranges for what a student types").

Lessons Learned v7zzzb (rules 106 to 109) has them.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either.
- A model of Solve for i in 12 digits: the bound on a rate is worked out, and the Virtual Calculator ran the one problem with close rates.
