# Round 133 (23 December 2026): the first screen and Help in ChatGPT's words

ChatGPT, who edits the prose of the book and of the website, wrote new words for two places in every program: the first screen, and the start of Help. The first screen now gives **a first activity**: one thing to try, with the keys to press. Help now begins with **how to read the result** of that activity. Roger said yes to putting the words into the programs, the ones of Volume I included.

This round puts them into 100 files: the 64 main programs, Sudoku, the 3 games, the 6 showcase programs, the 2 templates, 11 of Claude's 12 Math Labs, 7 of ChatGPT's 8 labs, and the 6 combined labs. ChatGPT's file has no words for PvsNPLab_Claude, EllipticLab_ChatGPT, CipherLab 1 to 5 and PhotoGramLab, so those are as they were.

**No calculation was changed in any program.** The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept.

## What a student sees

| Kind of program | Files | The first activity | How to read the result |
|---|---|---|---|
| It has an opening page with room | 71 | on the opening page, where the explanation and the "What to do" lines stood | a new first page of Help, "Help: reading the result"; the old pages follow |
| It has no opening page, or a full one | 12 | on a new page at the start, "<Name>: try this first" | the same new first page of Help |
| The six combined labs | 6 | on a new page at the start | a new first page of "About" |
| ChatGPT's seven labs, which have no Help | 7 | on a new page at the start | on a page after the first result, once in a session |
| TouchKit template | 1 | on a new page at the start | on a page at the end |
| HelloDice | 1 | a message box at the start | two message boxes after the picture |
| CentralLimit | 1 | 16 lines of the opening page and of the three Help pages, each in the place of the line it replaces | |
| FinanceLab | 1 | see below | |

A key or a tap leaves each new page. On the new first page of Help, Esc goes back where Help's own pages have an Esc.

**Twelve programs with a page of their own at the start:** BayesTree, DataLoad, DNAMixLR, EpiStats, FDAES, Norm3, ScatterLab, StatDist, StudRange, TestChooser, TTestLab and TTestLabG. FDAES has an opening page, but it is full, and its first activity would have made a second page of it; the page of its own keeps the opening page as it was.

**Norm3** is a function of three numbers and has no menu. It shows the page when it is started with no numbers or with numbers it cannot use, and not when a student types `Norm3(100,15,115)`.

**Sudoku, DrugSampLab, ResampLab and BurrLab** draw their opening pages in ways of their own, so `special.py` changes them one by one.

**FinanceLab** (beta ver16). ChatGPT gave its words place by place:

- a new page after the opening page gives the first activity (the opening page is full);
- the small top line of each of the ten working pages now says what to try there;
- 27 paragraphs of Help, one line of the opening page, and the amortization page's message for a register that still shows "?" have the new words;
- where a paragraph became shorter, the lines below it moved up;
- seven top lines named the HP calculators that a page is adapted from. They moved to the last Help page of that activity (Bonds, Cash flows, Interest rates, Depreciation, Forecasting, Order size, Break-even), where Help did not say it already.

## Where the programs differ from ChatGPT's file

These are for ChatGPT to look at. `wording.json` has ChatGPT's words for each program, and under `changed` the ten places where a word was changed.

