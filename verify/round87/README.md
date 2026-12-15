# Round 87 (14 December 2026, night): TestChooser beta ver02, starter pack v41 and the Prime Loader v3h, whose Samples follow the book's four volumes

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

On the evening of 14 December 2026 Roger reorganized the book. In his words, at 19:34: "Ok I want to only use the Statisticles that work for the undergraduate statistics class.  We can put the more advanced ones and the forensics and business in later volumes." Volume I is now the A-to-Z edition (Draft 201): 26 *Statisticles* in alphabetical order, and DataLoad in Appendix A. The other 37 programs go to three later volumes (Volume II, research methods; Volume III, applied statistics, with the forensic and business programs; Volume IV, advanced statistics). At 20:00 he sent ConfoundLab to Volume II, TTestLab to Volume III ("2) to volume 3") and BiNorm3D to Volume IV.

Two things in this repository still followed the old draft:

- **TestChooser**, which is in Volume I, sent the student to TTestLab on two of its pages: the details of test 1 (two independent groups) and of test 3 (matched pairs). TTestLabG, the *t*-test program of Volume I, does what those two pages ask (the pooled and the separate-variances *t*, and pairs in D1 and D2), so **TestChooser beta ver02** names TTestLabG there. The scan below then showed one more page with a program of Volume I to name: test 10 (the relative risk, the odds ratio and chi-square) named only EpiStats, of Volume IV, and the Prime's own Inference app, while ChiTable, in Volume I, gives the relative risk and the odds ratio with their 95% intervals; so its line names ChiTable first. Nothing else on its screens changed. `docs/changes/TestChooser_beta_ver02_CHANGES.md` has the changes line by line, the verification and the device checklist.
- **The Prime Loader's Samples** for a real HP Prime were made from the old draft's chapters (Chapters 1–3, 4–6 and so on, Advanced 1 to 3, and Sections II to IV). Asked how a real HP Prime should get Volume I (about 22:00), Roger chose "By topic, course order" over the alphabet, and for the later volumes "By volume". So **the Prime Loader v3h** has nine Samples:

| Sample | What it holds | Programs | Characters by cable |
|---|---|---|---|
| 1 | Volume I (data, probability, and distributions) | BayesTree, CoinLab, DataLoad, DescribeLab, FishLab, GaltonBoard, MontyLab, Norm3, NormExplorer, SampleLab, StatDist, TankLab, TestChooser | 1,261,293 |
| 2 | Volume I (sampling, estimates, and tests for means) | CentralLimit (the app, which goes by the Connectivity Kit), CICatcher, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG | 748,461 |
| 3 | Volume I (counts, relationships, and groups) | AnovaLab, ChiTable, CorrLab, DiceLab, FitCheck, RankLab, ScatterLab, TestChooser | 1,101,142 |
| 4 | Volume II (research methods) | AgreeLab, CheckLab, ConfoundLab, DesignChooser, GraphLab, HotSpotLab, MeasureLab, NetworkLab, RateLab, RRLab, RTMLab, SeriesLab | 496,572 |
| 5 | Volume III (applied statistics) | BenfordLab, DNAMixLR, ErrorRate, ExhibitLab, GlassLab, IDLab, LineupLab, LRLab, MetaLab, NetLab, ProfileLab, RiskLab, SurvLab, TippettLab, TTestLab | 1,457,021 |
| 6 | Volume III (FDAES by itself) | FDAES | 275,392 |
| 7 | Volume III (FinanceLab by itself) | FinanceLab | 311,291 |
| 8 | Volume IV (advanced statistics) | BayesLab, BiNorm3D, BurrLab, OCLab, RegressLab, StudRange, TrendTest | 737,906 |
| 9 | Volume IV (EpiStats by itself) | EpiStats | 293,972 |

