# Round 23 (28 November 2026, evening): the label

**What Roger asked.** 17:45: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them ... the '_beta_ver01' name for example doesn't have to go in the manual". 17:50: "I think we should show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number."

**What was done.** Every program of the book, and the bonus, is now `<Name>_beta_ver01`: the name of its source file, the label in its header, the line of a page that shows a version (nine programs have one), the name of its file in the starter pack, the name the cable sends and the name the calculator's Program Catalog shows. Each is the version it was the day before, under the new name, and its next change makes it `_beta_ver02`. The book and the pages' own lists keep the plain names. Starter pack v30, the Prime Loader v2u and the Data Loader v9 carry the labeled names; Lessons Learned is v7zzb.

## The 32, before and after

| Program | Was | Is | What changed in its code |
| --- | --- | --- | --- |
| AgreeLab | beta 1j | `AgreeLab_beta_ver01` | the line that shows the version: "AgreeLab - beta ver01" |
| AnovaLab | beta 1k | `AnovaLab_beta_ver01` | the line that shows the version: "AnovaLab - beta ver01" |
| BayesTree | beta 8l | `BayesTree_beta_ver01` | none |
| BiNorm3D | beta 1h | `BiNorm3D_beta_ver01` | none |
| BurrLab | beta 1s | `BurrLab_beta_ver01` | the line that shows the version: "BurrLab beta ver01: the long right tail" |
| CentralLimit | beta 3h | `CentralLimit_beta_ver01` | none (the app; the step of its header for saving the app by hand names the copy with its label) |
| ChiTable | beta 3n | `ChiTable_beta_ver01` | none |
| CICatcher | beta 2n | `CICatcher_beta_ver01` | none |
| DataLoad | beta 1i | `DataLoad_beta_ver01` | none |
| DNAMixLR | beta 3k | `DNAMixLR_beta_ver01` | none |
| EpiStats | v1.7o | `EpiStats_beta_ver01` | the lines that show the version: "EpiStats beta ver01 ═════" and "EpiStats beta ver01" |
| ErrorRate | beta 1k | `ErrorRate_beta_ver01` | none |
| ExhibitLab | beta 1j | `ExhibitLab_beta_ver01` | none |
| FitCheck | beta 1k | `FitCheck_beta_ver01` | the line that shows the version: "FitCheck - beta ver01" |
| GaltonBoard | beta 3j | `GaltonBoard_beta_ver01` | none |
| Norm3 | v2.4h | `Norm3_beta_ver01` | none |
| NormExplorer | beta 42k | `NormExplorer_beta_ver01` | none |
| PowerViz | v2.5v | `PowerViz_beta_ver01` | none |
| RankLab | beta 1l | `RankLab_beta_ver01` | the line that shows the version: "RankLab - rank tests, beta ver01" |
| ResampLab | beta 1k | `ResampLab_beta_ver01` | the line that shows the version: "(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026" |
| RiskLab | beta 1i | `RiskLab_beta_ver01` | the line that shows the version: "beta ver01, 28 Nov 2026.  Help is in the menu." |
| SampDist | v2.3l | `SampDist_beta_ver01` | none |
| ScatterLab | beta 2n | `ScatterLab_beta_ver01` | none |
| StatDist | v2.7p | `StatDist_beta_ver01` | none |
| StudRange | beta 15o | `StudRange_beta_ver01` | none |
| Sudoku | beta 2a | `Sudoku_beta_ver01` | none (the bonus) |
| SurvLab | beta 1h | `SurvLab_beta_ver01` | the line that shows the version: "beta ver01, 28 Nov 2026.  Help is in the menu." |
| TDist3D | beta 1c | `TDist3D_beta_ver01` | none |
| TestChooser | beta 2i | `TestChooser_beta_ver01` | none |
| TrendTest | beta 3o | `TrendTest_beta_ver01` | none |
| TTestLab | beta 1n | `TTestLab_beta_ver01` | none |
| TTestLabG | beta 1k | `TTestLabG_beta_ver01` | none |

For 23 of the 32 no line of code changed. `make_round23.py` built each file from the version before (read from git at the commit before the round), and `make_round23.py --check` shows that with the new entry of the header taken out again, each file is the old one line for line but for its title line and the lines in the table.

