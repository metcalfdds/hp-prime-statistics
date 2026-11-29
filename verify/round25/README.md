# Round 25 (28 November 2026, late night): the second candidate, BayesLab beta ver01

**What Roger asked.** 18:17: "yes lets start working on these extra programs for our advanced section"; 18:20, of the lower tail and the upper tail on a screen: "report both". 22:06: "Remember we haven't published this for students yet, so you can set things up however you need to right now without worrying about students yet—do whatever works best for you" (so the candidates stay in `candidates/`, and one round at the end takes all five into the pack, the Loader and the book). 22:20: "Be sure to check all those Prime programs we uploaded to D:\HP-Prime too for anything helpful".

**What was done.** `candidates/BayesLab_beta_ver01.txt`: a prior, the data and the posterior for a proportion (one case at a time, by buttons under the chart), for a mean with σ known, and for two proportions; the credible interval beside the confidence interval; the chance below a dragged marker beside the chance above; and the chance that p₁ < p₂ beside the chance that p₁ > p₂. [`docs/changes/BayesLab_beta_ver01_CHANGES.md`](../../docs/changes/BayesLab_beta_ver01_CHANGES.md) says what it is, what was read in the library and the fleet, how each number is made, and what to look at first on a calculator. Nothing that a student gets has changed: `tools/current_check_v1.py` ends 0 failed, as before.

**The library, searched on Roger's word** (D:\HP-Prime, `libsearch_v1.py`, the community programs and our own; the hits that matter):

- For BayesLab: nothing Bayesian outside the fleet. `statistic.zip` works the Beta curve out by a CAS integral, and the CAS has had `betad`, `betad_cdf` and `betad_icdf` since firmware 7820. BayesLab uses the F commands instead (below).
- For RegressLab, next: `regress10.zip` (Regress.hpprgm), `bestfit.zip` and `bestfit3.zip`, `sqlinreg.zip`, `cosreg.zip`, `rtable.zip`, `shammaspoly.zip`, `hpcalc/math/hubermlr.zip` (Huber's robust regression, with residuals and outliers) and `hpcalc/math/mlrnn.zip`; and HP's own AP Statistics sheets in the root of D:\HP-Prime, 65 to 67 (scatterplots, least-squares lines, residual plots) and 86 to 88 (the slope's interval and test, transforming to achieve linearity).
- For DescribeLab: `quartile.zip` (Quartile.hpprgm, the ways of working out quartiles) and HP's sheets 60 to 62 and 64 (histograms, box plots, numerical summaries, normal probability plots). Nothing in the community programs draws a box plot, a stem-and-leaf or a dot plot, or works out skewness, kurtosis or a trimmed mean.
- For SampleLab: HP's sheet 68 (a simple random sample); nothing else.

## The records

| File | What it is |
| --- | --- |
| `make_fprobe.py`, `../../diagnostics/FProbe_beta1b.txt`, `fprobe_beta1b_vc.png` (and `fprobe_beta1a_vc.png`, the run before) | the probe that measured the calculator's own `FISHER_CDF`, `FISHER_ICDF` and `FISHER` as the Beta curve, with SciPy's values written into it: 362 tails, 75 quantiles and the heights at 15 pairs of a and b up to 10,500; on the Virtual Calculator at 22:22, "tails 4.27E−7 #82, quant 1.93E−12 #34, dens 1.03E−8 #52, err 0, ms 20 37". Beta 1 and 1a, run at 22:15 and 22:17 before the points far from the mean were added, said 8.00E−8, 1.93E−12 and 8.75E−10. |
| `../verify_BayesLab_beta_ver01.py`, `..._output.txt` | 84 checks, 0 failed: static, arithmetic (SciPy, statsmodels, QUADPACK, brute force, simulation), behaviour (every key, button, form, menu, Cancel and refusal), layout at measured glyph widths. |
| `../monkey_BayesLab_beta_ver01_output.txt` | `tools/monkey_v1b.py candidates/BayesLab_beta_ver01.txt "BayesLab()" --runs 1000 --lists`: 1,000 OK, on the final file. |
| `monkey_labels_BayesLab.py`, `monkey_labels_BayesLab_output.txt` | the labels under random use: 300 runs, 4,654 different screens, 4,858 different texts, nothing overlapping and nothing cut. |
| `gate_BayesLab_beta_ver01.txt` | the gate's lines: PASS. |
| `make_checked_zip.py` | round 24's, with the date in the zip taken from the checked file: puts the checked file into `candidates/BayesLab_beta_ver01_checked.zip`, and stops unless the file holds the source and a compiled block. |
| `vc_BayesLab.py`, `vc/` (40 captures), `vc_record.txt` | the Virtual Calculator: a tour of every page of the final file (Checked 23:01) from its checked file, 23:02 to 23:05. |
| `vc_first_file/cases_one_success.png` | the first file (Checked 22:54) after one success: "95% Wilson CI: 0.206549 to 1.000000", the fault that only the calculator showed. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every number read from the final tour's screens beside SciPy's and statsmodels' (43 lines): 0 differ. |
| `make_ll_v7zzd.py` | Lessons Learned v7zzd from v7zzc, by exact replacements. |
| `make_docs_r25.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, by exact replacements. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzd has each)

1. **Wilson's interval for 1 of 1 printed with six decimals on the calculator.** Its upper end is exactly 1 by the algebra; in 12 digits it came out a hair below 1, and the format gives six decimals near an end. The harness, at 16 digits, gave exactly 1, and its checks passed. The ends are now set exactly when k = n or k = 0.
2. **The first prototype of P(p₁ > p₂) integrated in p and was wrong by 0.012 for shapes below 1**, where the curve runs off to infinity at an end. In the angle t, with p = sin²t, the curve is bounded and close to normal; shapes such as 0.7 still gave 2.4E−5, so a and b go in steps of 0.5, which the F commands need anyway.
3. **Two names were built-ins in another case**: a parameter `caS` (CAS) and a local `caT` (cat). The gate's E11 found them.
4. **The automatic window first took a half-width from a finer ladder** and cut the posterior of 339 successes in 870 trials short (0.3 to 0.5 against six standard deviations each way, 0.2909 to 0.4890); it now takes round ends that hold six standard deviations each way (0.25 to 0.5). OCLab's ladder skips a step (8 to 2); BayesLab's does not.
5. **The tour stopped on its own check string**: the text that the driver reads has no punctuation, so "Beta(7.5,3.5)" is "Beta7535" there. The screen was right.
6. **The reference for the chance that p₁ < p₂ was labelled the wrong way round** in `vc_numbers.py`'s first run (SciPy's expectation of group 1's upper tail is the chance that p₁ > p₂); the calculator's numbers were right.

## Not done

- No G1, no G2.
- The book: no section for BayesLab yet, and its count stays 31.
- The other three candidates: RegressLab, SampleLab, DescribeLab.
