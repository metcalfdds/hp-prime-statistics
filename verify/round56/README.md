# Round 56: FinanceLab beta ver01, the first candidate for Beyond the 12C (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

On 6 December 2026 Roger approved the title Beyond the 12C, approved a concept screen for a "Classic 12C" solver (`docs/statisticles/CLASSIC_12C_UI_MOCKUP.md`, on the `statisticles-development` branch), answered the plan to build it with "Great! Go!" (08:48), and made Beyond the 12C a section of its own in the one Statisticles book ("Its own section", about 09:45). The technical review that came first is `docs/statisticles/beyond12c/CLASSIC_12C_TECHNICAL_REVIEW_v1.md` on that branch; its reference script and output are copied here.

What the program does, how it works out its answers and what was found while it was built: [the change note](../../docs/changes/FinanceLab_beta_ver01_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver01.txt` | the program |
| `../../candidates/FinanceLab_beta_ver01_checked.zip` | the file that the Virtual Calculator wrote back after the sixth Check, collected before anything ran |
| `../verify_FinanceLab_beta_ver01.py`, `../verify_FinanceLab_beta_ver01_output.txt` | the verify script and its output: 59 checks, 0 failed, the checked file (Z1) included |
| `digits12_model_v1.py` | a model of the Prime's 12 digits for PV, PMT and FV, which the verify script imports (A7): each step rounded to 12 digits, LNP1, EXPM1 and EXP correctly rounded; it also says how many digits of money the program may show; `digits12_model_v1_output.txt` is its run with 10,000 problems of each kind (27,031 kept: the error at most 0.573 of the bound, no shown text different from the exact answer's) |
| `tvm_reference_v1.py`, `tvm_reference_v1_output.txt` | the technical review's reference: 62 checks against HP's 12c platinum user's guide (Edition 4, 2005) and the HP Prime User Guide, in mpmath at 50 digits |
| `gate_FinanceLab_beta_ver01.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver01.txt` | the monkey test of the file as it is: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab.txt`, `vc_financelab/` | the six Checks and their tours on the Virtual Calculator (2.4.2, build 2026-09-09) and their captures (`tour1/`, the first file; `tour2/`, after Roger's top line; `tour3/`, after `fyHalf`; `tour4/`, the four findings of Codex's review and the rates' decided decimals; `tour5/`, Roger's "LX"), with every number read |
| `../../diagnostics/FinProbe_beta1.txt`, `FinProbe_beta2.txt`, `gate_FinProbe_beta2.txt`, `vc_financelab/probe/` | two probes run on the Virtual Calculator: LNP1 and EXPM1, and the Prime's own Finance functions under their two sets of names |
| `finprobe_compare.py`, `finprobe_compare_output.txt` | the probes' answers, read from the captures, beside the exact End and Begin answers (mpmath): the seventh argument of `TvmPMT`, `TvmFV` and `TvmIPYR` gives Begin for 0 and End for 1, the other way from the User Guide |

`../../tools/prime_facts_v1.py` gained fact 14: LNP1 and EXPM1, which the harness did not have, modelled as Python's `math.log1p` and `math.expm1` from hp-prime-kit's reading of the Virtual Calculator 2.4 (0.405465108108 and 0.6487212707 at 0.5).

## What the Virtual Calculator showed, and what changed

Every answer on the screens is the harness's: the mortgage's 1,380.51 (End) and 1,374.50 (Begin), and each of the six examples. Roger saw the first tour's screenshot and asked, at 10:01, for the top line to read "Adapted from the Classic 12C and HP 95/100/200 LX Financial Solver"; it does, and the settings moved under it, in words. A run of the model of the 12 digits then found one whole number whose last digit the bound did not decide, and `fyHalf` now drops such a digit. Codex's automatic review of the pull request found four faults, each with an example, and the tour of their mends found a fifth (a rate shown with digits that are not known where two rates nearly touch); all five are mended (the change note's section "Codex's review of pull request #80"). Roger then added "LX" to his line (10:40). The program stayed beta ver01, because none of this had left the pull request, and was Checked and toured after each change. The Prime's own Finance functions, which FinanceLab does not call, are named `TvmPMT` and so on on this firmware (the User Guide's `CalcPMT` is refused), and their seventh argument works the other way from the guide. Lessons Learned v7zzza (`../../docs/lessons-learned_v7zzza.md`) has all of this.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either. How long Solve for i takes on a G1 is for Roger's run; on the Virtual Calculator every Solve took about 2 seconds, counted to the moment the screen settled.
