# Starter pack v42: notes (15 December 2026)

Built by `tools/make_starter_pack_v9.py v42 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `4a4b7e5089b6`.

## Why

Round 88 (15 December 2026). CentralLimit has a new version, beta ver05, which is an ordinary program and no longer an app. Roger had found that the app, dragged onto his G1 and G2 by the Connectivity Kit, started on its Symbolic view, and that it worked only after he deleted it and pasted its program in again (15 December 2026, 09:18: "we need a simple way to load this app because students just won't do this--"). An app that arrives as files brings its program as text that has not been compiled yet, so its `START` routine does not run; an ordinary program is compiled the first time it runs. `verify/round88/README.md` is the round's account.

## What changed

- **CentralLimit's file is beta ver05's**, `CentralLimit_beta_ver05.hpprgm`, an ordinary program, in the place of the app's three files in the folder `CentralLimit_beta_ver04.hpappdir`. It is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round88/checked/`). The builder took it as a program, because its header no longer says "THIS IS AN APP": the last line of the build reads "64 programs and 0 app".
- **`READ_ME_FIRST.txt`**: the first line says v42, 2026-12-15; the line about starting the app from the Apps key is gone, because there is no app; and in the list of programs, CentralLimit's line gives `CentralLimit`, the name to type in Home, where it said "Apps > CentralLimit_beta_ver04".
- **Nothing else.** 65 files of the zip are v41's, byte for byte: the other 63 programs, the bonus and the sample data (`verify/round88/pack_compare.py`, whose output is beside it). The builder is v9, as for v41.

## What has been tested

The first pass built the pack without checked files; CentralLimit's file went onto the Virtual Calculator, with the calculator closed, and it was Checked there under its labeled name: "No errors in the program" (`verify/round88/vc/check_ver05_final.png`). The calculator was closed and the file was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: the line of each of the 64 programs, and the bonus's, ends "checked (+N)", where N is the size of the compiled block in bytes (`verify/round88/pack_v42_pass2_output.txt`). The checked files of the 63 programs that did not change, and of the bonus, are the files of pack v41.

Earlier the same morning, a build of beta ver05 whose code and screens are the same as this file's (only five comment lines of its header differ) was run from the Program Catalog on the Virtual Calculator, with the old app beside it and after the old app was taken off: it started at once, with nothing to Check (`verify/round88/vc/vc_record.txt`).

**Not tried on a G1 or a G2.** No file of this pack has been on a calculator.

## What the version means for someone who copies the pack by hand

CentralLimit has a new name, because the version is part of the name, and its older copies are folders, because they were apps: `CentralLimit.hpappdir` (from before the labels) and `CentralLimit_beta_ver01.hpappdir` to `CentralLimit_beta_ver04.hpappdir`. The pack's instructions begin with moving the older copies out of the calculator's folder; their sentence names `CentralLimit.hpappdir` and "a lower number in its label", which is how a folder such as `CentralLimit_beta_ver04.hpappdir` is known. An old app left there does no harm: on the Virtual Calculator the old app and the new program each ran their own routines. The Prime Loader moves the older copies into its backup by itself.

**For the next pack:** the sentence calls an older copy "a file", and the app's older copies are folders. It could say "a file or a folder" and name `CentralLimit_beta_ver04.hpappdir`, which needs a new version of the builder; it was left for the next pack, because the old app does no harm and the Prime Loader takes it out.
