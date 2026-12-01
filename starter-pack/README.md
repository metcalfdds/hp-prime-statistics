# Starter pack for the Virtual Calculator

*v33, 2026-11-30. Built by `tools/make_starter_pack_v8.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All 36 programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v33.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v33_NOTES.md](../docs/changes/StarterPack_v33_NOTES.md).*

### What you need
- A Windows PC with the HP Prime Virtual Calculator (64-bit). It is a free download from hpcalc.org, which lists Hewlett-Packard as its author. The pack was tested on the Virtual Calculator 2.4.2 (build 2026-09-09), 64-bit.
- The zip, unzipped (right-click it, Extract All).

### Install
1. Start the Virtual Calculator once, then close it (Calculator menu, Exit). That first start makes its folder: `Documents\HP Prime\Calculators\Prime`.
2. If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first, because two copies of one program share the names of their routines, and the calculator gives no warning when it holds both. An older copy is a file with no label in its name, such as `TTestLabG.hpprgm`, or with a lower number in its label, and the folder `CentralLimit.hpappdir`. (The Prime Loader page does this step for you, and keeps the older copies in a backup folder.)
3. Open the unzipped folder `Copy these into Prime` and copy everything in it into that Prime folder. The calculator must be closed while you copy: it reads its folder only when it starts.
4. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs. Each name ends with its label, such as _beta_ver01, which tells you which version you have; the book leaves the label out of every name.

### Run a program
- In the Program Catalog, tap the program, then tap Run. Or type its name in Home (the list below; the name to type has no label) and press Enter. Nothing to check or compile first: every file in this pack was checked on the Virtual Calculator before it was packed.
- If a program ever says Syntax Error, or Run does nothing (a different version of the Virtual Calculator may want to compile it again): tap it, tap Edit, tap Check, tap OK, press Esc, then tap Run. Once is enough.
- CentralLimit_beta_ver01 is an app, built on Statistics 1Var: press Apps, highlight it and tap Start (touching its icon opens its spreadsheet instead). Then press View for its menu.
- BurrLab, ErrorRate, GaltonBoard, NormExplorer and StudRange carry MicroPython. They work the same way: the Virtual Calculator has the calculator's own MicroPython.

### Your own data: DataLoad
- Typing a long data set into a calculator is not feasible. The HP Prime Data Loader, a web page in this repository (its folder `data-loader`), turns columns pasted from Excel, SPSS or a CSV file into the calculator's own matrix file, `M1.hpmat`. Copy it into the Prime folder the same way (calculator closed), then run DataLoad: it puts each column, or each group's scores, into the Statistics 1Var lists D1-D9 (or Statistics 2Var C1-C9) that the other programs read.
- Open the Statistics 1Var app once (Apps) before the first load: its lists do not exist until then.
- If DataLoad says lists after the new ones hold data from before, choose clear. AnovaLab, RankLab and AgreeLab read every list that holds data as one more group (or rater).
- `Sample data (optional)` holds `M1.hpmat`: the Rossi re-arrest data (432 rows x 5 columns: week of first re-arrest, arrest 1/0, financial aid 1/0, age, prior convictions). Copy it too if you want data to try: it becomes the calculator's matrix M1 and replaces what M1 held. Then DataLoad, Scores by group, scores in column 1, groups in column 3, puts the weeks without and with financial aid in D1 and D2, ready for TTestLab.

### Just for fun: the bonus
- The folder `Bonus (optional)` holds `Sudoku_beta_ver01.hpprgm`, a bonus that is not one of the 36 *Statisticles*: Sudoku beta ver01, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver02 | `AgreeLab_beta_ver02` | 3,106 | `AgreeLab` |  | `d138cc0a1780` |
| AnovaLab | beta ver01 | `AnovaLab_beta_ver01` | 4,764 | `AnovaLab` |  | `c8e1c4421e94` |
| BayesLab | beta ver01 | `BayesLab_beta_ver01` | 1,835 | `BayesLab` |  | `004c944851e4` |
| BayesTree | beta ver02 | `BayesTree_beta_ver02` | 3,488 | `BayesTree` |  | `6a1519550d84` |
| BiNorm3D | beta ver02 | `BiNorm3D_beta_ver02` | 1,636 | `BiNorm3D` |  | `da12b90b4b0d` |
| BurrLab | beta ver02 | `BurrLab_beta_ver02` | 4,753 | `BurrLab` | MicroPython | `726f2e7fd0f3` |
| CICatcher | beta ver01 | `CICatcher_beta_ver01` | 2,504 | `CICatcher` |  | `17fb8fac8694` |
| CentralLimit | beta ver01 | `CentralLimit_beta_ver01` | 2,804 | (an app) | app on Statistics 1Var | `5010c4bf6f1e` |
| ChiTable | beta ver01 | `ChiTable_beta_ver01` | 3,878 | `ChiTable` |  | `8a5ed87328de` |
| DNAMixLR | beta ver02 | `DNAMixLR_beta_ver02` | 3,497 | `DNAMixLR` |  | `0eadebab0dae` |
| DataLoad | beta ver01 | `DataLoad_beta_ver01` | 1,262 | `DATALOAD` |  | `cb60e688520f` |
| DescribeLab | beta ver01 | `DescribeLab_beta_ver01` | 2,455 | `DescribeLab` |  | `6e2331e0616c` |
| EpiStats | beta ver01 | `EpiStats_beta_ver01` | 6,320 | `EpiStats` |  | `230ee1153a89` |
| ErrorRate | beta ver01 | `ErrorRate_beta_ver01` | 2,872 | `ErrorRate` | MicroPython | `9875bbaa42f3` |
| ExhibitLab | beta ver01 | `ExhibitLab_beta_ver01` | 2,918 | `ExhibitLab` |  | `f90494d10aeb` |
| FitCheck | beta ver02 | `FitCheck_beta_ver02` | 3,953 | `FitCheck` |  | `081b113bf861` |
| GaltonBoard | beta ver01 | `GaltonBoard_beta_ver01` | 2,548 | `GaltonBoard` | MicroPython | `9be0914dbde8` |
| Norm3 | beta ver01 | `Norm3_beta_ver01` | 1,140 | `Norm3` |  | `f4397cf5504f` |
| NormExplorer | beta ver01 | `NormExplorer_beta_ver01` | 4,246 | `NormExp` | MicroPython | `a42de8c21b3e` |
| OCLab | beta ver01 | `OCLab_beta_ver01` | 1,953 | `OCLab` |  | `fc2543c52bfd` |
| PowerViz | beta ver02 | `PowerViz_beta_ver02` | 4,241 | `POWERVIZ` |  | `3678a9ac3c9a` |
| RankLab | beta ver01 | `RankLab_beta_ver01` | 5,115 | `RankLab` |  | `299d156149eb` |
| RegressLab | beta ver01 | `RegressLab_beta_ver01` | 2,085 | `RegressLab` |  | `49b0f46ee3f6` |
| ResampLab | beta ver01 | `ResampLab_beta_ver01` | 3,075 | `ResampLab` |  | `2010d606f24d` |
| RiskLab | beta ver01 | `RiskLab_beta_ver01` | 3,184 | `RiskLab` |  | `bef5c91eb016` |
| SampDist | beta ver01 | `SampDist_beta_ver01` | 1,954 | `SampDist` |  | `7b7abfb2e378` |
| SampleLab | beta ver01 | `SampleLab_beta_ver01` | 2,630 | `SampleLab` |  | `4dcc10ce0f74` |
| ScatterLab | beta ver01 | `ScatterLab_beta_ver01` | 2,750 | `ScatterLab` |  | `3cb0afa6f9db` |
| StatDist | beta ver01 | `StatDist_beta_ver01` | 5,153 | `StatDist` |  | `327f1a40d27c` |
| StudRange | beta ver01 | `StudRange_beta_ver01` | 2,775 | `StudRange` | MicroPython | `1a54e4991970` |
| SurvLab | beta ver01 | `SurvLab_beta_ver01` | 2,763 | `SurvLab` |  | `c14c8ac441d7` |
| TDist3D | beta ver01 | `TDist3D_beta_ver01` | 1,187 | `TDist3D` |  | `d9320f2a35bb` |
| TTestLabG | beta ver01 | `TTestLabG_beta_ver01` | 2,507 | `TTESTLABG` |  | `43dba7286421` |
| TTestLab | beta ver01 | `TTestLab_beta_ver01` | 2,542 | `TTESTLAB` |  | `bc6b7a2fe955` |
| TestChooser | beta ver01 | `TestChooser_beta_ver01` | 1,936 | `TestChooser` |  | `35a7c8b385d4` |
| TrendTest | beta ver02 | `TrendTest_beta_ver02` | 2,328 | `TrendTest` |  | `d3831ab77468` |
| Sudoku | beta ver01 | `Sudoku_beta_ver01` | 1,969 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `16a44bbcfd73` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v8.py v34 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
