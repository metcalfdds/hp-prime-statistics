# Round 26 (29 November 2026, after midnight): the third candidate, RegressLab beta ver01

**What Roger asked.** 28 Nov, 18:17: "yes lets start working on these extra programs for our advanced section"; 18:20, of the lower tail and the upper tail on a screen: "report both". 22:06: "Remember we haven't published this for students yet, so you can set things up however you need to right now without worrying about students yet" (so the candidates stay in `candidates/`, and one round at the end takes all five into the pack, the Loader and the book). 22:20: "Be sure to check all those Prime programs we uploaded to D:\HP-Prime too for anything helpful". 29 Nov, 00:27: another chat "posted a list of more websites that we might want to reference ... in the project" (`claude/HP_calculator_web_resources_2026-11-29.md`).

**What was done.** `candidates/RegressLab_beta_ver01.txt`: multiple and polynomial regression, a curve of degree 1 to 5 or up to five predictors, with every coefficient's standard error, interval and t-test, both tails of every test, the band for the mean and the band for one new y, and the residuals, leverage and Cook's distance of every point; from the student's own lists C0-C9 and D0-D9, or three examples. [`docs/changes/RegressLab_beta_ver01_CHANGES.md`](../../docs/changes/RegressLab_beta_ver01_CHANGES.md) says what it is, what was read, how each number is made, and what to look at first on a calculator. Nothing that a student gets has changed: `tools/current_check_v1.py` ends 0 failed, as before. One tool is new, `tools/case_scan_v2.py` (below).

**What was read** (the change note has the details): Urroz (2000), MLIN and POLY, for the idea; the library (`regress10.zip`, `hubermlr.zip`, `mlrnn.zip`, `bestfit.zip`, `bestfit3.zip`, `cosreg.zip`: coefficients, robust fits and transforms, and no test of a term anywhere); from the Project's list of websites, Edward Shore's blog, hpcalc.org's regression programs and HP's *AP Statistics Summer Institute* (2015, pages 17 to 19); and the Prime itself, whose Inference app offers, for a straight line only, Linear t test, Interval: Slope, Interval: Intercept, Interval: Mean response and Prediction interval (`inference_regression_types_vc.png`, the Virtual Calculator at 00:38).

## The records

| File | What it is |
| --- | --- |
| `RegressLab_template_part1.txt` to `_part3.txt`, `make_regresslab.py`, `galileo_drake1978.csv` | the program's source in three parts, and the build that joins them, takes BayesLab's small helpers word for word (renamed from `by` to `rg`), and writes the three examples' numbers from their sources (Galileo's from the CSV, which cites Drake 1978; stack loss and state crime from statsmodels). `python3 verify/round26/make_regresslab.py` writes `candidates/RegressLab_beta_ver01.txt`; check S10 builds it again and compares. |
| `../verify_RegressLab_beta_ver01.py`, `..._output.txt` | 54 checks, 0 failed: static (12), arithmetic against an exact answer in rational arithmetic (9), behaviour (27: every key, soft key, page, form, menu, Cancel and refusal), layout at measured glyph widths (6). |
| `decimal12_model.py` | RegressLab's arithmetic written again in Python step for step, so that it can run in 12 significant digits as a model of the calculator; check A9 runs it in double precision (it finds the harness's numbers to 7E−13) and in 12 digits against the exact answers (267 problems to 1E−8; Galileo's quintic to 1E−9). |
| `../monkey_RegressLab_beta_ver01_output.txt` | `tools/monkey_v1b.py candidates/RegressLab_beta_ver01.txt "RegressLab()" --runs 1000 --lists`: 1,000 OK, on the final file. |
| `monkey_labels_RegressLab.py`, `monkey_labels_RegressLab_output.txt` | the labels under random use: 300 runs, all OK, 1,260 different screens, 2,929 different texts, nothing overlapping and nothing cut. |
| `gate_RegressLab_beta_ver01.txt` | the gate's lines: PASS. |
| `make_rgseed.py`, `../../diagnostics/RgSeed_beta1.txt` | a diagnostic that fills the calculator's lists C1 to C9, D1 and D2 with the tour's data (and empties the rest), so that the tour can take RegressLab's Data path on the calculator; `vc_numbers.py` reads the same numbers from `make_rgseed.py`. |
| `vc_RegressLab.py`, `vc/` (61 captures), `vc_record.txt` | the Virtual Calculator: the final file (Checked 00:56) from its checked file, toured 00:57 to 01:02: seed, start, curve, examples, lists, refuse, help, quit. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every number read from the screens (read at 00:47 from the tour of the file Checked at 00:39) beside the exact answer: 67 lines, 0 differ. |
| `vc_same_screens.txt` | the final tour's captures beside the tour before, pixel for pixel: 49 the same, 10 that differ only in the catalog's column of sizes behind a dialog, and 2 new (the box that leaves a list of 1E50 out). |
| `vc_first_file/examples_statecrime_curve.png` | the first file (Checked 00:20): state crime after Galileo's cubic, switched to A curve, came up as a cubic, the fault that only the tour showed. |
| `inference_regression_types_vc.png` | the Prime's Inference app, Method: Regression, its five types, for help page 1 and the header. |
| `make_ll_v7zze.py` | Lessons Learned v7zze from v7zzd, by exact replacements. |
| `make_docs_r26.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, by exact replacements. |

## What went wrong on the way, and what it taught (Lessons Learned v7zze has each)

1. **One spelling for two things.** The first draft had a file-level `rgP` (the number of terms) beside the routine `rgP(v)`, which the build took from BayesLab (`byP`). The harness keeps routines and variables apart, so every run passed; the gate, `fleet_names_v2` and `case_scan_v1` passed it too (`case_scan_v1` reads no file-level LOCAL line, and two names of one spelling made one entry). It was renamed `rgNT` before the calculator saw it. `tools/case_scan_v2.py` reports such a pair now (SAME-NAME), and check S7 compares every routine, file-level name and local, ignoring case.
2. **statsmodels fails on a quintic of x near 1,000** with raw powers: R² 0.99698, where the exact answer is 0.99996 (check A4). Every reference of the verify script is therefore exact, the normal equations in rational arithmetic.
3. **New data kept the last degree** (the first tour, `vc_first_file/`): the state crime data, switched to A curve after Galileo's cubic, came up as a cubic. New data start as a straight line now.
4. **A list of 1E50 was left out of the menu without a word**, where AnovaLab says so in a sentence. RegressLab says so too now (seen on the Virtual Calculator, `vc/lists_list_left_out.png`).
5. **The header's claim "Galileo's quintic came out right to 5E−10"** came from a prototype; the 12-digit model of the program as written gives 5.8E−10. The header now says 1E−9, and check A9 counts it.
6. **The tour's own checks read text that tesseract gives in its own case** ("c5" for "C5", and "That is all" missed on a highlighted row); the screens were right each time, and the checks now read the parts that tesseract reads reliably.

## Not done

- No G1, no G2.
- The book: no section for RegressLab yet, and its count stays 31.
- The last two candidates: SampleLab and DescribeLab.
