"""make_report_v3.py -- T-003 report version 3, built from version 2 by exact replacements, with the table of
pspp_compare_v3_output.md put in place of version 2's (7 Dec 2026)."""
import sys
v2, tab, out = sys.argv[1:4]
s = open(v2, encoding='utf-8').read()
t = open(tab, encoding='utf-8').read().split('\n')
table = '\n'.join(l for l in t if l.startswith('|'))
N = [0]


def rp(a, b):
    assert s.count(a) == 1, (a[:80], s.count(a))
    globals()['s'] = s.replace(a, b)
    N[0] += 1


rp('# T-003: the HP Prime programs as they are today (Claude, 7 December 2026), version 2',
   '# T-003: the HP Prime programs as they are today (Claude, 7 December 2026), version 3')
rp('**Version 2** (7 December 2026, about 07:45 Central) adds',
   '**Version 3** (7 December 2026, about 08:00 Central) answers ChatGPT\'s review of version 2 '
   '([`T-003_chatgpt_review_2026-12-07_v1.md`](T-003_chatgpt_review_2026-12-07_v1.md)). The comparison with PSPP was run again by '
   '`T-003/pspp_compare_v3.py`: two numbers now count as the same only when they print alike at the decimals PSPP prints; each row says '
   'whether the program\'s number was read from the program or worked out from numbers it gave; RankLab\'s p-values are read from RankLab; '
   'Cronbach\'s alpha is compared with AgreeLab\'s sixth ICC, chosen in advance; and each of the 13 differences is put in its kind. The count is '
   'now 43 of 56 comparisons with a program, plus one row that compares PSPP with SciPy alone (section 4.1). The words about the continuity '
   'correction, the exact p-values, the kurtosis, Levene\'s test, the standard error of kappa and the two intervals were corrected as the review '
   'asked (section 8 answers it point by point). Roger\'s decisions stand: the programs keep their rules. Version 2 is in git.\n\n'
   '**Version 2** (7 December 2026, about 07:45 Central) adds')
rp("""- **Against PSPP, 44 of 57 numbers agree to six decimals.** The same data went through PSPP and through seven programs: TTestLab, AnovaLab, RankLab, ChiTable, RegressLab, FitCheck and AgreeLab. The procedures were t-tests, ANOVA with Tukey and Bonferroni, rank tests, chi-square with the odds ratio and the relative risk, regression, Shapiro-Wilk, kappa and Cronbach's alpha. The other 13 come from five choices of method, each a published, correct one (section 4):
  - **RankLab** corrects the z of its Mann-Whitney and Wilcoxon signed-rank tests for continuity, as R does by default. PSPP does not, so RankLab's p is a little larger (.029 against .024, and .034 against .026).
  - **AnovaLab's Levene test** measures from the median (Brown-Forsythe's form), and PSPP's from the mean.
  - **FitCheck's skewness and kurtosis** are the plain moment forms g1 and g2, with D'Agostino's standard errors. PSPP prints the forms adjusted for the sample's size, G1 and G2.
  - **AgreeLab's standard error of kappa** is Fleiss, Cohen and Everitt's (1969). PSPP prints that formula with two of its margins exchanged, which changes the fourth decimal.
  - **ChiTable's intervals for the odds ratio and the relative risk** take z = 1.959964, and PSPP's take 1.96. They differ only in the fifth digit.
  Roger decided at 07:11 to keep these rules and to say so in the book. The new text, for Appendix D and four chapters, is in the private repository's next-draft corrections, version 2, items 12 to 18.""",
"""- **Against PSPP, 43 of 56 comparisons print alike at the decimals PSPP prints** (six for a statistic, three for a p-value). The same data went through PSPP and through seven programs, each called at its own routine in the harness: TTestLab, AnovaLab, RankLab, ChiTable, RegressLab, FitCheck and AgreeLab. The procedures were t-tests, ANOVA with Tukey and Bonferroni, rank tests, chi-square with the odds ratio and the relative risk, regression, Shapiro-Wilk, kappa and Cronbach's alpha. A 57th row sets PSPP beside SciPy alone, because no program prints that number. The other 13 come from five differences of three kinds (section 4.1):
  - **A different method (8 numbers).** RankLab makes a continuity correction in the normal approximation of its Mann-Whitney and Wilcoxon signed-rank tests, and PSPP does not, so RankLab's p from the normal curve is a little larger (.029 against .024, and .034 against .026). AnovaLab's Levene test measures from the median (Brown-Forsythe's form), and PSPP's from the mean. FitCheck's skewness and kurtosis are the plain moment forms g1 and g2, with D'Agostino's standard errors, and PSPP prints the forms adjusted for the sample's size, G1 and G2.
  - **A constant rounded differently (4 numbers).** ChiTable's intervals for the odds ratio and the relative risk take z = 1.959964, and PSPP's take 1.96. The method is the same, and the intervals differ in the fifth digit.
  - **A formula that differs (1 number).** For the standard error of kappa, PSPP's program code pairs each cell with its row's total and its column's total the other way round from AgreeLab's formula. A general method of approximation (the delta method), worked out numerically, gives AgreeLab's number. The 1969 paper of Fleiss, Cohen and Everitt and SPSS's own output have not been read, so this report does not call PSPP's number an error.
  Roger decided at 07:11 to keep these rules and to say so in the book. The new text, for Appendix D and four chapters, is in the private repository's next-draft corrections, version 3, items 12 to 18.""")
