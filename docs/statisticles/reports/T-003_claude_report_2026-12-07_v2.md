# T-003: the HP Prime programs as they are today (Claude, 7 December 2026), version 2

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

**Version 2** (7 December 2026, about 07:45 Central) adds the second batch of comparisons with PSPP that Roger asked for at 07:09 ("I think we should add the new comparisons for PSPP and note in that section on differences in textbooks there can also be a difference in software…even software that is supposed to be work-alike"), and follows his decision of 07:11 ("Also keep the differences you found and note them in our prose"): the programs keep their rules, and the book says where those rules differ (section 6). Version 1 is in git.

T-003 of the work queue asks for an inventory of the programs, of how their output compares with SPSS and PSPP, of how far they have been tested on calculators, and of their known problems, **before anything is rebuilt**. This report gives that inventory and proposes nothing that has been done. Roger asked for the work on 7 December 2026 at 06:21 Central ("Very well, Sounds good. Go!").

Every number here was read from the repository `metcalfdds/hp-prime-statistics` at `main`, commit `b9a46ff` (pull request #87, 6 December 2026), or worked out by the scripts in [`T-003/`](T-003/), which anyone can run again. FinanceLab beta ver07 (round 65) waits on its own branch for the next pull request. It changes nothing in this report except FinanceLab's line.

Some words used below, explained once:

- **SPSS** is IBM's statistics program, the one most often taught in social-science and criminal-justice courses. **PSPP** is a free program, written to look and work like SPSS. The version tried here is GNU PSPP 2.0.0.
- **The harness** is a model of the calculator, written in Python, that runs a program on a PC. It counts in 16 digits, where the Prime keeps 12.
- **The Virtual Calculator** is HP's own copy of the Prime for a PC (version 2.4.2, the calculator software of 9 September 2026). In this project it runs in the cloud session.
- **A G1 and a G2** are the two models of the real HP Prime calculator. Roger owns one of each.
- **A verify script** is a Python program that checks a program's numbers against an independent reference (SciPy, statsmodels, exact arithmetic or a printed table) and drives its menus, forms and refusals.
- **The monkey test** drives a program 1,000 times with random keys, taps and odd numbers typed into its forms, and counts the runs that end normally.

## 1. In short

- **68 programs, about 159,000 lines of code.** These are the 36 *Statisticles* in `programs/` (4.7 million characters), 28 candidates in `candidates/`, the 3 showcase programs and the bonus Sudoku. Six carry MicroPython (BurrLab, ErrorRate, GaltonBoard, NormExplorer, StudRange and MandelLab), 13 can show an exact answer from the calculator's CAS (computer algebra system), and every one responds to a finger on the screen.
- **On the PC, every program passes its own checks.** Every one has verify scripts whose saved outputs end with 0 failed: ExhibitLab's are named for its old name, SeizureLab, and Sudoku's are in `extras/sudoku/`. Every one but CentralLimit, which is an app that the harness cannot drive, has had the monkey test of 1,000 runs. The few runs that did not end normally were explained in their rounds (section 3).
- **On the Virtual Calculator, every program has been Checked under its present name, and every one has been run there.** Each candidate's checked file is kept beside it.
- **No present version of any program has run on a G1 or a G2.** Before the programs took their labels (28 November 2026), Roger gave the earlier versions of the 31 original programs cursory checks on both calculators. On 18 November, 12 of them were started from the Program Catalog after being loaded through the cable. The five advanced programs of 29 November, all 28 candidates and the 3 showcase programs have never been on a real calculator.
- **Against PSPP, 44 of 57 numbers agree to six decimals.** The same data went through PSPP and through seven programs: TTestLab, AnovaLab, RankLab, ChiTable, RegressLab, FitCheck and AgreeLab. The procedures were t-tests, ANOVA with Tukey and Bonferroni, rank tests, chi-square with the odds ratio and the relative risk, regression, Shapiro-Wilk, kappa and Cronbach's alpha. The other 13 come from five choices of method, each a published, correct one (section 4):
  - **RankLab** corrects the z of its Mann-Whitney and Wilcoxon signed-rank tests for continuity, as R does by default. PSPP does not, so RankLab's p is a little larger (.029 against .024, and .034 against .026).
  - **AnovaLab's Levene test** measures from the median (Brown-Forsythe's form), and PSPP's from the mean.
  - **FitCheck's skewness and kurtosis** are the plain moment forms g1 and g2, with D'Agostino's standard errors. PSPP prints the forms adjusted for the sample's size, G1 and G2.
  - **AgreeLab's standard error of kappa** is Fleiss, Cohen and Everitt's (1969). PSPP prints that formula with two of its margins exchanged, which changes the fourth decimal.
  - **ChiTable's intervals for the odds ratio and the relative risk** take z = 1.959964, and PSPP's take 1.96. They differ only in the fifth digit.
  Roger decided at 07:11 to keep these rules and to say so in the book. The new text, for Appendix D and four chapters, is in the private repository's next-draft corrections, version 2, items 12 to 18.
- **The programs use textbook words where SPSS uses its own.** They write "p" where SPSS writes "Sig.", "SE" where it writes "Std. Error", and "< 0.001" where SPSS prints ".000". A table of the two sets of words would let a student read both (section 4.3).
- **Open questions in the change notes: 159**, from the newest change note of each program. 73 of them speak of the G1 or the G2, nearly all to say that the version has not run there yet. Most of the others are decisions that are Roger's (section 5).

## 2. What is there

| Group | Programs | Lines | Characters |
| --- | ---: | ---: | ---: |
| The *Statisticles* (`programs/`) | 36 | 108,617 | 4,706,651 |
| Candidates (`candidates/`) | 28 | 44,815 | 1,835,530 |
| Showcase programs (`extras/showcase/`) | 3 | 3,217 | 120,693 |
| The bonus, Sudoku (`extras/sudoku/`) | 1 | 1,969 | 98,050 |

