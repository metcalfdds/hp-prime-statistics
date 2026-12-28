# Starter pack v54: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v54 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `caf9dc53e6a1`.

## Why

Round 141 gave each of the 65 programs its next version: every first screen now says "Teaching aid only. Not validated for clinical, forensic or legal use." (ChatGPT, in the BUS, 24 December 2026: "Roger approved the teaching-aid warning. Approved opening wording for all programs: “Teaching aid only. Not validated for clinical, forensic or legal use.” Please use the same wording across the set, wrap it as needed, and verify it fits on the opening screens."). `verify/round141/README.md` is the account of the programs and of the tests.

## What changed

- **All 65 programs' files**, in the table below, each in the place of the older one.
- **Sudoku's file** is v53's, byte for byte.
- **`READ_ME_FIRST.txt`** names v54, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v53's, byte for byte.

| Program | In v53 | In v54 |
|---|---|---|
| AgreeLab | ver08 | ver09 |
| AnovaLab | ver10 | ver11 |
| BayesLab | ver06 | ver07 |
| BayesTree | ver10 | ver11 |
| BenfordLab | ver05 | ver06 |
| BiNorm3D | ver07 | ver08 |
| BurrLab | ver10 | ver11 |
| CentralLimit | ver10 | ver11 |
| CheckLab | ver04 | ver05 |
| ChiTable | ver06 | ver07 |
| CICatcher | ver06 | ver07 |
| CoinLab | ver05 | ver06 |
| ConfoundLab | ver05 | ver06 |
| CorrLab | ver05 | ver06 |
| DataLoad | ver06 | ver07 |
| DescribeLab | ver05 | ver06 |
| DesignChooser | ver04 | ver05 |
| DiceLab | ver09 | ver10 |
| DNAMixLR | ver10 | ver11 |
| DrugSampLab | ver05 | ver06 |
| EpiStats | ver09 | ver10 |
| ErrorRate | ver08 | ver09 |
| FDAES | ver08 | ver09 |
| FinanceLab | ver18 | ver19 |
| FishLab | ver07 | ver08 |
| FitCheck | ver10 | ver11 |
| GaltonBoard | ver07 | ver08 |
| GlassLab | ver07 | ver08 |
| GraphLab | ver04 | ver05 |
| HotSpotLab | ver05 | ver06 |
| IDLab | ver05 | ver06 |
| LineupLab | ver05 | ver06 |
| LRLab | ver06 | ver07 |
| MeasureLab | ver04 | ver05 |
| MetaLab | ver04 | ver05 |
| MontyLab | ver04 | ver05 |
| NetLab | ver06 | ver07 |
| NetworkLab | ver04 | ver05 |
| Norm3 | ver06 | ver07 |
| NormExplorer | ver06 | ver07 |
| OCLab | ver06 | ver07 |
| PhotoGramLab | ver02 | ver03 |
| PowerViz | ver06 | ver07 |
| ProfileLab | ver05 | ver06 |
| RankLab | ver10 | ver11 |
| RateLab | ver05 | ver06 |
| RegressLab | ver06 | ver07 |
| ResampLab | ver09 | ver10 |
| RiskLab | ver06 | ver07 |
| RRLab | ver05 | ver06 |
| RTMLab | ver05 | ver06 |
| SampDist | ver05 | ver06 |
| SampleLab | ver05 | ver06 |
| ScatterLab | ver08 | ver09 |
| SeriesLab | ver05 | ver06 |
| StatDist | ver09 | ver10 |
| StudRange | ver08 | ver09 |
| SurvLab | ver06 | ver07 |
| TankLab | ver05 | ver06 |
| TDist3D | ver08 | ver09 |
| TestChooser | ver09 | ver10 |
| TippettLab | ver06 | ver07 |
| TrendTest | ver07 | ver08 |
| TTestLab | ver08 | ver09 |
| TTestLabG | ver07 | ver08 |

## What has been tested

- The first pass built the pack without checked files (`verify/round141/pack_v54_pass1_output.txt`). Each of the 65 new files went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program", 65 of 65. Nothing was run on these files: the calculator was closed after Check and the file it wrote back was kept (`verify/round141/calculator_check.md`; `verify/round141/checked_sha256.txt` has each file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round141/pack_v54_pass2_output.txt`).
- ResampLab's file was mended on 28 December, after those passes (a stop with very small values; the round's README). It was Checked again that day, alone on a factory-clean calculator, "No errors in the program", and the pack was built again with that file. The other 64 files are the ones Checked on 25 December.
- `verify/round141/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, with the SHA-256 of the checked files, and with pack v53: all 65 programs have a new file, and Sudoku's did not change.

What was run on the Virtual Calculator, and what it showed (the first screen of each of the 65), is in `verify/round141/calculator_check.md`: that was a second pass, on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
