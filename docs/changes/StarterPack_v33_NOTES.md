# Starter pack v33: notes (30 November 2026)

Built by `tools/make_starter_pack_v8.py v33 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `b048beaf226a`.

## Why

Round 39 (30 November 2026, evening), the lines that programs return. When a program is run from the Program Catalog, the calculator shows the line that the program returns in a box of five lines and drops the rest without a mark. Four programs could return a line of more than five lines. `verify/round39/README.md` is the round's account.

## What changed

- **Four programs are beta ver02**, each with a line that fits in the five lines of the box: `BayesTree_beta_ver02.hpprgm` (after two tests), `BurrLab_beta_ver02.hpprgm` (after a fit), `FitCheck_beta_ver02.hpprgm` (after several tests) and `TrendTest_beta_ver02.hpprgm` (with a note about its scores or its counts). Their ver01 files are no longer in the pack. Each change note in `docs/changes/` (`<Name>_beta_ver02_CHANGES.md`) says what changed, line by line.
- **Nothing else.** The other 31 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v32's, byte for byte (36 files). `READ_ME_FIRST.txt` differs from v32's in its first line (v33, 2026-11-30) and in the four rows of its table that name the new versions. The builder is v8, unchanged.

## What has been tested

The four new files were Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 30 November 2026, each with "No errors in the program" (BayesTree at 18:21, BurrLab at 18:24, FitCheck at 18:25 and TrendTest at 18:28), and collected before anything was run from them (`verify/round39/checked/`). The pack holds those four files byte for byte. The second pass of the builder read each Checked file's source back, found it equal to its file in `programs/`, and found a compiled block in each (`verify/round39/pack_v33_pass2_output.txt`). Then each of the four was run from the Program Catalog to the case that its ver01 could not show, and each box showed the whole line (`verify/round39/vc_record.txt`). **None of the four has run on a G1 or a G2.**

## What the version means for someone who copies the pack by hand

A new version has a new name, so `BayesTree_beta_ver02.hpprgm` does not replace `BayesTree_beta_ver01.hpprgm`. Someone who copies this pack over v32 has two copies of each of the four, which share the names of their routines. Step 2 of the instructions says to move the older copies out first, and why; the Prime Loader (v2y) does it for the person who uses it.
