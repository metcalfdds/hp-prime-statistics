# Starter pack v34: notes (1 December 2026)

Built by `tools/make_starter_pack_v8.py v34 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `f162a60e13ad`.

## Why

Round 41 (1 December 2026, morning), a lineup of plots. Roger asked for the two ideas found in the journal *Technology Innovations in Statistics Education*; the second, Casement and McSweeney's (2022) classroom lineup, is a new page of FitCheck. `verify/round41/README.md` is the round's account.

## What changed

- **FitCheck is beta ver03**: `FitCheck_beta_ver03.hpprgm`, with a lineup of 20 plots on its normality pages (the sixth soft key is More; the second row of keys holds Lineup and Menu). Its ver02 file is no longer in the pack. `docs/changes/FitCheck_beta_ver03_CHANGES.md` says what changed, line by line.
- **Nothing else.** The other 34 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v33's, byte for byte. `READ_ME_FIRST.txt` differs from v33's in its first line (v34, 2026-12-01) and in FitCheck's row of its table. The builder is v8, unchanged. The zip is 1.93 MB.

## What has been tested

The new file was Checked on the Virtual Calculator 2.4.2 in the cloud workspace on 1 December 2026, with "No errors in the program" (05:27), and collected before anything was run from it (`verify/round41/checked/`). The pack holds that file byte for byte. The second pass of the builder read the Checked file's source back, found it equal to `programs/FitCheck_beta_ver03.txt`, and found a compiled block in it (`verify/round41/pack_v34_pass2_output.txt`). Then FitCheck was toured on the Virtual Calculator: Darwin's differences and Rossi's ages, each with a lineup, a pick, Hist, New, Show and Why, a refusal for crimtab, the help pages and Quit (`verify/round41/vc_record.txt`). **It has not run on a G1 or a G2.**

## What the version means for someone who copies the pack by hand

A new version has a new name, so `FitCheck_beta_ver03.hpprgm` does not replace `FitCheck_beta_ver02.hpprgm`. Someone who copies this pack over v33 has two copies of FitCheck, which share the names of their routines. Step 2 of the instructions says to move the older copies out first, and why; the Prime Loader (v2z) does it for the person who uses it.
