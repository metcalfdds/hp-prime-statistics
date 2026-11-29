# Starter pack v31: notes (29 November 2026)

Built by `tools/make_starter_pack_v7.py v31 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `5c9852b507bc`.

## Why

Round 29 (29 November 2026), the message boxes. A message box on the HP Prime wraps its own words, shows five lines, and drops the rest without a mark. Four programs had a box that could need six lines, and the Virtual Calculator showed two of them cut. `verify/round29/README.md` is the round's account.

## What changed

- **Four programs are beta ver02**, each with its boxes in five lines or fewer: `AgreeLab_beta_ver02.hpprgm` (an ICC's note is two boxes), `BiNorm3D_beta_ver02.hpprgm` (the timing box, one time a line), `DNAMixLR_beta_ver02.hpprgm` (the worked example's note ends "as Results shows.") and `PowerViz_beta_ver02.hpprgm` (the box at the end is two boxes). Their ver01 files are no longer in the pack. Each change note in `docs/changes/` (`<Name>_beta_ver02_CHANGES.md`) says what changed, line by line.
- **Nothing else.** The other 26 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v30's, byte for byte (31 files). `READ_ME_FIRST.txt` differs from v30's in its first line (v31, 2026-11-29) and in the four rows of its table that name the new versions. The builder is v7, unchanged.

## What has been tested

The four new files were Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 29 November 2026, each with "No errors in the program" (DNAMixLR at 09:07, PowerViz and AgreeLab at 09:23, BiNorm3D at 09:29), and collected before anything was run from them. The first pass of the builder writes exactly the four files that were loaded into the calculator and Checked; the second pass read each Checked file's source back, found it equal to its file in `programs/`, and found a compiled block in each. The other 28 Checked files are v30's. Then each new program was run from the Program Catalog and every box it changed was captured (`verify/round29/vc_after/`): nothing was cut.

## What the version means for a student who copies the pack by hand

A new version has a new name, so `PowerViz_beta_ver02.hpprgm` does not replace `PowerViz_beta_ver01.hpprgm`. A student who copies this pack over v30 has two copies of each of the four, which share the names of their routines. Step 2 of the instructions says to move the older copies out first, and why; the Prime Loader (v2v) does it for the student.
