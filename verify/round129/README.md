# Round 129 (22 and 23 December 2026): Hewlett-Packard's published examples

HP printed worked examples in the books of its statistics programs, from the HP 9100 desktop calculator of 1968 to the HP-28S. The check in `verify/hp_examples/` put the data of 64 of them through our programs, and all 149 numbers came out right. Roger liked the old examples and asked for many of them in the programs, "especially in Vol 4", with the credit to HP. Twelve programs have them now: eight of Volume IV (RegressLab, TrendTest, BayesLab, OCLab, EpiStats, StudRange, BiNorm3D and BurrLab), three of Volume I (TTestLabG, RankLab and AnovaLab) and TTestLab of Volume III.

| Program | HP examples | Where they are | What they show |
|---|---|---|---|
| RegressLab beta ver05 | 8 | Load an example, item 4 | polynomials of degree 2 and 3; two and three predictors; the value of a lot of land |
| TTestLab beta ver06, TTestLabG beta ver05 | 6 each | the opening menu, and Examples | pairs; two means with pooled and with separate variances; one sample, three times |
| RankLab beta ver08 | 8 | Load a preset, item 12 | Mann-Whitney, Kruskal-Wallis, Wilcoxon, Friedman, Kendall's W, Spearman twice, and runs |
| AnovaLab beta ver08 | 8 | Load a preset, item 6 | one-way ANOVA three times, randomized blocks twice, two-way ANOVA three times |
| TrendTest beta ver06 | 3 | Examples, the last item | three samples; school children; a 2 by 3 table |
| BayesLab beta ver05 | 4 | Load an example, item 6 | a television poll; two of three samples; two tests of a mean |
| OCLab beta ver05 | 4 | Load an example, items 3 to 6 | two sampling plans; two tests of a mean |
| EpiStats beta ver08 | 5 | soft key "HP ex." in modules 1 and 3 | a television poll; Yates' correction; two groups; Fisher's exact test; Bayes' formula |
| StudRange beta ver07 | 3 | the main menu, item 5 | three analyses of variance, and the next step that HP left out |
| BiNorm3D beta ver06 | 3 | the menu, item 7 | the bivariate normal density; math and reading scores; a weak correlation |
| BurrLab beta ver09 | 1 | the Fit menu, item 6 | six failure times and their Weibull distribution |

That is 59 menu items and 45 different examples. The two t-test programs have the same six, and eight more menu items repeat an example of another program, because each program asks a question of its own about the data.

**Each example opens on a page of credit.** (In BurrLab the page comes after the fit.) It names HP's book, its part number where that is known for certain, and the page. It gives the answer that HP printed and the answer that our program works out from the same data. Where the two differ, the page says why. Each program names HP's books in its help, and its header lists every book in which an example was found.

**What was taken from HP's books:** the numbers of the data and the printed answers, and nothing else. No HP program and no text of a book is in our programs.

**Six things that the examples teach.**

- *HP made mistakes too.* In the Kruskal-Wallis example, nine of the 33 ranks that HP printed are wrong, so its H is 2.29 where the data give 2.123. RankLab says which two values were put in the wrong place.
- *A high R² is not enough.* HP's cubic for five points has R² = 0.87. RegressLab adds the test that HP's book did not have: p = 0.45.
- *A t is not a z.* For five IQ scores HP gave both. The t of 3.58 rejects H₀ at α = 0.05, and the z of 1.94 does not, because the two use different standard deviations. OCLab adds that five scores would find a true mean of 113 less than half of the time.
- *An F does not say which means differ.* HP's book for the HP-41C says that a method with the studentized range "has not been included in this program". StudRange is that method. One pair of treatments is above HP's least significant difference and below Tukey's.
- *A correction can move p over a limit.* In HP's example of Yates' correction p is 0.0682 with it and 0.0371 without it. EpiStats calls the result borderline.
- *Regression to the mean.* A math score that is 1.36 standard deviations below its mean predicts a reading score only 0.88 below its own. BiNorm3D shows it with HP's numbers.

No formula, no test and no older example changed in any of the twelve.

**Two part numbers are uncertain.** The scan of *HP-65 Stat Pac 2* has 00065-67053 on its back cover, and an older note of ours has 00065-90275. No program shows a part number for that book. The scan of the HP-67/HP-97 *Test Statistics* has 00097-90183, and an older note has 00097-90163; no program shows that one either.

## The files

- `fix_<Program>.py` builds each new version from the old one with counted replacements (`fix_TTestLab.py` builds both t-test programs). They use `pk.py`, which also draws the page of credit.
- `calculator_check.md`: what was seen on the Virtual Calculator, and the steps for a G1 or a G2.
- `update_results.py` writes this round into `verify/standard/results.json`.

## The checks

| Program | Standard test | Round 105's test | 1,000 random sessions |
|---|---|---|---|
| RegressLab | 206 passed, 0 failed | 24 passed, 0 failed | no stop |
| TTestLab | 52 passed, 0 failed | 40 passed, 0 failed | no stop |
| TTestLabG | 53 passed, 0 failed | 36 passed, 0 failed | no stop |
| RankLab | 65 passed, 0 failed | 16 passed, 0 failed | no stop |
| AnovaLab | 98 passed, 0 failed | 20 passed, 0 failed | no stop |
| TrendTest | 105 passed, 0 failed | none | 934 without a stop; 66 need the CAS |
| BayesLab | 124 passed, 0 failed | none | no stop |
| OCLab | 139 passed, 0 failed | none | no stop |
| EpiStats | 71 passed, 0 failed | 43 passed, 0 failed | 905 without a stop; 95 need the CAS |
| StudRange | 261 passed, 0 failed | 27 passed, 0 failed | no stop |
| BiNorm3D | 164 passed, 0 failed | none | no stop |
| BurrLab | 81 passed, 0 failed | 19 passed, 0 failed | 718 without a stop; 282 need the CAS |

"Need the CAS" means that the session asked for an exact answer from the CAS, the calculator's algebra system. The runner on the PC does not have it, so the session ended there; it is not a fault of the program.

Round 105's tests write the old version of a program into one file in the common temporary folder. Do not run the same test twice at the same time: for a moment that file is empty, and a test that reads it then stops with a `KeyError`. This happened once with BurrLab; seven later runs passed.

`verify/standard/tests/test_Round127Pictures.py` looks at one picture each of EpiStats and BurrLab; it reads the new versions now and passes.

HP's answers were worked out again with R 4.6.1 or with Python. `verify/hp_examples/check_hp_examples_v1.py` now looks for the newest version of each program by itself, and gives the same 149 right numbers with the new versions.

**The Virtual Calculator, 22 and 23 December 2026:** Check says "No errors in the program" for all twelve, and all 59 menu items were opened there. The numbers agree with the tests on the PC, and no text is cut off. **None of the twelve has been run on a G1 or a G2 yet.**
