# Round 135 (23 December 2026): every screen of Volumes I to III read for four questions

Roger asked that the text of the programs be read, so that it is clear in each one **what the program does, what to enter, what comes out, and how to read what comes out**. That is for Volumes I to III; Volume IV is for programmers and gets write-ups of another kind, which this round does not hold (see "Not done in this round").

All 56 programs of the three volumes were read: every text a program can put on the screen, in its source file, with the four questions beside it. A script also listed, for each program, the short forms on its screens that the program never says in words, and each one it listed was looked up in the program before anything was changed.

**27 programs changed and 29 did not. No calculation, key or menu was changed in any program.** The 27 took the next version number.

## What the reading found

**The four questions are answered almost everywhere.** Earlier rounds had already given every program a first activity on its opening page and a first Help page on how to read the result (round 133), and most forms say under each box what it takes. In 54 of the 56 programs nothing was missing on what the program does, what to enter or what comes out.

**What was missing was words.** A screen said "SD", "df", "CI", "CAS", "ROC" or "MGF" and the program never said what the letters stand for. A student who meets "df = 29" on a result page and has not yet had the chapter cannot look it up on the calculator. This was so in 26 of the 27 programs that changed.

**Five findings that need a line of their own:**

1. **Norm3** named its three numbers only by their symbols. The opening page said "Enter Norm3(100,15,115)" and never that the three are the mean, the standard deviation and the score where the area is cut.
2. **DiceLab's** game page gave half of a rule: "a right call wins 50". That a wrong call costs 50 stood only in Help.
3. **BayesTree's** Diagnostics page named six numbers (balanced accuracy, NND, diagnostic OR, F1, MCC, Cohen κ) with no word on what each measures.
4. **AgreeLab** uses "MS" for two things: multiple sclerosis in its examples ("MS diagnosis: Winnipeg") and mean square on the ICC page. Neither was said.
5. **FinanceLab's** Cash flows page shows NPV, NUS, NFV and IRR% and its Help said what each does, but not what the letters stand for.

**The 29 programs that were clear as they were:** BenfordLab, CheckLab, CoinLab, ConfoundLab, CorrLab, DescribeLab, DesignChooser, DrugSampLab, FishLab, GlassLab, GraphLab, HotSpotLab, IDLab, LineupLab, LRLab, MeasureLab, MetaLab, MontyLab, NetLab, NetworkLab, ProfileLab, RateLab, RRLab, RTMLab, SampDist, SampleLab, SeriesLab, TankLab and TippettLab. Most of them have a page of their own for the words, or say each word where they first use it. DescribeLab is the model: every word on its screens is said on the screen.

## How it was mended

**A part that begins "Words:" on the first page of Help, in 22 programs.** Round 133 gave every program the page "Help: reading the result" with ChatGPT's sentences. That page holds nine lines, and ChatGPT's sentences take four or five of them. The new lines stand under ChatGPT's sentences, which are as they were, to the letter. Where the page has room, an empty line stands between. `build.py` stops if a page would need a tenth line or a line would be wider than the page's 292 pixels, and three first drafts were shortened for that.

**A line or two changed or added, in 6 programs** (BayesTree, CentralLimit, DataLoad, DiceLab, FinanceLab, TDist3D), where the program has no such page or the word is said in one place. Each new line was measured in the calculator's font against the width that the old line had to keep.

**One sentence on Norm3's opening page,** under the first activity.

## Every new and changed sentence, by program

For ChatGPT's review: the wording of the screens is ChatGPT's lane, and Roger asked for this reading directly. Where ChatGPT wants other words, those win, and `words.json` is the one file to change (then `build.py`).

### Volume I

**AnovaLab** (beta ver10, was beta ver09)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. SE = standard error. CI = confidence interval. MS = mean square: a sum of squares (SS) divided by its degrees of freedom (df). SST, SSTr, SSE = the total, treatment and error sums of squares."

**BayesTree** (beta ver09, was beta ver08)

