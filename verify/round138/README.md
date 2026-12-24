# Round 138 (23 December 2026): a mending round

Earlier rounds had written down faults and left them. This round mends them. Nothing new was built, and **no calculation was changed in any program.**

| What | Where it was written down | What was done |
|---|---|---|
| The PC runner's `POS` | round 137, in the notes for PrimeRaceLab and TwinPrimeLab | measured on the Virtual Calculator, and the runner mended to match |
| Five short forms in programs of Volumes I to III | round 135, "Not done in this round" | said in words; five programs took the next version |
| A comment of HelloDice | the check of 22 December | mended in a new v3 |
| Code faults in ChatGPT's eight number-theory labs | the check of 22 December (`verify/standard/RESULTS.md`) | mended in seven; the eighth had none |
| Two faults of the gate | found in this round, by running it twelve at a time | mended |
| The student downloads | each round that changes a program | starter pack v52, the Prime Loader v3w |

## 1. `POS` in the PC runner

`tools/ppl_run_v3e.py` runs a program's text on a PC. Its `POS` turned a list into text and looked for the text of the element, so `POS({2,4,7,8,12,30,45,50},5)` gave 17, the place of the "5" of "45" in the text. The calculator gives 0.

**The calculator was asked first.** `probe/posprobe.txt` is a program of 18 calls of `POS`; it writes each answer to a note. It was Checked and run on a factory-clean Virtual Calculator, and `probe/posprobe_result.txt` is what it wrote. `POS` takes a list only. It answers the place of the first element that equals the second argument, counting from 1, and 0 when there is none. A string, a vector, a matrix or a number in the first place is an error. A string never equals a number, and a part of an element is not found.

The old runner matched 3 of the 18 answers. The mended one matches all 18, and a new saved test holds it to them: `verify/standard/tests/test_RunnerPOS.py` reads the probe and the calculator's note and compares each answer.

**What the fault had hidden.** Random use of three Math Labs was wrong on the PC and nobody could tell, because the programs were right: PrimeRaceLab stopped in 44 of 60 sessions and TwinPrimeLab in 37 of 60 ("index out of range"), and PerfectNumberLab's loop `kk:=POS(ratL,2); WHILE kk>0 ...` never came to an end (stopped after 40 minutes). With the mended runner all three run 60 of 60, PerfectNumberLab in 37 seconds (`random_use_output.txt`).

## 2. Five programs of Volumes I to III

Round 135 said the short forms in words in 27 programs and found five more after its programs were built. `edits.json` holds every changed line, `build.py` put them in, and `built.json` is what it did, with the width of each new text in dots beside the room it has.

| Program | Was | Is | Version |
|---|---|---|---|
| StatDist | "sd" in four help lines, two labels and two result lines | "std dev" ("σ (log std dev):", "mean = 1.6487, std dev = 2.1612") | ver08 to ver09 |
| AgreeLab | "MS: targets ... (MS = mean square, two-way ANOVA)" | "mean squares (MS): targets ... (two-way analysis of variance)" | ver07 to ver08 |
| BayesTree | "TPR" and "FPR (1-spec)" on the axes of the ROC plot | "True positive rate (sens)" and "False positive rate (1 - spec)" | ver09 to ver10 |
| FinanceLab | "CORR describes the fitted relationship" | "CORR, the correlation coefficient, describes the fitted relationship" (the paragraph set again in five lines) | ver17 to ver18 |
| ScatterLab | a button "Reveal LS" and "Hide LS" | "Reveal least-sq" and "Hide least-sq" | ver07 to ver08 |

FinanceLab keeps "CORR" on its other pages: it is the name on the key of the HP 19BII that the page copies, and the Help page is where the name is now explained.

**A fault of my own, caught by the tests.** BayesTree's new axis name stood on the plot's "1.0" in the first build. A saved test found text on text; the name moved to the right of the number, and the d′ and AUC line moved to the right end of the same row. `test_BayesTree.py` now checks that no text lies on another on the ROC picture, at ordinary numbers and at three sets of extreme ones; that the marker at its highest place stays under the name was seen on the Virtual Calculator. The file was built and Checked a second time; the pack holds the second.

## 3. HelloDice v3

`templates/HelloDice_v3.txt` takes the place of v2. One comment said the list of counts has a place for each sum; it has 12 places, and place 1 stays 0. The comment now says so. `HelloDice_v1.txt` is the listing of the book's Appendix F and keeps the old comment: the book is ChatGPT's, and the point is in the BUS.

## 4. ChatGPT's number-theory labs

The words of these labs are ChatGPT's. What was mended is code: what a screen shows while the calculator works, what a refused entry is told, a number written wrongly. `labs.json` holds each change with its reason, and `mend_labs.py` put them in.

