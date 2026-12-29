# Round 143: all seven candidates into the main set, starter pack v56 and the Prime Loader v4a (28 December 2026)

## Why

Roger, 28 December 2026, 19:54 Central, to the Claude chat that wrote BetaDistLab: "Put them all in please".

Seven programs were waiting in `candidates/` that evening: BetaDistLab, BloodLab, DamagesLab, DisparityLab, EyewitnessLab, JuryLab and MatchLab. This chat read "all" as all seven, and told Roger so in its next message. **He had not answered that message when the pull request was opened.** If he meant only BetaDistLab and BloodLab, the five court programs (DamagesLab, DisparityLab, EyewitnessLab, JuryLab and MatchLab) can be taken out again before the merge; the last part of this page says how.

None of the seven has run on a real HP Prime (a G1 or a G2), on an iPhone or on an iPad. The rule of `candidates/README.md` is that a program waits there until Roger has run it on a calculator, so this round is the author's exception to that rule, as rounds 30, 72 and 139 were.

## What was done

1. **The seven programs moved from `candidates/` to `programs/`, byte for byte** (`git mv`). No program text changed, so no program has a new version number. The zip with each program's checked file (the file that the Virtual Calculator wrote back after Check) moved to `verify/round143/checked/`. `candidates/` holds no program now.
2. **The places that named the old folder** (`move_paths.py`): two verify scripts that read the checked zip beside the program, BetaDistLab's build script, and the seven pages of `docs/programmer-notes/`. Five of those pages also said that the newest version "has run on a PC only". That was out of date: on 28 December another Claude session ran each newest version on the Virtual Calculator on Roger's PC (pull request #184), and the pages now say so.
3. **Starter pack v56** (`tools/make_starter_pack_v10.py v56 --kit KIT --checked FOLDER`): 72 programs and the bonus, Sudoku. The seven new files are the checked files of `verify/round143/checked/`. The other 65 programs' files and Sudoku's are pack v55's, byte for byte.
4. **The Prime Loader v4a** (`make_v4a.py`, then `prime-loader/build_loader_v4a.py`): v3z's page built from pack v56. The page has ten Samples, as before, with the same numbers and titles.

| Program | Volume | Sample on a real HP Prime |
|---|---|---|
| BetaDistLab beta ver02 | IV, advanced statistics | Sample 9, Volume IV (advanced statistics) |
| BloodLab beta ver03 | III, applied statistics | Sample 5, Volume III (evidence and likelihood ratios) |
| EyewitnessLab beta ver03 | III | Sample 5 |
| MatchLab beta ver03 | III | Sample 5 |
| DamagesLab beta ver03 | III | Sample 6, Volume III (data, error rates, and risk) |
| DisparityLab beta ver03 | III | Sample 6 |
| JuryLab beta ver04 | III | Sample 6 |

5. **The counts**: 72 where the repository's own documents and pages said 65 (`make_docs.py`), and the Loader's test and the cable's test count the new numbers (`make_test_v4a.py`, `make_usbtest_r143.py`). The books and the website count the programs too. Those texts belong to ChatGPT and to the chat that publishes the website, and this round did not touch them.

## The seven lines in the Loader are drafts

The Loader, the program index and (later) the Download page of the website say in one line what each program does. ChatGPT writes and approves such lines. Until it has, the Loader carries these drafts:

| Program | The line | Where it comes from |
|---|---|---|
| BetaDistLab | Compare a normal curve and a beta curve for test scores that have a lowest and a highest value, and see how far the two disagree at a cutoff | This chat's draft, posted in the BUS on 28 December |
| BloodLab | Estimate the angle at which one drop of blood landed from the width and length of its stain, with an approximate 95% range | The draft of Roger's main Claude chat, posted in the BUS on 28 December |
| DamagesLab | How much money today replaces years of lost pay? Pay growth, the discount rate, and one lump sum | Written from the program's first screen, which ChatGPT approved |
| DisparityLab | Two groups are picked at different rates: three checks of the same gap, and why they can disagree | The same |
| EyewitnessLab | A witness chooses the suspect from a lineup and says they are sure: how much does that count? | The same |
| JuryLab | How often would a random draw do this? A jury pool, a lawyer's strikes, and the jury itself | The same |
| MatchLab | What does a 1 in 100,000 match mean? The lab's statement beside the prosecutor's fallacy and the defender's fallacy | The same |

When ChatGPT changes a line, change it in `PROGRAMS` in the Loader's build script, build the page again, and run `tools/make_site_pages_v1.py`.

## The numbers of the Loader

| | v3z | v4a |
|---|---|---|
| Programs (the Population) | 65 | 72 |
| Characters that travel by cable | 7,522,801 | 7,964,488 |
| Reports of a G1, of a G2 | 238,912, 14,742 | 252,944, 15,608 |
| Names that the page takes off a calculator before a Sample | 561 | 589 |
| Volume III, Volume IV | 18, 8 | 24, 9 |
| Sample 5 | 9 programs, 928,814 characters | 12 programs, 1,116,565 characters |
| Sample 6 | 7 programs, 824,713 characters | 10 programs, 996,362 characters |
| Sample 9 | 7 programs, 861,403 characters | 8 programs, 943,690 characters |

The largest Sample is still Sample 1, with 1,398,251 characters; the limit is 1,500,000. The seven programs bring 28 names: each one's name of today, its plain name, and its earlier labels. No earlier version of these seven was ever in the starter pack or the Loader. Earlier versions were handed to Roger as files for his own calculators, though, and the page takes every earlier label off, as it does for every program.

**How long a Sample takes by cable** (`cable_time_estimate.py`, which adds up the page's own waits): with 28 more names to take off, each Sample takes about 8 seconds longer. No Sample can take less than 3 minutes 1 second, and Sample 1 on a G1 no less than 3 minutes 55 seconds, before the time that a calculator takes to answer. The page's sentence, "three to five minutes", stays. Not timed on a G1 or a G2.

## What has run where

| Program | On a PC (the simulation) | On the Virtual Calculator, before this round | In this round |
|---|---|---|---|
| BetaDistLab beta ver02 | its verify script, 81 checks; its saved test, 178 checks | Check and a whole tour, 25 December (`verify/betadistlab_ver02/calculator_check.md`) | The pack's file ran from the Program Catalog with no Check |
| BloodLab beta ver03 | 64 checks; 141 checks | Check and 16 of 16 steps on Roger's PC, 28 December (`verify/bloodlab_ver03/calculator_check.md`) | The same |
| DamagesLab beta ver03 | 23 checks; 113 checks | Check and 16 of 16 steps on Roger's PC, 28 December (`verify/damageslab_ver03/calculator_check.md`) | The same |
| DisparityLab beta ver03 | 25 checks; 78 checks | Check and 10 of 10 steps on Roger's PC, 28 December (`verify/disparitylab_ver03/calculator_check.md`) | The same |
| EyewitnessLab beta ver03 | 24 checks; 66 checks | Check and 9 of 9 steps on Roger's PC, 28 December (`verify/eyewitnesslab_ver03/calculator_check.md`) | The same |
| JuryLab beta ver04 | 31 checks; 108 checks | Check and 9 of 9 steps on Roger's PC, 28 December (`verify/jurylab_ver04/calculator_check.md`) | The same |
| MatchLab beta ver03 | 26 checks; 68 checks | Check and 6 of 6 steps on Roger's PC, 28 December (`verify/matchlab_ver03/calculator_check.md`) | The same |

**In this round, on the Virtual Calculator** (HP's Virtual Calculator in a cloud workspace, `tools/vc_cloud_v2/README.md`): the seven files were taken out of the finished pack v56 and put on a factory-clean calculator that held nothing else (`vc/files_sha256.txt`). Each was run from the Program Catalog with no Check before it. Each showed its opening page with the line "Teaching aid only. Not validated for clinical, forensic or legal use.", and after one key its first working page. The 14 pictures are in `vc/`, with the list of steps and the player's output. This run shows that the pack's files start and draw their first two pages. It is not a test of the programs' other pages; those were tested in the runs of the third column.

**None of the seven has run on a G1, a G2, an iPhone or an iPad.** The Prime Loader v4a was not tried on a real calculator's cable.

## The results

| Check | Result | Saved output |
|---|---|---|
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,264 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| The seven programs' own verify scripts, from their new place | 81, 64, 23, 25, 24, 31 and 26 checks; 0 failed | `verify_<Name>_output.txt` |
| The first screens of all 72, and the two calls with numbers (`opening_check.py`) | 72 programs; the approved line in full on the first screen of 72, and in a message box at 2 of 2 calls with numbers; 0 with a fault | `opening_check_output.txt`, `opening_check.json` |
| The gate on each of the seven (`tools/ppl_gate_v1e.py`, with hp-prime-kit) | RESULT: PASS, 7 of 7 | `gate_output.txt` |
| The case scan on each of the seven (`tools/case_scan_v3.py --strict`) | no finding, 7 of 7 | |
| Names across the fleet (`tools/fleet_names_v2.py programs/*.txt`) | 72 files, 5,533 routine names, 0 collisions | `fleet_names_output.txt` |
| Screen text (`tools/screen_text_v1.py programs/*.txt`) | 72 programs; places against the rules: 0 | `screen_text_output.txt` |
| Starter pack v56 (`tools/make_starter_pack_v10.py`, with `--checked`) | every one of the 73 files "read back: same", checked | `pack_v56_output.txt` |
| The Prime Loader's page in Chromium (`prime-loader/tests/test_loader_v4a.js`) | 200 PASS, 0 FAIL | `test_loader_v4a_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` (before the counts were changed: `usbtest_before_output.txt`, 92 PASS, 3 FAIL, the three that count) |
| Data Loader's encoder and page (the page was not changed; its test reads the current Prime Loader) | 34 PASS, 0 FAIL; 50 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v15_output.txt` |
| Both pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The downloads against the repository's text, and against pack v55 (`compare_downloads.py`) | 25 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |

**Two things that the checks found, and what was done.**

- BetaDistLab's verify script stopped at its check W1 after the move, because its build script read the program in `candidates/` only. The build script now looks in `programs/` too, as the build scripts of the other six already did, and the verify script passes all 81 checks.
- `opening_check.py` of round 142 calls the word "casework" on a first screen a fault, because it was a word of the old disclaimers that round 141 took away. BloodLab's first screen ends with its own caution, "Do not use for casework.", and BloodLab never had an old disclaimer. This round's `opening_check.py` lets that one sentence stand and still looks for the old words in the rest of the screen.

**One command that no longer runs as printed.** `python3 tools/fleet_names_v2.py programs/*.txt candidates/*.txt` stops with "No such file" while `candidates/` holds no program, because the shell hands the tool the pattern itself. Use `python3 tools/fleet_names_v2.py programs/*.txt` until a candidate is there again. `CLAUDE.md`, `candidates/README.md` and Lessons Learned section 17 print the longer command; this round did not change them.

## What this round did not do

- **The website.** The Download page, the Welcome page and the other pages of Statisticles.com that count or list the programs belong to the chat that publishes the website. It adds the seven programs and changes the counts after Roger merges this round, with ChatGPT's wording.
- **The books.** Each book's count of the programs, the lists of Volume III and Volume IV, and any text about the seven programs are ChatGPT's.
- **Volume V** (the teaching decks, the handouts and the Volume V book) says "all 65 programs" in places, and has a deck for BetaDistLab that was held back until the program joined the set. That work belongs to the Volume V chat.
- **The two parts of `docs/programmer-notes/` that a script writes** (each program's history and its tests, `verify/round137/facts_sections.py`) were not written again. The seven pages keep the parts that were written by hand while the programs were candidates.
- **A real calculator.** See above.

## If only BetaDistLab and BloodLab were meant

Before the merge, on this branch: move the five court programs' files back to `candidates/` and their five zips out of `verify/round143/checked/` to `candidates/`; take the five out of `PROGRAMS`, `VOLUMES` and `LATER_SAMPLES` in `make_v4a.py`; then build the pack, the Loader, the tests' counts and the documents again with this folder's scripts, with 67 in the place of 72. The five programs' own files are not changed by any of this.

## The files of this folder

| File | What it is |
|---|---|
| `checked/` | The seven zips, each with the program's checked file from the Virtual Calculator |
| `move_paths.py` | The scripts and notes that named `candidates/`, changed by exact replacement |
| `make_v4a.py`, `make_test_v4a.py`, `make_usbtest_r143.py` | The scripts that made the Loader's build and template, its test, and the cable's test |
| `loader_counts.py`, `loader_counts.json`, `cable_time_estimate.py` | The counts read from the built page, and the times worked out from them |
| `opening_check.py`, `opening_check.json` | The first screens of all 72 programs in the PC simulation |
| `compare_downloads.py` | The downloads compared with the repository and with pack v55 |
| `count_checks.py`, `checks.json`, `all_tests_output.txt` | Every saved test, and its count of checks |
| `vc/` | The seven pack files on a clean Virtual Calculator: 14 pictures, the steps, the player's output, and the SHA-256 of the seven files |
| `make_docs.py` | The documents that count the programs or name the pack and the Loader, and `docs/changes/StarterPack_v56_NOTES.md` |
| the other `*_output.txt` files | The saved output of each check in the table above |
