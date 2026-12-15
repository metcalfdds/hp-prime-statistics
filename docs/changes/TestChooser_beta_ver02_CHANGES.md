# TestChooser_beta_ver02: changes (14 December 2026, night)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Round 87. The book's Volume I is now the A-to-Z edition (Draft 201): 26 *Statisticles* in alphabetical order, with DataLoad in Appendix A. It has an entry for TTestLabG, the general *t*-test program, and none for TTestLab, the advanced one, which goes to Volume III (Roger, 14 December 2026, 20:00: "2) to volume 3"). TestChooser is in Volume I, but two of its pages sent the student to TTestLab: the details page of test 1 (two independent groups) and of test 3 (matched pairs). A student with Volume I's programs on a G1 or a G2 would not have TTestLab, because the Prime Loader v3h puts Volume I on a real calculator in three Samples that do not carry it. TTestLabG has both forms of the two-sample *t*-test (the pooled one and the one for separate variances) and reads pairs from D1 and D2, as TTestLab does, so those two pages now name TTestLabG. The book's own entry for TestChooser already names TTestLabG and ChiTable under "See also".

A scan of every program of Volume I for the names of the later volumes' programs (`verify/round87/xvol_scan.py`) then showed one more page with a program of Volume I to name: the details of test 10 (relative risk, odds ratio, χ²) sent the student only to EpiStats, which is in Volume IV, and to the Prime's own Inference app. ChiTable, in Volume I, gives the relative risk and the odds ratio of a 2 × 2 table with their 95% intervals, and that page already said "Check: expected counts ≥ 5 in ChiTable." So its line under "On the Prime:" names ChiTable first.

The file is `programs/TestChooser_beta_ver02.txt`, built from beta ver01 by `verify/round87/make_testchooser_ver02.py`. Every change is an exact replacement that the script counts. The file has 1,951 lines (beta ver01 had 1,935).

## What changed (line numbers are beta ver02's)

1. **The details page of test 1** (`tcDetail`, line 432), the line under "On the Prime:": "Fleet: TTestLab.  Inference: T-Test μ₁-μ₂." became "Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.".
2. **The details page of test 3** (`tcDetail`, line 444), the line under "On the Prime:": "Fleet: TTestLab, pairs in D1 and D2." became "Fleet: TTestLabG, pairs in D1 and D2.".
3. **The details page of test 10** (`tcDetail`, line 486), the line under "On the Prime:": "Fleet: EpiStats > Risk; Inference χ²." became "Fleet: ChiTable; EpiStats > Risk; Inference χ².".
4. **The comment above `tcDetail`** (lines 424 and 425). It said "Each line is at most 42 characters", which the new line of test 1, with 43 characters, would have made false. It now gives each line's room in pixels, as the fleet measures a line: "Each line fits its box, 296 px at font 1 from x = 14: the widest is 209 px (the glyph widths measured on the Virtual Calculator)." The verify script measures that widest line.
5. **The header**: the title line says beta ver02 (line 4); the credit for AI assistance is the house form (lines 8 to 12); the status line says that beta ver02 was Checked on the Virtual Calculator and has not yet been run on a G1 or a G2 (lines 31 to 35); and the entry for this version heads the history (lines 37 to 49).

Nothing else changed: no statement, number, variable, key or menu item, and no other word on any screen. The other pages that name EpiStats (tests 6 and 8) and TrendTest (tests 7 and 10) keep those names: test 6 names ChiTable beside EpiStats already, and no program of Volume I does McNemar's test (test 8) or the chi-square test for trend (TrendTest); both programs are in Volume IV.

## Verification

- **Its verify script**, `verify/verify_TestChooser_beta_ver02.py`, with its output beside it, 32 PASS, 0 FAIL:
  - B: the build script, run on beta ver01 from git, gives the file byte for byte.
  - 1: the three new lines, as the harness draws them on the details pages of tests 1, 3 and 10, in blue as before, and beta ver01's lines in the same places; every other line of the 24 details pages (120 lines) is drawn as beta ver01 drew it.
  - 2: every line of the 24 details pages is inside its box of 296 pixels at font 1, measured with the glyph widths of the Virtual Calculator (the widest is 209 pixels, "Normal data?  One-sample t has more power.", test 21), and the comment above `tcDetail` gives that number.
  - 3: of the program's 53 routines only `tcDetail` differs from beta ver01, and in it only the three strings; every other line that differs is a comment.
  - 4: no screen names TTestLab (TTestLabG is named twice), test 10's line names ChiTable before EpiStats and keeps the Inference app, no screen says "chance" or "share", and no glyph is new.
  - 5: TTestLabG is in `programs/`, with the pooled and the separate-variances *t*, and reads pairs from D1 and D2; and ChiTable is in `programs/`, and its page of a 2 × 2 table gives the relative risk and the odds ratio with their 95% intervals.
  - 6: `tools/text_overlap_v1.py` over the 24 details pages: no firm overlap, straddle or overrun, as for beta ver01.
  - 7: the monkey test, 300 random runs from `TestChooser()`: all 300 ended OK (`verify/round87/monkey_TestChooser_beta_ver02.txt`).
  - 8: the gate's record, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` (below).
  - K: the checked file holds this source and a compiled block.
