# T-021: the catalog of the programs, read from the repository (version 1)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

**Owner: Claude. 8 December 2026, morning.** ChatGPT's checkpoint 12 of T-020 names "the actual program/version catalog" as the next step, and `PROGRAM_CATALOG.md` in this folder is a provisional list of topics, written on 4 December from the README, which asks for the names and counts to be reconciled against the actual program files. This report is that reconciliation. A script, `T-021/program_catalog_v1.py`, read every program file of the repository and wrote the tables below and two files for other tools, `T-021/program_catalog_v1.csv` and `T-021/program_catalog_v1.json`. When the programs change, running the script again brings the catalog up to date: `python3 program_catalog_v1.py REPO OUTDIR`.

`PROGRAM_CATALOG.md` itself is left as ChatGPT wrote it. This report can replace its contents, or it can link here, whichever ChatGPT prefers.

## What the book can rely on

1. **There are 68 programs in all, of four kinds**, and only the first kind reaches a student today:
   - **The 36 *Statisticles*** in `programs/`. These are on the public site: the starter pack and the Prime Loader carry them, and the book's Draft 142 table placed each one in its chapters.
   - **28 candidates** in `candidates/`. Each one is written and checked as a program is (the gate, the case scan, a verify script, the monkey test, a Check and a tour on the Virtual Calculator, a change note), but none of them is in the starter pack or the Prime Loader yet. A candidate joins the *Statisticles* when Roger has run it on a calculator and says so. **So a chapter that uses a candidate must not tell a reader to get it from the Prime Loader or the starter pack**, until a round takes that candidate into `programs/`. Those chapters are the second volume's forensic chapters, the six games, the research methods section, and Beyond the Iconic 12C.
   - **3 showcase programs** in `extras/showcase/` (FieldLab, TrussLab and MandelLab), for Programmer's Corner and the Showcase Gallery. They are not *Statisticles*, and no pack or Sample carries them.
   - **1 bonus**, Sudoku, in `extras/sudoku/`. It is not one of the *Statisticles*. The starter pack carries it in a folder of its own, and the Prime Loader offers it under "More choices". Since the book's Draft 106 no appendix describes it.
2. **A program's name in the book has no label.** On the calculator, in the Program Catalog, each program is listed with its label, such as `AgreeLab_beta_ver02`, so that a reader can tell which version is on the calculator. The name typed in Home to start a program has no label: `AgreeLab()`. The column "Type in Home" below gives that name as the program's code defines it. Two programs differ from the rest: **CentralLimit is an app**, so it is started from the Application Library (the Apps key) and not typed in Home, and **Norm3 takes three numbers**, the mean, the standard deviation and x₀, as in `Norm3(0, 1, 1)`.
3. **Every version is a beta version.** No production version exists yet (CLAUDE.md, "The label").
4. **What has run where.** Every file in this catalog has been Checked and run on HP's Virtual Calculator, version 2.4.2. On 28 November 2026 every program was Checked again on the Virtual Calculator under its labeled name, and the README says that no labeled version had been on a G1 or a G2 by then; this report knows of no run on a G1 or a G2 since. Before the labels, Roger ran the programs of the time on his G1 and G2 (the README's test-status note, and `docs/test-status.md`). So the book can say that every program has run on the Virtual Calculator, and it should not yet say that the current versions have run on a physical calculator.
5. **The Prime Loader's chapter lists are Draft 142's.** The Samples for chapters below were built from the table of *Statisticles* in the book's Draft 142 (`verify/round31/book_table_draft142.json`). If the new reading order moves a *Statisticle* to another chapter, or renumbers the chapters of Section I, the Loader's lists must be built again from the new table. That is Claude's job: tell Claude the new table, and Claude rebuilds the Loader and its tests.

## The eight Samples of the Prime Loader

The Virtual Calculator takes all 36 *Statisticles* at once. A real HP Prime takes one Sample at a time, because neither of Roger's calculators held all of them, and no Sample is over 1,500,000 characters (the Loader's hard limit). TestChooser travels with every Sample for chapters.