- On "Help: reading the result", under ChatGPT's sentences: "Words: PPV, NPV = positive and negative predictive value. LR = likelihood ratio. ROC = receiver operating characteristic. AUC = area under the ROC curve. CAS = computer algebra system."
- A line that read `"balanced accuracy" + bt_Eq(bt_Cm(bt_fmtp(bacc,3)))` now reads `"balanced accuracy" + bt_Eq(bt_Cm(bt_fmtp(bacc,3))) + "   (the mean of sens and spec)"`
- A line that read `"NND = " + bt_Cm(sNND) + "   (1/J)"` now reads `"NND (number needed to diagnose, 1/J) = " + bt_Cm(sNND)`
- A line that read `"diagnostic OR" + bt_Cm(bt_Eq(sDOR))` now reads `"diagnostic odds ratio" + bt_Cm(bt_Eq(sDOR))`
- A line that read `"F1" + bt_Eq(bt_Cm(bt_fmtp(f1,3)))` now reads `"F1" + bt_Eq(bt_Cm(bt_fmtp(f1,3))) + "   (harmonic mean of PPV and sens)"`
- A line that read `"MCC" + bt_Eq(bt_Cm(bt_fmtp(mcc,3)))` now reads `"MCC (Matthews correlation coefficient)" + bt_Eq(bt_Cm(bt_fmtp(mcc,3)))`
- A line that read `"Cohen κ" + bt_Cm(bt_Eq(sKap))` now reads `"Cohen κ" + bt_Cm(bt_Eq(sKap)) + "   (agreement beyond chance)"`

**CentralLimit** (beta ver10, was beta ver09)

- A line that read `"σ/SD: how many times narrower the spread of the means is; it is"` now reads `"σ/SD: how many times narrower the means spread; near √n after"`
- A line that read `"  close to √n after many samples, so every n offered is a square."` now reads `"  many samples, so each n is a square. SD = standard deviation."`
- A line that read `"Menu (or Enter): settings, the CAS pages, Help."` now reads `"Menu (or Enter): settings, the CAS (computer algebra) pages, Help."`
- A line that read `"Menu, Why the bell?: coin flips, cosh(t/√n)^n"` now reads `"Menu, Why the bell?: coin flips, cosh(t/√n)^n, and its limit"`
- A line that read `"  and its limit e^(t²/2), the bell's MGF."` now reads `"  e^(t²/2), the bell's MGF (moment generating function)."`

**ChiTable** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: df = degrees of freedom. CI = confidence interval. CAS = the calculator's computer algebra system, which gives exact answers."

**CICatcher** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. CAS = the calculator's computer algebra system, which gives exact answers."

**DataLoad** (beta ver06, was beta ver05)

- A line that read `"(odd n: median left out). The SD s divides by (n - 1)."` now reads `"(odd n: median left out). Standard deviation s divides by (n - 1)."`

**DiceLab** (beta ver09, was beta ver08)

- A line that read `"Ten rolls cost 1 point; a right call wins 50."` now reads `"10 rolls cost 1 point. A right call wins 50; a wrong call costs 50."`

**FitCheck** (beta ver10, was beta ver09)

- On "Help: reading the result", under ChatGPT's sentences: "Words: df = degrees of freedom. CDF = cumulative distribution function: the probability of a value at or below x. ECDF = empirical CDF: the proportion of the data at or below x. MAD = mean absolute deviation."

**GaltonBoard** (beta ver07, was beta ver06)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CAS = the calculator's computer algebra system, which gives exact answers. PPL = the Prime's own programming language."

**Norm3** (beta ver06, was beta ver05)

- On the page at the start, under the first activity: "Norm3(μ, σ, x₀) takes three numbers: the mean μ, the standard deviation σ, and the score x₀ that divides the area under the normal curve."
- On "Help: reading the result", under ChatGPT's sentences: "Words: μ = the mean. σ = the standard deviation. x₀ = the value that divides the area. pdf = probability density function: the height of the curve. S-curve = the area at or below each x."

**NormExplorer** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CDF = cumulative distribution function: the probability of a value at or below x. Its graph is the S-curve."

**PowerViz** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SE = standard error. df = degrees of freedom. CAS = the calculator's computer algebra system, which gives exact answers."

**RankLab** (beta ver10, was beta ver09)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. df = degrees of freedom. HL = Hodges-Lehmann. KW = Kruskal-Wallis."

