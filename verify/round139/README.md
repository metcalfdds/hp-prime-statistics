# Round 139 (23 December 2026, night): PhotoGramLab into the student downloads

Roger, to another Claude session, of PhotoGramLab: "Put it in downloads and on website"; and, asked there whether it should go live before it has been tried on a real Prime: "Yes, go live now". His words reached this session through messages from those sessions.

This round is the half that goes through a pull request: the program into `programs/`, starter pack v53 and the Prime Loader v3x. The line on statisticles.com is a separate step after the merge, on Roger's word.

**No program changed in this round.** PhotoGramLab's text is the one that rounds 131 and 132 wrote and tested. It moved from one folder to another.

| What | Before | Now |
|---|---|---|
| `programs/` | 64 programs | **65**: `PhotoGramLab_beta_ver02.txt`, moved from `candidates/`, byte for byte |
| `candidates/` | PhotoGramLab | no program; its README tells what happened |
| The checked file's zip | `candidates/PhotoGramLab_beta_ver02_checked.zip` | `verify/round132/checked/`, with the round that made it |
| Starter pack | v52 | **v53**: one new file; the other 65 are v52's, byte for byte (`docs/changes/StarterPack_v53_NOTES.md`) |
| Prime Loader | v3w | **v3x**: PhotoGramLab in Volume III and in Sample 5 |
| Program index page | 64 programs | 65, made from v3x. The Math Labs page says 65 too, and reads that count from the catalog now |
| The count in the repository's own documents | 64 | 65: the front README, `START_HERE.md`, `CLAUDE.md`, the READMEs of `programs/`, `extras/` (and its `games/` and `showcase/`), `other-calculators/` and `prime-loader/`, and the site's front page. `docs/README-history.md` is kept as it stood |

## An exception to the rule for candidates

`candidates/README.md` says a candidate waits until the author has run it on a calculator, "or, as in round 30, when he chooses to take it in before that". PhotoGramLab has run on the Virtual Calculator only: in rounds 131 and 132, and once more in this round. Rounds 30 and 72 were exceptions of the same kind.

Nothing in the repository, the pack or the Loader says that it has run on a real HP Prime. The pack's notes, the Loader's README and this file say that it has not.

## Where it is in the Loader

- **In the list of Volume III**, between NetLab and ProfileLab. Its line is "Estimate a person's height from a security camera photo, and map a scene to scale, each with a margin of error". That is the line for the website, without its full stop, because no line of the list has one.
- **In Sample 5**, "Volume III (evidence and likelihood ratios)". It is about evidence from a photo and from a scene, and IDLab, which works with a person's stature, is in the same Sample. Sample 5 was also the smaller of Volume III's two large Samples.
- **The ten Samples keep their numbers and their titles**, so every Sample number in the book stays right. No other Sample changed.

| Sample | Programs | Characters by cable | In v3w |
|---|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,390,516 | 1,390,516 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 974,459 | 974,459 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,209,605 | 1,209,605 |
| 4. Volume II (research methods) | 12 | 552,821 | 552,821 |
| **5. Volume III (evidence and likelihood ratios)** | **9** | **925,080** | 780,601 (8 programs) |
| 6. Volume III (data, error rates, and risk) | 7 | 821,412 | 821,412 |
| 7. Volume III (FDAES by itself) | 1 | 294,002 | 294,002 |
| 8. Volume III (FinanceLab by itself) | 1 | 323,900 | 323,900 |
| 9. Volume IV (advanced statistics) | 7 | 858,577 | 858,577 |
| 10. Volume IV (EpiStats by itself) | 1 | 322,182 | 322,182 |

Each is under Roger's limit of 1,500,000. PhotoGramLab is 144,479 characters by the cable, so it is far from the 260,000 at which a program goes in a Sample by itself.

## The counts

| | v3w | v3x |
|---|---|---|
| Programs that travel by cable | 64 | 65 |
| Characters | 7,345,219 | 7,489,698 |
| Reports of a G1 | 233,268 | 237,856 |
| Reports of a G2 | 14,389 | 14,672 |
| Names a program can have on a calculator | 490 | 493 |

PhotoGramLab brings three names: today's, its plain name, and beta ver01, which was never in a download. Before a Sample goes on by the cable, the page takes the older names off, one every 0.3 seconds. Before Sample 1 that is 480 names now, or 2 minutes 24 seconds (477 and 2 minutes 23 in v3w). Roger's choice from round 134 is still open: take off only the names that were in a download at some time, or send the deletes closer together after a trial on a real G1 and G2.

`loader_counts.py` read these numbers from the built page and the pack (`loader_counts.json`) before they were typed into the tests.

**The Loader's test says "64" with two meanings**: the count of the programs, and the 64 bytes of a G1's report. `make_test_v3x.py` changes the count line by line. It stops if a line of code that says 64 is in neither of its two lists, so no report's size could become 65 by mistake. In all 41 lines of the file differ from v3w's, and no check was dropped or loosened.

