# Starter pack for the Virtual Calculator

*v59, 2026-12-29. Built by `tools/make_starter_pack_v10.py`, and two sentences changed by `verify/round149/make_round149.py` as v11 writes them, from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All of our programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v59.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v59_NOTES.md](../docs/changes/StarterPack_v59_NOTES.md).*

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
- The folder `Bonus (optional)` holds `Sudoku_beta_ver04.hpprgm`, a bonus that is not one of the *Statisticles*: Sudoku beta ver04, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver10 | `AgreeLab_beta_ver10` | 3,272 | `AgreeLab` |  | `e6cb1875d2f8` |
| AnovaLab | beta ver13 | `AnovaLab_beta_ver13` | 5,215 | `AnovaLab` |  | `a128b04a4866` |
| BayesLab | beta ver08 | `BayesLab_beta_ver08` | 2,178 | `BayesLab` |  | `147bf234b737` |
| BayesTree | beta ver12 | `BayesTree_beta_ver12` | 3,758 | `BayesTree` |  | `4df19b1f8a0f` |
| BenfordLab | beta ver07 | `BenfordLab_beta_ver07` | 1,358 | `BenfordLab` |  | `4fbe414a881e` |
| BetaDistLab | beta ver03 | `BetaDistLab_beta_ver03` | 2,097 | `BetaDistLab` |  | `0af90b9199c7` |
| BiNorm3D | beta ver09 | `BiNorm3D_beta_ver09` | 1,907 | `BiNorm3D` |  | `7395c4771261` |
| BloodLab | beta ver04 | `BloodLab_beta_ver04` | 2,127 | `BloodLab` |  | `5b7ee42aa147` |
| BurrLab | beta ver12 | `BurrLab_beta_ver12` | 5,032 | `BurrLab` | MicroPython | `9cd199cd6087` |
| CICatcher | beta ver08 | `CICatcher_beta_ver08` | 2,624 | `CICatcher` |  | `77fbc1e4e467` |
| CentralLimit | beta ver12 | `CentralLimit_beta_ver12` | 3,183 | `CentralLimit` |  | `8f12aef629bf` |
| CheckLab | beta ver06 | `CheckLab_beta_ver06` | 1,042 | `CheckLab` |  | `5bee9d5ad2c7` |
| ChiTable | beta ver08 | `ChiTable_beta_ver08` | 4,136 | `ChiTable` |  | `e33c05786b7e` |
| CoinLab | beta ver07 | `CoinLab_beta_ver07` | 1,174 | `CoinLab` |  | `a679f311f49b` |
| ConfoundLab | beta ver07 | `ConfoundLab_beta_ver07` | 1,141 | `ConfoundLab` |  | `6651e2b87e27` |
| CorrLab | beta ver07 | `CorrLab_beta_ver07` | 1,310 | `CorrLab` |  | `08ed39eef5c1` |
| DNAMixLR | beta ver12 | `DNAMixLR_beta_ver12` | 3,903 | `DNAMixLR` |  | `a0f854ea5133` |
| DamagesLab | beta ver04 | `DamagesLab_beta_ver04` | 1,339 | `DamagesLab` |  | `844612a67302` |
| DataLoad | beta ver08 | `DataLoad_beta_ver08` | 1,429 | `DATALOAD` |  | `a7c54a8bafd6` |
| DescribeLab | beta ver07 | `DescribeLab_beta_ver07` | 2,644 | `DescribeLab` |  | `e073cf0a43a6` |
| DesignChooser | beta ver06 | `DesignChooser_beta_ver06` | 989 | `DesignChooser` |  | `db2fa79ee3d9` |
| DiceLab | beta ver11 | `DiceLab_beta_ver11` | 1,138 | `DiceLab` |  | `fb45f6bd2a75` |
| DrugSampLab | beta ver07 | `DrugSampLab_beta_ver07` | 3,137 | `DrugSampLab` |  | `f0108da42562` |
| EpiStats | beta ver12 | `EpiStats_beta_ver12` | 6,819 | `EpiStats` |  | `764b48c6d068` |
| ErrorRate | beta ver10 | `ErrorRate_beta_ver10` | 3,079 | `ErrorRate` | MicroPython | `7e9413d2cf63` |
| EyewitnessLab | beta ver04 | `EyewitnessLab_beta_ver04` | 1,285 | `EyewitnessLab` |  | `e045d013f22c` |
| FDAES | beta ver10 | `FDAES_beta_ver10` | 5,993 | `FDAES` |  | `8ce3d0d86153` |
| FinanceLab | beta ver20 | `FinanceLab_beta_ver20` | 7,840 | `FinanceLab` |  | `6401f9fc6737` |
| FishLab | beta ver09 | `FishLab_beta_ver09` | 1,153 | `FishLab` |  | `7026a9098a6d` |
| FitCheck | beta ver12 | `FitCheck_beta_ver12` | 4,656 | `FitCheck` |  | `a8d0adaf2e82` |
| GaltonBoard | beta ver09 | `GaltonBoard_beta_ver09` | 2,827 | `GaltonBoard` | MicroPython | `a0768b64efa9` |
| GlassLab | beta ver09 | `GlassLab_beta_ver09` | 2,805 | `GlassLab` |  | `6e536b5a29dc` |
| GraphLab | beta ver06 | `GraphLab_beta_ver06` | 786 | `GraphLab` |  | `ab666c133c94` |
| HotSpotLab | beta ver07 | `HotSpotLab_beta_ver07` | 971 | `HotSpotLab` |  | `e35360277c16` |
| IDLab | beta ver07 | `IDLab_beta_ver07` | 1,585 | `IDLab` |  | `62ee22e1357d` |
| JuryLab | beta ver05 | `JuryLab_beta_ver05` | 1,458 | `JuryLab` |  | `5e28402e799d` |
| LRLab | beta ver08 | `LRLab_beta_ver08` | 2,373 | `LRLab` |  | `65373240b3ff` |
| LineupLab | beta ver07 | `LineupLab_beta_ver07` | 1,721 | `LineupLab` |  | `acc1d7f7cd40` |
| MatchLab | beta ver04 | `MatchLab_beta_ver04` | 1,119 | `MatchLab` |  | `bd7404db8d74` |
| MeasureLab | beta ver06 | `MeasureLab_beta_ver06` | 1,057 | `MeasureLab` |  | `176141286e6c` |
| MetaLab | beta ver06 | `MetaLab_beta_ver06` | 2,398 | `MetaLab` |  | `d0a834c417cf` |
| MontyLab | beta ver06 | `MontyLab_beta_ver06` | 1,155 | `MontyLab` |  | `08cd43955a77` |
| NetLab | beta ver08 | `NetLab_beta_ver08` | 1,531 | `NetLab` |  | `e6e1550c4605` |
| NetworkLab | beta ver06 | `NetworkLab_beta_ver06` | 940 | `NetworkLab` |  | `ff5bde316828` |
| Norm3 | beta ver10 | `Norm3_beta_ver10` | 1,329 | `Norm3` |  | `a0802bf35574` |
| NormExplorer | beta ver08 | `NormExplorer_beta_ver08` | 4,605 | `NormExp` | MicroPython | `0aecd46fb619` |
| OCLab | beta ver08 | `OCLab_beta_ver08` | 2,235 | `OCLab` |  | `4b555736acc1` |
| PhotoGramLab | beta ver04 | `PhotoGramLab_beta_ver04` | 3,548 | `PhotoGramLab` |  | `b7a02facf5d7` |
| PowerViz | beta ver08 | `PowerViz_beta_ver08` | 4,476 | `POWERVIZ` |  | `569bb9711772` |
| ProfileLab | beta ver07 | `ProfileLab_beta_ver07` | 2,449 | `ProfileLab` |  | `3fb221a019b1` |
| RRLab | beta ver07 | `RRLab_beta_ver07` | 928 | `RRLab` |  | `d494a8fcc2a5` |
| RTMLab | beta ver07 | `RTMLab_beta_ver07` | 876 | `RTMLab` |  | `d3f83e1add11` |
| RankLab | beta ver12 | `RankLab_beta_ver12` | 5,594 | `RankLab` |  | `eefbf33788c7` |
| RateLab | beta ver07 | `RateLab_beta_ver07` | 950 | `RateLab` |  | `52ad132d1ce1` |
| RegressLab | beta ver08 | `RegressLab_beta_ver08` | 2,502 | `RegressLab` |  | `6bf8e4e6ad3f` |
| ResampLab | beta ver11 | `ResampLab_beta_ver11` | 3,307 | `ResampLab` |  | `a22cb3b79372` |
| RiskLab | beta ver08 | `RiskLab_beta_ver08` | 3,420 | `RiskLab` |  | `cd2031bf2b68` |
| SampDist | beta ver07 | `SampDist_beta_ver07` | 2,134 | `SampDist` |  | `9542737eee2e` |
| SampleLab | beta ver07 | `SampleLab_beta_ver07` | 2,760 | `SampleLab` |  | `a05ee6dfe80b` |
| ScatterLab | beta ver10 | `ScatterLab_beta_ver10` | 2,990 | `ScatterLab` |  | `df8e370b7ecf` |
| SeriesLab | beta ver07 | `SeriesLab_beta_ver07` | 822 | `SeriesLab` |  | `49e9f6fc87b7` |
| StatDist | beta ver11 | `StatDist_beta_ver11` | 5,561 | `StatDist` |  | `73b2d9b18d60` |
| StudRange | beta ver10 | `StudRange_beta_ver10` | 3,126 | `StudRange` | MicroPython | `9378e065c428` |
| SurvLab | beta ver08 | `SurvLab_beta_ver08` | 2,936 | `SurvLab` |  | `257a5ffc9221` |
| TDist3D | beta ver10 | `TDist3D_beta_ver10` | 1,390 | `TDist3D` |  | `736825ed5bd8` |
| TTestLabG | beta ver09 | `TTestLabG_beta_ver09` | 2,864 | `TTESTLABG` |  | `7b97a46929b5` |
| TTestLab | beta ver10 | `TTestLab_beta_ver10` | 2,921 | `TTESTLAB` |  | `8cca7bce256d` |
| TankLab | beta ver07 | `TankLab_beta_ver07` | 1,258 | `TankLab` |  | `130dd993e464` |
| TestChooser | beta ver11 | `TestChooser_beta_ver11` | 2,070 | `TestChooser` |  | `6b9edd10fb15` |
| TippettLab | beta ver08 | `TippettLab_beta_ver08` | 1,928 | `TippettLab` |  | `9cbdc0b11731` |
| TrendTest | beta ver09 | `TrendTest_beta_ver09` | 2,675 | `TrendTest` |  | `60ab1d5211a9` |
| Sudoku | beta ver04 | `Sudoku_beta_ver04` | 2,116 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `04c83ec1a27b` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v11.py v60 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
