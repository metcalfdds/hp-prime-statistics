# Starter pack v50: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v50 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `938ae19474f6`.

## Why

Round 133 gave every program the next version after v49 was built: the opening page gives a first activity, one thing to try with the keys to press, and Help begins with a new page on how to read the result. The words are ChatGPT's, and no calculation was changed. `verify/round134/README.md` is the account of this build.

## What changed

- **All 64 programs' files and Sudoku's**, in the table below, each in the place of the older one. What round 133 changed is in `verify/round133/README.md`.
- **`READ_ME_FIRST.txt`** names v50, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v49's, byte for byte.

| Program | In v49 | In v50 |
|---|---|---|
| AgreeLab | ver05 | ver06 |
| AnovaLab | ver08 | ver09 |
| BayesLab | ver05 | ver06 |
| BayesTree | ver07 | ver08 |
| BenfordLab | ver04 | ver05 |
| BiNorm3D | ver06 | ver07 |
| BurrLab | ver09 | ver10 |
| CentralLimit | ver08 | ver09 |
| CheckLab | ver03 | ver04 |
| ChiTable | ver04 | ver05 |
| CICatcher | ver04 | ver05 |
| CoinLab | ver04 | ver05 |
| ConfoundLab | ver04 | ver05 |
| CorrLab | ver04 | ver05 |
| DataLoad | ver04 | ver05 |
| DescribeLab | ver04 | ver05 |
| DesignChooser | ver03 | ver04 |
| DiceLab | ver07 | ver08 |
| DNAMixLR | ver08 | ver09 |
| DrugSampLab | ver04 | ver05 |
| EpiStats | ver08 | ver09 |
| ErrorRate | ver06 | ver07 |
| FDAES | ver06 | ver07 |
| FinanceLab | ver15 | ver16 |
| FishLab | ver06 | ver07 |
| FitCheck | ver08 | ver09 |
| GaltonBoard | ver05 | ver06 |
| GlassLab | ver06 | ver07 |
| GraphLab | ver03 | ver04 |
| HotSpotLab | ver04 | ver05 |
| IDLab | ver04 | ver05 |
| LineupLab | ver04 | ver05 |
| LRLab | ver05 | ver06 |
| MeasureLab | ver03 | ver04 |
| MetaLab | ver03 | ver04 |
| MontyLab | ver03 | ver04 |
| NetLab | ver05 | ver06 |
| NetworkLab | ver03 | ver04 |
| Norm3 | ver04 | ver05 |
| NormExplorer | ver04 | ver05 |
| OCLab | ver05 | ver06 |
| PowerViz | ver04 | ver05 |
| ProfileLab | ver04 | ver05 |
| RankLab | ver08 | ver09 |
| RateLab | ver04 | ver05 |
| RegressLab | ver05 | ver06 |
| ResampLab | ver07 | ver08 |
| RiskLab | ver04 | ver05 |
| RRLab | ver04 | ver05 |
| RTMLab | ver04 | ver05 |
| SampDist | ver04 | ver05 |
| SampleLab | ver04 | ver05 |
| ScatterLab | ver05 | ver06 |
| SeriesLab | ver04 | ver05 |
| StatDist | ver06 | ver07 |
| StudRange | ver07 | ver08 |
| Sudoku | ver02 | ver03 |
| SurvLab | ver04 | ver05 |
| TankLab | ver04 | ver05 |
| TDist3D | ver06 | ver07 |
| TestChooser | ver07 | ver08 |
| TippettLab | ver05 | ver06 |
| TrendTest | ver06 | ver07 |
| TTestLab | ver06 | ver07 |
| TTestLabG | ver05 | ver06 |

## What has been tested

- The first pass built the pack without checked files (`verify/round134/pack_v50_pass1_output.txt`). Each of the 65 files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 65 of 65. The calculator was closed and the file copied back before anything ran (`verify/round134/vc/vc_record.txt`, with every file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round134/pack_v50_pass2_output.txt`).
- `verify/round134/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

**This round Checked the programs and did not run them.** What was run on the Virtual Calculator in round 133, and what it showed, is in `verify/round133/calculator_check.md`.

**Not tried on a G1 or a G2** as this pack.
