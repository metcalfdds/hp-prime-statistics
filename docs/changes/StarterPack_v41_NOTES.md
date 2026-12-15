# Starter pack v41: notes (14 December 2026, night)

Built by `tools/make_starter_pack_v9.py v41 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `13761b217231`.

## Why

Round 87 (14 December 2026, night). TestChooser has a new version, beta ver02, whose details pages of the two *t*-tests name TTestLabG, the *t*-test program of the book's Volume I, where they named TTestLab, which goes to Volume III, and whose page of test 10 names ChiTable, of Volume I, before EpiStats. `verify/round87/README.md` is the round's account.

## What changed

- **TestChooser's file is beta ver02's**, `TestChooser_beta_ver02.hpprgm`, in the place of `TestChooser_beta_ver01.hpprgm`. It is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round87/checked/`).
- **The first line of `READ_ME_FIRST.txt`**: v41, 2026-12-14.
- **Nothing else.** 67 files of the zip are v40's, byte for byte: the other 62 programs, the app's three files, the bonus and the sample data (`verify/round87/pack_compare.py`, whose output is beside it). The builder is v9, as for v40.

## What has been tested

The first pass built the pack without checked files; TestChooser's file went onto the Virtual Calculator, with the older copy moved out of the calculator's folder first, and it was Checked there under its labeled name: "No errors in the program" (`verify/round87/vc/c01_check.png`). The calculator was closed and the file was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: the line of each of the 64 programs, and the bonus's, ends "checked (+N)", where N is the size of the compiled block in bytes (`verify/round87/pack_v41_pass2_output.txt`). The checked files of the 63 programs that did not change, and of the bonus, are the files of pack v40. Then the calculator was started again and TestChooser_beta_ver02 was run from the Program Catalog: it started at once, with nothing to Check, and its three changed pages showed their new lines whole (`verify/round87/vc/vc_record.txt`).

**Not tried on a G1 or a G2.** No file of this pack has been on a calculator.

## What the version means for someone who copies the pack by hand

TestChooser has a new name, because the version is part of the name, so the older copy, `TestChooser_beta_ver01.hpprgm` (or `TestChooser.hpprgm`, from before the labels), must come out of the calculator's folder first. The pack's instructions begin with that step, and the Prime Loader does it by itself.