The largest are EpiStats (293,173 characters), FDAES (275,393), FinanceLab (261,330), StatDist (229,363) and RankLab (221,079). Size matters on a calculator. Roger's G1 was full after 15 programs, about 2.1 million characters, and his G2 stopped at the 14th. So the Prime Loader sends a real calculator one Sample, a group of chapters, at a time, and no Sample may be over 1,500,000 characters.

The table in section 3 lists every program, with what it does and how far it has been tested. `T-003/inventory.csv` holds more for each program: its menus, its soft keys, whether it uses the CAS or MicroPython, the lists it leaves in Home, and the procedures that its screens name.

## 3. How far each program has been tested

There are four kinds of evidence, and the review standard in `COORDINATION_PROTOCOL.md` asks that they be kept apart:

1. **A reference computation**: a verify script, run in the harness, against SciPy, statsmodels, exact arithmetic or a printed table. Every program has had this.
2. **The Virtual Calculator**: Check (the calculator's own syntax check), then a run and, for the newer programs, a tour whose screens are read number by number. Every program has had this under its present label. Each of the 36 was Checked under its label on 28 November (round 23), or in the later round that made its present version, and each candidate's checked file is in `candidates/`.
3. **A real G1 or G2**: only Roger can do this. The last column of the table below gives what is recorded.
4. **An untested proposal**: nothing in this report's tables is of this kind. Section 6 holds the proposals.

In the column "Its newest own verify script", the script named is the newest one that carries the program's name. For many of the 31 original programs that is a narrow script, such as round 5's check of the commas. Their arithmetic and dialog checks are in their earlier scripts. Every program in `programs/` is also covered by the fleet-wide scripts of rounds 17 (the words on the screen), 18 (the Home settings), 23 (the labels), 29 (the message boxes) and 39 (the returned lines). The "Monkey test" column gives the version that the 1,000 random runs drove. For the 31 original programs this was the version before the label, whose code the label did not change.

| Program | Group | What it does | Lines | Its newest own verify script | Monkey test | G1 or G2 |
| --- | --- | --- | ---: | --- | --- | --- |
| AgreeLab_beta_ver02 | one of the 36 | Agreement between raters: Cohen's and Fleiss's kappa (and weighted kappa), ICCs, Cronbach's alpha, Bland-Altman | 3,106 | beta1d: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta1j | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| AnovaLab_beta_ver01 | one of the 36 | One-way ANOVA with its checks, Welch, post hoc tests (Tukey, Bonferroni, Scheffe, Dunnett) and power | 4,764 | beta1i: 51 checks, 0 failed | 1000 of 1000 OK, beta1k | an earlier version: cursory checks |
| BayesLab_beta_ver01 | one of the 36 | A prior, the data and the posterior, for a proportion and for a mean | 1,835 | beta_ver01: 84 checks, 0 failed | 1000 of 1000 OK | none recorded |
| BayesTree_beta_ver02 | one of the 36 | Bayes's rule as a tree: base rate, sensitivity, specificity, PPV and NPV | 3,488 | beta8g: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta8l | an earlier version: cursory checks |
| BiNorm3D_beta_ver02 | one of the 36 | The bivariate normal as a surface, its ellipses and the circular error probable | 1,636 | beta1g: 44 checks, 0 failed | 1000 of 1000 OK, beta1h | an earlier version: cursory checks |
| BurrLab_beta_ver02 | one of the 36 | Fitting a Burr XII and other curves to long-tailed data (the time to identify remains) | 4,753 | beta1l: 21 PASS, 0 FAIL | 1000 of 1000 OK, beta1s | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| CICatcher_beta_ver01 | one of the 36 | Many confidence intervals drawn at once, and how many catch the true value | 2,504 | beta2l: 37 checks, 0 failed | 1000 of 1000 OK, beta2n | an earlier version: cursory checks |
| CentralLimit_beta_ver01 | one of the 36 | The central limit theorem (an app): sample means from any population | 2,804 | beta3e: 11 PASS, 0 FAIL | none, an app | an earlier version: cursory checks |
| ChiTable_beta_ver01 | one of the 36 | Chi-square for a two-way table, with Yates, the likelihood ratio, Fisher's exact test, risks and odds | 3,878 | beta3m: 17 of 17 checks PASS | 1000 of 1000 OK, beta3n | an earlier version: cursory checks; started on the G2 after a cable load, 18 Nov |
| DNAMixLR_beta_ver02 | one of the 36 | Likelihood ratios for a two-person DNA mixture | 3,497 | beta3g: 13 PASS, 0 FAIL | 1000 of 1000 OK, beta3k | an earlier version: cursory checks |
| DataLoad_beta_ver01 | one of the 36 | Puts data from the Data Loader web page into the Statistics app | 1,262 | beta1i: 37 PASS, 0 FAIL | 999 of 1000 OK, beta1h | an earlier version: cursory checks; started on the G2 after a cable load, 18 Nov |
| DescribeLab_beta_ver01 | one of the 36 | Grouped data: a frequency table and its statistics, beside those of the raw values | 2,455 | beta_ver01: 53 checks, 0 failed | 1000 of 1000 OK | none recorded |
| EpiStats_beta_ver01 | one of the 36 | Epidemiology: 2 x 2 tables, risks, odds, McNemar, Mantel-Haenszel, kappa, sample sizes | 6,320 | v1.7h: 11 PASS, 0 FAIL | 1000 of 1000 OK, v1.7o | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| ErrorRate_beta_ver01 | one of the 36 | Error rates of a forensic method from a black-box study, with their uncertainty | 2,872 | beta1f: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta1k | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| ExhibitLab_beta_ver01 | one of the 36 | How many seized items to test: the hypergeometric sampling plan for drug exhibits | 2,918 | SeizureLab_beta1c (its old name): 11 PASS, 0 FAIL | 1000 of 1000 OK, beta1j | an earlier version: cursory checks |
| FitCheck_beta_ver03 | one of the 36 | Does a model fit the data: normality tests, Q-Q plots and a lineup, Dixon, Poisson and binomial fits | 4,413 | beta_ver03: 126 checks, 0 failed | 1000 of 1000 OK, beta1k | an earlier version: cursory checks |
| GaltonBoard_beta_ver01 | one of the 36 | The Galton board: falling balls build the binomial and the normal curve | 2,548 | beta3g: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta3j | an earlier version: cursory checks |
| Norm3_beta_ver01 | one of the 36 | Three normal curves at once, and the areas between them | 1,140 | v2.4e: 11 PASS, 0 FAIL | 1000 of 1000 OK, v2.4h | an earlier version: cursory checks |
| NormExplorer_beta_ver01 | one of the 36 | Normal probabilities and their inverses, with bounds a finger drags | 4,246 | beta42g: 12 PASS, 0 FAIL | 1000 of 1000 OK, beta42k | an earlier version: cursory checks; started on the G2 after a cable load, 18 Nov |
| OCLab_beta_ver01 | one of the 36 | Operating characteristic and power curves | 1,953 | beta_ver01: 94 checks, 0 failed | 1000 of 1000 OK | none recorded |
| PowerViz_beta_ver02 | one of the 36 | Power and sample size for t- and z-tests, drawn as two curves | 4,241 | v2.5n: 11 PASS, 0 FAIL | 1000 of 1000 OK, v2.5v | an earlier version: cursory checks |
| RankLab_beta_ver01 | one of the 36 | Rank tests: sign, Wilcoxon, Mann-Whitney, Kruskal-Wallis, Friedman, Spearman, Kendall, Page, runs | 5,115 | beta1j: 57 checks, 0 failed | 1000 of 1000 OK, beta1l | an earlier version: cursory checks |
| RegressLab_beta_ver01 | one of the 36 | Multiple regression, with its intervals, residuals and leverage | 2,085 | beta_ver01: 54 checks, 0 failed | 1000 of 1000 OK | none recorded |
| ResampLab_beta_ver01 | one of the 36 | The bootstrap, permutation tests and the jackknife | 3,075 | beta1d: 12 PASS, 0 FAIL | 1000 of 1000 OK, beta1k | an earlier version: cursory checks |
| RiskLab_beta_ver01 | one of the 36 | Risk assessment instruments: ROC curves and the AUC (COMPAS, Rossi) | 3,184 | beta1d: 10 PASS, 0 FAIL | 1000 of 1000 OK, beta1i | an earlier version: cursory checks |
| SampDist_beta_ver01 | one of the 36 | Sampling distributions of a mean or a proportion | 1,954 | v2.3g: 12 PASS, 0 FAIL | 1000 of 1000 OK, v2.3l | an earlier version: cursory checks |
| SampleLab_beta_ver01 | one of the 36 | Random samples, random assignment and synthetic data | 2,630 | beta_ver01: 88 checks, 0 failed | 1000 of 1000 OK | none recorded |
| ScatterLab_beta_ver01 | one of the 36 | A scatter plot, Pearson's r and its line, with residuals and Anscombe's sets | 2,750 | beta2l: 42 checks, 0 failed | 1000 of 1000 OK, beta2n | an earlier version: cursory checks; started on the G2 after a cable load, 18 Nov |
| StatDist_beta_ver01 | one of the 36 | 27 probability distributions, their curves and their probabilities | 5,153 | v2.7i: 11 PASS, 0 FAIL | 999 of 1000 OK, v2.7p | an earlier version: cursory checks |
| StudRange_beta_ver01 | one of the 36 | The studentized range (Tukey's q): its curve, probabilities and table | 2,775 | beta15i: 15 PASS, 0 FAIL | 957 of 1000 OK, beta15o | an earlier version: cursory checks |
| SurvLab_beta_ver01 | one of the 36 | Survival: Kaplan-Meier curves, the log-rank test and hazards | 2,763 | beta1c: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta1h | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| TDist3D_beta_ver01 | one of the 36 | The t family as a surface that turns | 1,187 | beta1: 85 PASS, 0 FAIL | 1000 of 1000 OK, beta1c | an earlier version: cursory checks |
| TTestLabG_beta_ver01 | one of the 36 | The t-test in five steps, general version | 2,507 | beta1k: 26 checks, 0 failed | 1000 of 1000 OK, beta1j | an earlier version: cursory checks |
| TTestLab_beta_ver01 | one of the 36 | The t-test and z-test in five steps, beside the printed t-table | 2,542 | beta1n: 26 checks, 0 failed | 1000 of 1000 OK, beta1m | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| TestChooser_beta_ver01 | one of the 36 | A flowchart that a finger taps: which test fits the question | 1,936 | beta2d: 11 PASS, 0 FAIL | 1000 of 1000 OK, beta2i | an earlier version: cursory checks; started on the G2 after a cable load, 18 Nov |
| TrendTest_beta_ver02 | one of the 36 | A trend in proportions: the Cochran-Armitage test | 2,328 | beta3i: 12 PASS, 0 FAIL | 1000 of 1000 OK, beta3o | an earlier version: cursory checks; started on the G1 after a cable load, 18 Nov |
| BenfordLab_beta_ver01 | candidate | Benford's law for the first digits of amounts (fraud in accounts) | 1,238 | beta_ver01: 51 checks, 0 failed | 1000 of 1000 OK | none recorded |
| CheckLab_beta_ver01 | candidate | Works out again a p-value or a table value that a paper printed | 1,005 | beta_ver01: 43 checks, 0 failed | 1000 of 1000 OK | none recorded |
| CoinLab_beta_ver01 | candidate | A game: real or made-up coin flips, by the longest run and the switches | 1,039 | beta_ver01: 47 checks, 0 failed | 1000 of 1000 OK | none recorded |
| ConfoundLab_beta_ver01 | candidate | A third variable behind a correlation, and what controlling for it does | 1,027 | beta_ver01: 40 checks, 0 failed | 1000 of 1000 OK | none recorded |
| CorrLab_beta_ver01 | candidate | A game: guess the correlation of a scatter plot | 1,173 | beta_ver01: 48 checks, 0 failed | 1000 of 1000 OK | none recorded |
| DesignChooser_beta_ver01 | candidate | From a research question to a research design | 911 | beta_ver01: 38 checks, 0 failed | 1000 of 1000 OK | none recorded |
| DiceLab_beta_ver01 | candidate | A game: is the die fair or loaded? Chi-square, false accusations and misses | 993 | beta_ver01: 44 checks, 0 failed | 1000 of 1000 OK | none recorded |
| FDAES_beta_ver01 | candidate | Roger's Forensic Dental Age Estimation System | 5,651 | beta_ver01: 54 checks, 0 failed | 1000 of 1000 OK | none recorded |
| FinanceLab_beta_ver06 | candidate | Beyond the Iconic 12C: time value of money and nine pages from the 12C, 17BII, 19BII and 10bII+ | 6,496 | beta_ver06: 152 checks, 0 failed | 999 of 1000 OK, HARNESS 1 | none recorded |
| FishLab_beta_ver02 | candidate | A game: capture and recapture with two nets | 1,040 | beta_ver02: 47 checks, 0 failed | 1000 of 1000 OK | none recorded |
| GlassLab_beta_ver02 | candidate | Glass evidence: the match intervals of the ASTM standards, element by element | 2,557 | beta_ver01: 59 checks, 0 failed | 1000 of 1000 OK | none recorded |
| GraphLab_beta_ver01 | candidate | Misleading graphs: a cut axis and the lie factor | 708 | beta_ver01: 35 checks, 0 failed | 1000 of 1000 OK | none recorded |
| HotSpotLab_beta_ver01 | candidate | Crime hot spots, and how much random points cluster by chance | 840 | beta_ver01: 39 checks, 0 failed | 1000 of 1000 OK | none recorded |
| IDLab_beta_ver02 | candidate | Positive identification: the likelihood ratios of five pieces of evidence (Steadman, Adams and Konigsberg) | 1,426 | beta_ver02: 49 checks, 0 failed | 1000 of 1000 OK | none recorded |
| LRLab_beta_ver03 | candidate | What a likelihood ratio is: two curves and the ratio of their heights | 2,203 | beta_ver02: 60 checks, 0 failed | 1000 of 1000 OK | none recorded |
| LineupLab_beta_ver02 | candidate | Eyewitness identification: the ROC curves of two kinds of lineup | 1,596 | beta_ver01: 51 checks, 0 failed | 1000 of 1000 OK | none recorded |
| MeasureLab_beta_ver01 | candidate | Reliability and validity, as shots at a target | 940 | beta_ver01: 38 checks, 0 failed | 1000 of 1000 OK | none recorded |
| MetaLab_beta_ver01 | candidate | Meta-analysis: a forest plot, fixed and random effects | 2,186 | beta_ver01: 49 checks, 0 failed | 1000 of 1000 OK | none recorded |
| MontyLab_beta_ver01 | candidate | A game: the Monty Hall problem, with 3 to 10 doors | 1,052 | beta_ver01: 46 checks, 0 failed | 1000 of 1000 OK | none recorded |
| NetLab_beta_ver02 | candidate | Bayesian networks for evidence: boxes, arrows and the chance of each state | 1,451 | beta_ver01: 52 checks, 0 failed | 1000 of 1000 OK | none recorded |
| NetworkLab_beta_ver01 | candidate | A social network: who has the most ties, and who connects two groups | 846 | beta_ver01: 37 checks, 0 failed | 1000 of 1000 OK | none recorded |
| ProfileLab_beta_ver02 | candidate | How rare a DNA profile is: the product rule and theta, locus by locus | 2,303 | beta_ver01: 47 checks, 0 failed | 1000 of 1000 OK | none recorded |
| RRLab_beta_ver01 | candidate | Randomized response: asking a sensitive question honestly | 810 | beta_ver01: 40 checks, 0 failed | 1000 of 1000 OK | none recorded |
| RTMLab_beta_ver01 | candidate | Regression to the mean in crime counts | 797 | beta_ver01: 36 checks, 0 failed | 1000 of 1000 OK | none recorded |
| RateLab_beta_ver01 | candidate | Counts and rates: populations of different sizes | 847 | beta_ver01: 39 checks, 0 failed | 1000 of 1000 OK | none recorded |
| SeriesLab_beta_ver01 | candidate | An interrupted time series: a trend and a jump | 744 | beta_ver01: 37 checks, 0 failed | 1000 of 1000 OK | none recorded |
| TankLab_beta_ver01 | candidate | A game: the German tank problem | 1,166 | beta_ver01: 44 checks, 0 failed | 1000 of 1000 OK | none recorded |
| TippettLab_beta_ver02 | candidate | Tippett plots: how well likelihood ratios separate same and different sources | 1,770 | beta_ver01: 59 checks, 0 failed | 1000 of 1000 OK | none recorded |
| FieldLab_beta_ver01 | showcase | Showcase, physics: the electric field of charges a finger drags | 1,371 | beta_ver01: 53 checks, 0 failed | 1000 of 1000 OK | none recorded |
| MandelLab_beta_ver01 | showcase | Showcase, mathematics: the Mandelbrot set (MicroPython) | 895 | beta_ver01: 48 checks, 0 failed | 1000 of 1000 OK | none recorded |
| TrussLab_beta_ver01 | showcase | Showcase, engineering: forces in a bridge truss as a load moves | 951 | beta_ver01: 41 checks, 0 failed | 1000 of 1000 OK | none recorded |
| Sudoku_beta_ver01 | bonus | The bonus: a Sudoku solver | 1,969 | beta2a, in `extras/sudoku/`: 161 checks, 161 PASS, 0 FAIL | 1000 of 1000 OK | none recorded |


Four monkey records are not 1,000 of 1,000, and each was explained in its round:

- **StudRange**: 43 runs were stopped at 30 seconds. They were slow plots in the PC harness, not stuck ones, and all 43 ended normally when given 240 seconds (round 18).
- **StatDist**: one run stopped on the Formula page, where Student's t with a df such as 17.83 waits for the CAS. The CAS on the PC did not finish in ten minutes. Whether the calculator also waits there is not known (round 18).
- **DataLoad**: one run broke on the harness's own arithmetic, which counts in binary where the calculator counts in decimal. Nothing in the program needed changing (round 18).
- **FinanceLab**: one run stopped at a forecast of about 1E419, which the Prime can hold and the harness cannot (round 64).

EpiStats's one stop in round 18, a division by zero, was mended in round 19.


## 4. The programs beside SPSS and PSPP

`EDUCATIONAL_DESIGN_PRIORITIES.md` makes this a high priority: the programs should use SPSS's and PSPP's words, layout and conventions "wherever practical". The aim is that a student who later meets SPSS knows the numbers, and also knows where the two differ and why. The review standard adds that methods must be matched before numbers are compared.

### 4.1 The same data through PSPP and through seven programs

One small data set went through both: three groups of six scores, A, B and C, with tied values so that the rank tests must handle ties. So did a 2 × 2 table, and Galileo's ramp, which is RegressLab's first example. The second batch (version 2) added the scores of A and B as six pairs, the three groups as six blocks, a 3 × 3 table of two raters' agreement, and Shrout and Fleiss's 6 × 4 table of ratings, which is AgreeLab's own example. On the PSPP side the procedures were T-TEST, ONEWAY with Tukey and Bonferroni, NPAR TESTS, CROSSTABS, REGRESSION, EXAMINE and RELIABILITY, with PSPP set to print six decimals. On the other side, each program was called at its own routine in the harness: TTestLab, AnovaLab, RankLab, ChiTable, RegressLab, FitCheck and AgreeLab. `T-003/pspp_compare_v2.py` does all of it again, and `T-003/pspp/` and `T-003/pspp2/` hold PSPP's syntax files and its output. "Same" means the same at the decimals PSPP prints: six for a statistic and three for a Sig.

| Procedure | Program | Statistic | PSPP calls it | PSPP | The program | Same at PSPP's decimals | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| independent t | TTestLab | t (Equal variances assumed) | t | -2.737319 | -2.737319 | yes |  |
| independent t | TTestLab | df (Equal variances assumed) | df | 10.000000 | 10.000000 | yes |  |
| independent t | TTestLab | p, two-tailed (Equal variances assumed) | Sig. (2-tailed) | 0.021 | 0.021 | yes |  |
| independent t | TTestLab | SE of the difference (Equal variances assumed) | Std. Error Difference | 1.400397 | 1.400397 | yes |  |
| independent t | TTestLab | t (Equal variances not assumed) | t | -2.737319 | -2.737319 | yes |  |
| independent t | TTestLab | df (Equal variances not assumed) | df | 9.976861 | 9.976861 | yes |  |
| independent t | TTestLab | p, two-tailed (Equal variances not assumed) | Sig. (2-tailed) | 0.021 | 0.021 | yes |  |
| independent t | TTestLab | SE of the difference (Equal variances not assumed) | Std. Error Difference | 1.400397 | 1.400397 | yes |  |
| independent t | (none) | Levene's F for A and B | Levene's Test, F | 0.056818 | 0.056818 | yes | PSPP takes the deviations from the mean |
| one-way ANOVA | AnovaLab | SS between | Sum of Squares | 161.444444 | 161.444444 | yes |  |
| one-way ANOVA | AnovaLab | SS within | Sum of Squares | 96.333333 | 96.333333 | yes |  |
| one-way ANOVA | AnovaLab | F | F | 12.569204 | 12.569204 | yes |  |
| one-way ANOVA | AnovaLab | p | Sig. | 0.001 | 0.001 | yes |  |
| one-way ANOVA | AnovaLab | Levene's statistic | Levene Statistic | 0.104167 | 0.101351 | NO | AnovaLab: deviations from the median (Brown-Forsythe), 0.101351; from the mean (PSPP): 0.104167 |
| Mann-Whitney | RankLab | U | Mann-Whitney U | 4.000000 | 4.000000 | yes |  |
| Mann-Whitney | RankLab | W (the rank sum of A) | Wilcoxon W | 25.000000 | 25.000000 | yes |  |
| Mann-Whitney | RankLab | z | Z | -2.257637 | -2.177008 | NO | RankLab corrects z by 0.5 toward the mean; PSPP does not (SciPy: -2.177008 with, -2.257637 without) |
| Mann-Whitney | RankLab | p, two-tailed, from z | Asymp. Sig. (2-tailed) | 0.024 | 0.029 | NO |  |
| Kruskal-Wallis | RankLab | H, corrected for ties | Chi-Square | 10.994629 | 10.994629 | yes |  |
| chi-square, 2 x 2 | ChiTable | Pearson chi-square | Pearson Chi-Square | 5.769596 | 5.769596 | yes |  |
| chi-square, 2 x 2 | ChiTable | its p | Asymptotic Sig. (2-tailed) | 0.016 | 0.016 | yes |  |
| chi-square, 2 x 2 | ChiTable | likelihood ratio G2 | Likelihood Ratio | 5.921101 | 5.921101 | yes |  |
| chi-square, 2 x 2 | ChiTable | Yates's chi-square | Continuity Correction | 4.322120 | 4.322120 | yes |  |
| chi-square, 2 x 2 | ChiTable | Fisher's exact p, two-sided | Fisher's Exact Test, Exact Sig. (2-tailed) | 0.025 | 0.025 | yes |  |
| chi-square, 2 x 2 | ChiTable | phi | Phi | 0.384628 | 0.384628 | yes |  |
| chi-square, 2 x 2 | ChiTable | Cramer's V | Cramer's V | 0.384628 | 0.384628 | yes |  |
| chi-square, 2 x 2 | ChiTable | contingency coefficient | Contingency Coefficient | 0.358989 | 0.358989 | yes |  |
| linear regression | RegressLab | residual SS | Sum of Squares, Residual | 5671.206340 | 5671.206340 | yes |  |
| linear regression | RegressLab | R squared | R Square | 0.926369 | 0.926369 | yes |  |
| linear regression | RegressLab | SE of the constant | Std. Error, (Constant) | 24.312391 | 24.312391 | yes |  |
| linear regression | RegressLab | SE of the slope | Std. Error, h | 0.042028 | 0.042028 | yes |  |
| Wilcoxon signed-rank | RankLab | z | Z | -2.232275 | -2.125976 | NO | RankLab corrects z by 0.5 toward the mean (SciPy: p 0.033505 with the correction, 0.025597 without) |
| Wilcoxon signed-rank | RankLab | p, two-tailed, from z | Asymp. Sig. (2-tailed) | 0.026 | 0.034 | NO |  |
| sign test | RankLab | p, two-sided, exact | Exact Sig. (2-tailed) | 0.031 | 0.031 | yes | RankLab: the exact binomial p, 0.03125; its own value, rkSt = 0.0 |
| paired t | TTestLab | t | t | -12.473501 | -12.473501 | yes |  |
| paired t | TTestLab | p, two-tailed | Sig. (2-tailed) | 0.000 | 0.000 | yes |  |
| Friedman | RankLab | chi-square, corrected for ties | Chi-Square | 9.478261 | 9.478261 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 2 | Sig. | 0.048 | 0.048 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 1 and 3 | Sig. | 0.000 | 0.000 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Tukey HSD, groups 2 and 3 | Sig. | 0.073 | 0.073 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 2 | Sig. | 0.058 | 0.058 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 1 and 3 | Sig. | 0.000 | 0.000 | yes |  |
| one-way ANOVA, post hoc | AnovaLab | Bonferroni, groups 2 and 3 | Sig. | 0.091 | 0.091 | yes |  |
| normality | FitCheck | Shapiro-Wilk W | Shapiro-Wilk, Statistic | 0.981242 | 0.981242 | yes |  |
| descriptives | FitCheck | skewness | Skewness | 0.067190 | 0.061456 | NO | FitCheck's g1 is the moment form; SPSS's and PSPP's G1 = g1 sqrt(n(n - 1))/(n - 2) = 0.067190 |
| descriptives | FitCheck | kurtosis | Kurtosis | -0.567104 | -0.737167 | NO | FitCheck's g2 is the moment form; SPSS's and PSPP's G2 = -0.567104 |
| descriptives | FitCheck | SE of skewness | Skewness, Std. Error | 0.536278 | 0.490511 | NO | FitCheck: sqrt(6(n - 2)/((n + 1)(n + 3))), D'Agostino's; SPSS's and PSPP's: sqrt(6n(n - 1)/((n - 2)(n + 1)(n + 3))) = 0.536278 |
| Cohen's kappa | AgreeLab | kappa | Kappa, Value | 0.576707 | 0.576707 | yes |  |
| Cohen's kappa | AgreeLab | its asymptotic SE | Asymp. Std. Error | 0.087596 | 0.087487 | NO | AgreeLab: Fleiss, Cohen and Everitt (1969), p_ij (p.i + pj.)^2 off the diagonal, 0.087487; PSPP's value is that formula with the two margins exchanged, p_ij (pi. + p.j)^2, 0.087596 |
| Cohen's kappa | AgreeLab | z under H0 | Approx. T | 6.317867 | 6.317867 | yes |  |
| Cronbach's alpha | AgreeLab | alpha, as ICC(3,k) | Cronbach's Alpha | 0.909316 | 0.909316 | yes | AgreeLab's ICCs: [0.165742, 0.289764, 0.714841, 0.442797, 0.620051, 0.909316] |
| 2 x 2 risks | ChiTable | odds ratio | Odds Ratio, Value | 5.142857 | 5.142857 | yes |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.299026 | 1.299059 | NO | both Woolf's interval: ChiTable takes z = 1.959964 (1.299059); PSPP's value is z = 1.96 exactly (1.299026) |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 20.360627 | 20.360112 | NO |  |
| 2 x 2 risks | ChiTable | relative risk (row 1 over row 2) | For cohort c = 1, Value | 2.218487 | 2.218487 | yes |  |
| 2 x 2 risks | ChiTable | its 95% CI, lower | Lower | 1.119042 | 1.119056 | NO |  |
| 2 x 2 risks | ChiTable | its 95% CI, upper | Upper | 4.398125 | 4.398070 | NO |  |

**44 of the 57 numbers are the same to six decimals.** The two-sample and paired t-tests, the ANOVA table with its Tukey and Bonferroni p-values, the Kruskal-Wallis H, Friedman's chi-square, the sign test, every chi-square and measure of association, the odds ratio and the relative risk, the regression, the Shapiro-Wilk W, kappa and its test, and Cronbach's alpha all agree. The other 13 come from five choices of method. Each choice is a published, correct form:

1. **RankLab corrects the z of the Mann-Whitney test and of Wilcoxon's signed-rank test for continuity**: z moves 0.5 toward its mean before the division, as R's `wilcox.test` does by default. PSPP does not. On these data RankLab gives z = −2.177 and p = .029 for the Mann-Whitney test, where PSPP gives z = −2.258 and p = .024. For the signed-rank test RankLab gives p = .034 and PSPP .026. RankLab's U (4) and W (25) are PSPP's. For small samples RankLab also works out the exact p, which needs no correction.
2. **AnovaLab's Levene test is Brown-Forsythe's form**: it measures each score's distance from its group's median, not its mean. Its screen calls it "Levene (Brown-Forsythe: |y - median|)". PSPP's "Levene Statistic" measures from the mean, so here it gives 0.104167 where AnovaLab gives 0.101351. Which form SPSS prints was not checked for this report. TTestLab works from typed means and SDs, so it shows no Levene test. PSPP's Levene F for groups A and B, 0.056818, is the one measured from the mean.
3. **FitCheck's skewness and kurtosis are the plain moment forms** g1 and g2 (0.061 and −0.737 for the 18 scores), with the standard errors of D'Agostino, Belanger and D'Agostino (1990), as its comments say. PSPP prints the forms adjusted for the size of the sample, G1 and G2 (0.067 and −0.567), with standard errors of their own (0.536 for the skewness, where FitCheck gives 0.491). The two forms come together as the sample grows.
4. **AgreeLab's standard error of kappa** is the large-sample formula of Fleiss, Cohen and Everitt (1969), with p_ij (p.i + pj.)² for each cell off the diagonal: 0.087487 for the 3 × 3 table. PSPP 2.0 prints 0.087596, which is the value of the same formula with the two margins exchanged, p_ij (pi. + p.j)², worked out again in `pspp_compare_v2.py`. For a table whose row totals equal its column totals the two are the same. Kappa itself and its z under H0 agree exactly.
5. **ChiTable's Woolf intervals for the odds ratio and the relative risk** take z = 1.959964, and PSPP's take z = 1.96 exactly. That changes the fifth digit (1.299059 against 1.299026). At the two decimals that PSPP prints by default, the two intervals are the same.

TTestLab also gives Cohen's d (−1.580 here, with the pooled SD). PSPP prints no effect size for a t-test. SPSS has done so since version 27, when "Estimate effect sizes" is ticked ([Kent State University's SPSS guide](https://libguides.library.kent.edu/SPSS/IndependentTTest)).

### 4.2 Conventions found in the code and in PSPP

- **Fisher's exact test, Yates's correction and the odds ratio's interval**: ChiTable's two-sided Fisher p and its Yates chi-square ("Continuity Correction" in SPSS) are PSPP's (section 4.1). Its comments name Woolf's log intervals for the odds ratio and the relative risk. That is the method behind PSPP's interval of 1.30 to 20.36 for this table's odds ratio, which was worked out again by hand for this report. ChiTable adds 0.5 to every cell only when a cell is 0 (Haldane and Anscombe).
- **Quartiles**: DataLoad and DescribeLab use the Prime's own rule (the median of each half), which gives Tukey's hinges. On the 18 scores, PSPP's EXAMINE gives a 75th percentile of 21 by both its "Weighted Average" and its "Tukey's Hinges", but PSPP's FREQUENCIES gives 20.75 for the same data. So even PSPP's two procedures can differ, and the book should say which rule a page uses.
- **What PSPP 2.0 cannot do**: NONPAR CORR (Spearman's rho and Kendall's tau) is "not yet implemented", so RankLab's Spearman and Kendall have no PSPP output to set beside them. PSPP also has no Kaplan-Meier (SurvLab), no ROC curve (RiskLab), no power analysis (PowerViz, OCLab) and no bootstrap (ResampLab). SPSS has all of these, some in extra modules. jamovi, JASP or R can stand in for them in the book's Software Laboratory.
- **Normality**: PSPP's EXAMINE prints the Shapiro-Wilk test, and FitCheck's W is the same, 0.981242 for the 18 scores. FitCheck's follows Royston's algorithm, as its comments say.
- **Software against software**: PSPP is written to work like SPSS, and yet PSPP's own two procedures gave two different 75th percentiles (above), and PSPP's kappa standard error is not the published formula's. So two programs meant to work alike can still differ, as Roger asked the book to say.

### 4.3 The words on the screen

| The programs write | SPSS and PSPP write | Programs that use the programs' word |
| --- | --- | --- |
| p = 0.021 | Sig. (2-tailed) .021 | 20 programs write "p =" |
| p < 0.001 | .000 | 22 programs write "< 0.001", as `EDUCATIONAL_DESIGN_PRIORITIES.md` asks; SPSS's ".000" means p < .0005 |
| SE | Std. Error | 15 programs |
| df | df | the same |
| Levene (Brown-Forsythe) | Levene Statistic | AnovaLab, measuring from the median where PSPP measures from the mean |
| Yates | Continuity Correction | ChiTable |
| likelihood ratio, G² | Likelihood Ratio | ChiTable |

The programs follow the textbooks and APA style in their words and their leading zeros (0.021, where APA and SPSS write .021). SPSS's words are its own.

### 4.4 Not compared yet

Still to compare: Pearson's r and its test (ScatterLab; RegressLab's R² already agrees); Dunnett's test (AnovaLab); and the standard error of the kurtosis (FitCheck, which uses Anscombe and Glynn's). PSPP 2.0 has no counterpart for Fleiss's kappa, weighted kappa, the intraclass correlations, Spearman's and Kendall's correlations, Kaplan-Meier, ROC curves, power or the bootstrap, so those need SPSS, jamovi, JASP or R.

