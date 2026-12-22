# AnovaLab_beta_ver03: changes (22 December 2026)

Round 105: faults found by reading the program, each confirmed on a runner before it was mended, nearly all on the Variances pages. `verify/round105/fix/fix_AnovaLab.py` builds the file from beta ver02 by exact, counted replacements. Line numbers are beta ver03's.

## What changed

1. **A new sample left by Esc** (`av_V1Ask`, line 4373; `av_V2Ask`, line 4416). Press "1 σ", type s = 5 and n = 20, and press Esc at the next form: the page said "Typed: s = 5.000, n = 20" over the old problem (s = 2, n = 12). The label now changes with the numbers, at the end.
2. **Esc at the last menu changed the kind of test.** "2 σ", four numbers, Esc at the alternative: a two-σ F-test made of leftover numbers came up (F = 0.1111, p = 0.0010). The kind of test now goes back.
3. **The verdict of a one-sided test** (`av_VDrawRes`, lines 4305 and 4313). With s₁ = 2, s₂ = 6 and H₁: σ₁²/σ₂² > 1, p = 0.9995, the page said "No evidence they differ" above an interval, 0.0320 to 0.3860, that leaves out 1. It says "No evidence that σ₁²/σ₂² > 1.  (The CI is two-sided.)"; for one σ, "No evidence that σ < 3.000.  (The CI is two-sided.)". The two-sided sentences are as they were.
4. **Numbers under 0.001 on the Variances pages** read 0.0000 ("χ² = 11 × 0.0000 / 0.0000 = 17.188"). They are written in the Prime's scientific form ("11 × 2.5000E-5 / 1.6000E-5 = 17.188"), as the tables of the other analyses do.
5. **Every key on the Variances pages worked the problem out again** (`av_VView`, line 4480): 1.8 seconds or more with n = 1,000. It is worked out only for new data or a new α, after a line "Working ..." when n is 200 or more.
6. **The 1970 draft preset stood still for 4.7 seconds** (`av_OCompute`, line 1936). The "Working" page comes from 200 values up; it was above 500.
7. **The curve page** (line 4351): "area (0.0636 each)" under a line that ends in "equal area" is "(0.0636 each)".
8. **α as shown and as used** (`av_AS`, line 740; `av_SetAlpha`, line 3466). An α of 0.0125 was used but shown as 0.013. α is now kept to 4 decimals, as the form's help line says, and shown with as many as it has; a confidence level shows two decimals when it needs them (98.75%).
9. **Titles and labels** (`av_Band`, line 808; lines 4275 and 4281) were cut by a count of characters: "Dots: Years of sentence by attractiv..", "(illustrative numbe". The limits now follow the measured widths, and both are whole.
10. **The form of one σ** (line 4391): "Sample size (a whole number, 2 or more)" is "Sample size: a whole number, 2 to 10,000", which is what it accepts.

No statistic, *p*-value, critical value or interval changed for any α of 4 decimals or fewer.

## For the book and the pages

- A figure of the dot plot of the mock-jury data (its title), of the variance curve page, or of the one-σ form needs a new capture, and so does one of the opening page (the version).
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 82: the length of the program (4,756 lines; now 4,800).
- `program-index/index.html` (line 92), `starter-pack/README.md` and the Prime Loader's pages name beta ver02.
- No guide, web page or book file in the repository repeats the old words or numbers.

## Checks

- `verify/round105/test/test_AnovaLab.py` (output beside it), a runner on a PC: 20 PASS, 0 FAIL. Reference values from R (`pchisq`, `qchisq`, `pf`, `qf`): χ² 17.1875 and the interval 1.254559E-5 to 7.206974E-5; F 0.1111, *p* 0.9995 one-sided and 0.0010 two-sided, interval 0.0320 to 0.3860. Sixty random variance problems give the same statistic, *p*, limits and interval as beta ver02.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver02.
- The times are the runner's statement counts at 0.17 ms each, not a clock on a calculator.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Variances, Type s and n, s = 2, n = 12, σ₀ = 3, ≠. Then "1 σ", s = 5, n = 20, and Esc at the next form: the label still says "s = 2.000, n = 12".
2. "2 σ", Type, 2, 12, 6, 12, level 0.95, the third alternative (>): the green panel says "No evidence that σ₁²/σ₂² > 1.  (The CI is two-sided.)"
3. "1 σ", s = 0.005, n = 12, σ₀ = 0.004: the blue line shows both variances in scientific form.
4. "1 σ", s = 2, n = 1,000, σ₀ = 3: press an arrow key and back; the pages change at once.
5. Load a preset, Draft 1970: by month: the "Working" page and its bar come first.
6. Set α to 0.0125: the menu and the one-way page read 0.0125.

## Unresolved

- On the other pages a mean or a difference under 0.001 that `av_Gn` writes still loses digits (0.0004). There, differences that are 0 but for the last digit also pass through it, so the change was kept to the Variances pages.
