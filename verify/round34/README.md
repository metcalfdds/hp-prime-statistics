# Round 34 (30 November 2026, night): LRLab beta ver02

**What Roger asked.** Nothing new: his standing rule, of a fault that a check finds, "when you find a problem like that that needs to be fixed—FIX IT—why do you keep asking". Round 33's model of the calculator's 12 digits (`verify/round33/digits12_lrlab.py`) found that LRLab beta ver01, the first program for the second volume of the Statisticles books, wrote LRs of 8 to 10 digits with another last digit than the exact LR's, the fault that ProfileLab's tour on the Virtual Calculator had shown first.

**What was done.** `candidates/LRLab_beta_ver02.txt`, built from beta ver01 by exact replacements (`make_lrlab_ver02.py`). It writes an LR in full only below 10,000, odds below 10,000 and "1 in N" below 1,000,000, each from the number itself. The model of this round (`lr12_model.py`, `digits12_lrlab_limits.py`) then found three more faults of the same kind in beta ver01, and beta ver02 fixes them too: far out in both tails, z_d − z_p (or z_d + z_p) is a small difference of two large z's, which z's of 12 digits lose, so each z is worked out to about 24 digits (`lrZ2`, with Dekker's product in decimal); the page of every number wrote six digits that the calculator does not keep, so a number known through its logarithm has at most six significant digits below 1E10, five below 1E100 and four beyond (`lrEL`); and two SDs that differ only in their last digits put the points where the LR is 1 out of place, so ln(SD_d / SD_p) comes from the series of ln(1 + u) (`lrLnR`), and an x on that page has at most 8 significant digits (`lrXd`). The tour on the Virtual Calculator found one thing more, which beta ver01 does too: "and it is smallest, 1.000," under "The LR is below 1"; the LR at its largest or smallest never prints as 1 now (`lrTop`). Nothing that a student sees has moved. The change note is `docs/changes/LRLab_beta_ver02_CHANGES.md`.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/LRLab_beta_ver02.txt`, `../../candidates/LRLab_beta_ver02_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (201,084 bytes, made by `verify/round25/make_checked_zip.py`). Beta ver01 and its zip are in git (`303875e`). |
| `make_lrlab_ver02.py` | beta ver02 from beta ver01 by exact replacements (it reads beta ver01 from git once the file is gone). |
| `lr12_model.py` | the model of LRLab's arithmetic in the calculator's 12 digits: Python's decimal module at 12 digits, rounding half away from zero, each step in the order of LRLab's routines, and the exact numbers beside them. |
| `digits12_lrlab_limits.py`, `digits12_lrlab_limits_output.txt` | the model's sweeps, 20,000 cases each: Dekker's product; LRs near the curves, by the limit below which an LR is written in full; LRs far out in both tails; the page of every number's six-digit texts by the size of their logarithms; and the points where the LR is 1 for SDs of four digits and of 12, for four ways of working out the LR's logarithm (beta ver01's, two rewrites that were dropped, and beta ver02's). |
| `../verify_LRLab_beta_ver02.py`, `..._output.txt` | the verify script and its output: 60 checks, 0 failed (beta ver01's checks with the new limits; S12; A9 and A10, the model; A11, the new helpers; B27 to B29, the screens that changed). |
| `../monkey_LRLab_beta_ver02_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py`): 1,000 runs, 1,000 OK, 661 s. |
| `monkey_labels_LRLab.py`, `monkey_labels_LRLab_output.txt` | LRLab's labels under random use on the final file: 300 runs, PASS (4,004 different screens, 8,352 different texts). |
| `gate_LRLab_beta_ver02.txt` | the gate's lines: PASS (the kit's lint 0 errors; its parser stops at `EXPORT LR_VALS;`, its known limit). |
| `vc_LRLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, with round 32's stages and three new ones (digits, far, cross): 100 captures, its log, and the record of what was seen on all four files. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a digit of the final tour's pages, boxes and returned line beside the harness's for the same keys: 92 captures, 1,145 texts, 1,062 found by tesseract, 83 read by eye. |
| `vc_look.py`, `vc_look_1.png` to `vc_look_4.png` | the 83 texts that tesseract did not find, cut from their captures where the harness drew them: 48 different pictures, each read by eye. |
| `vc_first_file/` | the tour of the file Checked at 01:43, whole: 100 captures, its log, its `vc_numbers` output and its four sheets, which showed "1.000" under "The LR is below 1". |
| `make_ll_v7zzm.py` | Lessons Learned v7zzm from v7zzl, by exact replacements. |
| `make_docs_r34.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, with the numbers read from these records. |
| (by hand) | in `verify/README.md`, beta ver01's entry says that its files are in git only now, and how to take them out of git before its verify script runs again. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzm has each)

- A rewrite of z_d − z_p that is exact for equal SDs was worse everywhere else in the model, and another, from products of the differences, was no better far out; the one that is kept, `lrZ2`, was found by trying them in the model (rule 61).
- `lrLnR` first took LN(1 + u) for u of 0.0001 or more, and the harness's check of the crossing points (A3) found a relative error of 3.3E−11 for SDs of 1,000 and 0.0001, where 1 + u loses the digits that a / b keeps; it takes LN(a / b) there now.
- Six significant digits of numbers known through their logarithms ended in another digit beyond 1E10 (21 of 49,256 in the model); `lrEL` writes fewer digits as the logarithm grows (rule 60).
- With 9 significant digits, one text of a point where the LR is 1 in 34,393 was wrong beyond a near tie; `lrXd` writes 8 (rule 62).
- The first tour of beta ver02 stopped on its opening page, which still said "beta ver01"; the build changes it now, and S1 reads it (rule 63).
- The first whole tour showed "and it is smallest, 1.000," under "The LR is below 1"; `lrTop` (§12).

## Not done

- LRLab has not run on a G1 or a G2. The change note's device checklist says what to look at first.
- The strip under the curves still works out its logarithms from z's of 12 digits, as beta ver01 did; it is drawn, not written.