## 5. Known problems and limits

### 5.1 Open items in the change notes

The newest change note of each program lists what is still open: 159 items in all (`T-003/unresolved.txt` lists them one per line). They fall into a few kinds:

- **Not yet on a real calculator (most of the 73 items that speak of the G1 or the G2).** This is the largest gap, and only Roger can close it. Each change note has a device checklist, a list of what to try on a G1 or a G2.
- **Two copies of one program on a calculator.** With the version in its name, a new version does not replace the old one by itself, and two copies share one pool of routine names, which has broken programs before. The two loader pages and the starter pack take the older copy off, but a student who loads by hand must do it, and the book must say so.
- **Decisions that are Roger's.** These include where the games and the research methods programs go in the book (CoinLab, CorrLab, DiceLab, MontyLab, TankLab, CheckLab, GraphLab and RRLab), the made-up examples (ConfoundLab, RTMLab and RateLab), the similar names NetLab and NetworkLab, CheckLab's soft key "Cases", GraphLab's returned words when the lie factor is 0, and MeasureLab's limits for "reliable" and "valid".
- **Features that a plan described and a program does not have yet.** SeriesLab has a trend and no season. HotSpotLab's grid is fixed at 6 × 6. CheckLab cannot take a one-tailed t or z, nor a result printed only as "p < .05". NetworkLab cannot move a person once placed. FinanceLab has the four curve fits of the 17BII and 19BII, and not the 10bII+'s two others.
- **Sources not read on a page.** Randomized response's paper of 1965 (RRLab), GraphLab's two books, Nigrini's book of 2012 (BenfordLab), and the title of an article cited by CheckLab. These are for the Phase 4 check of citations.
- **Small layout matters.** MetaLab's forest plot has rows 7 or 8 pixels apart when there are 13 to 15 studies, and RegressLab's Galileo chart leaves out its x-axis label "1,000".

