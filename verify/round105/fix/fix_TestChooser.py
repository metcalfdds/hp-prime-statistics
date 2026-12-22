"""fix_TestChooser.py -- round 105: builds programs/TestChooser_beta_ver03.txt from beta ver02 by exact, counted replacements."""
from r105 import B
b = B('programs/TestChooser_beta_ver02.txt', 'programs/TestChooser_beta_ver03.txt')
b.r('// TESTCHOOSER - beta ver02\n', '// TESTCHOOSER - beta ver03\n')
b.r('''// Firmware: written for the 2026-09-09 firmware (2.4.2).  beta
//   ver02 was Checked on the HP Prime Virtual Calculator (build
//   2026-09-09, 14 Dec 2026), and its three changed pages were
//   shown there; beta 2 passed the emulator on 17 Oct 2026.  It
//   has not yet been run on a G1 or a G2.
//
''', '''// Firmware: written for the 2026-09-09 firmware (2.4.2).  beta
//   ver03 has not yet been Checked or run on the HP Prime Virtual
//   Calculator, a G1 or a G2; beta ver02 was Checked on the
//   Virtual Calculator (build 2026-09-09, 14 Dec 2026), and beta 2
//   passed the emulator on 17 Oct 2026.
//
// beta ver03 (22 Dec 2026): Round 105: FAULTS FOUND BY READING.  (1) The table's one-sample column named every one
//   of its four tests "Cox regress."; the cells now read "t-test, 1 sample", "1-prop., z, χ²", "Wilcoxon, or sign"
//   and "survival, 1 group" (tcCell).  (2) Lines of the details pages stood under headings that they did not fit:
//   the ANOVA page's advice on a significant F ran on under "If an assumption fails:", and the regression page's
//   under "Afterwards:".  Each page's third, fourth and fifth line now fits its own heading, the fifth heading is
//   "If this test does not fit:", and the ANOVA page names Kruskal-Wallis there.  (3) Six tests that programs of
//   this collection run were hatched as "Not on the Prime": the pages now send the student to AnovaLab
//   (repeated measures), RankLab (Mann-Whitney, Kruskal-Wallis, Wilcoxon signed-rank, Friedman) and SurvLab (the
//   log-rank test for two groups), the one-sample Wilcoxon page to RankLab, and those seven cells are not hatched
//   (tcNotP).  (4) "re-offence" is "re-offense" (quiz case 17).
//   verify/round105/test/test_TestChooser.py is the check.
''')
# 1. the one-sample column's cells
b.r('''    IF clI == 19 THEN RETURN {"(none)", ""}; END;
    DEFAULT RETURN {"Cox", "regress."};
''', '''    IF clI == 19 THEN RETURN {"(none)", ""}; END;
    IF clI == 20 THEN RETURN {"Cox", "regress."}; END;
    IF clI == 21 THEN RETURN {"t-test", "1 sample"}; END;
    IF clI == 22 THEN RETURN {"1-prop.", "z, χ²"}; END;
    IF clI == 23 THEN RETURN {"Wilcoxon", "or sign"}; END;
    DEFAULT RETURN {"survival", "1 group"};
''')
# 2. and 3. the details lines
b.r('''      "Significant F?  Tukey HSD, or Dunnett vs",
      "a control; Bonferroni t for a few pairs."}; END;''', '''      "Significant F?  Tukey; Dunnett vs a control; Bonferroni.",
      "Not normal?  Kruskal-Wallis."}; END;''')
b.r('''      "Fleet: TTestLabG, pairs in D1 and D2.",
      "Or Inference > T-Test: 1 μ, diffs, μ₀ = 0.",
''', '''      "Fleet: TTestLabG.  Inference: T-Test: 1 μ, diffs, μ₀ = 0.",
      "Report the mean difference with its 95% CI.",
''')
b.r('"Not on the Prime.  R: aov + Error(); JMP.",', '"Fleet: AnovaLab > Randomized blocks.",')
b.r('''      "Statistics 2Var: r, slope.  Inference >",
      "Regression: t-test and CI for the slope.",
''', '''      "Statistics 2Var: r, slope.  Inference > Regression.",
      "Report the t-test and the CI for the slope.",
''')
b.r('''      "Inference > χ² test > 2-way (matrix).",
      "Fleet: EpiStats > 2x2 Table; ChiTable.",
      "Report the OR or RR with a 95% CI."}; END;''', '''      "Fleet: EpiStats > 2x2 Table; ChiTable.  Inference χ².",
      "Report the OR or RR with a 95% CI.",
      "An expected count under 5?  Fisher's exact."}; END;''')
