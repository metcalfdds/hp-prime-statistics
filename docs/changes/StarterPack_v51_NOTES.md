# Starter pack v51: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v51 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `621700b1bd54`.

## Why

Round 135 gave 27 programs the next version after v50 was built: each says in words the short forms it uses (SD, df, CI and the like), most of them in a "Words:" block on the first Help page. No calculation was changed. `verify/round136/README.md` is the account of this build, and `verify/round135/README.md` of the programs.

## What changed

- **27 programs' files**, in the table below, each in the place of the older one.
- **The other 38 files** (37 programs and Sudoku) are v50's, byte for byte.
- **`READ_ME_FIRST.txt`** names v51, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v50's, byte for byte.

| Program | In v50 | In v51 |
|---|---|---|
| AgreeLab | ver06 | ver07 |
| AnovaLab | ver09 | ver10 |
| BayesTree | ver08 | ver09 |
| CentralLimit | ver09 | ver10 |
| ChiTable | ver05 | ver06 |
| CICatcher | ver05 | ver06 |
| DataLoad | ver05 | ver06 |
| DiceLab | ver08 | ver09 |
| DNAMixLR | ver09 | ver10 |
| ErrorRate | ver07 | ver08 |
| FDAES | ver07 | ver08 |
| FinanceLab | ver16 | ver17 |
| FitCheck | ver09 | ver10 |
| GaltonBoard | ver06 | ver07 |
| Norm3 | ver05 | ver06 |
| NormExplorer | ver05 | ver06 |
| PowerViz | ver05 | ver06 |
| RankLab | ver09 | ver10 |
| ResampLab | ver08 | ver09 |
| RiskLab | ver05 | ver06 |
| ScatterLab | ver06 | ver07 |
| StatDist | ver07 | ver08 |
| SurvLab | ver05 | ver06 |
| TDist3D | ver07 | ver08 |
| TestChooser | ver08 | ver09 |
| TTestLab | ver07 | ver08 |
| TTestLabG | ver06 | ver07 |

## What has been tested

- The first pass built the pack without checked files (`verify/round136/pack_v51_pass1_output.txt`). Each of the 27 new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 27 of 27. The calculator was closed and the file copied back before anything ran (`verify/round136/vc/vc_record.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round136/pack_v51_pass2_output.txt`).
- `verify/round136/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

What was run on the Virtual Calculator of the 27 programs, and what it showed, is in `verify/round135/calculator_check.md`: that was done on calculators whose files were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
