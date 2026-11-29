# Round 31: the Prime Loader's chapter lists from the book, and a hard limit of 1,500,000 characters (29 November 2026, evening)

Roger, 29 November 2026, 16:24: "And why is ther a 1.3 million character limit for Samples?", and in the same message he asked for the Loader's chapter plan to be fixed without waiting. 16:26: "Then lets use a hard limit of 1.5 million for safety".

"The plan" is the Prime Loader's chapter plan. The Loader's build held the chapter plan of the Companion Guide of 31 October 2026, typed by hand (`CHAPTERS` in `prime-loader/build_loader_v2w.py`), and the book's chapters have changed many times since. The check of the book's Draft 141 (every count of the *Statisticles*, and every reference from one part of the book to another) found that the two no longer agreed.

**What a student saw of the old plan.** A real HP Prime takes one Sample of programs at a time, and a Sample for chapters was made from the old list. So a student on Chapter 3, with Sample 1 on the calculator, had no FitCheck, which Chapter 3 describes; a student on Chapters 4 to 6 had neither FitCheck nor the app CentralLimit; and TTestLab and StudRange, which Chapters 9, 11 and 14 name, were in Advanced 3, because the build took every program that no chapter named for an advanced program. Under "More choices", the tag beside a program in the list to tick ("Ch. 9, 12") named other chapters than the book's table does for 11 programs.

**What a student did not see.** The Draft 141 notes said that the page's menu "One chapter" shows "Chapter 1 ... (no program yet)". The page's catalog held those words, and the page has kept that menu hidden for both calculators since v2g (18 November). `see_page.js` opens a page in Chromium and prints what is visible; its output for v2w is `see_page_v2w_output.txt`, and for v2x `see_page_v2x_output.txt`.

## What v2x does

1. **The chapter lists are the book's.** `read_book_table.py` read the book's table of the *Statisticles* (its column "In this book") and the sections of each chapter from the manuscript of Draft 142, the text that the book's Word file is made of, and wrote `book_table_draft142.json`. `make_v2x.py` writes the build's `CHAPTERS` from that record: for each chapter, every program that the table names for the chapter, the ones with a section of their own in the chapter first.
2. **The advanced programs are named.** `ADVANCED` is the 14 programs that the book's Appendix A describes one by one. A Sample for chapters holds what its chapters name, less the advanced programs, and TestChooser. The advanced programs are in Samples 6 to 8 and in no other, whatever chapter points to them. The build stops at a program that is named neither by a chapter nor as advanced.
3. **The limit is 1,500,000 characters, a hard limit.** It was 1,300,000 from v2g to v2w. It is not a limit of the calculator: on 18 November the author's G1 held 15 programs (2,104,376 characters) and kept only the name of the 16th, and his G2 stopped at the 14th, at about 1.9 million characters, after its answers had slowed from 0.4 s to 22 s. The build stops at a Sample that is over the limit.
4. **The page is v2w's, word for word.** Its words, its controls and its code did not change; it reads the lists from its catalog. The pack is starter pack v32, and no program changed.

## The eight Samples, before and after

