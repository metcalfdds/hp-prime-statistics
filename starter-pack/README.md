# Starter pack for the Virtual Calculator

*v53, 2026-12-23. Built by `tools/make_starter_pack_v10.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All 65 programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v53.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v53_NOTES.md](../docs/changes/StarterPack_v53_NOTES.md).*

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
- The folder `Bonus (optional)` holds `Sudoku_beta_ver03.hpprgm`, a bonus that is not one of the 65 *Statisticles*: Sudoku beta ver03, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver08 | `AgreeLab_beta_ver08` | 3,262 | `AgreeLab` |  | `4762b8c32a5b` |
| AnovaLab | beta ver10 | `AnovaLab_beta_ver10` | 5,202 | `AnovaLab` |  | `275ed162a902` |
| BayesLab | beta ver06 | `BayesLab_beta_ver06` | 2,170 | `BayesLab` |  | `390ee9d6bae5` |
| BayesTree | beta ver10 | `BayesTree_beta_ver10` | 3,743 | `BayesTree` |  | `fba0b369ae45` |
| BenfordLab | beta ver05 | `BenfordLab_beta_ver05` | 1,343 | `BenfordLab` |  | `5ca65b60d8be` |
| BiNorm3D | beta ver07 | `BiNorm3D_beta_ver07` | 1,897 | `BiNorm3D` |  | `f7d64011ef87` |
| BurrLab | beta ver10 | `BurrLab_beta_ver10` | 5,023 | `BurrLab` | MicroPython | `8274813f0349` |
| CICatcher | beta ver06 | `CICatcher_beta_ver06` | 2,612 | `CICatcher` |  | `206dad5a5b8a` |
| CentralLimit | beta ver10 | `CentralLimit_beta_ver10` | 3,174 | `CentralLimit` |  | `8c3acb0ddc68` |
| CheckLab | beta ver04 | `CheckLab_beta_ver04` | 1,030 | `CheckLab` |  | `c6099ec2155e` |
| ChiTable | beta ver06 | `ChiTable_beta_ver06` | 4,125 | `ChiTable` |  | `b30b72d13ca7` |
| CoinLab | beta ver05 | `CoinLab_beta_ver05` | 1,164 | `CoinLab` |  | `7b90dbee604b` |
| ConfoundLab | beta ver05 | `ConfoundLab_beta_ver05` | 1,131 | `ConfoundLab` |  | `f24a74a2b3c3` |
| CorrLab | beta ver05 | `CorrLab_beta_ver05` | 1,300 | `CorrLab` |  | `c96adeaa8c7b` |
| DNAMixLR | beta ver10 | `DNAMixLR_beta_ver10` | 3,891 | `DNAMixLR` |  | `0021a113e464` |
| DataLoad | beta ver06 | `DataLoad_beta_ver06` | 1,415 | `DATALOAD` |  | `c560288d1d2d` |
| DescribeLab | beta ver05 | `DescribeLab_beta_ver05` | 2,633 | `DescribeLab` |  | `81fbb2d5dd42` |
| DesignChooser | beta ver04 | `DesignChooser_beta_ver04` | 978 | `DesignChooser` |  | `da06c0d84069` |
| DiceLab | beta ver09 | `DiceLab_beta_ver09` | 1,127 | `DiceLab` |  | `caf95871599c` |
| DrugSampLab | beta ver05 | `DrugSampLab_beta_ver05` | 3,124 | `DrugSampLab` |  | `65e5365b1dab` |
| EpiStats | beta ver09 | `EpiStats_beta_ver09` | 6,800 | `EpiStats` |  | `21aa46a787ca` |
| ErrorRate | beta ver08 | `ErrorRate_beta_ver08` | 3,064 | `ErrorRate` | MicroPython | `ec727571717a` |
| FDAES | beta ver08 | `FDAES_beta_ver08` | 5,979 | `FDAES` |  | `e2124cd1f23f` |
| FinanceLab | beta ver18 | `FinanceLab_beta_ver18` | 7,824 | `FinanceLab` |  | `8dbb28ecdf21` |
| FishLab | beta ver07 | `FishLab_beta_ver07` | 1,143 | `FishLab` |  | `eb6c4f5b0ab0` |
| FitCheck | beta ver10 | `FitCheck_beta_ver10` | 4,645 | `FitCheck` |  | `db38f4311fb9` |
| GaltonBoard | beta ver07 | `GaltonBoard_beta_ver07` | 2,816 | `GaltonBoard` | MicroPython | `097c26b973cf` |
| GlassLab | beta ver07 | `GlassLab_beta_ver07` | 2,795 | `GlassLab` |  | `c6cbcdf87109` |
| GraphLab | beta ver04 | `GraphLab_beta_ver04` | 774 | `GraphLab` |  | `b297fdc2c717` |
| HotSpotLab | beta ver05 | `HotSpotLab_beta_ver05` | 959 | `HotSpotLab` |  | `1150d4abd7b2` |
| IDLab | beta ver05 | `IDLab_beta_ver05` | 1,572 | `IDLab` |  | `ec4a585bcc4b` |
| LRLab | beta ver06 | `LRLab_beta_ver06` | 2,358 | `LRLab` |  | `2e06973db049` |
| LineupLab | beta ver05 | `LineupLab_beta_ver05` | 1,710 | `LineupLab` |  | `673b209107e4` |
| MeasureLab | beta ver04 | `MeasureLab_beta_ver04` | 1,047 | `MeasureLab` |  | `75a0b7cda893` |
| MetaLab | beta ver04 | `MetaLab_beta_ver04` | 2,386 | `MetaLab` |  | `7dc946f1ff3b` |
| MontyLab | beta ver04 | `MontyLab_beta_ver04` | 1,145 | `MontyLab` |  | `ef83a43a2abf` |
| NetLab | beta ver06 | `NetLab_beta_ver06` | 1,521 | `NetLab` |  | `f38d46c16d52` |
| NetworkLab | beta ver04 | `NetworkLab_beta_ver04` | 930 | `NetworkLab` |  | `960166959253` |
| Norm3 | beta ver06 | `Norm3_beta_ver06` | 1,293 | `Norm3` |  | `16ba1b228c14` |
| NormExplorer | beta ver06 | `NormExplorer_beta_ver06` | 4,588 | `NormExp` | MicroPython | `d23650086653` |
| OCLab | beta ver06 | `OCLab_beta_ver06` | 2,227 | `OCLab` |  | `b0ffb54884bb` |
| PhotoGramLab | beta ver02 | `PhotoGramLab_beta_ver02` | 3,536 | `PhotoGramLab` |  | `52be88c7c218` |
| PowerViz | beta ver06 | `PowerViz_beta_ver06` | 4,465 | `POWERVIZ` |  | `047d10117619` |
| ProfileLab | beta ver05 | `ProfileLab_beta_ver05` | 2,439 | `ProfileLab` |  | `62ce2c58e647` |
| RRLab | beta ver05 | `RRLab_beta_ver05` | 917 | `RRLab` |  | `0cf0997ea510` |
| RTMLab | beta ver05 | `RTMLab_beta_ver05` | 863 | `RTMLab` |  | `8a2189926cd7` |
| RankLab | beta ver10 | `RankLab_beta_ver10` | 5,586 | `RankLab` |  | `5c04ab2b01cc` |
| RateLab | beta ver05 | `RateLab_beta_ver05` | 937 | `RateLab` |  | `8ef15f5d9880` |
| RegressLab | beta ver06 | `RegressLab_beta_ver06` | 2,494 | `RegressLab` |  | `fc051ebf2a3a` |
| ResampLab | beta ver09 | `ResampLab_beta_ver09` | 3,292 | `ResampLab` |  | `0fa01aa46cb3` |
| RiskLab | beta ver06 | `RiskLab_beta_ver06` | 3,407 | `RiskLab` |  | `f9c8d6f46218` |
| SampDist | beta ver05 | `SampDist_beta_ver05` | 2,123 | `SampDist` |  | `cd1ee792c906` |
| SampleLab | beta ver05 | `SampleLab_beta_ver05` | 2,735 | `SampleLab` |  | `69a4f25728be` |
| ScatterLab | beta ver08 | `ScatterLab_beta_ver08` | 2,976 | `ScatterLab` |  | `5fbce274d61e` |
| SeriesLab | beta ver05 | `SeriesLab_beta_ver05` | 811 | `SeriesLab` |  | `ff8f3ff9fe71` |
| StatDist | beta ver09 | `StatDist_beta_ver09` | 5,546 | `StatDist` |  | `19e60288d3af` |
| StudRange | beta ver08 | `StudRange_beta_ver08` | 3,114 | `StudRange` | MicroPython | `c094d574db42` |
| SurvLab | beta ver06 | `SurvLab_beta_ver06` | 2,924 | `SurvLab` |  | `47995210537c` |
| TDist3D | beta ver08 | `TDist3D_beta_ver08` | 1,377 | `TDist3D` |  | `c4ca9208a9a0` |
| TTestLabG | beta ver07 | `TTestLabG_beta_ver07` | 2,855 | `TTESTLABG` |  | `330eaf68012b` |
| TTestLab | beta ver08 | `TTestLab_beta_ver08` | 2,912 | `TTESTLAB` |  | `42e9b7b4e036` |
| TankLab | beta ver05 | `TankLab_beta_ver05` | 1,246 | `TankLab` |  | `fad9f2902cec` |
| TestChooser | beta ver09 | `TestChooser_beta_ver09` | 2,056 | `TestChooser` |  | `2724d5cb3b3c` |
| TippettLab | beta ver06 | `TippettLab_beta_ver06` | 1,905 | `TippettLab` |  | `dd3747e9160d` |
| TrendTest | beta ver07 | `TrendTest_beta_ver07` | 2,667 | `TrendTest` |  | `9ea94239a439` |
| Sudoku | beta ver03 | `Sudoku_beta_ver03` | 2,112 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `e4b0e44293a0` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v10.py v54 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
