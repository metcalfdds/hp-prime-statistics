# Starter pack for the Virtual Calculator

*v56, 2026-12-28. Built by `tools/make_starter_pack_v10.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All 72 programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v56.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v56_NOTES.md](../docs/changes/StarterPack_v56_NOTES.md).*

### What you need
- A Windows PC with the HP Prime Virtual Calculator (64-bit). It is a free download from hpcalc.org, which lists Hewlett-Packard as its author. The pack was tested on the Virtual Calculator 2.4.2 (build 2026-09-09), 64-bit.
- The zip, unzipped (right-click it, Extract All).

### Install
1. Start the Virtual Calculator once, then close it (Calculator menu, Exit). That first start makes its folder: `Documents\HP Prime\Calculators\Prime`.
2. If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first, because two copies of one program share the names of their routines, and the calculator gives no warning when it holds both. An older copy is a file with no label in its name, such as `TTestLabG.hpprgm`, or with a lower number in its label, and the folder `CentralLimit.hpappdir`. DrugSampLab was called ExhibitLab, so `ExhibitLab_beta_ver01.hpprgm`, `ExhibitLab.hpprgm` and `SeizureLab.hpprgm` are older copies of it too. (The Prime Loader page does this step for you, and keeps the older copies in a backup folder.)
3. Open the unzipped folder `Copy these into Prime` and copy everything in it into that Prime folder. The calculator must be closed while you copy: it reads its folder only when it starts.
4. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs. Each name ends with its label, such as _beta_ver01, which tells you which version you have; the book leaves the label out of every name.

### Run a program
- In the Program Catalog, move the highlight to the program with the up and down arrow keys, then tap Run. Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run. Or type its name in Home (the list below; the name to type has no label) and press Enter. Nothing to check or compile first: every file in this pack was checked on the Virtual Calculator before it was packed.
- If a program ever says Syntax Error, or Run does nothing (a different version of the Virtual Calculator may want to compile it again): move the highlight to it, tap Edit, tap Check, tap OK, press Esc, then tap Run. Once is enough.
- BurrLab, ErrorRate, GaltonBoard, NormExplorer and StudRange carry MicroPython. They work the same way: the Virtual Calculator has the calculator's own MicroPython.

### Your own data: DataLoad
- Typing a long data set into a calculator is not feasible. The HP Prime Data Loader, a web page in this repository (its folder `data-loader`), turns columns pasted from Excel, SPSS or a CSV file into the calculator's own matrix file, `M1.hpmat`. Copy it into the Prime folder the same way (calculator closed), then run DataLoad: it puts each column, or each group's scores, into the Statistics 1Var lists D1-D9 (or Statistics 2Var C1-C9) that the other programs read.
- Open the Statistics 1Var app once (Apps) before the first load: its lists do not exist until then.
- If DataLoad says lists after the new ones hold data from before, choose clear. AnovaLab, RankLab and AgreeLab read every list that holds data as one more group (or rater).
- `Sample data (optional)` holds `M1.hpmat`: the Rossi re-arrest data (432 rows x 5 columns: week of first re-arrest, arrest 1/0, financial aid 1/0, age, prior convictions). Copy it too if you want data to try: it becomes the calculator's matrix M1 and replaces what M1 held. Then DataLoad, Scores by group, scores in column 1, groups in column 3, puts the weeks without and with financial aid in D1 and D2, ready for TTestLab.

### Just for fun: the bonus
- The folder `Bonus (optional)` holds `Sudoku_beta_ver03.hpprgm`, a bonus that is not one of the 72 *Statisticles*: Sudoku beta ver03, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver09 | `AgreeLab_beta_ver09` | 3,268 | `AgreeLab` |  | `42989c626c78` |
| AnovaLab | beta ver12 | `AnovaLab_beta_ver12` | 5,211 | `AnovaLab` |  | `b57bd6262f4d` |
| BayesLab | beta ver07 | `BayesLab_beta_ver07` | 2,174 | `BayesLab` |  | `198b322be30c` |
| BayesTree | beta ver11 | `BayesTree_beta_ver11` | 3,751 | `BayesTree` |  | `abb5488e9274` |
| BenfordLab | beta ver06 | `BenfordLab_beta_ver06` | 1,349 | `BenfordLab` |  | `10a20efd2a65` |
| BetaDistLab | beta ver02 | `BetaDistLab_beta_ver02` | 2,093 | `BetaDistLab` |  | `5e0115115915` |
| BiNorm3D | beta ver08 | `BiNorm3D_beta_ver08` | 1,901 | `BiNorm3D` |  | `820f2820c490` |
| BloodLab | beta ver03 | `BloodLab_beta_ver03` | 2,123 | `BloodLab` |  | `6200744b603d` |
| BurrLab | beta ver11 | `BurrLab_beta_ver11` | 5,028 | `BurrLab` | MicroPython | `57426d63f09e` |
| CICatcher | beta ver07 | `CICatcher_beta_ver07` | 2,619 | `CICatcher` |  | `7cd949232532` |
| CentralLimit | beta ver11 | `CentralLimit_beta_ver11` | 3,179 | `CentralLimit` |  | `b2303210c2ad` |
| CheckLab | beta ver05 | `CheckLab_beta_ver05` | 1,037 | `CheckLab` |  | `a935fb1068b7` |
| ChiTable | beta ver07 | `ChiTable_beta_ver07` | 4,131 | `ChiTable` |  | `a5fcc1d72f07` |
| CoinLab | beta ver06 | `CoinLab_beta_ver06` | 1,170 | `CoinLab` |  | `04ebdca7836e` |
| ConfoundLab | beta ver06 | `ConfoundLab_beta_ver06` | 1,137 | `ConfoundLab` |  | `3d23640341a7` |
| CorrLab | beta ver06 | `CorrLab_beta_ver06` | 1,306 | `CorrLab` |  | `aeff44ec55cf` |
| DNAMixLR | beta ver11 | `DNAMixLR_beta_ver11` | 3,899 | `DNAMixLR` |  | `1e20a13da60c` |
| DamagesLab | beta ver03 | `DamagesLab_beta_ver03` | 1,335 | `DamagesLab` |  | `c144c548104d` |
| DataLoad | beta ver07 | `DataLoad_beta_ver07` | 1,423 | `DATALOAD` |  | `cf03babbf7b9` |
| DescribeLab | beta ver06 | `DescribeLab_beta_ver06` | 2,640 | `DescribeLab` |  | `afdd1f22dedf` |
| DesignChooser | beta ver05 | `DesignChooser_beta_ver05` | 986 | `DesignChooser` |  | `45219997c2f1` |
| DiceLab | beta ver10 | `DiceLab_beta_ver10` | 1,134 | `DiceLab` |  | `5312faa590e9` |
| DisparityLab | beta ver03 | `DisparityLab_beta_ver03` | 1,343 | `DisparityLab` |  | `812732dd77d1` |
| DrugSampLab | beta ver06 | `DrugSampLab_beta_ver06` | 3,132 | `DrugSampLab` |  | `7883196eea72` |
| EpiStats | beta ver11 | `EpiStats_beta_ver11` | 6,813 | `EpiStats` |  | `fc4f2b78a03c` |
| ErrorRate | beta ver09 | `ErrorRate_beta_ver09` | 3,070 | `ErrorRate` | MicroPython | `930e0cb1ddca` |
| EyewitnessLab | beta ver03 | `EyewitnessLab_beta_ver03` | 1,281 | `EyewitnessLab` |  | `6c7ffdb7de43` |
| FDAES | beta ver09 | `FDAES_beta_ver09` | 5,987 | `FDAES` |  | `77eef37b2d0e` |
| FinanceLab | beta ver19 | `FinanceLab_beta_ver19` | 7,836 | `FinanceLab` |  | `6d23db608b13` |
| FishLab | beta ver08 | `FishLab_beta_ver08` | 1,149 | `FishLab` |  | `1bea7e9b1c8d` |
| FitCheck | beta ver11 | `FitCheck_beta_ver11` | 4,651 | `FitCheck` |  | `d32635b705b8` |
| GaltonBoard | beta ver08 | `GaltonBoard_beta_ver08` | 2,823 | `GaltonBoard` | MicroPython | `d2c417462aac` |
| GlassLab | beta ver08 | `GlassLab_beta_ver08` | 2,801 | `GlassLab` |  | `f7a52d4139a2` |
| GraphLab | beta ver05 | `GraphLab_beta_ver05` | 781 | `GraphLab` |  | `2d81287ed810` |
| HotSpotLab | beta ver06 | `HotSpotLab_beta_ver06` | 966 | `HotSpotLab` |  | `5210f4cab168` |
| IDLab | beta ver06 | `IDLab_beta_ver06` | 1,578 | `IDLab` |  | `1c524f121242` |
| JuryLab | beta ver04 | `JuryLab_beta_ver04` | 1,454 | `JuryLab` |  | `aef7cd2ac4b7` |
| LRLab | beta ver07 | `LRLab_beta_ver07` | 2,364 | `LRLab` |  | `93eea9016b5a` |
| LineupLab | beta ver06 | `LineupLab_beta_ver06` | 1,716 | `LineupLab` |  | `f929a823d8f8` |
| MatchLab | beta ver03 | `MatchLab_beta_ver03` | 1,115 | `MatchLab` |  | `b9ef96257ff7` |
| MeasureLab | beta ver05 | `MeasureLab_beta_ver05` | 1,053 | `MeasureLab` |  | `f1e770d8e5d1` |
| MetaLab | beta ver05 | `MetaLab_beta_ver05` | 2,392 | `MetaLab` |  | `d7d7b60d1c14` |
| MontyLab | beta ver05 | `MontyLab_beta_ver05` | 1,151 | `MontyLab` |  | `08a953c0efbe` |
| NetLab | beta ver07 | `NetLab_beta_ver07` | 1,527 | `NetLab` |  | `950276faea23` |
| NetworkLab | beta ver05 | `NetworkLab_beta_ver05` | 936 | `NetworkLab` |  | `93d8c071a342` |
| Norm3 | beta ver08 | `Norm3_beta_ver08` | 1,314 | `Norm3` |  | `92f30fcb4c99` |
| NormExplorer | beta ver07 | `NormExplorer_beta_ver07` | 4,594 | `NormExp` | MicroPython | `71f418a16e0f` |
| OCLab | beta ver07 | `OCLab_beta_ver07` | 2,231 | `OCLab` |  | `732e4fef61e9` |
| PhotoGramLab | beta ver03 | `PhotoGramLab_beta_ver03` | 3,543 | `PhotoGramLab` |  | `6145cd2967fe` |
| PowerViz | beta ver07 | `PowerViz_beta_ver07` | 4,471 | `POWERVIZ` |  | `9651a8b24955` |
| ProfileLab | beta ver06 | `ProfileLab_beta_ver06` | 2,445 | `ProfileLab` |  | `3b5e58fd7b8b` |
| RRLab | beta ver06 | `RRLab_beta_ver06` | 924 | `RRLab` |  | `b857fe97e22a` |
| RTMLab | beta ver06 | `RTMLab_beta_ver06` | 870 | `RTMLab` |  | `906e263330a6` |
| RankLab | beta ver11 | `RankLab_beta_ver11` | 5,589 | `RankLab` |  | `1fe2b41aa0da` |
| RateLab | beta ver06 | `RateLab_beta_ver06` | 945 | `RateLab` |  | `19a8ba76bbd5` |
| RegressLab | beta ver07 | `RegressLab_beta_ver07` | 2,498 | `RegressLab` |  | `c3d1a1a75b35` |
| ResampLab | beta ver10 | `ResampLab_beta_ver10` | 3,303 | `ResampLab` |  | `7b1d0894b51e` |
| RiskLab | beta ver07 | `RiskLab_beta_ver07` | 3,415 | `RiskLab` |  | `f38f56e0e298` |
| SampDist | beta ver06 | `SampDist_beta_ver06` | 2,128 | `SampDist` |  | `55cbea86f88a` |
| SampleLab | beta ver06 | `SampleLab_beta_ver06` | 2,744 | `SampleLab` |  | `fc8e50c2c1f4` |
| ScatterLab | beta ver09 | `ScatterLab_beta_ver09` | 2,984 | `ScatterLab` |  | `27ba642851d1` |
| SeriesLab | beta ver06 | `SeriesLab_beta_ver06` | 818 | `SeriesLab` |  | `bea5e82e01b3` |
| StatDist | beta ver10 | `StatDist_beta_ver10` | 5,555 | `StatDist` |  | `10e91cddf6c1` |
| StudRange | beta ver09 | `StudRange_beta_ver09` | 3,119 | `StudRange` | MicroPython | `7f0ebda5d162` |
| SurvLab | beta ver07 | `SurvLab_beta_ver07` | 2,931 | `SurvLab` |  | `851b003e0a79` |
| TDist3D | beta ver09 | `TDist3D_beta_ver09` | 1,384 | `TDist3D` |  | `1292772b02ac` |
| TTestLabG | beta ver08 | `TTestLabG_beta_ver08` | 2,860 | `TTESTLABG` |  | `681863c39df4` |
| TTestLab | beta ver09 | `TTestLab_beta_ver09` | 2,917 | `TTESTLAB` |  | `3c9551ea0393` |
| TankLab | beta ver06 | `TankLab_beta_ver06` | 1,253 | `TankLab` |  | `536f92c9cc15` |
| TestChooser | beta ver10 | `TestChooser_beta_ver10` | 2,064 | `TestChooser` |  | `b5e23de3f6fe` |
| TippettLab | beta ver07 | `TippettLab_beta_ver07` | 1,911 | `TippettLab` |  | `bb527367efd8` |
| TrendTest | beta ver08 | `TrendTest_beta_ver08` | 2,671 | `TrendTest` |  | `293cb1e03113` |
| Sudoku | beta ver03 | `Sudoku_beta_ver03` | 2,112 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `e4b0e44293a0` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v10.py v57 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