| Lab | Fault | Now |
|---|---|---|
| CollatzLab | 999,995,001 was written "10.000E8"; the fitted shapes were shown to four decimals that the search does not settle | "1.000E9"; three significant figures |
| EllipticLab | an empty screen while the points are counted | a page with the title and "Please wait; ON aborts." |
| EuclidLab | "Values outside allowed range." named no range; "Fermat tests can be fooled by composites." stood under every answer | the message names the three ranges; the line stands only under a Fermat test |
| GoldbachLab | nothing on the screen while the primes are found; in a batch the wait page came after the wait | the wait page first, in both |
| PerfectLab | a long search showed no progress | "Checked 250 of 5000", after every 250 |
| PrimeLab | the line under the plot called the teal curve blue | "Exact (teal); asymptotic (orange)" |
| RiemannLab | two labels cut ("Real part sig...", "Imaginary par..."); "Invalid range." named no range | "sigma (real):", "t (imaginary):"; each message names its ranges |

TwinPrimeLab had no such fault and is unchanged.

**Left to ChatGPT:** a page in each lab that explains its words. The check of 22 December found that no lab has one. That is writing, and I did not write it; the BUS asks ChatGPT for the text.

**Not touched: the six combined labs** (`math-theory-combined/programs/*_Combined.txt`, ChatGPT's builds). They hold copies of the same code, so CollatzLab_Combined still writes "10.000E8". This is flagged in the BUS.

## 5. The gate

`tools/ppl_gate_v1e.py` runs five checks on a program's text before it goes on a calculator. To save time this round ran it on 12 files at once, and one file's verdict changed between two runs. Two faults came out, and both made a checker that had stopped read as a checker that had found nothing.

1. **Two runs spoiled each other.** Every run wrote the same small file in the temp folder. A checker that read it while another run was writing it stopped with an error. The gate looked for error codes in what the checker had printed, found none, and printed "tally: clean".
2. **On Windows the checker stopped by itself in three programs.** It prints each finding with the line of the program, and this PC's console cannot print √ or ₀. At the first such finding the checker stopped, and the gate counted only what had come before: "1 E4" for BayesTree, "clean" for Norm3 and NormExplorer.

**The mend.** Each run writes a file of its own and removes it. A tool that stops with an error of its own is reported as "DID NOT RUN", with its last line, and the gate fails. Every tool is run with UTF-8 output. The name stays `ppl_gate_v1e.py`; the note at its head has the date.

**The check of the mend** (`gate_race.py`, 5 PASS, 0 FAIL): the gate of main reads a stopped checker as clean and the mended gate says "DID NOT RUN"; with a whole file the count is as before; 24 runs, 12 at a time, each print what a single run prints; no file is left behind.

**The whole repository through both gates** (`gate_fleet.py`, `gate_fleet_output.txt`): 102 program files, the mended gate eight at a time against the gate of main one at a time. (A first run, twelve at a time, gave the same lines.) The lines differ for three files only, and only in the tally of step 2:

| Program | The gate of main | The mended gate |
|---|---|---|
| BayesTree_beta_ver10 | 1 E4 | 1 E4, 2 E5, 3 E7, 1 E9, 4 W3 |
| Norm3_beta_ver06 | clean | 2 E5, 4 E7, 17 W3 |
| NormExplorer_beta_ver06 | clean | 5 E5, 3 E7, 9 W3 |

**No hard error was hidden.** The codes that fail the gate are E2, E3, E6, E8, E10, E11 and E12, and none of the three programs has one. The others are advice of the kind nearly every program of the repository carries (E7, for one, is in 101 of the 102 files). The verdicts are the same through both gates: 85 pass, and 17 end at step 5 with "look at the lines above", as they always have (the twelve Math Labs and the five parts of CipherLab, whose routine names do not carry the file's tag).

**What is not mended:** the kit's first unpacking into the temp folder. Two first runs at the same moment on a PC that has never run the gate could still meet there. After the first run the folder exists and nothing is written.

## The Virtual Calculator

All 13 changed files were Checked on a factory-clean Virtual Calculator: "No errors in the program", 13 of 13 (`vc/vc_record.txt`, with each file's size and SHA-256, and `vc/checks_13.png`). The five files in the pack are the files the calculator wrote back, SHA-256 equal, 5 of 5.

31 changed pages were looked at as the calculator drew them (`calculator_pages.png`; `calculator_check.md` says what each shows). One was not: CollatzLab's "1.000E9" needs a search of many minutes to reach, and is checked on the PC only.

**A program that was never Checked does not run from the catalog; it opens in the editor.** The first pass of the looking forgot that for the new files and was made again.

## The downloads

Starter pack v52 and the Prime Loader v3w hold the five new versions. The other 60 files of the pack are v51's, byte for byte. The eight labs and HelloDice are in no download. The Data Loader stays v14: DataLoad did not change.

| Sample | Programs | Characters by cable | In v3v |
|---|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,390,516 | 1,389,532 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 974,459 | 974,459 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,209,605 | 1,209,265 |
| 4. Volume II (research methods) | 12 | 552,821 | 552,452 |
| 5. Volume III (evidence and likelihood ratios) | 8 | 780,601 | 780,601 |
| 6. Volume III (data, error rates, and risk) | 7 | 821,412 | 821,412 |
| 7. Volume III (FDAES by itself) | 1 | 294,002 | 294,002 |
| 8. Volume III (FinanceLab by itself) | 1 | 323,900 | 323,372 |
| 9. Volume IV (advanced statistics) | 7 | 858,577 | 858,577 |
| 10. Volume IV (EpiStats by itself) | 1 | 322,182 | 322,182 |

Each is under Roger's limit of 1,500,000. StatDist is 250,848 characters by the cable and stays in Sample 1 (a program goes alone from 260,000). The programs can stand on a calculator under 490 names now (485 in v3v); making room before Sample 1 takes 2 minutes 23 seconds.

## Tests

| Test | Result |
|---|---|
| Every saved test of the programs, on the final files (`all_tests_output.txt`) | 125 tests, 11,489 checks, 0 failed (5 minutes, eight at a time) |
| The first-run test alone (`test_FirstRun_output.txt`) | 1,012 checks, 0 failed |
| The static checks of the 13 files, each beside the file it replaces (`static_checks_output.txt`) | the gate passes all 26; the same findings in each pair, 13 of 13 |
| The gate's mend (`gate_race.py`) | 5 PASS, 0 FAIL |
| Random use, new side beside old (`random_use_output.txt`) | 34 of 37 the same; the three that differ are the Math Labs of section 1 |
| Every program in the downloads against the repository's text, and against pack v51 (`compare_downloads.py`) | 21 PASS, 0 FAIL |
| The Prime Loader in Chromium (`prime-loader/tests/test_loader_v3w.js`) | 200 PASS, 0 FAIL (62 minutes) |
| The cable's code against a pretend calculator (`prime-loader/usb/tests/test_usb_core_v3d.js`) | 95 PASS, 0 FAIL |
| The Data Loader's page and its core | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| Accessibility of the pages (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL |
| The notes for programmers (`verify/round137/check_notes.py`) | 357 checks passed, 0 failed |
| The repository's own check (`tools/current_check_v3.py`) | 0 failed |

The Loader's page, the program index, the Math Labs page, the Data Loader and the pack's page were also opened in a browser at a phone's width (375 dots), from a server on this PC: each shows its new version and the five new names, and none runs off the side.

**What random use could not do here.** This Windows PC has no Giac for the runner, so a session that reaches a CAS call stops there. That is all 60 sessions of BayesTree, 17 of ScatterLab and one of StatDist, on both sides. BayesTree's change was tested by its own saved tests and seen on the Virtual Calculator, not by random use.

## Not done

- **Not tried on a G1 or a G2.** `calculator_check.md` ends with four things to look at on one.
- **The website is not changed, and nothing on it breaks.** Each button of its download page fetches the newest pack, the newest Prime Loader, or a program's file and source text from `main`, by the labels in `starter-pack/README.md`, and the page names no version of them. What round 134's account says of the three casino games and Sudoku there still holds.
- **The six combined labs** and **HelloDice v1 with Appendix F** keep the old code and comment (sections 3 and 4).
- **The pages that explain the labs' words** (section 4).
- **CollatzLab's "1.000E9"** was not seen on a calculator.
- Nobody but Claude has read the changed sentences. They are listed for ChatGPT in the BUS.

## Files

`build.py`, `edits.json`, `built.json` and `words.json` are the five programs; `update_tests.py` changed their tests. `mend_labs.py` and `labs.json` are the labs. `probe/` is the probe of `POS`. `gate_race.py` checks the gate's mend, and `gate_fleet.py` puts every program through both gates. `calculator.json`, `calculator_check.md` and `calculator_pages.png` are what was seen; `vc/` is the record of the Checks. `checks.json` holds the counts of the saved tests, `make_notes.py` wrote the six change notes from them, and `update_results.py` brought `verify/standard/results.json` up to date. `make_v3w.py`, `make_test_v3w.py` and `make_usbtest_r138.py` made the Loader's build and the tests from the last ones by exact replacements; `compare_downloads.py` compares the downloads with the repository; `make_docs.py` changed the documents and wrote the pack's notes. The other files are saved outputs.
