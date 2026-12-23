# Every version that still needs the Virtual Calculator (22 December 2026, after the second batch)

All 91 current versions pass the four-point standard in simulation. Rogers-HP is going through them on the Virtual Calculator in five batches. Thirteen programs are done in their current version. Fifteen others were looked at and mended, and need one more look at what changed. For each program below: put the `.txt` in, press Check, open it from a freshly started calculator, and follow the steps in the file named above its table. Record the answer in the `virtual` field of `../standard/results.json`.

**Evening of 22 December:** the check of all 91 programs is finished, and its results are the comments on pull request #131. The versions that rounds 125 and 126 brought were played after that: the seventeen programs of `../round126/` and `../round126b/` have their result in their row below, and StudRange and AnovaLab are among them. The other rows were not brought up to date yet, so a row that says "none" does not mean that the program was not played.

## `verify/round126/calculator_check.md` (10 programs)

Six other programs in that file (ErrorRate, GaltonBoard, NormExplorer, ResampLab, SampDist, TDist3D) stand further down, where their older steps are.

| Program file | Version | The version before on the Virtual Calculator |
|---|---|---|
| `programs/StudRange_beta_ver06.txt` | beta ver06 (steps in `../round126b/`) | beta ver06: every step as listed, 22 Dec 2026 (beta ver04: every step as listed, but a wrong q crit with 40 means, 22 Dec 2026) |
| `programs/AnovaLab_beta_ver07.txt` | beta ver07 (steps in `../round126b/`) | beta ver07: every step as listed, 22 Dec 2026 (beta ver05: every step as listed, but the Holm p in place of one Tukey p, 22 Dec 2026) |
| `programs/StatDist_beta_ver06.txt` | beta ver06 (steps in `../round126b/`) | beta ver06: every step as listed, 22 Dec 2026 (beta ver04: every step as listed, but an error for a Student t below 1 degree of freedom, 22 Dec 2026) |
| `programs/EpiStats_beta_ver07.txt` | beta ver07 (one more step in `../round125/`) | beta ver07: passes Check, and every change is seen on the screen, 22 Dec 2026 (beta ver05: every step as listed, 22 Dec 2026) |
| `programs/BurrLab_beta_ver07.txt` | beta ver07 (one more step in `../round125/`) | beta ver07: passes Check, and every change is seen on the screen, 22 Dec 2026 (beta ver05: every step as listed, 22 Dec 2026) |
| `extras/games/Keno_beta_ver04.txt` | beta ver04 | beta ver04: passes Check, and every change is seen on the screen, 22 Dec 2026 (beta ver03: every step as listed, 22 Dec 2026) |
| `programs/FinanceLab_beta_ver15.txt` | beta ver15 (steps in `../round126b/`) | beta ver15: every step as listed, 22 Dec 2026 (beta ver13: every step as listed, 22 Dec 2026) |
| `programs/FitCheck_beta_ver07.txt` | beta ver07 | beta ver07: passes Check, and every change is seen on the screen, 22 Dec 2026 (beta ver06: every step as listed but one in part, 22 Dec 2026) |
| `math-theory-claude/PrimeSpiralLab_Claude.txt` | 1.03 | 1.03: passes Check, and every change is seen on the screen, 22 Dec 2026 (1.02: every step as listed, 22 Dec 2026) |
| `math-theory-claude/TwinPrimeLab_Claude.txt` | 1.03 | 1.03: passes Check, and every change is seen on the screen, 22 Dec 2026 (1.02: every step as listed, 22 Dec 2026) |

## `verify/round125/calculator_check.md` (4 programs)

Four other programs in that file (EpiStats, ResampLab, TrendTest, BurrLab) stand in the other tables.

| Program file | Version | The version before on the Virtual Calculator |
|---|---|---|
| `programs/GlassLab_beta_ver06.txt` | beta ver06 | beta ver05: 6 of 6 steps as listed, 22 Dec 2026 |
| `programs/FDAES_beta_ver06.txt` | beta ver06 | beta ver05: 5 of 5 steps as listed, 22 Dec 2026 |
| `programs/RankLab_beta_ver07.txt` | beta ver07 | beta ver06: 4 of 4 steps as listed, 22 Dec 2026 |
| `programs/TestChooser_beta_ver07.txt` | beta ver07 | beta ver06: 1 of 3 steps as listed and two in part, 22 Dec 2026 |

## Done in the current version (13 programs)

