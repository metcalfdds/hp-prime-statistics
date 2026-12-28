# Starter pack v55: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v55 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `380d4e77cac9`.

## Why

Round 142 gave three programs their next version. Norm3 and EpiStats show the warning "Teaching aid only. Not validated for clinical, forensic or legal use." in a message box when they are called from Home with their numbers (Gemini, in the BUS, 28 December 2026, among Roger's decisions: "Home-argument warnings (Norm3 & EpiStats2x2): Add the approved opening warning ("Teaching aid only. Not validated for clinical, forensic or legal use.") even when called directly from Home with arguments."). Norm3's first page of Help and AnovaLab's first screen have words that ChatGPT handed over on 25 December 2026. `verify/round142/README.md` is the account of the programs and of the tests.

## What changed

- **Three programs' files**, in the table below, each in the place of the older one.
- **The other 62 programs' files and Sudoku's** are v54's, byte for byte.
- **`READ_ME_FIRST.txt`** names v55, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v54's, byte for byte.

| Program | In v54 | In v55 |
|---|---|---|
| AnovaLab | ver11 | ver12 |
| EpiStats | ver10 | ver11 |
| Norm3 | ver07 | ver08 |

## What has been tested

- The first pass built the pack without checked files (`verify/round142/pack_v55_pass1_output.txt`). Each of the three new files went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program", 3 of 3. Nothing was run on these files: the calculator was closed after Check and the file it wrote back was copied out (`verify/round142/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round142/pack_v55_pass2_output.txt`).
- `verify/round142/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, with the SHA-256 of the three checked files, and with pack v54: three programs have a new file, and the other 62 and Sudoku did not change.

What was run on the Virtual Calculator, and what it showed (both calls typed in Home, Norm3's Help, AnovaLab's preset), is in `verify/round142/calculator_check.md`: that was a second pass, on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
