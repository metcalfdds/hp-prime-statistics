# TestChooser_beta_ver03: changes (22 December 2026)

Round 105: faults found by reading the program, each confirmed on a runner before it was mended. `verify/round105/fix/fix_TestChooser.py` builds the file from beta ver02 by exact, counted replacements. Line numbers are beta ver03's.

## What changed

1. **The one-sample column of the table** (`tcCell`, line 407). The corner key "< show 1 group" opened a column whose four cells all read "Cox / regress.". They read "t-test / 1 sample", "1-prop. / z, χ²", "Wilcoxon / or sign" and "survival / 1 group". The Cox cell of the other page is as it was.
2. **Lines under the wrong heading** (`tcDetail`, line 441, and the page's fifth heading, line 1054). The five lines of a test ran on over the headings of the details page. The third line is now always where to run the test, the fourth what to do afterwards, and the fifth what to use instead; its heading, "If an assumption fails:", is "If this test does not fit:". The tests with new lines:
   - One-way ANOVA: "Significant F?  Tukey HSD, or Dunnett vs" / "a control; Bonferroni t for a few pairs." is "Significant F?  Tukey; Dunnett vs a control; Bonferroni." / "Not normal?  Kruskal-Wallis."
   - Paired *t*: both places to run it are on one line; afterwards, "Report the mean difference with its 95% CI."
   - Regression: "Statistics 2Var: r, slope.  Inference > Regression." / "Report the t-test and the CI for the slope."
   - χ² 2x2: "Fleet: EpiStats > 2x2 Table; ChiTable.  Inference χ²." / "Report the OR or RR with a 95% CI." / "An expected count under 5?  Fisher's exact."
   - χ² r x c, relative risk, and one proportion: the fourth and fifth lines changed places.
   - McNemar: the formula stands beside "Discordant pairs b, c only"; afterwards, "Report b and c, and their ratio b/c (the OR)."
   - Spearman, before/after survival, and one-sample survival: the program or the R command is on the third line.
3. **"Not on the Prime" for tests that this collection runs** (`tcDetail`; `tcNotP`, line 1921). Repeated-measures ANOVA is "Fleet: AnovaLab > Randomized blocks."; Mann-Whitney, Kruskal-Wallis, Wilcoxon signed-rank, Friedman and the one-sample Wilcoxon name RankLab and its menu item; the two-group log-rank test names SurvLab. Their seven cells are not hatched. Six stay hatched: Cochran's Q, the log-rank test for several groups, the two "(none)" cells, Cox, and one-sample survival.
4. **Quiz case 17** (line 758): "re-offence" is "re-offense".

No test, quiz answer, key or menu item changed.

## For the book and the pages

- A figure of the table's one-sample page, of the table itself (fewer hatched cells), or of any details page named above needs a new capture.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 108: the length of the program (1,928 lines; now 1,965).
- `program-index/index.html` (line 103), `starter-pack/README.md` and the Prime Loader's pages name beta ver02.
- No guide, web page or book file in the repository repeats the old lines.

## Checks

- `verify/round105/test/test_TestChooser.py` (output beside it), a runner on a PC: 17 PASS, 0 FAIL. It reads the details pages of all 24 tests in both versions, checks that each named menu item is in the program named, that a cell is hatched exactly when its page says "Not on the Prime", and that every line fits its 296 pixels.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver02.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Run it and choose Browse the table. Tap "< show 1 group": the first column names four different tests, and only "survival / 1 group" in it is hatched.
2. Tap "show >", then tap "one-way / ANOVA" twice: the last line reads "Not normal?  Kruskal-Wallis."
3. Back, then tap "Mann- / Whitney" twice: under "On the Prime:" it reads "Fleet: RankLab > Mann-Whitney."

## A choice for Roger

- Quiz case 7 (blood alcohol of stopped drivers) accepts only the *t*-test. Such values have many zeros and a long tail, and case 1 accepts the rank test for skewed sentence lengths, so Mann-Whitney could fairly be accepted too. What the quiz accepts was put to Roger before (D4, `TestChooser_beta2a_CHANGES.md`), so it is left as it was.

## Unresolved

- The second line of a few pages, under "Assumes:", describes the method more than an assumption (tests 9, 10, 11, 12, 14 and 15). It was not among the faults and is as it was.
