# Round 144: DisparityLab back to the candidates, starter pack v57 and the Prime Loader v4b (28 December 2026, late night)

## Why

Round 143 took all seven candidates into the main set (72 programs), after Roger's words of 19:54 Central: "Put them all in please". Roger then held one of them back. This is the order in which things happened, all on 28 December 2026, Central time:

| Time | What happened |
|---|---|
| 20:28 | Roger, to his main Claude chat: "Hold DisparityLab back". Another Claude chat posted the words in the shared log (the BUS) at 20:33. |
| 21:32 | The chat that made round 143 opened pull request #188 with all seven programs. It had not read the note. |
| About 21:33 | That chat read the note. By 21:38 it had marked the pull request "ON HOLD, do not merge yet", in the title and at the top of its text, and it told Roger in its own chat. It began to build the round again with six programs. |
| 21:46 | Pull request #188 was merged as it stood, with all seven programs. DisparityLab was then in `programs/` and in the public downloads (starter pack v56, Prime Loader v4a). |
| 22:13 | Roger, to his main Claude chat: "Take DisparityLab out". |
| 22:53 | Roger, to a third Claude chat, which had asked whether he still wanted DisparityLab held back: "Hold it back". |

Roger's words to the other chats are known here from their notes in the BUS. The reason that those notes give is that DisparityLab's page on the four-fifths rule still has to be checked against the EEOC's final rule.

**A lesson for the next round.** A note in the BUS can hold a word of Roger's that changes a round while the round is being built. The chat that holds the lock should read the BUS again just before it opens the pull request, and not only when it takes the lock and when it is done.

## What was done

1. **DisparityLab went back to `candidates/`** (`git mv`): `programs/DisparityLab_beta_ver03.txt`, and its checked file's zip from `verify/round143/checked/`. Both are, byte for byte, what they were before round 143 (commit `51a18e20`), and `compare_downloads.py` checks that. Nothing in the program changed.
2. **DisparityLab's two notes** (`move_paths.py`): its page of `docs/programmer-notes/` names `candidates/` again, and its newest change note has a paragraph on this round.
3. **Starter pack v57**: 71 programs and the bonus, Sudoku. Every one of its 72 files is pack v56's, byte for byte. DisparityLab's is the one file that is gone.
4. **The Prime Loader v4b** (`make_v4b.py`): v4a's page built from pack v57. Volume III has 23 programs, and Sample 6 (data, error rates, and risk) has nine. The ten Samples keep their numbers and titles.
5. **The counts**: 71 where the repository's own documents and pages said 72 (`make_docs.py`), and the Loader's test and the cable's test count the new numbers (`make_test_v4b.py`, `make_usbtest_r144.py`).

The other six programs of round 143 stay in the main set: BetaDistLab, BloodLab, DamagesLab, EyewitnessLab, JuryLab and MatchLab. The lines that say what each of them does are still drafts for ChatGPT, as round 143's README says.

The pack and the page have new names, v57 and v4b, because v56 and v4a were public with 72 programs. Two different files should not carry one name.

## A copy of DisparityLab that is already on a calculator

The Prime Loader v4b does not take DisparityLab off a calculator. The page takes off only the programs of its own catalog, and DisparityLab is no longer in it. Whoever loaded the whole set or Sample 6 from v4a, or copied pack v56 into the Virtual Calculator, keeps `DisparityLab_beta_ver03` in the Program Catalog until it is deleted there. Nothing goes wrong if it stays: its routines share no name with any other program (`fleet_names_output.txt` counts the 71 programs and DisparityLab together, with 0 collisions).

## The numbers of the Loader

| | v3z | v4a | v4b |
|---|---|---|---|
| Programs (the Population) | 65 | 72 | 71 |
| Characters that travel by cable | 7,522,801 | 7,964,488 | 7,908,332 |
| Reports of a G1, of a G2 | 238,912, 14,742 | 252,944, 15,608 | 251,160, 15,498 |
| Names that the page takes off a calculator before a Sample | 561 | 589 | 585 |
| Volume III, Volume IV | 18, 8 | 24, 9 | 23, 9 |
| Sample 6 | 7 programs, 824,713 characters | 10 programs, 996,362 characters | 9 programs, 940,206 characters |

