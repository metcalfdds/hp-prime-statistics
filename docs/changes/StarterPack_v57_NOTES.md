# Starter pack v57: notes (28 December 2026, late night)

Built by `tools/make_starter_pack_v10.py v57 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `9cdd746eb9ea`.

## Why

Round 144 took DisparityLab out of `programs/` again and put it back in `candidates/` (Roger, in words to his main Claude chat that notes in the BUS relay: "Hold DisparityLab back" (28 December 2026, 20:28) and, after round 143 had been merged with DisparityLab in it, "Take DisparityLab out" (22:13); and to another Claude chat, asked whether he still wanted it held back: "Hold it back" (22:53)). The reason given is that the program's page on the four-fifths rule still has to be checked against the EEOC's final rule. Pack v56 held DisparityLab and was public from 21:46 on 28 December 2026, when round 143 was merged, so this pack has a new number. `verify/round144/README.md` is the account of the round and of the tests.

## What changed

- **One program file is gone**: `DisparityLab_beta_ver03.hpprgm`. The pack holds 71 programs and the bonus, Sudoku.
- **The other 71 programs' files and Sudoku's** are v56's, byte for byte.
- **`READ_ME_FIRST.txt`** names v57, counts 71 programs, and its table no longer lists DisparityLab.
- **The sample data** (`M1.hpmat`) is v56's, byte for byte.

## A copy of DisparityLab that is already on a calculator

Neither this pack nor the Prime Loader v4b takes DisparityLab off a calculator. Whoever copied pack v56 into a Virtual Calculator, or loaded Sample 6 or the whole set from the Loader v4a, has `DisparityLab_beta_ver03` in the Program Catalog until it is deleted there. The pack's instructions name older copies of the programs that it carries, and DisparityLab is no longer one of those.

## What has been tested

- No program text changed in this round, so no file had to be Checked again, and nothing was run on a Virtual Calculator for this pack. Each of its 72 files was in pack v56 already.
- The build, with `--checked`, read every one of the 72 checked files' source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round144/pack_v57_output.txt`).
- `verify/round144/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v56: every file of v57 is v56's, and DisparityLab's is the one file that v57 no longer has. It also checks that DisparityLab's file and its checked zip in `candidates/` are what they were before round 143.

**Not tried on a G1 or a G2** as this pack.