## What the label costs

**With the version in the name, a new version no longer replaces the old one by itself.** Until this round a pack or a Loader wrote `AnovaLab.hpprgm` over `AnovaLab.hpprgm`. Now the new file has another name and the old one stays: the Program Catalog lists both (seen on the Virtual Calculator with `Norm3` beside `Norm3_beta_ver01`, and Check had nothing to say about it), and two copies of one program have every routine's name in common, in the one pool that all the programs of a calculator share (Lessons Learned, section 5: found on a calculator on 10 October 2026, when a call from one program ran another program's routine of the same name). **So whatever puts a program on a calculator now takes the older copy away:**

| Route | What becomes of an older copy of a program being loaded |
| --- | --- |
| The Prime Loader, the Virtual Calculator (Edge, Chrome) | Moved into the dated backup, named in the report, with the reason. |
| The Prime Loader, the cable | A delete is sent for it before the programs go. A Sample of c programs now begins with (60 − c) deletes where it began with (30 − c), 0.3 s apart: about 9 s more. |
| The Prime Loader's steps for the Kit, and for Firefox's unpacking | The steps say how to take it out by hand, and why. |
| The starter pack, copied by hand | Its instructions begin with moving the older copies out of the calculator's folder. |

The catalog of the Prime Loader gives each program its `calc` name and its `older` names (the plain name, and each earlier label), so the same code will take `_beta_ver01` away when `_beta_ver02` goes on. **What a program does while its older copy is still on the calculator was not tried.**

## Three kinds of versions, and who has an older copy today

Roger, the same evening, after reading what the label costs:

- 19:38: "of course no students have the old versions yet -- only a few folks that might have downloaded from hpcalc.org or The Calculator Store". **What is at hpcalc.org** (read there on 28 November 2026): "Statistics Package", by Roger Metcalf, entry 9888, `hp-prime-statistics.zip`, added on 19 October 2026, 75 downloads so far. It is this repository as it stood that day: 253 files, with 19 programs as text in `programs/` (`StatDist_v2.7e.txt`, `EpiStats_v1.7d.txt` and so on), and no calculator files. Whoever put one of those on a calculator gave the program its plain name, which is the first of the `older` names that the Prime Loader takes away. One of the 19, Burr3, is not among today's 31, and so the Loader never touches it. His programs were not found on The Calculator Store's site by searching, so nothing can be said here of the names that its copies carry.
- 19:45: "Maybe say that the alpha versions have no version number at all, then come the beta versions that are still being tested and those have a version number, and then the regular production versions will have just a version number but no beta designation -- say they should delete all the programs except those with format 'Program_verN'". So: **alpha** is a plain name (`AnovaLab`), **beta** is `AnovaLab_beta_ver01`, and **production** will be `AnovaLab_ver01`. No production version exists yet. The builds of the pack and of the two pages, `kit_reference_v2.py` and the Virtual Calculator's driver take only the beta form today; they are widened in the round that makes the first production version, where each program's `older` names gain its beta labels.
- 19:48: "Should we say their loader will always pull the most current version from GitHub?" The page fetches nothing when it runs: the programs are inside it. So the book's Draft 139 says that the Prime Loader page "always has the newest version of every *Statisticle*", that the reader opens the page from the book's website each time, and that a saved copy of the page never gets the newer versions. **`tools/current_check_v1.py`** is the check that the sentence rests on: `programs/`, the pack, the page that the site opens and the Data Loader page must agree. What the check cannot see is the merge: the site shows what is on `main`.

## What changed, file by file

