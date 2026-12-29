# Starter pack v58: notes (29 December 2026)

Built by `tools/make_starter_pack_v10.py v58 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `ffc8cabce25c`.

## Why

Round 146 gave Norm3 its next version. The first line of the page "Help: reading the result" says "Light red shows the proportion of scores above x₀."; it said "Red" before, and the picture draws that area in light red. The page says "proportion" in the four lines that said "share". `verify/round146/README.md` is the account of the program and of the tests.

## What changed

- **One program's file**: `Norm3_beta_ver09.hpprgm` is in the place of `Norm3_beta_ver08.hpprgm`.
- **The other 70 programs' files and Sudoku's** are v57's, byte for byte.
- **`READ_ME_FIRST.txt`** names v58, and its table gives the new label.
- **The sample data** (`M1.hpmat`) is v57's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round146/pack_v58_pass1_output.txt`). Norm3's new file went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program". Nothing was run on that file: the calculator was closed after Check, and the file it wrote back was copied out (`verify/round146/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round146/pack_v58_pass2_output.txt`).
- `verify/round146/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v57.

What was run on the Virtual Calculator, and what it showed, is in `verify/round146/calculator_check.md`: that was a second pass, on a file that was thrown away, not on the file in this pack.

**Not tried on a G1 or a G2** as this pack.
