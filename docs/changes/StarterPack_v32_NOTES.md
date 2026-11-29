# Starter pack v32: notes (29 November 2026)

Built by `tools/make_starter_pack_v8.py v32 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `de97684dee8a`.

## Why

Round 30 (29 November 2026, afternoon). The five advanced programs that rounds 24 to 28 wrote and checked as candidates, OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, went into `programs/`, because Roger chose to put them into the book's Draft 140 and into the pack and the Prime Loader together ("Book and Loader now"). `verify/round30/README.md` is the round's account.

## What changed

- **Five programs more, 36 in all:** `OCLab_beta_ver01.hpprgm` (operating characteristic curves and power curves), `BayesLab_beta_ver01.hpprgm` (a prior, the data and the posterior), `RegressLab_beta_ver01.hpprgm` (multiple and polynomial regression), `SampleLab_beta_ver01.hpprgm` (random samples, random assignment and made-up data) and `DescribeLab_beta_ver01.hpprgm` (grouped data). Each is the checked file that the Virtual Calculator wrote back after one Check in its own round, collected before anything was run from it, byte for byte as its zip in `verify/round30/checked/` holds it. Each one's change note (`docs/changes/<Name>_beta_ver01_CHANGES.md`) has its device checklist.
- **Nothing else in the programs.** The other 30 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v31's, byte for byte (35 files). `READ_ME_FIRST.txt` differs from v31's in its first line (v32), in the five new rows of its table, and in one sentence: the bonus is "not one of the 36 Statisticles", where it said 31.
- **The builder is v8.** v7 typed "31" into that sentence; v8 counts the programs that it packs, and its page's "Building it again" names the next pack's number, where v7 named v31 whatever it built (`verify/round30/make_pack_tool_v8.py` made v8 from v7 by exact replacements).

## What has been tested

No program file changed, so no Check was needed for this pack: the first pass of the builder built all 37 files and read each one back the same as its source, and the second pass took each of the 37 from the checked-files folder, read its source back, found it equal to its file in `programs/` (or `extras/sudoku/`), and found a compiled block in each (`verify/round30/pack_v32_pass2_output.txt`). The checked files are v31's 32 (its 30 programs, the app and the bonus) and the five from their zips (`verify/round30/make_round30.py --checked FOLDER`). Each of the five was Checked ("No errors in the program") and run from the Program Catalog from that very file on the Virtual Calculator 2.4.2 in its own round (`verify/round24/` to `verify/round28/`). **None of the five has run on a G1 or a G2.**

## What a student who copies the pack by hand should know

The five are new names, so they replace nothing: a student who copies this pack over v31 gets the five beside the 31 that are there already, and no older copy of any program. The Prime Loader (v2w) gives a real HP Prime the five in its advanced Samples: OCLab and DescribeLab in Sample 7 (Advanced 2), and BayesLab, RegressLab and SampleLab in Sample 8 (Advanced 3).
