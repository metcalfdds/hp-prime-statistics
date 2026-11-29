# Starter pack v30: notes (28 November 2026)

Built by `tools/make_starter_pack_v7.py v30 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `47f4a32a37d6`.

## Why

Round 23 (28 November 2026, evening), the label: every program is `<Name>_beta_ver01`, in its file's name and on the calculator (Roger: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got"). `verify/round23/README.md` is the round's account.

## What changed

- **Every file's name.** `Copy these into Prime` holds `AgreeLab_beta_ver01.hpprgm` to `TTestLab_beta_ver01.hpprgm` (30 programs) and the app's folder, `CentralLimit_beta_ver01.hpappdir`, with its three files under the same name; `Bonus (optional)` holds `Sudoku_beta_ver01.hpprgm`. A file's name is the program's name on the calculator, so the Program Catalog lists each with its label, and the Application Library shows the app's name on two lines.
- **Every file's content**, by the seven lines that each program's header gained and, in nine programs, the line that shows a version on the screen. Nothing else: each source is the version before, line for line (`verify/verify_round23_labels_v1.py`, B and T2).
- **The builder, v7** (`verify/round23/make_tools_r23.py pack` made it from v6 by 19 replacements): it takes a program's name from the whole name of its file; it stops at a file in `programs/` that is not `<Name>_beta_verNN.txt`; the instructions begin with a new step 2, "If the Prime folder already holds these programs from an older pack, move the older copies out of the Prime folder first", with its reason; step 4 says what the label at the end of each name is; and the tables of READ_ME_FIRST.txt and of `starter-pack/README.md` have a column for the name in the Program Catalog beside the name to type in Home, which has no label.
- **`Sample data (optional)/M1.hpmat`**: as before.

## What has been tested

All 32 were Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 28 November 2026 between 18:20 and 18:41, each with "No errors in the program", and collected at 18:42 before anything was run from them (`verify/round23/vc_record.txt`). The builder read each Checked file's source back and found it equal to its file in `programs/` (or `extras/sudoku/`), with a compiled block in each. Afterwards, between 19:19 and 19:24, nine of the pack's Checked programs were each run from the Program Catalog under their labeled names, and every one started with no Check. The pack's own copy of the app was Checked and not started: the labeled app that was started from the Application Library, at 18:09, was an earlier copy of the same source, which opened on its own opening screen once its program had been Checked. The Prime Loader v2u is built from this pack (`prime-loader/README.md`, "What v2u changes").

## What the label means for a student who copies the pack by hand

A file with a new name does not replace the file with the old name. A student who has the programs from an older pack and copies this one in has two copies of each, which share the names of their routines. That is why the instructions now begin with moving the older copies out, and why the same step will be needed at every later label. The Prime Loader does it for the student.
