# Round 56: FinanceLab beta ver01, the first candidate for Beyond the 12C (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

On 6 December 2026 Roger approved the title Beyond the 12C, approved a concept screen for a "Classic 12C" solver (`docs/statisticles/CLASSIC_12C_UI_MOCKUP.md`, on the `statisticles-development` branch), answered the plan to build it with "Great! Go!" (08:48), and made Beyond the 12C a section of its own in the one Statisticles book ("Its own section", about 09:45). The technical review that came first is `docs/statisticles/beyond12c/CLASSIC_12C_TECHNICAL_REVIEW_v1.md` on that branch; its reference script and output are copied here.

What the program does, how it works out its answers and what was found while it was built: [the change note](../../docs/changes/FinanceLab_beta_ver01_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver01.txt` | the program |
| `../verify_FinanceLab_beta_ver01.py`, `../verify_FinanceLab_beta_ver01_output.txt` | the verify script and its output: 52 checks, 0 failed, run with `--no-zip` (the checked file does not exist yet) |
| `digits12_model_v1.py` | a model of the Prime's 12 digits for PV, PMT and FV, which the verify script imports (A7): each step rounded to 12 digits, LNP1, EXPM1 and EXP correctly rounded; it also says how many digits of money the program may show |
| `tvm_reference_v1.py`, `tvm_reference_v1_output.txt` | the technical review's reference: 62 checks against HP's 12c platinum user's guide (Edition 4, 2005) and the HP Prime User Guide, in mpmath at 50 digits |
| `gate_FinanceLab_beta_ver01.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver01.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |

`../../tools/prime_facts_v1.py` gained fact 14: LNP1 and EXPM1, which the harness did not have, modelled as Python's `math.log1p` and `math.expm1` from hp-prime-kit's reading of the Virtual Calculator 2.4 (0.405465108108 and 0.6487212707 at 0.5).

## Not yet done

- **The Virtual Calculator.** HP's installer is in Roger's `D:\HP-Prime`, and his computer was not on the bridge when the program was finished, so the program has not been Checked or run there. When it is: Check it and collect the checked file into `candidates/FinanceLab_beta_ver01_checked.zip` before anything runs; run the verify script without `--no-zip`; tour it as the change note's device checklist says, with a screenshot of the solved mortgage for Roger; read every number on the captures.
- **Lessons Learned.** What this round learned (LNP1 and EXPM1; money shown with the digits a bound allows; a search for two close roots; the Prime's Finance commands, whose names changed from `CalcPMT` to `TvmPMT` and which make `STRING` write two decimals while the Finance app is current) goes into the next letter of Lessons Learned with what the tour finds.