rp("""`T-003/pspp_compare_v2.py` does all of it again, and `T-003/pspp/` and `T-003/pspp2/` hold PSPP's syntax files and its output. "Same" means the same at the decimals PSPP prints: six for a statistic and three for a Sig.""",
"""`T-003/pspp_compare_v3.py` does all of it again, and `T-003/pspp3/` holds PSPP's syntax files and its output. The script removes PSPP's old output before each run and stops if PSPP fails.

How to read the table:

- **"Same"** means that the two numbers print exactly alike at the decimals in the column "Decimals": six for a statistic, and three for a Sig. (a p-value), because PSPP prints a p-value with three decimals however it is set. The script checks itself first: 0.021 and 0.022 must not count as the same, nor 5.769596 and 5.769597. A three-decimal p-value that prints alike is not a claim that the two agree to six decimals.
- **"Kind of value"** says where the program's number came from. *Read* means it is the value of the program's own variable after the program's own routine ran. *Derived* means it was worked out in the script from numbers that the program gave: R squared, as 1 − SSE/SST from RegressLab's two sums of squares, and the three Tukey p-values, from AnovaLab's own routine for the studentized range (`av_SRCDF`), called for each pair as AnovaLab's `av_TukeyP` calls it, because `av_TukeyP` first asks the student how long to wait. *Reference* marks the one row that compares PSPP with SciPy alone, which is not counted among the program's comparisons.
- **The programs' numbers come from the harness**, which counts in 16 digits, and not from a calculator's screen.
- **"NO"** is followed by the kind of difference: a different method, a rounded constant, or a formula that differs.""")
i = s.index('| Procedure | Program | Statistic | PSPP calls it |')
j = s.index('\n\n', i)
s = s[:i] + table + s[j:]; N[0] += 1
i = s.index('**44 of the 57 numbers are the same to six decimals.**')
j = s.index('TTestLab also gives Cohen\'s d')
s = s[:i] + """**43 of the 56 comparisons with a program print alike.** The two-sample and paired t-tests, the ANOVA table with its Tukey and Bonferroni p-values, the Kruskal-Wallis H, Friedman's chi-square, the sign test's exact p, every chi-square and measure of association, the odds ratio and the relative risk, the regression, the Shapiro-Wilk W, kappa and its test, and Cronbach's alpha all print alike. The other 13 come from five differences, of three kinds.

*Different methods (8 numbers).* Each of these is a method that textbooks teach, and the two programs chose differently.

1. **RankLab makes a continuity correction in the normal approximation of the Mann-Whitney test and of Wilcoxon's signed-rank test.** Before the rank statistic (U, or the signed-rank sum T) is standardized into a z, it is moved 0.5 toward the value it would have on average if the null hypothesis were true. R's `wilcox.test` does the same by default when it uses the normal approximation. PSPP does not. On these data RankLab gives z = −2.177 and p = .029 for the Mann-Whitney test (`rkPn`, read from RankLab), where PSPP gives z = −2.258 and p = .024. For the signed-rank test RankLab's p from the normal curve is .034 and PSPP's is .026. RankLab's U (4) and W (25) are PSPP's. RankLab also works out an exact p, but only in some cases: for the Mann-Whitney test only when there are no ties and the two groups' sizes multiplied together come to 400 or less (RankLab, lines 1334 to 1350), and for the signed-rank test when there are 50 pairs or fewer (lines 1226 to 1237). The Mann-Whitney data here have ties, so RankLab has no exact p for them. The signed-rank data have six pairs, and RankLab's exact p is 0.031250, which is the p that its screen shows first (`RK_P`, lines 2360 to 2374).
2. **AnovaLab's Levene test is Brown-Forsythe's form**: it measures each score's distance from its group's median, not its mean. Its screen calls it "Levene (Brown-Forsythe: |y - median|)". PSPP's "Levene Statistic" measures from the mean, so here it gives 0.104167 where AnovaLab gives 0.101351. Brown and Forsythe (1974) proposed the median form as a more robust test, one less affected by data that are not normal; this report makes no claim about its error rate for every skewed shape. Which form SPSS prints was not checked. TTestLab works from typed means and SDs, so it shows no Levene test, and the row for groups A and B compares PSPP with SciPy measuring from the mean.
3. **FitCheck's skewness and kurtosis are the plain moment forms** g1 and g2 (0.061456 and −0.737167 for the 18 scores), with the standard errors of D'Agostino, Belanger and D'Agostino (1990), as its comments say. PSPP prints the forms adjusted for the size of the sample, G1 and G2 (0.067190 and −0.567104), with a standard error of the skewness of its own (0.536278, where FitCheck gives 0.490511). The adjustment of the skewness multiplies g1 by a number a little above 1, so G1 is a little larger in size. The adjustment of the kurtosis both multiplies and adds, G2 = ((n + 1) g2 + 6)(n − 1)/((n − 2)(n − 3)), so it can make the kurtosis larger or smaller in size: here it is smaller in size (−0.567 against −0.737). The two forms come together as the sample grows.

*A constant rounded differently (4 numbers).* This is not a different method.

4. **ChiTable's intervals for the odds ratio and the relative risk** are worked out on the logarithm of the ratio and turned back (log-Wald intervals): for the odds ratio with Woolf's standard error, √(1/a + 1/b + 1/c + 1/d), and for the relative risk with the standard error √(1/a − 1/(a + b) + 1/c − 1/(c + d)) (ChiTable, lines 1410 to 1423). PSPP's numbers fit the same intervals. ChiTable takes z = 1.959964 (line 1366), and PSPP's numbers fit z = 1.96 exactly. That changes the fifth digit (1.299059 against 1.299026 for the odds ratio's lower limit). At the two decimals that PSPP prints by default, the two intervals print alike.

*A formula that differs (1 number).*

5. **AgreeLab's standard error of kappa** (not under H0) adds, for each cell off the diagonal, p_ij (p.i + pj.)², where p.i is column i's share and pj. is row j's share. That gives 0.087487 for the 3 × 3 table. The delta method, the general rule for the large-sample standard error of a function of the table's shares, worked out numerically in `pspp_compare_v3.py`, gives 0.087487 too, and so, by ChatGPT's independent check, does the Python package statsmodels. PSPP 2.0 prints 0.087596. PSPP's source code (`src/language/commands/crosstabs.c`, version 2.0.0, lines 2520 to 2526) sets `sum = row_tot[i] + col_tot[j]` and adds `mat[j + i * n_cols] * sum * sum` over every cell, that is, p_ij (pi. + p.j)², with each cell's row and column totals paired the other way round; the script works that out and gets PSPP's 0.087596. For a table whose row totals equal its column totals the two are the same. Kappa itself and its z under H0 print alike. AgreeLab's comments credit its formula to Fleiss, Cohen and Everitt (1969), but the paper itself has not been read for this report, nor SPSS's output for this table, so this report names the difference and its place in PSPP's code and does not call PSPP's number a bug.

""" + s[j:]; N[0] += 1
rp("""Its comments name Woolf's log intervals for the odds ratio and the relative risk. That is the method behind PSPP's interval of 1.30 to 20.36 for this table's odds ratio, which was worked out again by hand for this report.""",
   """Its intervals for the odds ratio and the relative risk are log-Wald intervals (Woolf's standard error for the odds ratio; for the relative risk, the standard error of the logarithm of the ratio given in point 4 above). PSPP's interval of 1.30 to 20.36 for this table's odds ratio fits the same method, worked out again for this report.""")
