# Starter pack for the Virtual Calculator

*v40, 2026-12-14. Built by `tools/make_starter_pack_v9.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All 64 programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v40.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v40_NOTES.md](../docs/changes/StarterPack_v40_NOTES.md).*

### What you need
- A Windows PC with the HP Prime Virtual Calculator (64-bit). It is a free download from hpcalc.org, which lists Hewlett-Packard as its author. The pack was tested on the Virtual Calculator 2.4.2 (build 2026-09-09), 64-bit.
- The zip, unzipped (right-click it, Extract All).

### Install
1. Start the Virtual Calculator once, then close it (Calculator menu, Exit). That first start makes its folder: `Documents\HP Prime\Calculators\Prime`.
2. If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first, because two copies of one program share the names of their routines, and the calculator gives no warning when it holds both. An older copy is a file with no label in its name, such as `TTestLabG.hpprgm`, or with a lower number in its label, and the folder `CentralLimit.hpappdir`. (The Prime Loader page does this step for you, and keeps the older copies in a backup folder.)
3. Open the unzipped folder `Copy these into Prime` and copy everything in it into that Prime folder. The calculator must be closed while you copy: it reads its folder only when it starts.
4. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs. Each name ends with its label, such as _beta_ver01, which tells you which version you have; the book leaves the label out of every name.

### Run a program
- In the Program Catalog, move the highlight to the program with the up and down arrow keys, then tap Run. Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run. Or type its name in Home (the list below; the name to type has no label) and press Enter. Nothing to check or compile first: every file in this pack was checked on the Virtual Calculator before it was packed.
- If a program ever says Syntax Error, or Run does nothing (a different version of the Virtual Calculator may want to compile it again): move the highlight to it, tap Edit, tap Check, tap OK, press Esc, then tap Run. Once is enough.
- CentralLimit_beta_ver04 is an app, built on Statistics 1Var: press Apps, highlight it and tap Start (touching its icon opens its spreadsheet instead). Then press View for its menu.
- BurrLab, ErrorRate, GaltonBoard, NormExplorer and StudRange carry MicroPython. They work the same way: the Virtual Calculator has the calculator's own MicroPython.

### Your own data: DataLoad
- Typing a long data set into a calculator is not feasible. The HP Prime Data Loader, a web page in this repository (its folder `data-loader`), turns columns pasted from Excel, SPSS or a CSV file into the calculator's own matrix file, `M1.hpmat`. Copy it into the Prime folder the same way (calculator closed), then run DataLoad: it puts each column, or each group's scores, into the Statistics 1Var lists D1-D9 (or Statistics 2Var C1-C9) that the other programs read.
- Open the Statistics 1Var app once (Apps) before the first load: its lists do not exist until then.
- If DataLoad says lists after the new ones hold data from before, choose clear. AnovaLab, RankLab and AgreeLab read every list that holds data as one more group (or rater).
- `Sample data (optional)` holds `M1.hpmat`: the Rossi re-arrest data (432 rows x 5 columns: week of first re-arrest, arrest 1/0, financial aid 1/0, age, prior convictions). Copy it too if you want data to try: it becomes the calculator's matrix M1 and replaces what M1 held. Then DataLoad, Scores by group, scores in column 1, groups in column 3, puts the weeks without and with financial aid in D1 and D2, ready for TTestLab.

### Just for fun: the bonus
- The folder `Bonus (optional)` holds `Sudoku_beta_ver01.hpprgm`, a bonus that is not one of the 64 *Statisticles*: Sudoku beta ver01, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver03 | `AgreeLab_beta_ver03` | 3,114 | `AgreeLab` |  | `389cfd03077a` |
| AnovaLab | beta ver02 | `AnovaLab_beta_ver02` | 4,772 | `AnovaLab` |  | `72b71cc51253` |
| BayesLab | beta ver02 | `BayesLab_beta_ver02` | 1,844 | `BayesLab` |  | `5eebf5ce4378` |
| BayesTree | beta ver03 | `BayesTree_beta_ver03` | 3,495 | `BayesTree` |  | `007a6d1d3ffd` |
| BenfordLab | beta ver02 | `BenfordLab_beta_ver02` | 1,251 | `BenfordLab` |  | `4fb7aa72b56b` |
| BiNorm3D | beta ver03 | `BiNorm3D_beta_ver03` | 1,642 | `BiNorm3D` |  | `938b85832e0b` |
| BurrLab | beta ver02 | `BurrLab_beta_ver02` | 4,753 | `BurrLab` | MicroPython | `726f2e7fd0f3` |
| CICatcher | beta ver02 | `CICatcher_beta_ver02` | 2,512 | `CICatcher` |  | `68297afe62f9` |
| CentralLimit | beta ver04 | `CentralLimit_beta_ver04` | 3,023 | (an app) | app on Statistics 1Var | `471012f7ecca` |
| CheckLab | beta ver01 | `CheckLab_beta_ver01` | 1,005 | `CheckLab` |  | `9119df42a0ac` |
| ChiTable | beta ver02 | `ChiTable_beta_ver02` | 3,884 | `ChiTable` |  | `9f2be0a5bf52` |
| CoinLab | beta ver03 | `CoinLab_beta_ver03` | 1,060 | `CoinLab` |  | `d80319375cf0` |
| ConfoundLab | beta ver02 | `ConfoundLab_beta_ver02` | 1,035 | `ConfoundLab` |  | `eb5b86df568b` |
| CorrLab | beta ver03 | `CorrLab_beta_ver03` | 1,196 | `CorrLab` |  | `ab8f3aab8e70` |
| DNAMixLR | beta ver03 | `DNAMixLR_beta_ver03` | 3,507 | `DNAMixLR` |  | `8d8f811c4208` |
| DataLoad | beta ver01 | `DataLoad_beta_ver01` | 1,262 | `DATALOAD` |  | `cb60e688520f` |
| DescribeLab | beta ver02 | `DescribeLab_beta_ver02` | 2,464 | `DescribeLab` |  | `75228ac5a991` |
| DesignChooser | beta ver02 | `DesignChooser_beta_ver02` | 924 | `DesignChooser` |  | `27a61a182212` |
| DiceLab | beta ver03 | `DiceLab_beta_ver03` | 1,022 | `DiceLab` |  | `baac19375220` |
| EpiStats | beta ver02 | `EpiStats_beta_ver02` | 6,328 | `EpiStats` |  | `159443284736` |
| ErrorRate | beta ver02 | `ErrorRate_beta_ver02` | 2,880 | `ErrorRate` | MicroPython | `4888a464ed50` |
| ExhibitLab | beta ver01 | `ExhibitLab_beta_ver01` | 2,918 | `ExhibitLab` |  | `f90494d10aeb` |
| FDAES | beta ver01 | `FDAES_beta_ver01` | 5,651 | `FDAES` |  | `64ddf142db71` |
| FinanceLab | beta ver11 | `FinanceLab_beta_ver11` | 7,594 | `FinanceLab` |  | `1df2c3437cbe` |
| FishLab | beta ver04 | `FishLab_beta_ver04` | 1,062 | `FishLab` |  | `715db809ead5` |
| FitCheck | beta ver04 | `FitCheck_beta_ver04` | 4,423 | `FitCheck` |  | `b955a7005c01` |
| GaltonBoard | beta ver02 | `GaltonBoard_beta_ver02` | 2,555 | `GaltonBoard` | MicroPython | `d63f948945fe` |
| GlassLab | beta ver03 | `GlassLab_beta_ver03` | 2,568 | `GlassLab` |  | `f433620c6adb` |
| GraphLab | beta ver01 | `GraphLab_beta_ver01` | 708 | `GraphLab` |  | `f936eb180b4b` |
| HotSpotLab | beta ver02 | `HotSpotLab_beta_ver02` | 851 | `HotSpotLab` |  | `8c7738e3a5d1` |
| IDLab | beta ver03 | `IDLab_beta_ver03` | 1,439 | `IDLab` |  | `9ce25c10252c` |
| LRLab | beta ver04 | `LRLab_beta_ver04` | 2,214 | `LRLab` |  | `8adc60f708fe` |
| LineupLab | beta ver03 | `LineupLab_beta_ver03` | 1,607 | `LineupLab` |  | `6232922693f0` |
| MeasureLab | beta ver02 | `MeasureLab_beta_ver02` | 948 | `MeasureLab` |  | `4bd2f39d1f25` |
| MetaLab | beta ver02 | `MetaLab_beta_ver02` | 2,199 | `MetaLab` |  | `af9b1650b607` |
| MontyLab | beta ver02 | `MontyLab_beta_ver02` | 1,058 | `MontyLab` |  | `219c123b7d87` |
| NetLab | beta ver03 | `NetLab_beta_ver03` | 1,467 | `NetLab` |  | `a1b0e87b4994` |
| NetworkLab | beta ver02 | `NetworkLab_beta_ver02` | 854 | `NetworkLab` |  | `68c19dd1f811` |
| Norm3 | beta ver01 | `Norm3_beta_ver01` | 1,140 | `Norm3` |  | `f4397cf5504f` |
| NormExplorer | beta ver01 | `NormExplorer_beta_ver01` | 4,246 | `NormExp` | MicroPython | `a42de8c21b3e` |
| OCLab | beta ver02 | `OCLab_beta_ver02` | 1,963 | `OCLab` |  | `3a5cd03bf878` |
| PowerViz | beta ver02 | `PowerViz_beta_ver02` | 4,241 | `POWERVIZ` |  | `3678a9ac3c9a` |
| ProfileLab | beta ver03 | `ProfileLab_beta_ver03` | 2,317 | `ProfileLab` |  | `6ce541eb9fc3` |
| RRLab | beta ver02 | `RRLab_beta_ver02` | 820 | `RRLab` |  | `bcdb35cd4732` |
| RTMLab | beta ver02 | `RTMLab_beta_ver02` | 809 | `RTMLab` |  | `31ab3c30c1e7` |
| RankLab | beta ver02 | `RankLab_beta_ver02` | 5,123 | `RankLab` |  | `51d0a5f443e6` |
| RateLab | beta ver02 | `RateLab_beta_ver02` | 859 | `RateLab` |  | `1d7745ef4b1c` |
| RegressLab | beta ver02 | `RegressLab_beta_ver02` | 2,095 | `RegressLab` |  | `c0752468fc28` |
| ResampLab | beta ver02 | `ResampLab_beta_ver02` | 3,082 | `ResampLab` |  | `51ac853edd58` |
| RiskLab | beta ver02 | `RiskLab_beta_ver02` | 3,191 | `RiskLab` |  | `51de5019b511` |
| SampDist | beta ver01 | `SampDist_beta_ver01` | 1,954 | `SampDist` |  | `7b7abfb2e378` |
| SampleLab | beta ver02 | `SampleLab_beta_ver02` | 2,637 | `SampleLab` |  | `963264f3e693` |
| ScatterLab | beta ver02 | `ScatterLab_beta_ver02` | 2,756 | `ScatterLab` |  | `6779ab0376b6` |
| SeriesLab | beta ver02 | `SeriesLab_beta_ver02` | 752 | `SeriesLab` |  | `7ff6b61758d3` |
| StatDist | beta ver01 | `StatDist_beta_ver01` | 5,153 | `StatDist` |  | `327f1a40d27c` |
| StudRange | beta ver02 | `StudRange_beta_ver02` | 2,781 | `StudRange` | MicroPython | `1666353611e3` |
| SurvLab | beta ver02 | `SurvLab_beta_ver02` | 2,769 | `SurvLab` |  | `c2972f57f322` |
| TDist3D | beta ver02 | `TDist3D_beta_ver02` | 1,193 | `TDist3D` |  | `7e24869328b8` |
| TTestLabG | beta ver01 | `TTestLabG_beta_ver01` | 2,507 | `TTESTLABG` |  | `43dba7286421` |
| TTestLab | beta ver01 | `TTestLab_beta_ver01` | 2,542 | `TTESTLAB` |  | `bc6b7a2fe955` |
| TankLab | beta ver02 | `TankLab_beta_ver02` | 1,171 | `TankLab` |  | `410575546c4c` |
| TestChooser | beta ver01 | `TestChooser_beta_ver01` | 1,936 | `TestChooser` |  | `35a7c8b385d4` |
| TippettLab | beta ver04 | `TippettLab_beta_ver04` | 1,794 | `TippettLab` |  | `ba106a8b127b` |
| TrendTest | beta ver02 | `TrendTest_beta_ver02` | 2,328 | `TrendTest` |  | `d3831ab77468` |
| Sudoku | beta ver01 | `Sudoku_beta_ver01` | 1,969 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `16a44bbcfd73` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v9.py v41 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
