# Starter pack v52: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v52 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `dfb8556465f8`.

## Why

Round 138 gave five programs the next version after v51 was built: each says in words a short form that round 135 had found too late ("analysis of variance", "True positive rate", "the correlation coefficient", "least-sq", "std dev"). No calculation was changed. `verify/round138/README.md` is the account of the programs and of this build.

## What changed

- **Five programs' files**, in the table below, each in the place of the older one.
- **The other 60 files** (59 programs and Sudoku) are v51's, byte for byte.
- **`READ_ME_FIRST.txt`** names v52, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v51's, byte for byte.

| Program | In v51 | In v52 |
|---|---|---|
| AgreeLab | ver07 | ver08 |
| BayesTree | ver09 | ver10 |
| FinanceLab | ver17 | ver18 |
| ScatterLab | ver07 | ver08 |
| StatDist | ver08 | ver09 |

## What has been tested

- The first pass built the pack without checked files (`verify/round138/pack_v52_pass1_output.txt`). Each of the five new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 5 of 5. The calculator was closed and the file copied back before anything ran (`verify/round138/vc/vc_record.txt`). BayesTree was done twice, because its first text of the round was mended; the file in the pack is the second.
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round138/pack_v52_pass2_output.txt`).
- `verify/round138/compare_downloads.py` opened the finished zip and compared it with the repository again, 65 of 65, and with pack v51: the five files changed and no other.

What was run on the Virtual Calculator of the five programs, and what it showed, is in `verify/round138/calculator_check.md`: that was done on calculators whose files were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