The largest Sample is still Sample 1, with 1,398,251 characters; the limit is 1,500,000. By the page's own waits, no Sample can take less than 3 minutes by cable, and Sample 1 on a G1 no less than 3 minutes 54 seconds, before the time that a calculator takes to answer (`cable_time_estimate.py`). The page's sentence, "three to five minutes", stays. Not timed on a G1 or a G2.

## The results

| Check | Result | Saved output |
|---|---|---|
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,263 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| DisparityLab's own verify script, from `candidates/` | 25 checks; 0 failed | `verify_DisparityLab_beta_ver03_output.txt` |
| The verify scripts of the six that stay (BetaDistLab, BloodLab, DamagesLab, EyewitnessLab, JuryLab, MatchLab) | 81, 64, 23, 24, 31 and 26 checks; 0 failed | `verify_<Name>_output.txt` |
| The first screens of all 71, and the two calls with numbers (`opening_check.py`) | 71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault | `opening_check_output.txt`, `opening_check.json` |
| Names across the fleet (`tools/fleet_names_v2.py programs/*.txt candidates/*.txt`) | 72 files (the 71 and DisparityLab), 5,533 routine names, 0 collisions | `fleet_names_output.txt` |
| Screen text (`tools/screen_text_v1.py programs/*.txt`) | 71 programs; places against the rules: 0 | `screen_text_output.txt` |
| Starter pack v57 (`tools/make_starter_pack_v10.py`, with `--checked`) | every one of the 72 files "read back: same", checked | `pack_v57_output.txt` |
| The Prime Loader's page in Chromium (`prime-loader/tests/test_loader_v4b.js`) | 200 PASS, 0 FAIL | `test_loader_v4b_output.txt` |
| The page as a student sees it: the menu of Samples and the list to tick (`verify/round31/see_page.js`) | ten Samples; Sample 6 without DisparityLab; 71 programs in the list | `see_page_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` (before the counts were changed: `usbtest_before_output.txt`, 92 PASS, 3 FAIL, the three that count) |
| Data Loader's encoder and page (the page was not changed; its test reads the current Prime Loader) | 34 PASS, 0 FAIL; 50 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v15_output.txt` |
| Both pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The downloads against the repository's text and against pack v56, and DisparityLab's files against those of before round 143 (`compare_downloads.py`) | 26 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |

No program file changed, so nothing was Checked or run again on the Virtual Calculator in this round. Round 143 ran the files of its seven programs from pack v56 (`verify/round143/vc/`), and the six that stay are the same files. The gate was run on them there too.

**None of the six has run on a G1, a G2, an iPhone or an iPad, and the Prime Loader v4b was not tried on a real calculator's cable.**

## What this round did not do

- **The check of DisparityLab's four-fifths page** against the EEOC's final rule. When that is done and Roger says so, a round takes DisparityLab in again, with the next numbers of the pack and the Loader.
- **The website, the books and Volume V.** They count and list the programs too, and those texts belong to ChatGPT and to the chats that publish them. None of them was ever changed to 72. The chat that publishes the website changed its count from 65 to 71 on the same night, with the six programs and without DisparityLab, as its note in the BUS says. The books and Volume V were not changed.
- **Round 143's folder.** It is the record of that round and stays as it is, but for DisparityLab's zip, which moved back to `candidates/`. Its README still says that `candidates/` holds no program; that was so until this round.

## The files of this folder

| File | What it is |
|---|---|
| `move_paths.py` | DisparityLab's two notes, changed by exact replacement |
| `make_v4b.py`, `make_test_v4b.py`, `make_usbtest_r144.py` | The scripts that made the Loader's build and template, its test, and the cable's test |
| `loader_counts.py`, `loader_counts.json`, `cable_time_estimate.py` | The counts read from the built page, and the times worked out from them |
| `opening_check.py`, `opening_check.json` | The first screens of all 71 programs in the PC simulation |
| `compare_downloads.py` | The downloads compared with the repository and with pack v56 |
| `count_checks.py`, `checks.json`, `all_tests_output.txt` | Every saved test, and its count of checks |
| `make_docs.py` | The documents that count the programs or name the pack and the Loader, and `docs/changes/StarterPack_v57_NOTES.md` |
| the other `*_output.txt` files | The saved output of each check in the table above |