**ResampLab** (beta ver09, was beta ver08)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CI = confidence interval. SE = standard error. SD = standard deviation. BCa = bias-corrected and accelerated: a bootstrap interval corrected for bias and skew."

**ScatterLab** (beta ver07, was beta ver06)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. CAS = the calculator's computer algebra system, which gives exact answers."

**StatDist** (beta ver08, was beta ver07)

- On "Help: reading the result", under ChatGPT's sentences: "Words: PDF = probability density function: the height of a curve. PMF = probability mass function: the probability of one count. CDF = cumulative distribution function: the probability up to x. df = degrees of freedom. CAS = computer algebra system."

**TDist3D** (beta ver08, was beta ver07)

- A line that read `"N(0,1), the z-curve: the normal curve with mean 0 and SD 1."` now reads `"N(0,1), the z-curve: normal, mean 0 and standard deviation 1."`

**TestChooser** (beta ver09, was beta ver08)

- On "Help: reading the result", under ChatGPT's sentences: "Words: df = degrees of freedom. SD = standard deviation. ANOVA = analysis of variance. CLT = central limit theorem. GOF = goodness of fit. HR = hazard ratio. M-W = Mann-Whitney."

**TTestLabG** (beta ver07, was beta ver06)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. df = degrees of freedom. JDCC = Juvenile Defendants in Criminal Courts, the source of the age-at-arrest example."

### Volume II

**AgreeLab** (beta ver07, was beta ver06)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CI = confidence interval. ICC = intraclass correlation. PABAK = prevalence-adjusted, bias-adjusted kappa. df = degrees of freedom. MS = multiple sclerosis in the examples, and mean square on the ICC page."

### Volume III

**DNAMixLR** (beta ver10, was beta ver09)

- On "Help: reading the result", under ChatGPT's sentences: "Words: RMP = random match probability. NRC = the U.S. National Research Council. ENFSI = European Network of Forensic Science Institutes. CAS = the calculator's computer algebra system."

**ErrorRate** (beta ver08, was beta ver07)

- On "Help: reading the result", under ChatGPT's sentences: "Words: PCAST = the President's Council of Advisors on Science and Technology (its 2016 report). CAS = computer algebra system: exact answers. PPL = the Prime's own programming language."

**FDAES** (beta ver08, was beta ver07)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CEJ = cemento-enamel junction, where the crown meets the root. M3 = third molar. ABFO = American Board of Forensic Odontology. SE = standard error."

**FinanceLab** (beta ver17, was beta ver16)

- Two new lines on the Help page "Cash flows help 2/3", in gray: "NPV = net present value. NFV = net future value. NUS = net uniform series. IRR% (next page) = internal rate of return."

**RiskLab** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: ROC = receiver operating characteristic. CI = confidence interval. SE = standard error. df = degrees of freedom. PPV, NPV = positive and negative predictive value. LR test = likelihood-ratio test. IRLS = iteratively reweighted least squares."

**SurvLab** (beta ver06, was beta ver05)

- On "Help: reading the result", under ChatGPT's sentences: "Words: CI = confidence interval. SE = standard error. df = degrees of freedom. G-B = Gehan-Breslow."

**TTestLab** (beta ver08, was beta ver07)

- On "Help: reading the result", under ChatGPT's sentences: "Words: SD = standard deviation. df = degrees of freedom. JDCC = Juvenile Defendants in Criminal Courts, the source of the age-at-arrest example."

## What was left as it was

- **ChatGPT's sentences** on the opening pages and on the first page of Help: not one letter.
- **DiceLab:** ChatGPT's own suggestion for the changed line (in the BUS, 23 December) was "10 rolls cost 1 point. A correct guess earns 50 points." The line now says "A right call wins 50; a wrong call costs 50", because the missing half of the rule was the finding, and "call" is the word DiceLab's Help uses. It is on the list above for ChatGPT.
- **FDAES:** the pages "v3.x CHANGES" end with "NOT YET TESTED ON HARDWARE". They are the history of old versions and read as that.

## Checks

Everything here ran in a simulation on a PC, except the part on the Virtual Calculator.

