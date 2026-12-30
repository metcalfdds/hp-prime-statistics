# Starter pack for the Virtual Calculator

*v60, 2026-12-30. Built by `tools/make_starter_pack_v12.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All of our programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v60.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v60_NOTES.md](../docs/changes/StarterPack_v60_NOTES.md).*

### What you need
- A Windows PC with the HP Prime Virtual Calculator (64-bit). It is a free download from hpcalc.org, which lists Hewlett-Packard as its author. The pack was tested on the Virtual Calculator 2.4.2 (build 2026-09-09), 64-bit.
- The zip, unzipped (right-click it, Extract All).

### Install
1. Start the Virtual Calculator once, then close it (Calculator menu, Exit). That first start makes its folder: `Documents\HP Prime\Calculators\Prime`.
2. If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first, because two copies of one program share the names of their routines, and the calculator gives no warning when it holds both. An older copy is a file with no label in its name, such as `TTestLabG.hpprgm`, or with a lower number in its label, and the folder `CentralLimit.hpappdir`. DrugSampLab was called ExhibitLab, so `ExhibitLab_beta_ver01.hpprgm`, `ExhibitLab.hpprgm`, and `SeizureLab.hpprgm` are older copies of it too. (The Prime Loader page does this step for you, and keeps the older copies in a backup folder.)
3. Open the unzipped folder `Copy these into Prime` and copy everything in it into that Prime folder. The calculator must be closed while you copy: it reads its folder only when it starts.
4. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs. Each name ends with its label, such as _beta_ver01, which tells you which version you have; the book leaves the label out of every name.

### Run a program
- In the Program Catalog, move the highlight to the program with the up and down arrow keys, then tap Run. Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run. Or type its name in Home (the list below; the name to type has no label) and press Enter. Nothing to check or compile first: every file in this pack was checked on the Virtual Calculator before it was packed.
- If a program ever says Syntax Error, or Run does nothing (a different version of the Virtual Calculator may want to compile it again): move the highlight to it, tap Edit, tap Check, tap OK, press Esc, then tap Run. Once is enough.
- BurrLab, ErrorRate, GaltonBoard, NormExplorer, and StudRange carry MicroPython. They work the same way: the Virtual Calculator has the calculator's own MicroPython.

### Your own data: DataLoad
- Typing a long data set into a calculator is not feasible. The HP Prime Data Loader, a web page in this repository (its folder `data-loader`), turns columns pasted from Excel, SPSS, or a CSV file into the calculator's own matrix file, `M1.hpmat`. Copy it into the Prime folder the same way (calculator closed), then run DataLoad: it puts each column, or each group's scores, into the Statistics 1Var lists D1-D9 (or Statistics 2Var C1-C9) that the other programs read.
- Open the Statistics 1Var app once (Apps) before the first load: its lists do not exist until then.
- If DataLoad says lists after the new ones hold data from before, choose clear. AnovaLab, RankLab, and AgreeLab read every list that holds data as one more group (or rater).
- `Sample data (optional)` holds `M1.hpmat`: the Rossi re-arrest data (432 rows x 5 columns: week of first re-arrest, arrest 1/0, financial aid 1/0, age, prior convictions). Copy it too if you want data to try: it becomes the calculator's matrix M1 and replaces what M1 held. Then DataLoad, Scores by group, scores in column 1, groups in column 3, puts the weeks without and with financial aid in D1 and D2, ready for TTestLab.

### Just for fun: the bonus
- The folder `Bonus (optional)` holds `Sudoku_beta_ver05.hpprgm`, a bonus that is not one of the *Statisticles*: Sudoku beta ver05, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes, and how it was tested are in the repository: programs/, docs/changes/, and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver11 | `AgreeLab_beta_ver11` | 3,275 | `AgreeLab` |  | `80363a2eb01e` |
| AnovaLab | beta ver14 | `AnovaLab_beta_ver14` | 5,218 | `AnovaLab` |  | `a523df5f75ce` |
| BayesLab | beta ver09 | `BayesLab_beta_ver09` | 2,182 | `BayesLab` |  | `3280024acda9` |
| BayesTree | beta ver13 | `BayesTree_beta_ver13` | 3,761 | `BayesTree` |  | `4689329b154b` |
| BenfordLab | beta ver08 | `BenfordLab_beta_ver08` | 1,362 | `BenfordLab` |  | `646a015e5de6` |
| BetaDistLab | beta ver04 | `BetaDistLab_beta_ver04` | 2,100 | `BetaDistLab` |  | `943fae90f642` |
| BiNorm3D | beta ver10 | `BiNorm3D_beta_ver10` | 1,911 | `BiNorm3D` |  | `e5874d808181` |
| BloodLab | beta ver05 | `BloodLab_beta_ver05` | 2,130 | `BloodLab` |  | `675895b586f2` |
| BurrLab | beta ver13 | `BurrLab_beta_ver13` | 5,035 | `BurrLab` | MicroPython | `0d47b47d0c14` |
| CICatcher | beta ver09 | `CICatcher_beta_ver09` | 2,628 | `CICatcher` |  | `3cd7af222783` |
| CentralLimit | beta ver13 | `CentralLimit_beta_ver13` | 3,187 | `CentralLimit` |  | `e7d8170613e1` |
| CheckLab | beta ver07 | `CheckLab_beta_ver07` | 1,046 | `CheckLab` |  | `c4052f6c01d4` |
| ChiTable | beta ver09 | `ChiTable_beta_ver09` | 4,140 | `ChiTable` |  | `934351bcb60f` |
| CoinLab | beta ver08 | `CoinLab_beta_ver08` | 1,178 | `CoinLab` |  | `a933ac03267b` |
| ConfoundLab | beta ver08 | `ConfoundLab_beta_ver08` | 1,145 | `ConfoundLab` |  | `f405602dec0b` |
| CorrLab | beta ver08 | `CorrLab_beta_ver08` | 1,314 | `CorrLab` |  | `881e3f8e0790` |
| DNAMixLR | beta ver13 | `DNAMixLR_beta_ver13` | 3,906 | `DNAMixLR` |  | `7d0a2b642370` |
| DamagesLab | beta ver05 | `DamagesLab_beta_ver05` | 1,342 | `DamagesLab` |  | `dc28dbf5d041` |
| DataLoad | beta ver09 | `DataLoad_beta_ver09` | 1,432 | `DATALOAD` |  | `034407e79b28` |
| DescribeLab | beta ver08 | `DescribeLab_beta_ver08` | 2,648 | `DescribeLab` |  | `c332c87fbf3c` |
| DesignChooser | beta ver07 | `DesignChooser_beta_ver07` | 993 | `DesignChooser` |  | `b85a70266abf` |
| DiceLab | beta ver12 | `DiceLab_beta_ver12` | 1,142 | `DiceLab` |  | `6f989ce61ca9` |
| DrugSampLab | beta ver08 | `DrugSampLab_beta_ver08` | 3,140 | `DrugSampLab` |  | `7421b14b9203` |
| EpiStats | beta ver13 | `EpiStats_beta_ver13` | 6,822 | `EpiStats` |  | `b17227469d0e` |
| ErrorRate | beta ver11 | `ErrorRate_beta_ver11` | 3,083 | `ErrorRate` | MicroPython | `8bb21cf66d52` |
| EyewitnessLab | beta ver05 | `EyewitnessLab_beta_ver05` | 1,288 | `EyewitnessLab` |  | `b96e9afd0c69` |
| FDAES | beta ver11 | `FDAES_beta_ver11` | 5,996 | `FDAES` |  | `e5c30b2103b4` |
| FinanceLab | beta ver21 | `FinanceLab_beta_ver21` | 7,843 | `FinanceLab` |  | `86303bf101e3` |
| FishLab | beta ver10 | `FishLab_beta_ver10` | 1,157 | `FishLab` |  | `88c1451fc10a` |
| FitCheck | beta ver13 | `FitCheck_beta_ver13` | 4,660 | `FitCheck` |  | `77823ae3beee` |
| GaltonBoard | beta ver10 | `GaltonBoard_beta_ver10` | 2,831 | `GaltonBoard` | MicroPython | `3e543ba1400e` |
| GlassLab | beta ver10 | `GlassLab_beta_ver10` | 2,809 | `GlassLab` |  | `3028e93b6e45` |
| GraphLab | beta ver07 | `GraphLab_beta_ver07` | 790 | `GraphLab` |  | `2408cda0034c` |
| HotSpotLab | beta ver08 | `HotSpotLab_beta_ver08` | 975 | `HotSpotLab` |  | `2548f70ec915` |
| IDLab | beta ver08 | `IDLab_beta_ver08` | 1,589 | `IDLab` |  | `7f93874fdfad` |
| JuryLab | beta ver06 | `JuryLab_beta_ver06` | 1,461 | `JuryLab` |  | `969d5e533013` |
| LRLab | beta ver09 | `LRLab_beta_ver09` | 2,377 | `LRLab` |  | `7569b9354d01` |
| LineupLab | beta ver08 | `LineupLab_beta_ver08` | 1,725 | `LineupLab` |  | `8343aed24a94` |
| MatchLab | beta ver05 | `MatchLab_beta_ver05` | 1,122 | `MatchLab` |  | `2d4a004532f7` |
| MeasureLab | beta ver07 | `MeasureLab_beta_ver07` | 1,061 | `MeasureLab` |  | `27cd859e1497` |
| MetaLab | beta ver07 | `MetaLab_beta_ver07` | 2,402 | `MetaLab` |  | `0800b5a9cfd9` |
| MontyLab | beta ver07 | `MontyLab_beta_ver07` | 1,159 | `MontyLab` |  | `161ab95c2f3e` |
| NetLab | beta ver09 | `NetLab_beta_ver09` | 1,535 | `NetLab` |  | `2957f7bb5925` |
| NetworkLab | beta ver07 | `NetworkLab_beta_ver07` | 944 | `NetworkLab` |  | `f6b9fe73bd5c` |
| Norm3 | beta ver11 | `Norm3_beta_ver11` | 1,332 | `Norm3` |  | `3605cf4f4d4e` |
| NormExplorer | beta ver09 | `NormExplorer_beta_ver09` | 4,609 | `NormExp` | MicroPython | `14c3559b6185` |
| OCLab | beta ver09 | `OCLab_beta_ver09` | 2,239 | `OCLab` |  | `03dc7992d3df` |
| PhotoGramLab | beta ver05 | `PhotoGramLab_beta_ver05` | 3,552 | `PhotoGramLab` |  | `9112dfbb56dc` |
| PowerViz | beta ver09 | `PowerViz_beta_ver09` | 4,480 | `POWERVIZ` |  | `2251b5b44c11` |
| ProfileLab | beta ver08 | `ProfileLab_beta_ver08` | 2,453 | `ProfileLab` |  | `6fc8e16a7b21` |
| RRLab | beta ver08 | `RRLab_beta_ver08` | 932 | `RRLab` |  | `e173607c408f` |
| RTMLab | beta ver08 | `RTMLab_beta_ver08` | 880 | `RTMLab` |  | `c8047c3b6ba4` |
| RankLab | beta ver13 | `RankLab_beta_ver13` | 5,598 | `RankLab` |  | `bdefe556b5a5` |
| RateLab | beta ver08 | `RateLab_beta_ver08` | 954 | `RateLab` |  | `d1da453d9881` |
| RegressLab | beta ver09 | `RegressLab_beta_ver09` | 2,506 | `RegressLab` |  | `807265649923` |
| ResampLab | beta ver12 | `ResampLab_beta_ver12` | 3,310 | `ResampLab` |  | `a94997ae69ee` |
| RiskLab | beta ver09 | `RiskLab_beta_ver09` | 3,423 | `RiskLab` |  | `131179abc241` |
| SampDist | beta ver08 | `SampDist_beta_ver08` | 2,137 | `SampDist` |  | `6bc625ab6a7c` |
| SampleLab | beta ver08 | `SampleLab_beta_ver08` | 2,764 | `SampleLab` |  | `c8899f6ab5a1` |
| ScatterLab | beta ver11 | `ScatterLab_beta_ver11` | 2,993 | `ScatterLab` |  | `777c25e0e5e6` |
| SeriesLab | beta ver08 | `SeriesLab_beta_ver08` | 826 | `SeriesLab` |  | `9c91961da342` |
| StatDist | beta ver12 | `StatDist_beta_ver12` | 5,564 | `StatDist` |  | `0dfb9d798528` |
| StudRange | beta ver11 | `StudRange_beta_ver11` | 3,129 | `StudRange` | MicroPython | `3f2975f123c0` |
| SurvLab | beta ver09 | `SurvLab_beta_ver09` | 2,939 | `SurvLab` |  | `66c3851403db` |
| TDist3D | beta ver11 | `TDist3D_beta_ver11` | 1,394 | `TDist3D` |  | `02ea2dd65779` |
| TTestLabG | beta ver10 | `TTestLabG_beta_ver10` | 2,867 | `TTESTLABG` |  | `bc9fd269f018` |
| TTestLab | beta ver11 | `TTestLab_beta_ver11` | 2,924 | `TTESTLAB` |  | `32096203e37c` |
| TankLab | beta ver08 | `TankLab_beta_ver08` | 1,262 | `TankLab` |  | `aa0134bd18e5` |
| TestChooser | beta ver12 | `TestChooser_beta_ver12` | 2,073 | `TestChooser` |  | `dd763acf5634` |
| TippettLab | beta ver09 | `TippettLab_beta_ver09` | 1,932 | `TippettLab` |  | `ec93f075b882` |
| TrendTest | beta ver10 | `TrendTest_beta_ver10` | 2,679 | `TrendTest` |  | `2b5dbb4d2918` |
| Sudoku | beta ver05 | `Sudoku_beta_ver05` | 2,119 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `8ec9263387fa` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v12.py v61 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
