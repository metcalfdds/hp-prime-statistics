# Starter pack v45: notes (20 December 2026)

Built by `tools/make_starter_pack_v10.py v45 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `af26d8038e23`.

## Why

Round 96 (20 December 2026). DataLoad is beta ver02: its help page 4 names DrugSampLab, which was ExhibitLab (`docs/changes/DataLoad_beta_ver02_CHANGES.md`). `verify/round96/README.md` is the round's account.

## What changed

- **DataLoad's file**, `DataLoad_beta_ver02.hpprgm`, in the place of `DataLoad_beta_ver01.hpprgm`. It is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round96/checked/`).
- **`READ_ME_FIRST.txt`** names v45, and its table gives DataLoad as beta ver02. Its step 2 is v44's: an older copy of DataLoad has a lower number in its label, which step 2's rule already covers.
- **Nothing else.** Every other file of the zip is v44's, byte for byte: the other 63 programs, the bonus and the sample data (65 entries compared by SHA-256).

## What has been tested

The first pass built the pack without checked files. DataLoad's file from that pass (100,202 bytes) went onto the Virtual Calculator, with the calculator closed, and was Checked there under its labeled name: "No errors in the program" (`verify/round96/vc/vc_record.txt`). The calculator was closed and the file (106,204 bytes) was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: 65 checked lines (`verify/round96/pack_v45_pass2_output.txt`).

**Not tried on a G1 or a G2** as this pack.