| Sample | In v2w | Characters | In v2x | Characters | What changed, and why |
|---|---|---|---|---|---|
| 1 (Chapters 1–3) | DataLoad, NormExplorer, ScatterLab, TestChooser | 435,649 | DataLoad, FitCheck, NormExplorer, ScatterLab, TestChooser | 615,365 | FitCheck comes in (Chapters 3, 5, 6, 9 and 12 describe it). |
| 2 (Chapters 4–6) | BayesTree, GaltonBoard, Norm3, NormExplorer, StatDist, TestChooser | 828,078 | BayesTree, CentralLimit, FitCheck, GaltonBoard, Norm3, NormExplorer, StatDist, TestChooser | 1,007,794 | FitCheck and the app CentralLimit come in (Chapter 4 describes CentralLimit). The app does not travel by the cable, so the page names it and points to the Connectivity Kit's steps, as it does for Sample 3. |
| 3 (Chapters 7–9) | AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLabG | 1,230,764 | AnovaLab, CentralLimit, CICatcher, FitCheck, GaltonBoard, PowerViz, ResampLab, SampDist, TDist3D, TestChooser, TTestLab, TTestLabG | 1,343,428 | TTestLab comes in (the book's table names it for Chapter 9, whose Figure 9.2 shows its screens). This is the largest Sample, and it is over the old limit of 1,300,000 and under the new one. |
| 4 (Chapters 10–12) | ChiTable, DataLoad, FitCheck, PowerViz, ResampLab, TDist3D, TestChooser, TTestLabG | 968,261 | ChiTable, FitCheck, PowerViz, RankLab, ResampLab, TestChooser, TTestLab, TTestLabG | 1,201,399 | TTestLab and RankLab come in (Chapter 11 describes TTestLab and names RankLab). DataLoad and TDist3D go out: Chapters 10 to 12 do not name them. The page still adds DataLoad whenever a data file is chosen. |
| 5 (Chapters 13–15) | AnovaLab, BiNorm3D, DataLoad, RankLab, ResampLab, ScatterLab, TestChooser | 867,595 | AnovaLab, BiNorm3D, RankLab, ResampLab, ScatterLab, StudRange, TestChooser | 933,817 | StudRange comes in (Chapter 14 describes it). DataLoad goes out: Chapters 13 to 15 do not name it. |
| 6 (Advanced 1) | EpiStats | 293,172 | EpiStats | 293,172 | No change. |
| 7 (Advanced 2) | BurrLab, DescribeLab, ErrorRate, OCLab, RiskLab, SurvLab, TrendTest | 850,583 | BurrLab, DescribeLab, ErrorRate, OCLab, RiskLab, TrendTest | 736,327 | SurvLab goes to Advanced 3. The build deals the advanced programs other than EpiStats into two Samples of about the same size, largest first, and with 13 programs to deal where there were 15, SurvLab falls on the other side. |
| 8 (Advanced 3) | AgreeLab, BayesLab, DNAMixLR, ExhibitLab, RegressLab, SampleLab, StudRange, TTestLab | 897,755 | AgreeLab, BayesLab, DNAMixLR, ExhibitLab, RegressLab, SampleLab, SurvLab | 784,190 | StudRange and TTestLab go to the Samples of their chapters, and SurvLab comes in from Advanced 2. |

The book's table names a chapter for a program in three places where the chapter gives the program no section of its own: TTestLab in Chapter 9 (a figure), RankLab in Chapter 11 (a preset that RankLab shares with ResampLab), and EpiStats in Chapter 8 (one sentence). The lists follow the table in all three, so the tags are the table's.

## What the round made

| File | What it is |
|---|---|
| `read_book_table.py`, `book_table_draft142.json`, `read_book_table_output.txt` | The reader of the book's manuscript, the record that it wrote, and what it printed: the table's 36 rows, Appendix A's 14 advanced programs, and each chapter's programs. The book's source is not in this repository, so the record is what the build is made from. |
| `make_v2x.py` | Makes `prime-loader/build_loader_v2x.py`, `loader_template_v2x.html` and `tests/test_loader_v2x.js` from v2w's by exact replacements, each one counted, and removes the v2w files (git keeps them). |
| `build_loader_v2x_output.txt` | What the build printed: the eight Samples with their sizes, the limit, and 36 of 36 files checked. |
| `check_plan_v2x.py`, `check_plan_v2x_output.txt` | The built page's catalog against the record: the 36 programs and their labels, each chapter's list, the 14 advanced programs, each Sample, the limit, and each Sample's size counted again from `programs/`. 7 checks, 0 failed. |
| `see_page.js`, `see_page_v2w_output.txt`, `see_page_v2x_output.txt` | What a student can see of the chapters and the Samples: which choices are visible for each calculator, the menu of Samples, and the tag beside each program in the list to tick, read in Chromium before and after. |
| `pages_a11y_r31_output.txt`, `data_loader_page_check_v9_output.txt`, `current_check_output.txt` | The other three checks of a change to the page, run against v2x. |
| `make_ll_v7zzj.py` | Lessons Learned v7zzj from v7zzi. |
| `make_docs_r31.py` | Wrote this README's table and numbers, and brought the READMEs, the working notes and the test status to v2x, from the round's records. |

## The checks

- `prime-loader/tests/test_loader_v2x.js`: **190 PASS, 0 FAIL** (`prime-loader/tests/test_loader_v2x_output.txt`). v2w's checks with the Samples as they now are, and two new checks: each Sample for chapters against the catalog's chapters and the advanced programs, and the tags of the list to tick. The whole Population still goes onto the Virtual Calculator file for file, and each of the eight Samples goes down the cable to the pretend calculator character for character; the largest, Chapters 7–9, is 11 programs by cable.
- `check_plan_v2x.py`: 7 checks, 0 failed.
- `tools/pages_a11y_v1.js` (both pages, WCAG 2.1 A and AA): 32 PASS, 0 FAIL.
- `data-loader/tests/page_check_v9.js` against this Prime Loader: 50 PASS, 0 FAIL.
- `tools/current_check_v1.py`: 5 passed, 0 failed (one labeled file for each program, one pack, the page carrying that pack file for file).
- The book's own verification of Draft 142 has a new check, R10, which compares this page's catalog with the book's table and Appendix A at every draft.

## What the round taught (Lessons Learned v7zzj)

- A list that says what the book says is read from the book by a script, and checked against the book at every draft (rule 52).
- Every member of a class is named; "whatever no list names" is not a class (rule 52).
- Say what a page shows only after a browser has shown it (rule 53).

## Not yet seen on a calculator

None of the eight Samples, as v2x makes them, has been sent to a G1 or a G2, by the cable or by the Connectivity Kit. Sample 3 is 1,343,428 characters, 112,664 more than the largest Sample of v2w. The limit of 1,500,000 is the author's choice of a margin; where a calculator begins to have trouble between 1.3 and 1.9 million characters has not been measured.

## To do it again

```
python3 verify/round31/read_book_table.py PATH_TO_THE_BOOK/manuscript.md verify/round31/book_table_draft142.json
python3 verify/round31/make_v2x.py          # from the v2w files; git has them
python3 prime-loader/build_loader_v2x.py starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit $HPKIT
python3 verify/round31/check_plan_v2x.py
node prime-loader/tests/test_loader_v2x.js prime-loader/PrimeLoader_v2x.html starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip
node tools/pages_a11y_v1.js && node data-loader/tests/page_check_v9.js && python3 tools/current_check_v1.py
```