TestChooser, the which-test flowchart, goes with each of the three Samples of Volume I. A program of more than 250,000 characters goes in a Sample by itself, after its volume's, as since v3a. The largest Sample, Sample 5, is under the hard limit of 1,500,000 characters. The page's words and controls are v3g's, but for the titles of the Samples, the tag beside a program in the list to tick (its volume; TestChooser's reads "Volume I, every Sample"), the name of a Sample's zip for the Connectivity Kit (`HP_Prime_Sample_N.zip`), and five programs' descriptions, which take the book's words ("rotate" for "turn", no "with a finger", no "chance", "z-scores" and "t-curve").

Starter pack v41 carries TestChooser beta ver02 and is otherwise v40, byte for byte; `docs/changes/StarterPack_v41_NOTES.md` has the notes.

## The files

| File | What it is |
|---|---|
| `make_testchooser_ver02.py` | builds TestChooser beta ver02 from beta ver01 by 8 exact, counted replacements; `--check` compares what it would write with the file in `programs/` |
| `../verify_TestChooser_beta_ver02.py`, `../verify_TestChooser_beta_ver02_output.txt` | the program's verify script and its output: 32 PASS, 0 FAIL |
| `gate_TestChooser_beta_ver02.txt` | the gate: PASS |
| `monkey_TestChooser_beta_ver02.txt` | the monkey test, 300 random runs from `TestChooser()`: all OK |
| `checked/TestChooser_beta_ver02_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the program as the Virtual Calculator wrote it back after one Check, collected before anything was run |
| `vc/` | the captures of the Check and of the tour on the Virtual Calculator, and `vc_record.txt`, which says what each one shows |
| `pack_v41_pass1_output.txt`, `pack_v41_pass2_output.txt`, `pack_compare.py`, `pack_compare_output.txt` | starter pack v41, in two passes (in the second, all 64 programs and the bonus are "checked"), and v41 beside v40: TestChooser's file and the instructions changed, and the other 67 files are v40's, byte for byte |
| `make_v3h.py`, `build_loader_v3h_output.txt`, `../../prime-loader/tests/test_loader_v3h_output.txt`, `test_loader_v3h_first_run_output.txt` | the Prime Loader v3h, its build, its page's source and its test made from v3g's by exact replacements, the build's account of the nine Samples, the test's output (191 PASS, 0 FAIL), and the output of its first run (below) |
| `make_usbtest_r87.py`, `usbtest_before_output.txt`, `../../prime-loader/usb/tests/test_usb_core_v3d_output.txt` | the cable's own test, its counts set again: run first with round 81's counts (91 PASS, 4 FAIL, each FAIL with the number that the test counted), then with the new counts |
| `xvol_scan.py`, `xvol_scan_output.txt` | the programs of the later volumes that a program of Volume I names on its screens |
| `current_check_output.txt`, `pages_a11y_output.txt`, `data_loader_page_check_output.txt` | the pack, the pages and the programs agree (0 failed); the two pages against WCAG 2.1 AA (32 PASS, 0 FAIL); and the Data Loader's own page check, which reads the current Prime Loader, now v3h, for the button and the step that the Data Loader names (50 PASS, 0 FAIL) |
| `make_docs_r87.py` | the documents: Lessons Learned v7zzzu, the READMEs, CLAUDE.md, the dated record of tests |
| `make_docs_r87b.py` | the documents again after Roger's decision of 15 December 2026, 02:48, that the names of programs of other volumes stay and that DataLoad's help gets nothing new: Lessons Learned v7zzzu (its first bullet and rule 165), this README, TestChooser's change note and CLAUDE.md |

## What was found while making it

- **A comment that counted characters.** The comment above TestChooser's `tcDetail` said that each line of a details page is at most 42 characters; the new line of test 1 has 43. The fleet measures a line in pixels, with the glyph widths measured on the Virtual Calculator, and every line of the 24 details pages fits its box of 296 pixels (the widest is 209). The comment now gives that measure. The first build's comment said 194 pixels; the verify script measured 209 ("Normal data?  One-sample t has more power.", test 21), so the comment was set right, and the program was Checked and toured again. Its third build added ChiTable to test 10's line (200 pixels), and was Checked and toured once more; the widest line is still 209 pixels.
- **The cable's own test had not been run since round 81.** Rounds 85 and 86 made CentralLimit beta ver03 and ver04, and the cable's test (`prime-loader/usb/tests/test_usb_core_v3d.js`) counts every file of `programs/`, the app's program too, although the app does not travel by the cable. Run with round 81's counts, it failed four checks, each printing the number that it counted: A14 (16 programs, where there were 15, do not fit 255 reports of a G2 without compression; the sixteenth is CentralLimit beta ver04, 262 reports), A18, F1 and F2 (the fleet's characters and reports). `make_usbtest_r87.py` set the new counts: 95 PASS, 0 FAIL. Lessons Learned v7zzzu, rule 166, asks every round that changes `programs/` to run it.
- **Two checks of the Loader's test read what the old Samples happened to be.** The page names the programs of a choice in its next steps only up to 8 and in its account of what happened only up to 12 (since v2u); Sample 1 is 13 programs, where Chapters 1–3 were fewer than 9, so the check that read the names failed on a page that was right. And the check that the page names CentralLimit as "Not sent this way" read the send of the largest Sample, which held the app when it was Chapters 7–9 and does not now that it is Volume III. The first run of v3h's test, on the pack that carried the first build of TestChooser beta ver02, ended with these two FAILs and every other check passed (188 PASS, 2 FAIL: `test_loader_v3h_first_run_output.txt`); `make_v3h.py` now makes the first check read the sentences that the page writes for 13 programs, keeps the named forms tested with the two programs ticked further on, reads the app's sentence after Sample 2 in the loop that sends every Sample, and asks the largest Sample's report to say nothing of an app.
- **Programs of Volume I that name programs of the later volumes.** `xvol_scan.py` read every quoted text of the code of the 27 programs of Volume I for the names of the 37 others: 15 texts in four programs. TestChooser names EpiStats (tests 6, 8 and 10; on test 10 after ChiTable, as below) and TrendTest (tests 7 and 10); AnovaLab credits StudRange's engine for its Tukey's *q*; BayesTree's page of results says "For p-values / CIs on real data: EpiStats 2×2."; and DataLoad's help 4/4 lists the programs that read each list, among them TTestLab, AgreeLab, BurrLab, ExhibitLab, RiskLab and SurvLab, because DataLoad serves all four volumes. TestChooser's page of test 10 had a program of Volume I to name, ChiTable, and beta ver02 names it there before EpiStats; its pages of tests 6 (which names ChiTable already), 7 and 8 keep their names, because no program of Volume I does McNemar's test or the chi-square test for trend. BayesTree's line could name ChiTable for a 2 × 2 table's intervals, though not for the sensitivity and the specificity, and DataLoad's help could name TTestLabG beside TTestLab. Roger decided that all of them stay as they are, because a program may send the student to another volume or to the book's website (Roger, 15 December 2026, 02:48: "1) let the programs point to other volumes and website; 2) dont add to DadaLoad help page").

## For the book

- The book's Appendix A says how to choose a Sample and does not name the Samples, so its steps stand. Its next draft may name Volume I's three Samples.
- The book's check R10 compared the Loader's catalog with the old draft's table of chapters; it is to be written again for the volumes. Until then: on 14 December 2026 the Loader's Volume I (`VOLUMES` in `build_loader_v3h.py`) was compared with the names of Draft 201's 26 entries and DataLoad, and they are the same 27 programs, name for name.
- The book's entry for TestChooser already sends the reader to TTestLabG and ChiTable.

## Not yet tried

- No Sample of v3h has been sent to a G1 or a G2, and TestChooser beta ver02 has not run on either.
