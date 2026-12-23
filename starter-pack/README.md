# Starter pack for the Virtual Calculator

*v49, 2026-12-23. Built by `tools/make_starter_pack_v10.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*

All 64 programs in one zip, ready for the free **HP Prime Virtual Calculator** on a Windows PC: no Connectivity Kit, no copying and pasting. Download **[HP_Prime_Statistics_Starter_Pack_v49.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip)** (one file).

*How this pack was tested on the Virtual Calculator: [docs/changes/StarterPack_v49_NOTES.md](../docs/changes/StarterPack_v49_NOTES.md).*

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
- The folder `Bonus (optional)` holds `Sudoku_beta_ver02.hpprgm`, a bonus that is not one of the 64 *Statisticles*: Sudoku beta ver02, a Sudoku puzzle game that keeps a record of the games you finish for a class experiment. Copy it into the Prime folder too if you want it, in the same way (calculator closed).

### Good to know
- Windows asks before it replaces a file of the same name. Replacing it replaces that program on the calculator.
- On a real HP Prime (G1 or G2), send programs with the Connectivity Kit instead, a few at a time: copying files works only for the Virtual Calculator.
- Each program's source, its change notes and how it was tested are in the repository: programs/, docs/changes/ and verify/.

## What is in the pack

| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |
|---|---|---|---|---|---|---|
| AgreeLab | beta ver05 | `AgreeLab_beta_ver05` | 3,219 | `AgreeLab` |  | `a3a06bdb56b4` |
| AnovaLab | beta ver08 | `AnovaLab_beta_ver08` | 5,163 | `AnovaLab` |  | `dfadb5028c3f` |
| BayesLab | beta ver05 | `BayesLab_beta_ver05` | 2,139 | `BayesLab` |  | `85e987a2d4cf` |
| BayesTree | beta ver07 | `BayesTree_beta_ver07` | 3,687 | `BayesTree` |  | `dabdd0dce5a1` |
| BenfordLab | beta ver04 | `BenfordLab_beta_ver04` | 1,314 | `BenfordLab` |  | `bb6e8f7081aa` |
| BiNorm3D | beta ver06 | `BiNorm3D_beta_ver06` | 1,866 | `BiNorm3D` |  | `d408ac7d6b60` |
| BurrLab | beta ver09 | `BurrLab_beta_ver09` | 4,991 | `BurrLab` | MicroPython | `c6f85bc71ab4` |
| CICatcher | beta ver04 | `CICatcher_beta_ver04` | 2,576 | `CICatcher` |  | `cc7d5adbf962` |
| CentralLimit | beta ver08 | `CentralLimit_beta_ver08` | 3,167 | `CentralLimit` |  | `56e3535af64c` |
| CheckLab | beta ver03 | `CheckLab_beta_ver03` | 1,000 | `CheckLab` |  | `090d16586aad` |
| ChiTable | beta ver04 | `ChiTable_beta_ver04` | 4,087 | `ChiTable` |  | `813009f6d0f3` |
| CoinLab | beta ver04 | `CoinLab_beta_ver04` | 1,132 | `CoinLab` |  | `dfd877be0a6c` |
| ConfoundLab | beta ver04 | `ConfoundLab_beta_ver04` | 1,100 | `ConfoundLab` |  | `6be19fc375e3` |
| CorrLab | beta ver04 | `CorrLab_beta_ver04` | 1,269 | `CorrLab` |  | `30c87fae6f88` |
| DNAMixLR | beta ver08 | `DNAMixLR_beta_ver08` | 3,838 | `DNAMixLR` |  | `c625068aea24` |
| DataLoad | beta ver04 | `DataLoad_beta_ver04` | 1,368 | `DATALOAD` |  | `10ac9ec62881` |
| DescribeLab | beta ver04 | `DescribeLab_beta_ver04` | 2,605 | `DescribeLab` |  | `275864b9f6b7` |
| DesignChooser | beta ver03 | `DesignChooser_beta_ver03` | 949 | `DesignChooser` |  | `1f788e6b051a` |
| DiceLab | beta ver07 | `DiceLab_beta_ver07` | 1,094 | `DiceLab` |  | `906e24b9082c` |
| DrugSampLab | beta ver04 | `DrugSampLab_beta_ver04` | 3,092 | `DrugSampLab` |  | `fdaa04a30673` |
| EpiStats | beta ver08 | `EpiStats_beta_ver08` | 6,758 | `EpiStats` |  | `d0a7cab9f49a` |
| ErrorRate | beta ver06 | `ErrorRate_beta_ver06` | 3,027 | `ErrorRate` | MicroPython | `e7e74c898ab7` |
| FDAES | beta ver06 | `FDAES_beta_ver06` | 5,928 | `FDAES` |  | `b8045243a516` |
| FinanceLab | beta ver15 | `FinanceLab_beta_ver15` | 7,819 | `FinanceLab` |  | `b153de81818c` |
| FishLab | beta ver06 | `FishLab_beta_ver06` | 1,112 | `FishLab` |  | `2635ef650da9` |
| FitCheck | beta ver08 | `FitCheck_beta_ver08` | 4,604 | `FitCheck` |  | `24ce83cb90a6` |
| GaltonBoard | beta ver05 | `GaltonBoard_beta_ver05` | 2,779 | `GaltonBoard` | MicroPython | `c093c569c053` |
| GlassLab | beta ver06 | `GlassLab_beta_ver06` | 2,764 | `GlassLab` |  | `a89ce22b02b3` |
| GraphLab | beta ver03 | `GraphLab_beta_ver03` | 744 | `GraphLab` |  | `26486109929a` |
| HotSpotLab | beta ver04 | `HotSpotLab_beta_ver04` | 929 | `HotSpotLab` |  | `977aaba62be2` |
| IDLab | beta ver04 | `IDLab_beta_ver04` | 1,544 | `IDLab` |  | `286243ba367f` |
| LRLab | beta ver05 | `LRLab_beta_ver05` | 2,327 | `LRLab` |  | `44cc0464754e` |
| LineupLab | beta ver04 | `LineupLab_beta_ver04` | 1,682 | `LineupLab` |  | `92be60fef5f7` |
| MeasureLab | beta ver03 | `MeasureLab_beta_ver03` | 1,015 | `MeasureLab` |  | `ba8c7d231b9c` |
| MetaLab | beta ver03 | `MetaLab_beta_ver03` | 2,356 | `MetaLab` |  | `9d0074baa437` |
| MontyLab | beta ver03 | `MontyLab_beta_ver03` | 1,114 | `MontyLab` |  | `5fdcf7370f52` |
| NetLab | beta ver05 | `NetLab_beta_ver05` | 1,491 | `NetLab` |  | `20fbafc0602a` |
| NetworkLab | beta ver03 | `NetworkLab_beta_ver03` | 901 | `NetworkLab` |  | `772e1cdfafaf` |
| Norm3 | beta ver04 | `Norm3_beta_ver04` | 1,236 | `Norm3` |  | `a63c3a057700` |
| NormExplorer | beta ver04 | `NormExplorer_beta_ver04` | 4,551 | `NormExp` | MicroPython | `8c704576884c` |
| OCLab | beta ver05 | `OCLab_beta_ver05` | 2,197 | `OCLab` |  | `aa623fa55180` |
| PowerViz | beta ver04 | `PowerViz_beta_ver04` | 4,427 | `POWERVIZ` |  | `6250515730e5` |
| ProfileLab | beta ver04 | `ProfileLab_beta_ver04` | 2,410 | `ProfileLab` |  | `a1a8a89b2314` |
| RRLab | beta ver04 | `RRLab_beta_ver04` | 889 | `RRLab` |  | `bbbceea58dc7` |
| RTMLab | beta ver04 | `RTMLab_beta_ver04` | 835 | `RTMLab` |  | `086a0e39d6db` |
| RankLab | beta ver08 | `RankLab_beta_ver08` | 5,548 | `RankLab` |  | `beee36a83c24` |
| RateLab | beta ver04 | `RateLab_beta_ver04` | 908 | `RateLab` |  | `2e8df8597ee3` |
| RegressLab | beta ver05 | `RegressLab_beta_ver05` | 2,462 | `RegressLab` |  | `3d96afc885bf` |
| ResampLab | beta ver07 | `ResampLab_beta_ver07` | 3,252 | `ResampLab` |  | `cd5bb59b807d` |
| RiskLab | beta ver04 | `RiskLab_beta_ver04` | 3,367 | `RiskLab` |  | `9b67ec8d77ef` |
| SampDist | beta ver04 | `SampDist_beta_ver04` | 2,094 | `SampDist` |  | `52ca9718ec2b` |
| SampleLab | beta ver04 | `SampleLab_beta_ver04` | 2,704 | `SampleLab` |  | `34fb08041a10` |
| ScatterLab | beta ver05 | `ScatterLab_beta_ver05` | 2,925 | `ScatterLab` |  | `b9ac2c2b23ae` |
| SeriesLab | beta ver04 | `SeriesLab_beta_ver04` | 783 | `SeriesLab` |  | `0b84f2c9c1b6` |
| StatDist | beta ver06 | `StatDist_beta_ver06` | 5,489 | `StatDist` |  | `ab02642a6fc7` |
| StudRange | beta ver07 | `StudRange_beta_ver07` | 3,073 | `StudRange` | MicroPython | `5a81256d8f98` |
| SurvLab | beta ver04 | `SurvLab_beta_ver04` | 2,888 | `SurvLab` |  | `87d5715a9730` |
| TDist3D | beta ver06 | `TDist3D_beta_ver06` | 1,347 | `TDist3D` |  | `96868a9d4bb7` |
| TTestLabG | beta ver05 | `TTestLabG_beta_ver05` | 2,804 | `TTESTLABG` |  | `61bce52c1d3b` |
| TTestLab | beta ver06 | `TTestLab_beta_ver06` | 2,861 | `TTESTLAB` |  | `c39a11116264` |
| TankLab | beta ver04 | `TankLab_beta_ver04` | 1,216 | `TankLab` |  | `4da45b4eb512` |
| TestChooser | beta ver07 | `TestChooser_beta_ver07` | 2,005 | `TestChooser` |  | `205219ed9071` |
| TippettLab | beta ver05 | `TippettLab_beta_ver05` | 1,875 | `TippettLab` |  | `543b60cfae4a` |
| TrendTest | beta ver06 | `TrendTest_beta_ver06` | 2,638 | `TrendTest` |  | `32c5bfc31b4d` |
| Sudoku | beta ver02 | `Sudoku_beta_ver02` | 2,081 | `Sudoku` | bonus, in `Bonus (optional)` (not one of the *Statisticles*) | `966d7d70ace4` |

*The checksum is the first 12 hex digits of SHA-256 over the program's source (line endings made LF, trailing blank lines dropped): the file in `programs/` (or, for the bonus, `extras/sudoku/`) it was built from. Every file in the zip was read back and matched its source before the zip was written.*

## Building it again

`python3 tools/make_starter_pack_v10.py v50 --kit PATH_TO_hp-prime-kit --checked FOLDER`, with the next number, after a program changes. The tool names each file, checks the names, builds with hp-prime-kit (MIT, [JordiRigau/hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit)), builds the sample matrix from `data-loader/examples/rossi.csv`, reads every file back, and writes the zip and this page. With `--checked` it carries each program as the Virtual Calculator wrote it back after one Check there (the same source plus its compiled block), so students never Check; it stops if a checked file's source differs from `programs/`. Build without `--checked` first, load that pack on the Virtual Calculator, Check each changed program, close it, and copy those files into FOLDER. Move the older zip out of this folder.

*Free for educational and personal use. © 2026 Roger Metcalf.*