b.r('''      "Inference > χ² test > 2-way (matrix).",
      "Ordered groups?  TrendTest (χ² for trend).",
      "Which cells differ?  Check contributions."}; END;''', '''      "Inference > χ² test > 2-way (matrix).",
      "Which cells differ?  Check contributions.",
      "Ordered groups?  TrendTest (χ² for trend)."}; END;''')
b.r('''      "Uses only the discordant pairs b and c.",
      "Fleet: EpiStats > 2x2 Table > Paired.",
      "By hand, 1 df: χ² = (|b-c| - 1)²/(b+c).",
''', '''      "Discordant pairs b, c only: χ² = (|b-c| - 1)²/(b+c).",
      "Fleet: EpiStats > 2x2 Table > Paired.",
      "Report b and c, and their ratio b/c (the OR).",
''')
b.r('''      "Ordered exposure levels?  TrendTest.",
      "Phi or Cramer's V gives the strength."}; END;''', '''      "Phi or Cramer's V gives the strength.",
      "Ordered exposure levels?  TrendTest."}; END;''')
b.r('"Not on the Prime.  R: wilcox.test(x, y).",', '"Fleet: RankLab > Mann-Whitney.",')
b.r('"Not on the Prime.  R: kruskal.test; JMP.",', '"Fleet: RankLab > Kruskal-Wallis + Dunn.",')
b.r('''      "Not on the Prime.  R: wilcox.test(paired).",
      "Few pairs or many ties?  Sign test.",
      "Normal differences?  Paired t has power."}; END;''', '''      "Fleet: RankLab > Wilcoxon signed-rank.",
      "Report the median difference and n.",
      "Many ties?  Sign test.  Normal?  Paired t."}; END;''')
b.r('"Not on the Prime.  R: friedman.test; JMP.",', '"Fleet: RankLab > Friedman + Kendall\'s W.",')
b.r('''      "Rank both lists, then Statistics 2Var r.",
      "R: cor.test(method = 'spearman'); JMP.",
''', '''      "Fleet: RankLab > Rank correlation.",
      "Report the coefficient, its p and n.",
''')
b.r('''      "Most powerful if hazards are proportional.",
      "Not on the Prime.  R: survdiff; JMP.",
''', '''      "Most powerful if hazards are proportional.",
      "Fleet: SurvLab > Compare groups: log-rank.",
''')
b.r('''      "Re-think: compare groups, or use Cox.",
      "Not on the Prime.  R: coxph + cluster().",
''', '''      "Not on the Prime.  R: coxph + cluster().",
      "Re-think: compare groups, or use Cox.",
''')
b.r('''      "Small n?  Exact binomial via BINOMIAL_CDF.",
      "Report " + CHAR(57345) + " with its CI (Z-Int: 1 π)."}; END;''', '''      "Report " + CHAR(57345) + " with its CI (Z-Int: 1 π).",
      "Small n?  Exact binomial via BINOMIAL_CDF."}; END;''')
b.r('''      "Not on the Prime.  R: wilcox.test(x, mu).",
      "Sign test: BINOMIAL_CDF on count above m0.",
''', '''      "Fleet: RankLab > Use my data > One sample.",
      "Report the median and n.",
''')
b.r('''      "Not on the Prime.  Start with KM + CI.",
      "R: survival (survfit; survdiff + offset).",
''', '''      "Not on the Prime.  R: survdiff + offset.",
      "Show the Kaplan-Meier curve with its CI (SurvLab).",
''')
b.r('TEXTOUT_P("If an assumption fails:", G1, 12, 159, 1, tcGRAY);', 'TEXTOUT_P("If this test does not fit:", G1, 12, 159, 1, tcGRAY);')
b.r('''//   (post hoc tests), and the alternative when an assumption fails.
''', '''//   (post hoc tests), and what to use when the test does not fit.
''')
b.r('''  // 1 = the test's details say "Not on the Prime" (tests 4, 9, 11-14,
  // 16-20, 23, 24): these cells are hatched.  Checked against tcDetail
  // on the PC.  beta 2a (T3): test 18, the before/after "(none)"
  // survival cell, says so on its fourth line and is hatched like its
  // twin, test 19.
  tcNotP := {0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1};''', '''  // 1 = the test's details say "Not on the Prime" (tests 9, 17-20 and
  // 24): these cells are hatched.  Checked against tcDetail on the PC.
  // Round 105: tests 4, 11-14, 16 and 23 run in AnovaLab, RankLab and
  // SurvLab, so their cells are not hatched.
  tcNotP := {0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1};''')
b.r('"Time to re-offence after release, with age,"', '"Time to re-offense after release, with age,"')
b.r('// 209 px (the glyph widths measured', '// 248 px (the glyph widths measured')
b.write()