- **`programs/` (31) and `extras/sudoku/` (1):** `make_round23.py`. A change note for each, `docs/changes/<Name>_beta_ver01_CHANGES.md` (`make_notes_r23.py`).
- **`tools/make_starter_pack_v7.py`** (from v6, `make_tools_r23.py pack`): a program's name on the calculator is its whole labeled name; the instructions begin with the older copies; the tables say what the Program Catalog shows. **Starter pack v30** was built in the two passes (`docs/changes/StarterPack_v30_NOTES.md`).
- **`tools/make_tlg1_v7.py`** (from v6, `make_tlg_r23.py`): builds `TTestLabG_beta_ver01` from `TTestLab_beta_ver01`, byte for byte the file in `programs/`, so the general version is still built from the advanced one.
- **`tools/vc_cloud_v2/`** (from `vc_cloud_v1`, `make_driver_r23.py`): the Virtual Calculator's driver tells two labeled names apart.
- **`prime-loader/`**: `build_loader_v2u.py`, `loader_template_v2u.html`, `PrimeLoader_v2u.html` and `tests/test_loader_v2u.js` (`make_loader_r23.py`, `make_loader_test_r23.py`); `usb/tests/kit_reference_v2.py` and, in place, `usb/tests/test_usb_core_v3d.js` (`make_usbtest_r23.py`). `loader_core_v3.js` and `usb/prime_usb_v3d.js` did not change.
- **`data-loader/`**: `page_template_v9.html`, `build_page_v9.py`, `DataLoader_v9.html`, `tests/page_check_v9.js` (`make_dataloader_r23.py`): its step 4 and its note in the zip name DataLoad as the Program Catalog shows it.
- **`docs/lessons-learned_v7zzb.md`** (`make_ll_v7zzb.py`), and the standing documents (`make_docs_r23.py`): `CLAUDE.md`, the front README, `START_HERE.md`, `docs/README.md`, `docs/test-status.md`, and the READMEs of `tools/`, `verify/`, `prime-loader/`, `prime-loader/usb/`, `data-loader/` and `extras/sudoku/`.
- **`templates/HelloDice_v1.txt`** and `templates/README.md`: the first program of the book's Appendix F, as the book prints it.
- **`tools/current_check_v1.py`**, new, with its test `verify/round23/current_check_test.py`: one command that says whether what a student gets is the newest version of every program.

## What was checked