- **The gate** (`verify/round87/gate_TestChooser_beta_ver02.txt`): PASS. The kit linter: 0 errors; `ppl_check_v5`: no hard errors, and the same tally as beta ver01 (3 E7, 14 W3); `lint_ppl`: the same 52 notes as beta ver01, each about a routine that draws into a GROB that it receives as a parameter; the full parse stops at `EXPORT TC_TEST;`, the kit's limit, as it does for beta ver01; `fleet_names_v2`: 64 files, 0 collisions.
- **`tools/case_scan_v3.py --strict`**: the same one pair as beta ver01 (`tcHATCH`, a variable of the file, and `tcHatch`, a routine), which passed Check on the Virtual Calculator in beta ver01 and again in beta ver02, because the two names differ in case and are not spelled exactly alike.
- **`tools/screen_text_v1.py`**: 0 places against the rules.
- **The HP Prime Virtual Calculator 2.4.2** (build 2026-09-09) in the cloud workspace, 14 December 2026 (`verify/round87/vc/`, whose `vc_record.txt` says what each capture shows):
  - Check under the name TestChooser_beta_ver02: "No errors in the program" (22:43). The checked file was collected before anything was run (`verify/round87/checked/`).
  - A tour: the menu; the table; the details of the unpaired *t*-test, whose line under "On the Prime:" reads "Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂." whole, inside the page; the details of the paired *t*-test, whose line reads "Fleet: TTestLabG, pairs in D1 and D2." whole; the details of test 10, whose line reads "Fleet: ChiTable; EpiStats > Risk; Inference χ²." whole; and Quit, after which the Program Catalog's box shows the line that the program returns, "TestChooser: Relative risk, odds ratio, χ²", whole.
  - An earlier build, with the two *t*-test lines only, was Checked (22:11) and toured the same way before test 10's line was added.
- **Starter pack v41** holds that checked file (`docs/changes/StarterPack_v41_NOTES.md`), and the Prime Loader v3h is built from the pack.

## Device checklist (for Roger)

1. Put the program on the G2 or the G1 with the Prime Loader v3h (Sample 1, 2 or 3 of Volume I each carry it), or put `TestChooser_beta_ver02.hpprgm` on with the Connectivity Kit. If the older copy, TestChooser_beta_ver01, is still in the Program Catalog, take it off first: move the highlight to it with the up and down arrow keys, tap More, then Delete.
2. Shift, Program: move the highlight to TestChooser_beta_ver02 with the up and down arrow keys, and tap Run.
3. Choose Browse the table (Glantz), item 2 of the menu: the table opens with the cell that reads "t-test" over "indep." highlighted. Press Enter: the line under "On the Prime:" reads "Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.", whole.
4. Press any key to go back to the table, press the right arrow key twice, so that the cell that reads "paired" over "t-test" is highlighted, and press Enter: the line reads "Fleet: TTestLabG, pairs in D1 and D2.", whole.
5. Press any key to go back to the table, press the down arrow key once and the right arrow key twice, so that the cell that reads "RR, OR," over "χ²" is highlighted, and press Enter: the line reads "Fleet: ChiTable; EpiStats > Risk; Inference χ².", whole.

## For the book

- No menu item moved, and no figure of the book shows the three details pages, so no step or figure changes. The book's entry for TestChooser already sends the reader to TTestLabG and ChiTable.

## Names of programs of other volumes

Four programs of Volume I name programs of the later volumes on their screens (`verify/round87/xvol_scan.py`, whose output is beside it): TestChooser (EpiStats, after ChiTable on test 10, and TrendTest, as above), AnovaLab (a credit on two pages: its Tukey's *q* is worked out by StudRange's engine), BayesTree (its page of results says "For p-values / CIs on real data: EpiStats 2×2.") and DataLoad (its help 4/4 lists the programs that read each list, among them TTestLab, AgreeLab, BurrLab, ExhibitLab, RiskLab and SurvLab, because DataLoad serves all four volumes). This round changed only TestChooser's three lines, which had a program of Volume I to name (TTestLabG; ChiTable), and Roger decided that the rest stay as they are, because a program may send the student to another volume or to the book's website, and that DataLoad's help gets nothing new (Roger, 15 December 2026, 02:48: "1) let the programs point to other volumes and website; 2) dont add to DadaLoad help page").

## Not resolved

- Nothing of this version has run on a G1 or a G2 yet.
