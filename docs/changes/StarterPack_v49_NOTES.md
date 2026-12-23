# Starter pack v49: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v49 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `82c2741c6f06`.

## Why

Two rounds changed programs after v48 was built. Round 127 mended small faults that the check of all the programs on the Virtual Calculator had found. Round 129 put Hewlett-Packard's published examples, with credit, into twelve programs. `verify/round130/README.md` is the account of this build.

## What changed

- **31 programs' files**, in the table below, each in the place of the older one. What changed in a program is in its own note, `docs/changes/<Name>_beta_verNN_CHANGES.md`.
- **The other 33 programs and Sudoku** are v48's files, byte for byte.
- **`READ_ME_FIRST.txt`** names v49, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v48's, byte for byte.

| Program | In v48 | In v49 | Has HP's examples |
|---|---|---|---|
| AgreeLab | ver04 | ver05 |  |
| AnovaLab | ver07 | ver08 | yes |
| BayesLab | ver03 | ver05 | yes |
| BiNorm3D | ver04 | ver06 | yes |
| BurrLab | ver07 | ver09 | yes |
| CheckLab | ver02 | ver03 |  |
| ChiTable | ver03 | ver04 |  |
| CICatcher | ver03 | ver04 |  |
| ConfoundLab | ver03 | ver04 |  |
| DescribeLab | ver03 | ver04 |  |
| DrugSampLab | ver03 | ver04 |  |
| EpiStats | ver07 | ver08 | yes |
| FitCheck | ver07 | ver08 |  |
| GraphLab | ver02 | ver03 |  |
| HotSpotLab | ver03 | ver04 |  |
| NetLab | ver04 | ver05 |  |
| OCLab | ver03 | ver05 | yes |
| RankLab | ver07 | ver08 | yes |
| RateLab | ver03 | ver04 |  |
| RegressLab | ver04 | ver05 | yes |
| RiskLab | ver03 | ver04 |  |
| RRLab | ver03 | ver04 |  |
| RTMLab | ver03 | ver04 |  |
| SampDist | ver03 | ver04 |  |
| SampleLab | ver03 | ver04 |  |
| SeriesLab | ver03 | ver04 |  |
| StudRange | ver06 | ver07 | yes |
| SurvLab | ver03 | ver04 |  |
| TrendTest | ver04 | ver06 | yes |
| TTestLab | ver05 | ver06 | yes |
| TTestLabG | ver04 | ver05 | yes |

## What has been tested

- The first pass built the pack without checked files (`verify/round130/pack_v49_pass1_output.txt`). Each of the 31 new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 31 of 31. The calculator was closed and the file copied back before anything ran (`verify/round130/vc/vc_record.txt`, with every file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round130/pack_v49_pass2_output.txt`).
- `verify/round130/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

**This round Checked the programs and did not run them.** What was run on the Virtual Calculator, and what it showed, is in each program's change note and in the accounts of rounds 127 and 129.

**Not tried on a G1 or a G2** as this pack.
