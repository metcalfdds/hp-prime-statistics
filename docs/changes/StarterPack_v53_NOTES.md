# Starter pack v53: notes (23 December 2026, night)

Built by `tools/make_starter_pack_v10.py v53 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `41addddbc6ca`.

## Why

Round 139 took PhotoGramLab beta ver02 from `candidates/` into `programs/` (Roger, to another Claude session, of PhotoGramLab: "Put it in downloads and on website"; and, asked there whether it should go live before it has been tried on a real Prime: "Yes, go live now"). The pack is built from `programs/`, so it holds one program more: 65 programs and the bonus, Sudoku. `verify/round139/README.md` is the account.

## What changed

- **One new file, `PhotoGramLab_beta_ver02.hpprgm`** (313,752 bytes). It is the checked file of round 132, byte for byte: the file the Virtual Calculator wrote back after Check, collected before anything was run (`verify/round132/checked/PhotoGramLab_beta_ver02_checked.zip`). The program's text did not change when it moved.
- **The other 65 program files** (64 programs and Sudoku) are v52's, byte for byte.
- **`READ_ME_FIRST.txt`** names v53, and its table has a row for PhotoGramLab.
- **The sample data** (`M1.hpmat`) is v52's, byte for byte.

## What has been tested

- **One pass, with `--checked`.** Earlier packs took two passes because their new files had to be Checked first. Here every checked file was at hand: the 65 of pack v52 and round 132's file for PhotoGramLab. The build read each checked file's source back, found each equal to its text in the repository, and found the calculator's compiled block in each: "read back: same  checked", 66 of 66 (`verify/round139/pack_v53_output.txt`).
- `verify/round139/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, and with pack v52: PhotoGramLab is the one new file, and no other program file changed.
- **The pack's own PhotoGramLab file on a factory-clean Virtual Calculator, with no Check.** The file was taken out of the finished zip (its SHA-256 begins `6a86a0be3687`), copied alone into a clean calculator folder, and run from the Program Catalog: the opening page, the photo, the menu with its eight entries, Near and far, and the scene map with its example markers (`verify/round139/vc/`). Afterwards the calculator folders were put back as they were, file for file.

**PhotoGramLab has run only on the Virtual Calculator. Not tried on a G1 or a G2**, as a program or as this pack.
