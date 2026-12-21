# Round 99 (20 December 2026): the usability check of Volume I; Norm3, TTestLab and TTestLabG beta ver02, starter pack v46, the Prime Loader v3p

Program development froze when CipherLab was finished, and the programs were sorted into the book's four volumes (`Volume_lists_v2`, Roger, 20 December 2026). Roger to Claude, the same evening: "Please go ahead with usability check." This check looks at how a program is used, not at its arithmetic, which earlier rounds checked: its menus, prompts and soft keys, where Esc and the arrow keys take a student, whether the screens can be read, and whether a student who is afraid of mathematics can tell what to do next. It goes volume by volume, and a program in two volumes is looked at once. This round is Volume I's 27 programs, and the two faults it found; one of them, in TTestLabG, is in TTestLab too, the advanced version from which TTestLabG is built, and the first look at Volume III found it there.

## How Volume I was checked

On the HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows 11 PC, driven by key presses and screen pictures, with each program alone in the calculator's folder (its file from starter pack v45, as checked there), so that nothing left by one program reached the next. The folder as Roger had it was put back afterwards, its 27 programs compared by SHA-256.

- **A first look at each program**: run it from the Program Catalog, take a picture, press Enter, then Esc, and see that it ends cleanly back in the catalog with its line in the box.
- **Every item of every main menu**: for each item, run the program, choose the item, and take a picture of the screen it opens, of the screen after Enter, and of the screen after Esc; then Esc until the catalog. A program that opens on a plot reaches its menu by the plot's Menu key; one that asks for numbers first was given its form's defaults. 231 items in all, each looked at in its pictures.
- Items whose pictures showed the steps had gone wrong (a key lost while a screen was still being drawn, a form whose OK was missing from the steps) were done again with longer waits.

## The faults, and beta ver02

