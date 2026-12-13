# Starter pack v38: notes (13 December 2026)

Built by `tools/make_starter_pack_v9.py v38 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `bf1c64fdcc1f`.

## Why

Round 81 (13 December 2026). Roger asked for the words on the programs' screens to be the book's ("Well,change the wording in the programs"): "probability" where a screen said "chance", and "proportion" where it said "share". Forty-eight programs of the main set have a new version, each with the next number of its label, so the pack was built again. `verify/round81/README.md` is the round's account.

## What changed

- **Forty-eight programs are new versions** (47 `.hpprgm` files and the app, CentralLimit). Each is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round81/checked/`).
- **The first line of `READ_ME_FIRST.txt`, and the names in it**: v38, 2026-12-13.
- **Nothing else.** 18 files of the zip are v37's, byte for byte: the other 16 programs, the bonus, the sample data and the app's files that are not its program (`verify/round81/pack_compare.py`, whose output is beside it). The builder is v9, as for v37.

## What has been tested

The first pass built the pack without checked files; its 43 new files of the round's second and third parts went onto the Virtual Calculator (the first five had gone on earlier in the day), and each was Checked there under its labeled name: "No errors in the program", 48 times (`verify/round81/check_log.txt`). The calculator was closed and the 48 files were copied back before any program ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: the line of each of the 64 programs, and the bonus's, ends "checked (+N)", where N is the size of the compiled block in bytes (`verify/round81/pack_v38_pass2_output.txt`). The checked files of the 16 programs that did not change, and of the bonus, are the files of pack v37.

**Not tried on a G1 or a G2.** No file of this pack has been on a calculator.

## What the version means for someone who copies the pack by hand

The 48 programs have new names, because the version is part of the name, so the older copies must come off the calculator first: two copies of one program share one pool of routine names. The pack's instructions begin with that step, and the Prime Loader does it by itself.
