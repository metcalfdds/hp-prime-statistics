# Starter pack v40: notes (14 December 2026, evening)

Built by `tools/make_starter_pack_v9.py v40 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `cd55db42314a`.

## Why

Round 86 (14 December 2026, evening). CentralLimit, the book's one app, has a new version, beta ver04: the book's usual limits on what a student types into its population forms, a list D1 that it cannot draw refused with a sentence, and room for long numbers on three of its pages. `verify/round86/README.md` is the round's account. (Pack v39, of round 85 earlier the same day, carried CentralLimit beta ver03; its README linked notes of its own that were never written, and these notes say what v39 changed too: the app was beta ver03, and every other file was v38's.)

## What changed

- **The app's three files are beta ver04's**, in the folder `CentralLimit_beta_ver04.hpappdir`. Its program is the file that the Virtual Calculator wrote back after one Check, collected before anything was run (`verify/round86/checked/`).
- **The first line of `READ_ME_FIRST.txt`, and the app's name in it**: v40, 2026-12-14, CentralLimit_beta_ver04.
- **Nothing else.** 65 files of the zip are v39's, byte for byte: the other 63 programs, the bonus and the sample data (`verify/round86/pack_compare.py`, whose output is beside it). The builder is v9, as for v39.

## What has been tested

The first pass built the pack without checked files; the app's three files went onto the Virtual Calculator, and its program was Checked there under its labeled name: "No errors in the program" (`verify/round86/vc/check_ver04.png`). The calculator was closed and the file was copied back before anything ran. The second pass, with `--checked`, read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each: the line of each of the 64 programs, and the bonus's, ends "checked (+N)", where N is the size of the compiled block in bytes (`verify/round86/pack_v40_pass2_output.txt`). The checked files of the 63 programs that did not change, and of the bonus, are the files of pack v39. Then the app's three files of this pack were put on the Virtual Calculator as a student would put them, and the tour of round 86 started the app at once on its opening page, with nothing to Check (`verify/round86/vc/vc_record.txt`).

**Not tried on a G1 or a G2.** No file of this pack has been on a calculator.

## What the version means for someone who copies the pack by hand

The app has a new name, because the version is part of the name, so the older copy, `CentralLimit_beta_ver03.hpappdir` (or an older one), must come off the calculator first. The pack's instructions begin with that step, and the Prime Loader does it by itself.