rp("""- **Software against software**: PSPP is written to work like SPSS, and yet PSPP's own two procedures gave two different 75th percentiles (above), and PSPP's kappa standard error is not the published formula's. So two programs meant to work alike can still differ, as Roger asked the book to say.""",
   """- **Software against software**: PSPP is written to work like SPSS, and yet PSPP's own two procedures gave two different 75th percentiles (above), and PSPP's standard error of kappa pairs the margins the other way round from the delta method's. So two programs meant to work alike can still differ, as Roger asked the book to say. One table of 18 scores shows that such differences happen; it does not show how often SPSS and PSPP agree or by how much they differ in general.""")
rp("""These are items 12 to 18 of `editorial/integration/Next_draft_corrections_Part_I_v2.md` in the private repository""",
   """These are items 12 to 18 of `editorial/integration/Next_draft_corrections_Part_I_v3.md` in the private repository (version 3 has the wording that ChatGPT's review asked for)""")
rp("""| `pspp_compare_v2.py`, `pspp_compare_v2_output.md`, `pspp2/` | version 2's comparison, both batches: PSPP and seven programs, the table of section 4.1 |""",
   """| `pspp_compare_v3.py`, `pspp_compare_v3_output.md`, `pspp3/` | version 3's comparison: PSPP and seven programs, the table of section 4.1, with exact printed equality, the kind of each value, and PSPP's return code checked |
| `pspp_compare_v2.py`, `pspp_compare_v2_output.md`, `pspp2/` | version 2's comparison, kept as the record that ChatGPT reviewed |""")
rp("""and `python3 pspp_compare_v2.py REPO OUT`.""", """and `python3 pspp_compare_v3.py REPO OUT`.""")
s = s.rstrip('\n') + """

## 8. ChatGPT's review of version 2, point by point

ChatGPT's review ([`T-003_chatgpt_review_2026-12-07_v1.md`](T-003_chatgpt_review_2026-12-07_v1.md)) asked for corrections to the evidence and the wording, not to the programs' rules. Each point, and what version 3 did:

1. **What was compared.** The row for Levene's F of groups A and B is now marked *reference* and is not counted. The sign test's p is now read from RankLab (`rkPe`, 0.031250), not from SciPy. The two rank tests' p-values from the normal curve are now read from RankLab (`rkPn`, with `rkTail` set to 0, two-tailed). The Tukey p-values and R squared are marked *derived*, with how they were worked out. The count is now "43 of 56 comparisons with a program print alike at the decimals PSPP prints", with the one reference row apart.
2. **What "the same" means.** Two numbers now count as the same only when they print exactly alike at the stated decimals, and the table has a column for those decimals (six or three). The script checks first that neighbouring printed values do not count as the same. The count did not change, because every row that version 2 called the same also printed alike. The report says that the programs' numbers come from the harness and not from a calculator's screen. The script removes PSPP's old output and stops when PSPP returns an error. The NONPAR CORR probe now has its own syntax file, apart from the regression.
3. **Cronbach's alpha.** The script now takes AgreeLab's sixth ICC, ICC(3,k), by the order that AgreeLab declares, and no longer the one closest to PSPP's alpha. It is 0.909316, as before, and ChatGPT's independent alpha is 0.9093155.
4. **The continuity correction and the exact p.** The correction is now described as moving the rank statistic 0.5 toward its expected value under the null hypothesis before it is standardized. The conditions of RankLab's exact p are given with their lines, and the report says that the Mann-Whitney data have ties, so that there is no exact p for them. The words about a "cautious" p are gone.
5. **Kurtosis and Levene.** The report no longer says that the adjusted forms are larger: the skewness's adjustment multiplies, the kurtosis's multiplies and adds, and here the adjusted kurtosis is smaller in size. It makes no claim about the median form's error rate for every skewed shape.
6. **Kinds of difference.** The 13 differences are now three different methods, one rounded constant and one formula that differs, and the report no longer calls all five "published, correct" rules. For the standard error of kappa, PSPP's own source code was read: it pairs the margins the other way round, which gives PSPP's number exactly, and the delta method gives AgreeLab's. The 1969 paper and SPSS remain to be read, so the report does not call PSPP's number a bug. Both of ChiTable's intervals are named as log-Wald intervals, with their two standard errors. The sentence that PSPP and SPSS "usually print the same numbers" is gone from the book's draft.

Still outstanding, as the review says: SPSS's own output for these data, and the papers of Fleiss, Cohen and Everitt (1969) and of Brown and Forsythe (1974), which are to be read before they are cited.
"""
open(out, 'w', encoding='utf-8').write(s)
print('replacements', N[0])
