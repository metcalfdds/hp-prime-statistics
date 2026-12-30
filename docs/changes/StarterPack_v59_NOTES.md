# Starter pack v59: notes (29 December 2026)

Built by `tools/make_starter_pack_v10.py v59 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `f16b9a4a5b5f`.

## Why

Round 148 gave every program its next version: each instruction on a screen is a whole sentence that says what to press, tap, drag or type (Roger, 29 December 2026: "you need to fix ALL the ... screens so it is CLEAR what to do---"). `verify/round148/README.md` is the account of the programs and of the tests, and `docs/changes/` has a note for each program.

## What changed

- **All 71 programs' files and Sudoku's** are new.
- **`READ_ME_FIRST.txt`** names v59, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v58's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round148/pack_v59_pass1_output.txt`). The files went onto a factory-clean Virtual Calculator and were Checked there: "No errors in the program", 72 of 72. Nothing was run on those files: the calculator was closed after Check, and the files it wrote back were copied out (`verify/round148/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round148/pack_v59_pass2_output.txt`).
- `verify/round148/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v58.

What was run on the Virtual Calculator, and what it showed, is in `verify/round148/calculator_check.md`: that was on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
