# Starter pack v48: notes (22 December 2026)

Built by `tools/make_starter_pack_v10.py v48 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `06b8277871e0`.

## Why

Every program in the pack has a newer version than the one in v47. The reading of all the programs (rounds 105 to 126, 22 December 2026) mended faults in them and held them to one written standard (`verify/standard/README.md`), and v47 still had the versions of 21 December. Roger asked for the downloads to be built again that evening ("Rebuild the downloads"). `verify/round128/README.md` is the round's account.

## What changed

- **All 65 programs' files** (the 64 and Sudoku), each in the place of the older one. What changed in a program is in its own note, `docs/changes/<Name>_beta_verNN_CHANGES.md`.
- **`READ_ME_FIRST.txt`** names v48, and its table gives the new labels. Its step 2 is v47's: an older copy has a lower number in its label, so the step's rule covers it.
- **The sample data** (`M1.hpmat`) is v47's, byte for byte.

| Program | In v47 | In v48 |
|---|---|---|
| AgreeLab | ver03 | ver04 |
| AnovaLab | ver02 | ver07 |
| BayesLab | ver02 | ver03 |
| BayesTree | ver03 | ver07 |
| BenfordLab | ver02 | ver04 |
| BiNorm3D | ver03 | ver04 |
| BurrLab | ver03 | ver07 |
| CentralLimit | ver05 | ver08 |
| CheckLab | ver01 | ver02 |
| ChiTable | ver02 | ver03 |
| CICatcher | ver02 | ver03 |
| CoinLab | ver03 | ver04 |
| ConfoundLab | ver02 | ver03 |
| CorrLab | ver03 | ver04 |
| DataLoad | ver02 | ver04 |
| DescribeLab | ver02 | ver03 |
| DesignChooser | ver02 | ver03 |
| DiceLab | ver03 | ver07 |
| DNAMixLR | ver04 | ver08 |
| DrugSampLab | ver02 | ver03 |
| EpiStats | ver03 | ver07 |
| ErrorRate | ver03 | ver06 |
| FDAES | ver01 | ver06 |
| FinanceLab | ver11 | ver15 |
| FishLab | ver04 | ver06 |
| FitCheck | ver04 | ver07 |
| GaltonBoard | ver02 | ver05 |
| GlassLab | ver03 | ver06 |
| GraphLab | ver01 | ver02 |
| HotSpotLab | ver02 | ver03 |
| IDLab | ver03 | ver04 |
| LineupLab | ver03 | ver04 |
| LRLab | ver04 | ver05 |
| MeasureLab | ver02 | ver03 |
| MetaLab | ver02 | ver03 |
| MontyLab | ver02 | ver03 |
| NetLab | ver03 | ver04 |
| NetworkLab | ver02 | ver03 |
| Norm3 | ver02 | ver04 |
| NormExplorer | ver01 | ver04 |
| OCLab | ver02 | ver03 |
| PowerViz | ver02 | ver04 |
| ProfileLab | ver03 | ver04 |
| RankLab | ver02 | ver07 |
| RateLab | ver02 | ver03 |
| RegressLab | ver02 | ver04 |
| ResampLab | ver02 | ver07 |
| RiskLab | ver02 | ver03 |
| RRLab | ver02 | ver03 |
| RTMLab | ver02 | ver03 |
| SampDist | ver01 | ver03 |
| SampleLab | ver02 | ver03 |
| ScatterLab | ver02 | ver05 |
| SeriesLab | ver02 | ver03 |
| StatDist | ver01 | ver06 |
| StudRange | ver02 | ver06 |
| Sudoku | ver01 | ver02 |
| SurvLab | ver02 | ver03 |
| TankLab | ver02 | ver04 |
| TDist3D | ver02 | ver06 |
| TestChooser | ver02 | ver07 |
| TippettLab | ver04 | ver05 |
| TrendTest | ver02 | ver04 |
| TTestLab | ver02 | ver05 |
| TTestLabG | ver02 | ver04 |

## What has been tested

- The first pass built the pack without checked files (`verify/round128/pack_v48_pass1_output.txt`). Each program's file from that pass went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 65 of 65. The calculator was closed and the file copied back before anything ran (`verify/round128/vc/vc_record.txt`, with every file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round128/pack_v48_pass2_output.txt`).
- `verify/round128/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

**This round Checked the programs and did not run them.** What was run on the Virtual Calculator before, and what it showed, is in each program's change note and in rounds 105 to 126.

**Not tried on a G1 or a G2** as this pack.