**The cable's test** counts the programs of `programs/`. Four of its checks have the new numbers. One of them, A14, counts the programs that are too long for the older framing when they are not compressed: 21 now, where it was 20, because PhotoGramLab takes 283 reports of a G2 and the older framing holds 255. The page sends every program in the newer framing, which has no such limit, so this changes nothing for a student.

## The Virtual Calculator

The pack's own file was taken out of the finished zip and copied alone into a factory-clean calculator folder (HP Prime Virtual Calculator 2.4.2). It was **run from the Program Catalog with no Check first**, as a student gets it.

| Picture | What was done | What the screen showed |
|---|---|---|
| `vc/1_run_without_check.png` | The Program Catalog; Run; a key; the menu; its first entry | The catalog lists `PhotoGramLab_beta_ver02`, 306 KB. Run opens the page "How tall is the person in the photo?", beta ver02. Then the photo with its four marks to place and the soft keys New, Mark, Check, Math, Help and Menu; the menu's eight entries; and Near and far: "By pixels alone: 203.2 × person/door = 246 cm" and "With perspective: 178 cm at every distance". |
| `vc/2_scene_map.png` | Back; Menu; Scene map; Help | The scene map of the made-up scene: four markers on the grid, "Marker 1: 120.0 cm along, 85.0 cm off", "± 6.1 cm along, ± 2.0 cm off: 95% margins of the measuring", the ellipse, and the soft keys Next, Type, Math, More and Help. Then a help page, and the map again. |

`vc/vc_record.txt` is the record. The player said "no change on the screen, pressed twice" two times: those were two steps of mine that had no key on that page, not a fault of the program.

Afterwards both calculator folders that were used were put back as they were, file for file.

## Tests

| Test | Result |
|---|---|
| Every saved test (`all_tests_output.txt`, `checks.json`) | 125 tests, 11,490 checks, 0 failed. One check more than in round 138: the test of all programs counts PhotoGramLab now |
| `verify/verify_PhotoGramLab_beta_ver02.py`, with the file in its new place (`verify_PhotoGramLab_output.txt`) | 108 checks, 0 failed |
| The gate, the case scan, the names of all 65 programs' routines, the screen-text check (`gate_output.txt`) | PASS, with the findings the file had in round 132; 5,073 routine names, 0 collisions |
| The Prime Loader v3x in Chromium (`test_loader_v3x_output.txt`) | 200 PASS, 0 FAIL |
| The cable's code against the pretend calculator (`usbtest_output.txt`) | 95 PASS, 0 FAIL |
| The downloads against the repository's text and against pack v52 (`compare_downloads_output.txt`) | 26 PASS, 0 FAIL |
| The accessibility check of the two loader pages (`pages_a11y_v1_output.txt`) | 32 PASS, 0 FAIL |
| The Data Loader's page and its core, which did not change (`page_check_v14_output.txt`, `test_core_v2_output.txt`) | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| The program index, the Math Labs page and the front page at a phone's width (`phone_width_output.txt`) | 4 PASS, 0 FAIL: none scrolls sideways at 320 px |
| `tools/current_check_v3.py` (`current_check_output.txt`) | 0 failed |
| The notes for programmers (`check_notes_output.txt`) | 357 passed, 0 failed |

The program index was also opened in the browser pane: PhotoGramLab is the thirteenth of Volume III's 18, with its line.

## Not done

- **Not tried on a G1 or a G2**: PhotoGramLab, Sample 5 with nine programs by the cable, and pack v53.
- **The website.** The line on statisticles.com waits for the merge and for Roger's word. The site's /download page must then be uploaded again as well, because its buttons name the commit that the pack was made from.
- **The book** counts the programs ("64") and lists Volume III's. That text is ChatGPT's.
- **The pack was built in one pass.** Earlier packs took two, because a new file had to be Checked first. Here all 66 checked files were at hand: the 65 of pack v52 and round 132's file for PhotoGramLab.
- **`docs/programmer-notes/`** has pages for Volume IV's programs only, so PhotoGramLab has none. Its change notes are `docs/changes/PhotoGramLab_beta_ver01_CHANGES.md` and `..._ver02_CHANGES.md`.

## Files

| File | What it is |
|---|---|
| `make_v3x.py` | Makes `prime-loader/build_loader_v3x.py` and `loader_template_v3x.html` from v3w's, by exact replacements |
| `make_test_v3x.py` | Makes `prime-loader/tests/test_loader_v3x.js` from v3w's |
| `make_usbtest_r139.py` | Changes the cable's test in place |
| `make_docs.py` | Changes the documents and writes the pack's notes; `--dry` looks for every old text and writes nothing |
| `loader_counts.py`, `loader_counts.json` | The counts, read from the built page and the pack |
| `compare_downloads.py` | Round 138's comparison, with five checks of this round |
| `checks.json` | The count of checks of each saved test |
| `vc/` | Two pictures and the record of the Virtual Calculator |
| `*_output.txt` | The saved outputs; local folder names are replaced by `<repository>` and `<work folder>` |
