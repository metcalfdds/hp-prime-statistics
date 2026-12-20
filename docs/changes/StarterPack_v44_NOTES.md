# Starter pack v44: notes (20 December 2026)

Built by `tools/make_starter_pack_v10.py v44 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `a7052295c500`.

## Why

Round 95 (20 December 2026). The drug-sampling program has a new name: ExhibitLab beta ver01 is now DrugSampLab beta ver02 (`docs/changes/DrugSampLab_beta_ver02_CHANGES.md`). `verify/round95/README.md` is the round's account.

## What changed

- **DrugSampLab's file**, `DrugSampLab_beta_ver02.hpprgm`, in the place of `ExhibitLab_beta_ver01.hpprgm`. It is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round95/checked/`).
- **`READ_ME_FIRST.txt`** names v44, and step 2 names the older copies of DrugSampLab that carry its old names: "DrugSampLab was called ExhibitLab, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm are older copies of it too." Step 2 tells a student who copies the files by hand to move older copies out first, and its rule, "a file with no label in its name ... or with a lower number in its label", does not catch a file under another name. That sentence is what builder v10 adds (`verify/round95/make_pack_tool_v10.py`).
- **Nothing else.** Every other file of the zip is v43's, byte for byte: the other 63 programs, the bonus and the sample data.

## What has been tested

The first pass built the pack without checked files. DrugSampLab's file from that pass is byte for byte the file that went onto the Virtual Calculator, with the calculator closed, and was Checked there under its labeled name: "No errors in the program" (`verify/round95/vc/vc_record.txt`). The calculator was closed and the file was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each (`verify/round95/pack_v44_pass2_output.txt`). The checked files of the 63 programs that did not change, and of the bonus, are the files of pack v43.

**Not tried on a G1 or a G2** as this pack. ExhibitLab has no recorded run on either.

## What the new name means for someone who copies the pack by hand

DrugSampLab is ExhibitLab under a new name, so a Prime folder that holds `ExhibitLab_beta_ver01.hpprgm` (or `ExhibitLab.hpprgm`, or `SeizureLab.hpprgm` from a pack before 4 November 2026) holds an older copy of it, with the same routines. The pack's instructions now say to move those out first. The Prime Loader v3l takes them off by itself.