- **Norm3.** Run from the Program Catalog, Norm3 shows the calculator's own form for its three arguments, `mu`, `sd` and `x0`, all 0, because it is a program with arguments (typed in Home, `Norm3(0, 1, 1)` gives the same start as beta ver02's). OK there gave only "σ must be > 0". Beta ver02 takes all three at 0 as "no numbers given" and starts at N(0, 1) with x0 = 1; any other numbers are used as before, and an sd of 0 or less, with a mean or an x0 given, is still refused with that sentence. `make_norm3_ver02.py` builds it from beta ver01 by exact replacements: one line in the program (the start), the banner, the credit for AI assistance and a version note.
- **TTestLabG.** Esc in "Which test?", in the flowchart of the two-means test, in the one-sample menu or its form, or in a tails or alpha menu ended the program with "TTestLabG: cancelled", so a student who backed out of one step lost the program. Beta ver02 asks for the test, its numbers and its tails inside the main menu's loop, so Esc at any of those steps comes back to the main menu; Esc on the main menu ends the program, as before, with the same line. `make_ttestlabg_ver02.py` builds it from beta ver01: the main routine only (a fourth local, the loop, and the three early returns after the main menu gone), the banner, the credit and a version note. No word on any screen is new.
- **TTestLab.** The same fault, and the same change (its "Choose the test" leads to the same steps). The rule for a general version and its advanced one (`CLAUDE.md`) is that the advanced one changes first and the general one is built from it, and TTestLabG was changed first here; so TTestLab beta ver02 came next, by `make_ttestlab_ver02.py`, and `tools/make_tlg1_v8.py` (v7 with block 51, the loop's last line, as beta ver02 writes it, and the version note in the header) builds TTestLabG beta ver02 from it byte for byte: the same file that `make_ttestlabg_ver02.py` gives. Both verify scripts check that. v8 takes v7's place in `tools/`, and `tlg1_v8_blocks.txt` takes `tlg1_v6_blocks.txt`'s, as v7 took v6's.

For each: `../verify_<Name>_beta_ver02.py` and its output beside it (Norm3 27 passed, 0 failed; TTestLab 37 passed, 0 failed; TTestLabG 38 passed, 0 failed), with the build checked byte for byte, the keys of the fault run against both versions in the PC harness, every other screen and line the same as beta ver01's, and 300 runs of the monkey test (`monkey_<Name>_beta_ver02.txt`; on Windows under `../round95/monkey_win.py`); `gate_<Name>_beta_ver02.txt`, PASS, the kit's lint 0 errors; `docs/changes/<Name>_beta_ver02_CHANGES.md`. On the Virtual Calculator (`vc/vc_record.txt`) each gave "No errors in the program" at Check, the files it wrote back are `checked/<Name>_beta_ver02_checked.zip`, and a short run showed the fix: Norm3 drew N(0, 1) from its form's zeros, and Esc in the "Which test?" of TTestLab and of TTestLabG came back to the main menu.

## Starter pack v46

Two passes (`pack_v46_pass1_output.txt`, `pack_v46_pass2_output.txt`, 65 checked lines). Every file is v45's, byte for byte, but the three programs' files, which take the beta ver01 files' places, and `READ_ME_FIRST.txt`, whose version line and the three programs' lines changed. In the first pass each of the three was byte for byte the file that went to the Virtual Calculator for Check. `docs/changes/StarterPack_v46_NOTES.md`. `tools/make_pack_index_v1.py` wrote `starter-pack/index.html` again. The pack builder is still v10.

## The Prime Loader v3p, and its tests

- `make_v3p.py` made `prime-loader/build_loader_v3p.py` and `loader_template_v3p.html` from v3o's: their names, the version note, and the template's example of a catalog name for a browser that runs no script (`TTestLabG_beta_ver02`). `build_loader_v3p_output.txt`: Sample 1, which carries Norm3, is 1,262,627 characters, Sample 2, which carries TTestLabG, 891,391, and Sample 5, which carries TTestLab, 1,459,983, the largest, under the limit of 1,500,000. The three programs' older names now include their beta ver01 labels. `tools/make_site_pages_v1.py` wrote `program-index/` and `math-labs/` again. The v3o page, build and template are gone; its test stays.
- **The Loader's test.** `make_test_v3p.py` makes `prime-loader/tests/test_loader_v3p.js` from v3o's: the page's version, the cable's counts (6,662,114 characters, 211,585 reports of a G1 and 13,061 of a G2, under 217 names), and four deletes where its check of two programs by cable (ChiTable and Norm3) counted three, because Norm3 now has an older copy to take off as ChiTable has two. No check is dropped. `test_loader_v3p_output.txt`: 199 PASS, 0 FAIL.
- **The cable's own test** (`prime-loader/usb/tests/test_usb_core_v3d.js`) counts the 64 programs. `make_usbtest_r99.py` gives A18, F1 and F2 the new counts and adds a note. `usbtest_before_output.txt` is the run before: 92 PASS and 3 FAIL (A18, F1 and F2), whose printed numbers gave the new counts. `usbtest_after_output.txt`: 95 PASS, 0 FAIL. The reference was built with hp-prime-kit's GitHub copy (b455e82), as in round 95.
- `pages_a11y_v1_output.txt`: `tools/pages_a11y_v1.js` on the Loader v3p and the Data Loader v11, 32 PASS, 0 FAIL.
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed: among its checks, the site's Prime Loader is v3p and carries pack v46 file for file.

## Seen and not changed

Each is small, and none stops a student; Roger may want some of them in a later round.

- **Help that Esc only pages through.** In DataLoad (4 pages), GaltonBoard (3), ResampLab and ChiTable (6), every key on a help page, Esc too, turns to the next page ("Any key = page 2"), so leaving help early takes up to six presses. Elsewhere Esc leaves help at once.
- **Keys pressed while a screen is still being worked out are lost**: NormExplorer's standardizing animation (item 8, about 11 seconds, meant to be watched), BayesTree's icon array of 1,000 people (about 3 seconds to draw), AnovaLab just after a preset loads.
- **TDist3D**: item 6, "Frame timing (G1 test)", is a teacher's check in the students' menu, and it leaves the 3-D view turned (35 to 55 degrees) until Reset.
- **The line a program leaves in Home when nothing was done**: NormExplorer's is zeros, and SampDist's lists the names of its Home variables (EP_SD_SE, EP_SD_P, ...).
- **Two help pages**: CentralLimit's page 2 of 3 is full to its edge; PowerViz's pages use the small font and leave half the page empty. Both can be read.
- **The game labs' title pages** (CoinLab, FishLab, MontyLab and the rest) do not say that Esc leaves, as DescribeLab's does; Esc on a game's main screen ends it, by design.
- **A test chosen before any data**: ResampLab says "No data yet: Load a preset, or Use my data" and goes back to its menu (RankLab loads a preset and says so, and ScatterLab says what it needs, "Guess needs 3 points with different x first": the friendliest answers in the volume).
- **PowerViz**: Esc on its first form goes on to the plot with the numbers the form showed, which is a fair reading of cancel.

## Checked again, and read in the code

- CICatcher's four menu items: twice the steps chose the item while its plot, not its menu, was on the screen. The third time, with one Enter more to open the menu, all four were seen: New asks "Which interval?" and then its form; Reset the counts clears them; Help has seven pages, and Esc leaves it; Quit ends the program.
- FitCheck's item 11, Quit, was read in the code (it ends the loop as Esc does); the walk down its list lost a key press.
- Norm3 has no main menu (it is a plot with soft keys); its first look and its run in `vc/` cover it.

## Left for later

- **Volumes II, III and IV** are next, in the same way. Their first looks (run, Enter, Esc) are done: TTestLab's fault, mended here, was the only one. EpiStats has two programs in its file (`EpiStats` and `EpiStats2x2`), so Run asks which; a note for Roger.
- **The book**: the catalog names `Norm3_beta_ver02`, `TTestLab_beta_ver02` and `TTestLabG_beta_ver02` where it showed ver01, if a figure or a table of the book shows them; the book's text belongs to its writer, and this round's BUS entry says so.
- **The six showcase programs** of CipherLab's volume (ChaosLab, FieldLab, LorenzLab, MandelLab, SpatterLab, TrussLab) are in no volume's list yet.