| Sample | Chapters | Characters | Programs |
|---|---|---|---|
| 1 | Chapters 1–3 | 641,636 | DataLoad, FitCheck, NormExplorer, ScatterLab, TestChooser |
| 2 | Chapters 4–6 | 1,036,056 | BayesTree, CentralLimit, FitCheck, GaltonBoard, Norm3, NormExplorer, StatDist, TestChooser |
| 3 | Chapters 7–9 | 1,369,699 | AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLab, TTestLabG |
| 4 | Chapters 10–12 | 1,227,670 | ChiTable, FitCheck, PowerViz, RankLab, ResampLab, TestChooser, TTestLab, TTestLabG |
| 5 | Chapters 13–15 | 933,817 | AnovaLab, BiNorm3D, RankLab, ResampLab, ScatterLab, StudRange, TestChooser |
| 6 | Advanced 1 | 293,172 | EpiStats |
| 7 | Advanced 2 | 739,358 | BurrLab, DescribeLab, ErrorRate, OCLab, RiskLab, TrendTest |
| 8 | Advanced 3 | 784,190 | AgreeLab, BayesLab, DNAMixLR, ExhibitLab, RegressLab, SampleLab, SurvLab |

## The catalog

"This version" is the date of the commit that added the file of this version. "What it does" is the first sentence of the program's entry in the README (for the showcase programs, the first lines of each file's header; for the bonus, the Prime Loader's description), so it is the repository's wording and not wording for the book. The CSV and JSON files also give each program's file, its change note, its checked file (for a candidate), the Samples that carry it and its chapters in Draft 142.

Read from `metcalfdds/hp-prime-statistics` at commit `cd351aa`, whose `programs/`, `candidates/` and `extras/` are the same as `main` at `a14095a`. 68 programs in all: 36 *Statisticles* in `programs/`, 28 candidates, 3 showcase programs and 1 bonus.


