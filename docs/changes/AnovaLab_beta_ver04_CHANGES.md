# AnovaLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `AnovaLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/AnovaLab.diff`.

## What changed

1. **Data with nothing left to test gave an F of 1E22.** Groups that are each constant at 0.333333333333, or blocks that differ by a constant (1, 2, 4 and 2, 3, 5), left a twelfth digit in the sum of squares. They are refused in words, as the exact case was.
2. **Large values with a small spread lost digits.** 1,000,000.001, 1,000,000.003, 1,000,000.002 against 1,000,000.002, .005, .004 gave F = 2.510; R gives 2.500. The values are worked as distances from the first one (`av_Ctr`, line 735), in the one-way, two-way, block, Tukey and Dunnett pages.
3. **Numbers under 0.001 on every page** read 0.0000; they are in scientific form, and those under 0.1 have one or two decimals more (`av_Gn`, line 551; `av_FitN`, line 607; `av_CmS`, line 858). This settles what beta ver03's note listed as unresolved.
4. **A result on the edge**: a *p* that rounds to α, and an F or a *q* that rounds to its critical value, has the decimals that tell them apart (`av_P4`, line 744; `av_Nr`, line 753).
5. **The s of a single value** reads "--", not 0.0000 (`av_SdT`, line 762).
6. **The Checks page** (line 2815) sent the student to a Welch's F that the table page could not give. It says "Welch's F needs n ≥ 2 and s > 0 in every group."
7. **Help page 7** (line 3483) adds that no correction for sphericity is made.

No statistic, *p*-value, critical value or interval changed for any α of 4 decimals or fewer by these changes.

Every unusual entry of `verify/standard/README.md` was put in through the screens, with every step rounded to 12 digits, as the calculator's Home arithmetic does, and compared with R. What was wrong is in the list above. The file has 4,887 lines.

The preset pages give the same numbers as before.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The help line of the form for alpha ended "0.05 is usua". Cause: the line is wider than the screen.

## For the book and the pages

- Any figure that shows a number under 0.1 may have more decimals now; the preset pages are as they were.
- A figure of the dot plot of the mock-jury data (its title), of the variance curve page, or of the one-σ form needs a new capture, and so does one of the opening page (the version).
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 82: the length of the program (4,756 lines; now 4,887).
- `program-index/index.html` (line 92), `starter-pack/README.md` and the Prime Loader's pages name beta ver02.
- No guide, web page or book file in the repository repeats the old words or numbers.

## Checks

- `verify/round105/test/test_AnovaLab.py` (output beside it), a runner on a PC: 20 PASS, 0 FAIL. Reference values from R (`pchisq`, `qchisq`, `pf`, `qf`): χ² 17.1875 and the interval 1.254559E-5 to 7.206974E-5; F 0.1111, *p* 0.9995 one-sided and 0.0010 two-sided, interval 0.03199 to 0.3860. Sixty random variance problems give the same statistic, *p*, limits and interval as beta ver02.
- `verify/standard/tests/test_AnovaLab.py`: 81 PASS, 0 FAIL, 2,213 entries, against R (`aov`, `oneway.test`, `bartlett.test`, `ptukey`, `pf`, `pchisq`). On the file as it was before items 1 to 7 it stops at the constant groups.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver02.
- The times are the runner's statement counts at 0.17 ms each, not a clock on a calculator.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Put 1000000.001, 1000000.003, 1000000.002 in D1 and 1000000.002, 1000000.005, 1000000.004 in D2, one-way: F = 2.500.

## Unresolved

- Nothing of the lists is left. Not yet on the calculator as this version.