- **`verify/standard/tests/test_FirstRun.py`:** 1,011 checks on the 100 programs, 0 failed (`test_FirstRun_output.txt`). 38 of them are new in this round: for each of the 27 programs the test opens the changed page and finds every new line on it, in full, inside the screen and on no other text; ChatGPT's sentences are still there above; and the page's last line can still be read.
- **Every saved test,** each as a process of its own: 124 tests, 11,457 checks, 0 failed (`all_tests_output.txt`). Round 134 had 11,419; the 38 more are the new checks.
- **The older tests were changed in four ways,** in 39 files, and no check of a number was changed: the new file names (47 places) and the version that a page shows (13 places), both by `update_tests.py`; the two tests of BayesTree read the six new labels through to the same numbers as before; and round 105's test of TestChooser looked for AnovaLab's file with a pattern that fitted versions 01 to 09 only, and AnovaLab is now ver10.
- **The gate, the case scan and the screen-text check** (`tools/ppl_gate_v1e.py`, `case_scan_v3.py --strict`, `screen_text_v1.py`) on each of the 27 files and on the file it replaces (`static_checks_output.txt`): the gate passes all 27 with no hard error. The new file has no finding that the old one did not have, with one kind of exception: the gate's rough guess of a line's width (the same number of pixels for every character) now names three more lines of CentralLimit and one more of DiceLab, all of them lines that this round changed. Measured in the calculator's font, the changed lines of the two programs are 251 to 300 pixels wide where 308 (DiceLab) or 311 (CentralLimit) fit, and the calculator shows each of them whole.
- **Random use** (`tools/monkey_v1b.py`, 60 sessions of 120 keys and taps for each program, seed 135; `random_use_output.txt`): in all 27 programs the new file and the old one end their 60 sessions the same way, line for line. 16 programs end every session. In the other 11 every stop is one that the PC runner makes: no Giac on this PC for `CAS(...)` (BayesTree, CentralLimit, ChiTable, CICatcher, ErrorRate, GaltonBoard, PowerViz, ScatterLab, StatDist), and lists or columns that DataLoad, GaltonBoard, NormExplorer and ScatterLab write as they are meant to.
- **`tools/current_check_v3.py`:** 0 failed (`../round136/current_check_output.txt`; it also reads the downloads, which round 136 built).
- **The Virtual Calculator** (`calculator_check.md`, `calculator_pages.png`): each program alone on a factory-clean calculator. Check says "No errors in the program" for all 27. Every changed page was opened and read: the 22 first pages of Help, BayesTree's Diagnostics page, CentralLimit's three Help pages, DataLoad's Help 1/4, DiceLab's game page, FinanceLab's Cash flows Help, Norm3's opening page and TDist3D's Help 5/6. All the new words can be read and nothing is cut off. Not tried on a G1 or a G2.

## The files

- `words.json`: every new and changed line, by program.
- `build.py [--dry] [Name ...]`: builds the 27 new versions from the ones round 134 left; `built.json` is what it did to each (lines, measured widths).
- `update_tests.py`, `update_results.py`, `make_notes.py`: the saved tests, `verify/standard/results.json`, and the 27 notes in `docs/changes/`.
- `checks.json`, `calculator.json`: the counts and what the calculator showed, which the notes quote.
- `test_FirstRun_output.txt`, `all_tests_output.txt`, `static_checks_output.txt`, `random_use_output.txt`: what the checks printed.
- `calculator_check.md`, `calculator_pages.png`: the Virtual Calculator.

## Not done in this round

1. **Volume IV.** Roger asked for something else there: for each program a write-up for a programmer (what it does, how its features were built and why, what was learned, how long writing and testing took, and its test programs). That is the next piece of work.
2. **Four short forms found after the programs were built and Checked,** left for the next round that changes these programs: "sd" in StatDist's forms and result lines (8 places; its first Help page is full), "ANOVA" in one line of AgreeLab, "TPR" and "FPR" on the axes of BayesTree's ROC plot, and "CORR" in FinanceLab's forecasting pages (10 places; it is the HP 19BII's own name for the key, and no page says "correlation").
3. **"LS" on two soft keys of ScatterLab** ("Reveal LS", "Hide LS"): a soft key holds six or seven letters, and the program says "least squares" in ten places.
4. **The downloads** hold these 27 versions since round 136, which is in the same pull request.
5. **No G1 and no G2.**