1. **Ten word changes.** Seven follow Roger's rules for the screen: "probability" where the file said "chance" (PowerViz, SampleLab, StatDist, OCLab), "at random" (CoinLab, ChaosLab), "proportion of" for "share of" (LineupLab). One follows the rule that a hyphen joins a statistic's letter to its noun: "t-distribution" (TDist3D). Two match the program: DescribeLab says "Tap Data and choose Rossi: prior convictions. Open Table.", because the program starts with the ages; LRLab says "the red line", which is what the program calls it.
2. **Titles and last lines of the new pages are Claude's:** "<Name>: try this first", "Help: reading the result", "About: reading the result", "Any key or tap = start", "Any key or tap = Help pages, Esc = back", and the titles of the result pages in ChatGPT's labs ("Reading the result", "For 24 and 18" and the like).
3. **Three rules were kept in FinanceLab's Help**, in gray under ChatGPT's paragraph, because the new paragraph no longer said them and a saved test requires that Help states every rule that can change an answer: "When two rates balance, i keeps the lower one." (FinanceLab help 5/6), "In this model SALES / EOQ orders come in a year, and the stock is half an order on the average." (Order size help 1/2), and "The break-even point is FIXED / (PRICE - COST) units." (Break-even help 1/2).
4. **Sentences that left a screen** with the old explanation: OCLab's "H₀ is the null hypothesis: the mean is μ₀, no difference." (it is still at the top of Help page 1); TankLab's lines on the history and "a rule like the one that they used"; DescribeLab's true example ("121 men aged 18 to 20 ...") and "The ages are those of 432 men released from prison."; CentralLimit's "The means form a bell when n is large ..." (now "Larger samples give less variable means."); FinanceLab's sentence on the sign of NPV (Cash flows help 2/3) and "A profit below 0 is a loss." (Break-even help 1/2). DiceLab's "Ten rolls cost a point" went the same way, as ChatGPT's note in the BUS foresaw.
5. **HelloDice v2 is not the listing of the book's Appendix F.** It has three message boxes with ChatGPT's sentences and is 33 lines long. The book prints the 28 lines of v1 and names the file `HelloDice_v1.txt`, so that file stays in `templates/`, unchanged, beside v2. Every other program's new version replaces the old file.
6. **The new first page of Help shows when Help opens at its first page.** Where a program opens Help at a later page, it goes straight there: Sudoku while a puzzle is typed, and IDLab and LineupLab from their charts, where the Help key opens the page for that chart (Menu, Help opens page 1, with the new page before it).
7. **ResampLab** shows the day beside its version; it now reads 23 Dec 2026.
8. **Five of ChatGPT's labs have one new line at file level,** `LOCAL nt..FrAsk;` (it remembers that the page after the first result was shown). The parser of hp-prime-kit, step 4 of the gate, cannot read a file-level LOCAL, so it now stops at that line in these five, as it did before in 85 of these 100 files. With the line set aside, all five parse as before. ChatGPT's own harness reads the line.

## Checks

Everything here ran in a simulation on a PC, except the part on the Virtual Calculator.