- **`verify/verify_round23_labels_v1.py`: 161 checks, 0 failed** (its output is beside it). B, the build made again; T1, the names; T2, the only lines of code that differ are the ten that show a version, and those only inside quotation marks; T3, the header; T4, each new text on a screen of the new version, inside its width by the Virtual Calculator's glyph widths, the old text on none; G, the gate, each against the version before (`gates/`); S, each start routine as before; M, the monkey, 20 seeds on the old and the new version of each of the nine, the same session screen for screen; TG, the general version built from the advanced one; N, fleet names and screen text; P, the pack, and the front README's link to it.
- **The bonus's own script** on the labeled file (`python3 extras/sudoku/verify_Sudoku_beta2a.py Sudoku_beta_ver01.txt`): 161 checks, 161 PASS.
- **On the Virtual Calculator 2.4.2** (`vc_record.txt`; captures in `vc/`): all 32 Checked under their labeled names, each with "No errors in the program", for the pack; then the nine programs that show a version were each run from the Program Catalog, started with no Check, and showed the new text whole. Before the pack's Check pass a first copy of the labeled app was started from the Application Library, where its name stands on two lines: it opened on the Numeric view of the app that it is built on until its program had been Checked, and then on its own opening screen.
- **The Prime Loader v2u:** `tests/test_loader_v2u.js`, 186 PASS, 0 FAIL (v2t's 174 and twelve more); the cable's own test under the labeled names, `usb/tests/test_usb_core_v3d.js`, 95 PASS, 0 FAIL.
- **The Data Loader v9:** `tests/test_core_v2.js`, 34 PASS; `tests/page_check_v9.js`, 50 PASS, 0 FAIL.
- **`tools/current_check_v1.py`:** 5 checks, 0 failed, on the tree as it is; and `verify/round23/current_check_test.py`, which breaks a copy of the repository in ten ways (a letter changed in a program, a new label with nothing rebuilt, two versions of one program, a file with no label, the README linking another pack, the page missing, the page built from another pack, the page fetching something, the Data Loader naming DataLoad without its label, a production name): 11 of 11 cases as expected (`current_check_test_output.txt`).
- **The two pages against WCAG 2.1 AA:** `tools/pages_a11y_v1.js`, 32 PASS, 0 FAIL (`pages_a11y_r23_output.txt`).

## What was found on the way, and fixed

1. **The Virtual Calculator's driver opened the wrong program.** It took the first row that read 0.8 like the name; with the label any two names share their last 11 characters, and `Norm3_beta_ver01` read 0.85 like `BiNorm3D_beta_ver01`. The Check tour read the editor's title and stopped, so nothing wrong was Checked. `tools/vc_cloud_v2` compares names without their labels, against every name in the calculator's folder, and takes the best only by a margin.
2. **The cable test's reference read "AgreeLab_beta" as a program's name** out of `AgreeLab_beta_ver01.txt` (`kit_reference_v1.py`'s pattern). v2 takes the whole labeled name.
3. **The general version's builder named files that were gone** (`make_tlg1_v6.py`). v7 builds the labeled pair.
4. **One time bound of the Loader's test** (a pulled cable reported "within seconds": 12 s) was the old number of deletes and 4 s. It is now written as its parts.
5. **The front README's link to the starter pack pointed to v28**, a file that had not been in the folder since round 21 made v29. It points to v30, and the verify script reads it (part P).
6. **PowerViz's row in the Lessons Learned table said v2.5u**; the file had been v2.5v since round 19, and the row has its entry now.

## Not done, and not tried

- **No labeled name has been on a G1 or a G2**, by the cable or by the Kit. On the cable a name is now 16 to 23 characters where it was 5 to 12, and a Sample begins with 56 deletes or so, where sends with 22, 26 and 27 deletes have been seen on the two calculators (`prime-loader/usb/README.md`).
- **A program was not run while an older copy of it was on the calculator.**
- On the Virtual Calculator, 22 of the 32 were Checked and not started under their labeled names (no line of their code changed); no labeled program was started from Home by its entry point's name; EpiStats' first help page was drawn in the PC harness only.
- The steps that the pages give for Windows (deleting an older file in File Explorer) were not walked on a Windows PC.
- `tools/lint_ppl.py` still takes a file's whole name for its entry point, and so remarks on every program that it has no routine of that name; it did so before the label too, and the gate does not count it.

## For Roger, after the merge

1. **On the PC:** open the Prime Loader in Edge, close the Virtual Calculator, click **Load onto the Virtual Calculator**. The report should name the older copies (the programs without a label) and say that they went into the backup. Start the calculator: Shift, Program lists every name with `_beta_ver01`, and no name of the book's without it.
2. **On the G2, then the G1:** choose a Sample and click **Send to the calculator**. "Making room" now takes about 17 s. Afterwards the Program Catalog should list the Sample's programs with their labels and none of the book's programs without one. Run one.
3. Save the details of each send (the page's button) into `prime-loader/usb/logs/`, as before: a labeled name on a calculator is new, and its log is what makes it "seen".

## For the book (Draft 139)

- **Figure B.2** can be `vc/catalog_x3.png` (960 × 720): the Program Catalog with the labeled names, the app's row first. Its sizes are the ones to quote: DataLoad 103 KB, EpiStats 600 KB.
- The note on the names says that the calculator shows the label; it should name the app's label in the Application Library too (`vc/app_library_label.png`).
- Where the book prints the starter pack's or the Loader's steps, they now begin with the older copies.
- A figure of the opening page of AgreeLab, AnovaLab, BurrLab, FitCheck, RankLab, ResampLab, RiskLab or SurvLab, or of EpiStats' main menu, shows the old label until it is captured again (`vc/<Name>_beta_ver01_1.png` are those screens today, at 320 × 240).

## The round's files

`make_round23.py`; `make_tools_r23.py` with `make_loader_r23.py`, `make_loader_test_r23.py`, `make_dataloader_r23.py`, `make_driver_r23.py`, `make_tlg_r23.py`, `make_usbtest_r23.py`; `make_ll_v7zzb.py`; `make_notes_r23.py`; `make_docs_r23.py` (which wrote this file, with the numbers read from the tests' saved outputs); `vc_r23.py`, `vc_record.txt` and `vc/`; `gates/`; `pages_a11y_r23_output.txt`; `current_check_test.py` and its output.
