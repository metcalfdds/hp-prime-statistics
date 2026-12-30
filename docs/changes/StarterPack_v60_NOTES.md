# Starter pack v60: notes (30 December 2026)

Built by `tools/make_starter_pack_v12.py v60 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `f2d34672b6f2`.

## Why

Round 150 gave every program its next version: a list of three or more things has a comma before its last "and" or "or" (Roger, 30 December 2026: "House style is to use the Oxford comma--sweep everything for that"). `verify/round150/README.md` is the account of the programs and of the tests, and `docs/changes/` has a note for each program.

## What changed

- **All 71 programs' files and Sudoku's** are new.
- **`READ_ME_FIRST.txt`** names v60, its table gives the new labels, and its lists have the comma too.
- **The sample data** (`M1.hpmat`) is v59's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round150/pack_v60_pass1_output.txt`). The files went onto a factory-clean Virtual Calculator and were Checked there: "No errors in the program", 72 of 72. Nothing was run on those files: the calculator was closed after Check, and the files it wrote back were copied out (`verify/round150/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round150/pack_v60_pass2_output.txt`).
- `verify/round150/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v59.

What was run on the Virtual Calculator, and what it showed, is in `verify/round150/calculator_check.md`: that was on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