### 5.2 What the calculator imposes

- **12 digits.** The Prime keeps 12 significant digits. A result worked out over many steps keeps about 10 of them, so the programs write numbers with no more digits than they know (Lessons Learned, rules 56 to 63). Its numbers reach 9.99999999999E499 and 1E-499, where the harness's stop near 1.8E308 and 2.2E-308.
- **Memory.** Roger's G1 was full after 15 programs, about 2.1 million characters, which is why the Prime Loader sends one Sample, a group of chapters, at a time, with a limit of 1,500,000 characters for each. EpiStats goes alone, because with two programs behind it the G1 reset at Run.
- **Loading through the cable.** A program loaded through the cable sometimes opens on the Check screen at its first Run, and runs normally after Check. Why is not known.
- **The firmware.** Roger's calculators ran build 15751 in the cable logs of 18 November. The Virtual Calculator runs the build of 9 September 2026.
- **The Virtual Calculator loses about one key press in eight** on a page that waits with GETKEY. Whether a G1 or a G2 does the same is not known.
- **Things only a real calculator shows**: speed (graphics can be slow on a G1), a key held down, and two fingers on the screen.

## 6. Proposals (not done; each is for Roger to decide)

1. **A run of the device checklists on the present versions**, starting with the programs that the book's first chapters use. Every program needs this, and nothing else can stand in for it.
2. **RankLab, AnovaLab, FitCheck, AgreeLab and ChiTable keep their rules** (Roger, 07:11: "Also keep the differences you found and note them in our prose"). The book says where each rule differs from PSPP's: a new paragraph and a second table in Appendix D, one sentence in each of Chapters 3, 14 and 15 and in Appendix A, and the Preface's sentence on Appendix D. These are items 12 to 18 of `editorial/integration/Next_draft_corrections_Part_I_v2.md` in the private repository, for the next draft. Appendix D's title, "Where and why the textbooks differ," is Roger's to keep or change.
3. *(Withdrawn by Roger's decision of 07:11: AnovaLab keeps its Brown-Forsythe form, as point 2 says.)*
4. **A table of words for the book**, the one in section 4.3 made complete for every program, rather than renaming the programs' screens. The textbooks that Section I accompanies use the programs' words. The book's Software Laboratory can show the SPSS and PSPP words beside them.
5. **The second batch of comparisons with PSPP** is done (section 4.1). Section 4.4 lists what is left. ChatGPT's laboratory chapters should read section 4 before they print SPSS or PSPP output.

## 7. The files

Everything is in [`T-003/`](T-003/) beside this report:

| File | What it is |
| --- | --- |
| `inventory_v1.py` | reads every program and the repository's records and writes `inventory.csv` and `inventory.json` |
| `inventory.csv` | one row for each of the 68 programs |
| `pspp_compare_v1.py` | version 1's comparison: PSPP and five programs in the harness |
| `pspp_compare_v2.py`, `pspp_compare_v2_output.md`, `pspp2/` | version 2's comparison, both batches: PSPP and seven programs, the table of section 4.1 |
| `pspp_compare_output.md` | its table, as section 4.1 shows it |
| `pspp/` | PSPP's syntax files and its output, as CSV |
| `make_report_v1.py` | writes the table of section 3 from `inventory.json` |
| `unresolved.txt` | the open items of each program's newest change note |

To run them again: `python3 inventory_v1.py REPO OUT`, then `python3 make_report_v1.py OUT/inventory.json`, and `python3 pspp_compare_v2.py REPO OUT`. The last needs GNU PSPP (`apt-get install pspp`), SciPy, and the hp-prime-kit at `$HPKIT`.