- **`verify/standard/tests/test_FirstRun.py`** (new): 973 checks on the 100 programs, 0 failed (`test_FirstRun_output.txt`). For each program: every key and menu item that the first activity names is in the program's code (`labels.json`, 69 names); the first activity stands in full on a screen within two answers of the start; nothing on that screen runs past an edge or lies on other text; a key and a tap lead on; Help shows the new page first, in ChatGPT's words, and then the page that was first before; Esc works where Help has an Esc; in the labs without Help the result page comes after the first result, once in a session.
- **Every saved test**, each as a process of its own: 124 tests, 11,333 checks, 0 failed (`all_tests_output.txt`). The older tests run with the new pages switched off, so that their keys land where they did: in `verify/round105/test/ppl.py`, `FIRST_RUN = False` makes every routine named `...FrNote` return at once. `test_FirstRun.py` and `test_AllPrograms.py` (random use) set it to `True`.
- **The older tests were changed in three ways,** and in no other: the new file names (95 files, 120 places); the version number that a page shows (42 places); and the words of the opening page or of a FinanceLab Help page (31 places by a script, and 17 files by hand). No check of a number was changed.
- **ChatGPT's own tests of the labs.** `math-theory-combined/tests`: all seven pass with the two new pages switched off (`first_pages_off.py`, which the tests import), and the new `test_first_pages.py` runs the six labs with the pages on. `extras/number-theory-chatgpt/tests`: five of six pass unchanged; `test_prime_ppl.py` stops on this PC with the unchanged program too (hp-prime-kit here does not cover `HSeparator`).
- **The gate, the case scan and the screen-text check** (`tools/ppl_gate_v1e.py`, `case_scan_v3.py --strict`, `screen_text_v1.py`) on each of the 100 files and on the file it replaces: the new file has no finding that the old one did not have, except item 8 above. No routine name is used twice in the fleet.
- **Random use** (`tools/monkey_v1b.py`, 60 sessions for each program, seed 133): 81 of the 100 programs ended every session. In the other 19 every stop is one the PC runner makes, and the file before round 133 stops the same way under the same seed: no Giac on this PC for `CAS(...)` (11 programs), `REVERSE` and `ASC` of a number not covered (GoldbachLab_Claude, LogicLab_Claude), lists L7 to L9 not set up (FirstDigitLab_Claude), one histogram of a one-value list that the PC rounds differently (DataLoad), and the lists and columns that DataLoad, SampleLab and ScatterLab write as they are meant to. Counted over the 18 programs of the plain test: 267 "not covered", 99 stops and 16 changed variables, against 267, 98 and 17 before; the new pages move the random keys by a place or two, so four programs differ by one or two sessions. PrimeRaceLab_Claude and TwinPrimeLab_Claude stop on a fault of the PC tool, not of the programs: `tools/ppl_run_v3e.py` works out `POS` of a list as a search in a text, so `primeL(POS(...)+1)` gets a place past the end. The tool waits for a later round. Two programs are too slow for the plain test. MandelLab was run the way round 60 ran it (`monkey_mandel.py`, 300 sessions): all ended, and so they did with beta ver02. PerfectNumberLab_Claude ended 37 of its 60 sessions; in the other 23 the PC runner was still sieving 5,000 numbers after 75 seconds, and those are the same 23 sessions with the file before.
- **The Virtual Calculator** (`calculator_check.md`): each program alone on a factory-clean calculator. Check says "No errors in the program" for all 100, and every first page and the page after it were read. The new page of Help, of About or after the result was opened in 50 of them. One fault was found there and mended: on MandelLab's opening page the activity stood right on the line under it. Not tried on a G1 or a G2.

## The files

- `wording.json`: ChatGPT's words, one entry for each program, from the file *Statisticles-Screen-And-Help-Copy.md* of 23 December 2026, and the ten words changed.
- `build.py`, with `special.py`, `finance.py` and `fr.py`: build every new version from the old one, which they take from git. `python3 verify/round133/build.py` builds all 100; a second run gives the same files. `openings.json` says which lines of each opening page gave way.
- `built.json`: what was done to each program, and the rows of each new page. `renamed.json`: the old and the new file names. `labels.json`: the keys and menu items that the first activities name.
- `make_notes.py`: writes the change notes in `docs/changes/` (the games' and Sudoku's are beside the programs) and the new section of each Math Lab's notes. `checks.json` holds the counts it prints.
- `update_results.py`: writes this round into `verify/standard/results.json`.
- `monkey_mandel.py`: the random-use test of MandelLab, as round 60 ran it, for any version of the program.
- `calculator_check.md`: what was seen on the Virtual Calculator, and steps for a G1 or a G2. `calculator.json`: the same in one line for each program, for `update_results.py`.

## Not done in this round

- **The student downloads still hold the versions before these:** the starter pack (v49), the Prime Loader (v3t), the Data Loader page, the program index, and `MathLabs_hpprgm.zip`. `tools/current_check_v3.py` says so (C3, C4 and C5 fail until they are built again). Rounds 127 and 129 left them to a round of their own in the same way.
- **The program index** (`program-index/index.html`) was put through its own tool again (`tools/make_site_pages_v1.py`), and nothing else of it changed: its 64 links to the text of the programs still open after the old files are gone, because they now point at the commit that holds the versions in the Prime Loader.
- **The website and the book** are not touched. The book's Appendix F prints HelloDice v1, which is still in `templates/`.
- The web pages and the PDF of the Math Labs name older versions, as they did before.