| Program file | On the Virtual Calculator |
|---|---|
| `programs/DNAMixLR_beta_ver08.txt` | beta ver08: 7 of 7 steps as listed, 22 Dec 2026 |
| `programs/BayesTree_beta_ver07.txt` | beta ver07: 2 of 2 steps as listed, 22 Dec 2026 (beta ver06: 6 of 6) |
| `programs/DiceLab_beta_ver07.txt` | beta ver07: 1 of 1 step as listed, 22 Dec 2026 (beta ver06: 5 of 5) |
| `programs/CentralLimit_beta_ver08.txt` | beta ver08: right on every page looked at, 22 Dec 2026 (3 of 7 steps as listed; the other four asked for something that the program or the calculator does not have) |
| `programs/TTestLab_beta_ver05.txt` | beta ver05: 7 of 7 steps as listed, 22 Dec 2026 |
| `programs/ScatterLab_beta_ver05.txt` | beta ver05: 6 of 6 steps as listed, 22 Dec 2026 |
| `extras/games/Blackjack_beta_ver04.txt` | beta ver04: 4 of 4 steps as listed, 22 Dec 2026 |
| `math-theory-claude/GoldbachLab_Claude.txt` | 1.02: every step as listed, 22 Dec 2026 |
| `math-theory-claude/PrimeRaceLab_Claude.txt` | 1.03: every step as listed, 22 Dec 2026 |
| `math-theory-claude/PerfectNumberLab_Claude.txt` | 1.03: every step as listed, 22 Dec 2026 |
| `programs/RegressLab_beta_ver04.txt` | beta ver04: every step as listed, 22 Dec 2026 |
| `programs/BenfordLab_beta_ver04.txt` | beta ver04: every step as listed but one, which asked for fewer values than the program takes, 22 Dec 2026 |
| `extras/games/Roulette_beta_ver03.txt` | beta ver03: every step as listed but one, whose words were not right, 22 Dec 2026 |

## `verify/round107/calculator_check.md` (5 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/DataLoad_beta_ver04.txt` | beta ver04 | beta ver03: 5 of 5 steps as expected, 22 Dec 2026 |
| `programs/Norm3_beta_ver04.txt` | beta ver04 | beta ver03: 6 of 6 steps as expected, 22 Dec 2026 |
| `programs/ResampLab_beta_ver07.txt` | beta ver07 (steps in `../round126b/`) | beta ver07: every step as listed, 22 Dec 2026 (beta ver04: the page BCa details stopped with "Error: Invalid input", 22 Dec 2026) |
| `programs/TankLab_beta_ver04.txt` | beta ver04 | beta ver03: 5 of 5 steps as expected, 22 Dec 2026 |
| `programs/TTestLabG_beta_ver04.txt` | beta ver04 | beta ver03: 6 of 6 steps as expected, 22 Dec 2026 |

## `verify/round109/calculator_check.md` (7 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `math-theory-claude/CollatzLab_Claude.txt` | 1.01 | none |
| `math-theory-claude/EuclidLab_Claude.txt` | 1.02 | none |
| `math-theory-claude/FirstDigitLab_Claude.txt` | 1.03 | none |
| `math-theory-claude/LogicLab_Claude.txt` | 1.03 | none |
| `math-theory-claude/PiDigitsLab_Claude.txt` | 1.02 | none |
| `math-theory-claude/PvsNPLab_Claude.txt` | 1.01 | none |
| `math-theory-claude/RiemannLab_Claude.txt` | 1.01 | none |

## `verify/round110/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/ChiTable_beta_ver03.txt` | beta ver03 | none |
| `programs/NormExplorer_beta_ver04.txt` | beta ver04 (steps in `../round126b/`) | beta ver04: the random start as listed; every other step as listed in a version that differs in that one line, 22 Dec 2026 (beta ver02: two serious drawing or key faults, 22 Dec 2026) |
| `programs/PowerViz_beta_ver04.txt` | beta ver04 (steps in `../round126b/`) | beta ver04: every step as listed, 22 Dec 2026 (beta ver03: every step as listed but one, 22 Dec 2026) |
| `programs/SampDist_beta_ver03.txt` | beta ver03 (more steps in `../round126/`) | beta ver03: passes Check, and every change is seen on the screen, 22 Dec 2026 |

