# Starter pack v35: notes (8 December 2026)

Built by `tools/make_starter_pack_v8.py v35 --kit KIT`, then again with `--checked FOLDER` (`StarterPack_v6_NOTES.md` has the two passes). SHA-256 of the zip begins `5aa2a12d12f9`.

## Why

Round 72 (8 December 2026, night). Roger, of the 28 candidates: "OH I think I want them all to go in", and a minute later: "We still just working on a draft remember, nothings published yet". `verify/round72/README.md` is the round's account.

## What changed

- **28 programs more**, the 28 that were candidates: LRLab, ProfileLab, GlassLab, TippettLab, LineupLab, NetLab, BenfordLab, MetaLab, IDLab and FDAES (for the book's Section II), the six games TankLab, DiceLab, CoinLab, MontyLab, FishLab and CorrLab, the eleven programs for the research methods part (ConfoundLab, RTMLab, MeasureLab, SeriesLab, DesignChooser, RateLab, HotSpotLab, NetworkLab, RRLab, GraphLab and CheckLab), and FinanceLab (for Section IV). Each one's file is the checked file that the Virtual Calculator wrote back after one Check in the program's own round, before anything was run (now in `verify/round72/checked/`), so the pack holds 63 programs, the app's three files and the bonus.
- **Nothing else.** The other 35 programs, the app's three files, the bonus and `Sample data (optional)/M1.hpmat` are v34's, byte for byte. `READ_ME_FIRST.txt` differs from v34's in its first line (v35, 2026-12-08), in the 28 new rows of its table, and in "not one of the 64 Statisticles" for the bonus. The builder is v8, unchanged. The zip is 2.68 MB.

## What has been tested

The second pass of the builder read every checked file's source back, found each equal to its file in `programs/`, and found a compiled block in each (`verify/round72/pack_v35_pass2_output.txt`). Each of the 28 was Checked and toured on the Virtual Calculator in its own round. Six of them (CorrLab, DiceLab, CoinLab, FishLab, TippettLab and FinanceLab) have gone onto Roger's G1, where he has begun running them; **the other 22 have not run on a G1 or a G2.**

## What the version means for someone who copies the pack by hand

The 28 are new names, so nothing of v34 is replaced. Someone who has put a candidate on a calculator from its zip already has a file of the same name, and copying v35 over it replaces it with the same program. Step 2 of the instructions says to move older copies out first, and why; the Prime Loader (v3a) does it for the person who uses it.