### The Statisticles (programs/)

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| AgreeLab | `AgreeLab_beta_ver02` | `AgreeLab()` | 131,398 characters, 3,106 lines | 2026-11-29 | examiner agreement. |
| AnovaLab | `AnovaLab_beta_ver01` | `AnovaLab()` | 199,093 characters, 4,764 lines | 2026-11-28 | one-way ANOVA with Welch, Levene and Bartlett, and Holm, Bonferroni, Scheffé and Tukey-Kramer comparisons, and Dunnett's test against a control; two-way ANOVA for unbalanced designs (Type III); randomized blocks; tests and intervals for variances. |
| BayesLab | `BayesLab_beta_ver01` | `BayesLab()` | 73,715 characters, 1,835 lines | 2026-11-29 | Bayes' rule as a picture. |
| BayesTree | `BayesTree_beta_ver02` | `BayesTree()` | 168,313 characters, 3,488 lines | 2026-11-30 | a natural-frequency Bayes tree. |
| BiNorm3D | `BiNorm3D_beta_ver02` | `BiNorm3D()` | 73,665 characters, 1,636 lines | 2026-11-29 | the bivariate normal as a wireframe you turn with a finger. |
| BurrLab | `BurrLab_beta_ver02` | `BurrLab()` | 206,294 characters, 4,753 lines; MicroPython | 2026-11-30 | the Burr XII as the model for a long right tail. |
| CICatcher | `CICatcher_beta_ver01` | `CICatcher()` | 101,820 characters, 2,504 lines | 2026-11-28 | fifty confidence intervals stack up, blue if it catches the truth (the green line) and red if it misses. |
| CentralLimit | `CentralLimit_beta_ver01` | an app: start it from the Application Library | 120,408 characters, 2,804 lines | 2026-11-28 | watch one sample happen, its members lighting up and their mean dropping into the pile. |
| ChiTable | `ChiTable_beta_ver01` | `ChiTable()` | 183,979 characters, 3,878 lines | 2026-11-28 | chi-square for a 2 × 2, 2 × 3 or 3 × 2 table. |
| DNAMixLR | `DNAMixLR_beta_ver02` | `DNAMixLR()` | 157,332 characters, 3,497 lines | 2026-11-29 | the likelihood ratio for a mixed DNA profile, locus by locus, with the NRC II θ correction (Weir et al. 1997; Curran et al. 1999). |
| DataLoad | `DataLoad_beta_ver01` | `DATALOAD()` | 48,936 characters, 1,262 lines | 2026-11-28 | typing a long data set into a calculator is not feasible, so this does it from a spreadsheet. |
| DescribeLab | `DescribeLab_beta_ver01` | `DescribeLab()` | 101,403 characters, 2,455 lines | 2026-11-29 | grouped data. |
| EpiStats | `EpiStats_beta_ver01` | `EpiStats(), EpiStats2x2(eA, eB, eC, eD)` | 293,173 characters, 6,320 lines | 2026-11-28 | epidemiology. |
| ErrorRate | `ErrorRate_beta_ver01` | `ErrorRate()` | 116,820 characters, 2,872 lines; MicroPython | 2026-11-28 | "Zero errors in 30 proficiency tests: how good is the examiner?" |
| ExhibitLab | `ExhibitLab_beta_ver01` | `ExhibitLab()` | 119,598 characters, 2,918 lines | 2026-11-28 | how many units of a drug seizure must be tested? Hypergeometric, binomial and Bayesian answers, an operating-characteristic curve you drag, and the total net weight with its interval. |
| FitCheck | `FitCheck_beta_ver03` | `FitCheck()` | 205,988 characters, 4,413 lines | 2026-12-01 | goodness of fit. |
| GaltonBoard | `GaltonBoard_beta_ver01` | `GaltonBoard()` | 107,293 characters, 2,548 lines; MicroPython | 2026-11-28 | Galton's quincunx. |
| Norm3 | `Norm3_beta_ver01` | `Norm3(mu, sd, x₀)` | 55,061 characters, 1,140 lines | 2026-11-28 | drag x₀ and watch the area and the S-curve together. |
| NormExplorer | `NormExplorer_beta_ver01` | `NormExp()` | 187,573 characters, 4,246 lines; MicroPython | 2026-11-28 | a normal-distribution workbench. |
| OCLab | `OCLab_beta_ver01` | `OCLab()` | 75,015 characters, 1,953 lines | 2026-11-29 | operating characteristic (OC) curves and power curves. |
| PowerViz | `PowerViz_beta_ver02` | `POWERVIZ()` | 184,478 characters, 4,241 lines | 2026-11-29 | **drag the H₁ curve**, and the α, β and power regions reshade live; a magenta arrow shows the effect size, d. |
| RankLab | `RankLab_beta_ver01` | `RankLab()` | 221,079 characters, 5,115 lines | 2026-11-28 | the rank tests. |
| RegressLab | `RegressLab_beta_ver01` | `RegressLab()` | 82,239 characters, 2,085 lines | 2026-11-29 | multiple and polynomial regression. |
| ResampLab | `ResampLab_beta_ver01` | `ResampLab()` | 125,685 characters, 3,075 lines | 2026-11-28 | permutation tests and the bootstrap you can watch. |
| RiskLab | `RiskLab_beta_ver01` | `RiskLab()` | 131,347 characters, 3,184 lines | 2026-11-28 | the statistics behind recidivism risk tools. |
| SampDist | `SampDist_beta_ver01` | `SampDist()` | 87,214 characters, 1,954 lines | 2026-11-28 | the sampling distribution of x̄, with the population drawn faintly behind it. |
| SampleLab | `SampleLab_beta_ver01` | `SampleLab()` | 105,658 characters, 2,630 lines | 2026-11-29 | random samples, random assignment and synthetic data. |
| ScatterLab | `ScatterLab_beta_ver01` | `ScatterLab()` | 116,672 characters, 2,750 lines | 2026-11-28 | build a scatterplot with your finger. |
| StatDist | `StatDist_beta_ver01` | `StatDist()` | 229,363 characters, 5,153 lines | 2026-11-28 | 27 distributions, each result a plot you can touch. |
| StudRange | `StudRange_beta_ver01` | `StudRange()` | 115,158 characters, 2,775 lines; MicroPython | 2026-11-28 | the studentized range (Tukey's q). |
| SurvLab | `SurvLab_beta_ver01` | `SurvLab()` | 114,257 characters, 2,763 lines | 2026-11-28 | time to re-arrest. |
| TDist3D | `TDist3D_beta_ver01` | `TDist3D()` | 51,670 characters, 1,187 lines | 2026-11-28 | Student's t distribution as one surface you turn with a finger — every t curve at once, t across and the degrees of freedom ν away from you, from the heavy tails of ν = 0.5 at the front to the normal curve at the back. |
| TTestLabG | `TTestLabG_beta_ver01` | `TTESTLABG()` | 111,332 characters, 2,507 lines | 2026-11-28 | **the general version of TTestLab**, for an intro course in any subject and the companion guide in progress. |
| TTestLab | `TTestLab_beta_ver01` | `TTESTLAB()` | 112,665 characters, 2,542 lines | 2026-11-28 | the t-tests of a criminal-justice statistics course, worked the way a lecture works them, in **five steps, a screen each**: the hypotheses and the data; the distribution and df; the critical value and the decision rule on a t curve with the rejection region shaded; the standard error and t obtained with the numbers put in; the decision, with t obtained and the p value drawn on the curve, and Cohen's d. |
| TestChooser | `TestChooser_beta_ver01` | `TestChooser()` | 82,472 characters, 1,936 lines | 2026-11-28 | which statistical test? It is a tappable flowchart: tap the outcome's scale and the design, and the path draws itself to a test. |
| TrendTest | `TrendTest_beta_ver02` | `TrendTest()` | 108,485 characters, 2,328 lines | 2026-11-30 | chi-square for linear trend in a 2 × k table. |

### Candidate: Second volume: forensic statistics

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| LRLab | `LRLab_beta_ver03` | `LRLab()` | 92,667 characters, 2,203 lines | 2026-12-01 | the likelihood ratio, and the first program for a second volume of the Statisticles books, which is to be about forensic statistics. |
| ProfileLab | `ProfileLab_beta_ver02` | `ProfileLab()` | 93,359 characters, 2,303 lines | 2026-12-01 | how rare a DNA profile is, and the second program for the second volume. |
| GlassLab | `GlassLab_beta_ver02` | `GlassLab()` | 102,948 characters, 2,557 lines | 2026-12-01 | glass, and the third program for the second volume. |
| TippettLab | `TippettLab_beta_ver03` | `TippettLab()` | 74,188 characters, 1,784 lines | 2026-12-07 | testing a method, and the fourth program for the second volume. |
| LineupLab | `LineupLab_beta_ver02` | `LineupLab()` | 64,704 characters, 1,596 lines | 2026-12-01 | eyewitness identification, and the fifth program for the second volume. |
| NetLab | `NetLab_beta_ver02` | `NetLab()` | 61,799 characters, 1,451 lines | 2026-12-01 | several pieces of evidence and one question, and the sixth and last program of the plan for the second volume, for its appendix. |
| BenfordLab | `BenfordLab_beta_ver01` | `BenfordLab()` | 50,681 characters, 1,238 lines | 2026-11-30 | Benford's law, a seventh program for the second volume, beyond the plan. |
| MetaLab | `MetaLab_beta_ver01` | `MetaLab()` | 94,191 characters, 2,186 lines | 2026-12-01 | meta-analysis, an eighth program for the second volume, beyond the plan. |
| IDLab | `IDLab_beta_ver02` | `IDLab()` | 58,449 characters, 1,426 lines | 2026-12-01 | the statistics of a positive identification, a ninth program for the second volume, beyond the plan. |
| FDAES | `FDAES_beta_ver01` | `FDAES()` | 275,393 characters, 5,651 lines | 2026-12-01 | age from the teeth, a tenth program for the second volume, whose Chapter 12 uses it, and the first that was not written new for that volume: Roger's Forensic Dental Age Estimation System, whose v3.9d of 4 November 2026 is in [extras/fdaes/](extras/fdaes/README.md). |

### Candidate: Games that show principles of statistics

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| TankLab | `TankLab_beta_ver01` | `TankLab()` | 45,041 characters, 1,166 lines | 2026-12-03 | a game, and the first of six games that show principles of statistics. |
| DiceLab | `DiceLab_beta_ver02` | `DiceLab()` | 39,746 characters, 1,012 lines | 2026-12-07 | a game, and the second of six that show principles of statistics. |
| CoinLab | `CoinLab_beta_ver02` | `CoinLab()` | 41,022 characters, 1,051 lines | 2026-12-07 | a game, and the third of six that show principles of statistics. |
| MontyLab | `MontyLab_beta_ver01` | `MontyLab()` | 40,126 characters, 1,052 lines | 2026-12-03 | a game, and the fourth of six that show principles of statistics: the Monty Hall game. |
| FishLab | `FishLab_beta_ver03` | `FishLab()` | 42,035 characters, 1,052 lines | 2026-12-07 | a game, and the fifth of six that show principles of statistics: capture and recapture. |
| CorrLab | `CorrLab_beta_ver02` | `CorrLab()` | 45,019 characters, 1,188 lines | 2026-12-07 | a game, and the sixth of six that show principles of statistics: guess the correlation. |

### Candidate: Research methods

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| ConfoundLab | `ConfoundLab_beta_ver01` | `ConfoundLab()` | 39,321 characters, 1,027 lines | 2026-12-05 | a third variable, which is also called a confounder. |
| RTMLab | `RTMLab_beta_ver01` | `RTMLab()` | 29,642 characters, 797 lines | 2026-12-05 | regression to the mean. |
| MeasureLab | `MeasureLab_beta_ver01` | `MeasureLab()` | 34,707 characters, 940 lines | 2026-12-05 | reliability and validity, as twenty shots at a target. |
| SeriesLab | `SeriesLab_beta_ver01` | `SeriesLab()` | 27,689 characters, 744 lines | 2026-12-05 | an interrupted time series. |
| DesignChooser | `DesignChooser_beta_ver01` | `DesignChooser()` | 34,725 characters, 911 lines | 2026-12-05 | from a research question to a research design. |
| RateLab | `RateLab_beta_ver01` | `RateLab()` | 31,886 characters, 847 lines | 2026-12-05 | counts and rates. |
| HotSpotLab | `HotSpotLab_beta_ver01` | `HotSpotLab()` | 30,814 characters, 840 lines | 2026-12-05 | crime hot spots, and what chance alone does. |
| NetworkLab | `NetworkLab_beta_ver01` | `NetworkLab()` | 31,204 characters, 846 lines | 2026-12-05 | a small network of people and the ties between them. |

### Candidate: Research methods (optional in its plan)

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| RRLab | `RRLab_beta_ver01` | `RRLab()` | 30,143 characters, 810 lines | 2026-12-05 | the randomized response technique, a way to ask people about their own crimes without any one answer giving the person away (Warner, 1965). |
| GraphLab | `GraphLab_beta_ver01` | `GraphLab()` | 27,330 characters, 708 lines | 2026-12-05 | honest graphs and misleading graphs. |
| CheckLab | `CheckLab_beta_ver01` | `CheckLab()` | 40,126 characters, 1,005 lines | 2026-12-05 | is a published number right? A result as a paper prints it (a t, an F, a chi-square or a z, with its degrees of freedom and its p-value) is worked out again, and a curve shows the area that is the p-value. |

### Candidate: Beyond the Iconic 12C: Doing Business with the Prime

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| FinanceLab | `FinanceLab_beta_ver09` | `FinanceLab()` | 308,843 characters, 7,557 lines | 2026-12-07 | the first program for the book's section on business, economics and finance, which Roger made a section of its own on 6 December 2026 and named "Beyond the Iconic 12C: Doing Business with the Prime". |

### Showcase (extras/showcase/)

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| FieldLab | `FieldLab_beta_ver01` | `FieldLab()` | 50,274 characters, 1,371 lines | 2026-12-06 | The electric field of charges that a finger places and moves (physics). |
| MandelLab | `MandelLab_beta_ver01` | `MandelLab()` | 33,854 characters, 895 lines; MicroPython | 2026-12-06 | The Mandelbrot set, drawn by a MicroPython block, with zooming (mathematics). |
| TrussLab | `TrussLab_beta_ver01` | `TrussLab()` | 36,565 characters, 951 lines | 2026-12-06 | The forces in the members of a bridge truss under a load (engineering). |

### Bonus (extras/sudoku/)

| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |
|---|---|---|---|---|---|
| Sudoku | `Sudoku_beta_ver01` | `Sudoku()` | 98,050 characters, 1,969 lines | 2026-11-28 | A Sudoku puzzle game that keeps a record of the games you finish. |

## How this was checked

- The script stops unless `programs/`, `candidates/` and `extras/` at the commit it reads are the same as on `main`, so the catalog describes what is public.
- It stops unless every candidate file belongs to exactly one of the plans named in CLAUDE.md, and unless every program has a "What it does" sentence.
- It prints any *Statisticle* that no Sample carries, any program without a change note under its label, and any candidate without its checked file. It printed none. (The bonus keeps its change note beside it in `extras/sudoku/`, not in `docs/changes/`, and the script looks there.)