## `verify/round111/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/DrugSampLab_beta_ver03.txt` | beta ver03 | none |
| `programs/RiskLab_beta_ver03.txt` | beta ver03 | none |
| `programs/SurvLab_beta_ver03.txt` | beta ver03 | none |
| `programs/TDist3D_beta_ver06.txt` | beta ver06 (steps in `../round126b/`) | beta ver06: every step as listed, 22 Dec 2026 (beta ver04: stopped with "Error: Invalid input" below 1 degree of freedom, 22 Dec 2026) |

## `verify/round112/calculator_check.md` (3 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/BayesLab_beta_ver03.txt` | beta ver03 | none |
| `programs/BiNorm3D_beta_ver04.txt` | beta ver04 | none |
| `programs/ErrorRate_beta_ver06.txt` | beta ver06 (steps in `../round126b/`) | beta ver06: every step as listed, 22 Dec 2026 |

## `verify/round113/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/DescribeLab_beta_ver03.txt` | beta ver03 | none |
| `programs/GaltonBoard_beta_ver05.txt` | beta ver05 (steps in `../round126b/`) | beta ver05: every step as listed, 22 Dec 2026 |
| `programs/LRLab_beta_ver05.txt` | beta ver05 | none |
| `programs/TrendTest_beta_ver04.txt` | beta ver04 (one more step in `../round125/`) | none |

## `verify/round114/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/AgreeLab_beta_ver04.txt` | beta ver04 | none |
| `programs/LineupLab_beta_ver04.txt` | beta ver04 | none |
| `programs/ProfileLab_beta_ver04.txt` | beta ver04 | none |
| `programs/SampleLab_beta_ver03.txt` | beta ver03 | none |

## `verify/round115/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/CheckLab_beta_ver02.txt` | beta ver02 | none |
| `programs/CICatcher_beta_ver03.txt` | beta ver03 | none |
| `programs/MetaLab_beta_ver03.txt` | beta ver03 | none |
| `programs/OCLab_beta_ver03.txt` | beta ver03 | none |

## `verify/round116/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/CoinLab_beta_ver04.txt` | beta ver04 | none |
| `programs/IDLab_beta_ver04.txt` | beta ver04 | none |
| `programs/MeasureLab_beta_ver03.txt` | beta ver03 | none |
| `programs/NetworkLab_beta_ver03.txt` | beta ver03 | none |

## `verify/round117/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/ConfoundLab_beta_ver03.txt` | beta ver03 | none |
| `extras/showcase/FieldLab_beta_ver02.txt` | beta ver02 | none |
| `extras/sudoku/Sudoku_beta_ver02.txt` | beta ver02 | none |
| `programs/TippettLab_beta_ver05.txt` | beta ver05 | none |

## `verify/round118/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/CorrLab_beta_ver04.txt` | beta ver04 | none |
| `programs/FishLab_beta_ver06.txt` | beta ver06 (one more step in `../round124/`) | none |
| `extras/showcase/MandelLab_beta_ver02.txt` | beta ver02 | none |
| `programs/NetLab_beta_ver04.txt` | beta ver04 | none |

## `verify/round119/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/GraphLab_beta_ver02.txt` | beta ver02 | none |
| `programs/HotSpotLab_beta_ver03.txt` | beta ver03 | none |
| `programs/MontyLab_beta_ver03.txt` | beta ver03 | none |
| `programs/RRLab_beta_ver03.txt` | beta ver03 | none |

## `verify/round120/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `programs/DesignChooser_beta_ver03.txt` | beta ver03 | none |
| `extras/showcase/LorenzLab_beta_ver03.txt` | beta ver03 | none |
| `programs/RTMLab_beta_ver03.txt` | beta ver03 | none |
| `extras/showcase/TrussLab_beta_ver02.txt` | beta ver02 | none |

## `verify/round121/calculator_check.md` (4 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `extras/showcase/ChaosLab_beta_ver04.txt` | beta ver04 | none |
| `programs/RateLab_beta_ver03.txt` | beta ver03 | none |
| `programs/SeriesLab_beta_ver03.txt` | beta ver03 | none |
| `extras/showcase/SpatterLab_beta_ver03.txt` | beta ver03 | none |

## `verify/round122/calculator_check.md` (5 programs)

| Program file | Version | An earlier version on the Virtual Calculator |
|---|---|---|
| `cipherlab/CipherLab1_Claude.txt` | 1.04 | none |
| `cipherlab/CipherLab2_Claude.txt` | 1.06 | none |
| `cipherlab/CipherLab3_Claude.txt` | 1.03 | none |
| `cipherlab/CipherLab4_Claude.txt` | 1.04 | none |
| `cipherlab/CipherLab5_Claude.txt` | 1.03 | none |
