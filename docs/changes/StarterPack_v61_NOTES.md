# Starter pack v61: notes (31 December 2026)

Built by `tools/make_starter_pack_v12.py v61 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `6a644e1b01f9`.

## Why

Round 153 gave CICatcher its next version. The line under its chart says "Batting average: in the long run, about 95 hits (blue) in 100.", where it said "Promise", and a blue line is a hit. `verify/round153/README.md` is the account of the program and of the tests.

## What changed

- **One program's file**: `CICatcher_beta_ver10.hpprgm` is in the place of `CICatcher_beta_ver09.hpprgm`.
- **The other 70 programs' files and Sudoku's** are v60's, byte for byte.
- **`READ_ME_FIRST.txt`** names v61, and its table gives the new label.
- **The sample data** (`M1.hpmat`) is v60's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round153/pack_v61_pass1_output.txt`). CICatcher's new file went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program". Nothing was run on that file: the calculator was closed after Check, and the file that it wrote back was copied out (`verify/round153/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round153/pack_v61_pass2_output.txt`).
- `verify/round153/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v60.

What was run on the Virtual Calculator, and what it showed, is in `verify/round153/calculator_check.md`: that was a second pass, on a file that was thrown away, not on the file in this pack.

The zip is a little larger than v60 (3.30 MB, where v60 was 3.26 MB), because it was built on Windows, where Python's zip writer packs a little less tightly. What is inside is the same, file for file.

**Not tried on a G1 or a G2** as this pack.
