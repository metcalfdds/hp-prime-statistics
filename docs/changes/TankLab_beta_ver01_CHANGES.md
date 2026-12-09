# TankLab beta ver01: a new candidate (3 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/TankLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/TankLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 1, Chapters 1–3, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The first of six games that show principles of statistics. Roger, 3 December 2026, 07:40, after a list of six games: "Shoot--lets do them all-a bit of history of the serial number game would help--is that from WW II and estimating the number of tanks?"; and at 07:46, of the history's table: put the Allies' guess first, then the estimate from the serial numbers, then "German records said this many".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

TankLab is a candidate (`candidates/README.md`): it has been checked by the fleet's rules, but it is not one of the 36 *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and nobody has it but the people who look at the repository on GitHub. It goes into `programs/` in a round of its own after Roger has run it on a calculator and says so. Which book and which chapter it belongs to is Roger's choice.

## What it is

The German tank problem, as a game. A factory numbers its tanks 1, 2, 3, ... up to N, the number that it made, and N is secret. Each round captures k tanks at random (5 at first) and draws them on a number line with their serial numbers. The student taps **Guess** and types a guess of N. Then a red line shows the true N, and the page scores the guess beside two other estimates: the largest number seen, m, which is always too low or exactly N, and the rule m + (m − k)/k, the largest number plus the average gap below it (the same number as m + m/k − 1). Points: 100 minus the percent that an estimate is off, and never below 0, so the student plays against the rule.

- **Rounds** shows every round's errors as percents of N, in three rows of dots (you, m, the rule), with the average error and its average size.
- **Many** plays up to 2,000 rounds at once with an N and a k that the student sets (300 and 5 at first), and draws the estimates of three rules as bar charts on one scale, with the true N as a red line: the largest (blue), twice the average of the numbers seen (orange; Texas Instruments' activity's first suggestion), and the rule (magenta), with each rule's average, SD and share below N. The largest is biased (its average is k(N + 1)/(k + 1)), twice the average is centered on N + 1 but spreads widely, and the rule is unbiased and spreads the least.
- **Settings** (in Menu): k from 2 to 10, the least and the most that N can be (10 to 10,000), and a seed from 0 to 9,999, so that a class can play the same game.
- **Seven help pages**: the game; the real tanks; the table of Ruggles and Brodie (1947, p. 89) in Roger's order; why m is too low and where the rule comes from; many rounds; rounds and settings; Home and sources.
- **TK_VALS** in Home: the rounds played, your points, the rule's points, and the last round's N, guess and rule. The program returns "TankLab: 3 rounds; points: you 250, the rule 241; see TK_VALS".

## The history, from the paper itself

Ruggles, R., and Brodie, H. (1947), "An empirical approach to economic intelligence in World War II", *Journal of the American Statistical Association* 42(237), 72–91. Roger sent the paper (Taylor & Francis's copy) at 07:57, and every number and sentence of help pages 2 and 3 was checked against its page images (`verify/round46/source_facts.json`):

| Month | Allied guess | Serial-number estimate | German records |
|---|---|---|---|
| June 1940 | 1,000 | 169 | 122 |
| June 1941 | 1,550 | 244 | 271 |
| August 1942 | 1,550 | 327 | 342 |

(p. 89; the Allied figures are those of Munitions Record No. 24, 10 August 1942, "the combined views of American and British intelligence agencies at that time"). Also: the Economic Warfare Division of the American Embassy in London, from early 1943 (p. 72); about 1,200 tank chassis serial numbers from captured log books, repair records and tanks that could be inspected, in a series for each type of tank (pp. 78–79); engine and gearbox numbers; the Mark V (Panther): the tires of the road wheels of two captured tanks gave 270 a month for February 1944, and the records found after the war said 276 (pp. 82–83), and one tire maker's highest mold number, 77, with gaps of about 3 between the numbers seen, gave about 80 molds, the same idea as the rule.

Before the paper came, the June 1941 and August 1942 guesses had been read from a scan's text layer (1560, and an unreadable cell) and from other accounts (1,550), and the program had left them out. The first draft of help page 2 said "captured and destroyed" tanks and that factories "numbered their parts in order"; neither is in the paper, and the page now says what the paper says (Lessons Learned v7zzy, rule 100).

## Credits

Written new. Texas Instruments' activity *German Tanks: Exploring Sampling Distributions* (2011, TI-Nspire, teacher notes in `D:\HP-Prime\_ti_sweep_2026-10-20\ti_extract.zip`) compares rules for the same problem over many samples (the largest plus 5, twice the median, the statisticians' rule and the student's own, for N = 245); it was read to see what it does, and none of its code is used. The help says so.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS, the kit's lint 0 errors (`verify/round46/gate_TankLab_beta_ver01.txt`; the kit's parser stops at the file-level LOCAL after the EXPORT, its known limit). `tools/case_scan_v3.py --strict`: nothing (the first draft had `kqMN` beside `kqMn`, now `kqMNt`). `tools/fleet_names_v2.py` over `programs/`, `candidates/` and TankLab: 0 collisions. `tools/screen_text_v1.py`: 0 places (the first draft wrote "m + m/k − 1", which the rule for "letter minus number" reads as "k − 1" outside parentheses; the screens write m + (m − k)/k, Lessons Learned v7zzy rule 99).
- **`verify/verify_TankLab_beta_ver01.py`**: 44 checks, 0 failed (`verify/verify_TankLab_beta_ver01_output.txt`). **S** static (with the history's numbers against `source_facts.json`); **A** arithmetic: the rule and the points against exact fractions, the averages that the help pages claim by counting every set of k numbers for N = 10, 12, 17 and 25, the sampler (k different numbers, sorted, each number equally likely), every line of 240 finished rounds' pages worked from the round's own numbers, and the page of many rounds' statistics and bars; **B** behaviour: every soft key and key, the guess's Cancel and three refusals, the settings' Cancel and four refusals, the seed (the same game twice), the page of rounds, the page of many rounds with its form's Cancel and three refusals and Esc in the middle, the menu with its Esc and every item, the seven help pages with Esc on each, TK_VALS and the returned line, and the pages at their widest numbers; **D** layout over every screen (no overlap, every text within its width at the measured glyph widths, menus, forms, message boxes, the returned line, soft keys, commas, the screen-text rules); **Z** the checked file.
- **The monkey test** (`tools/monkey_v1b.py candidates/TankLab_beta_ver01.txt "TankLab()" --runs 1000 --lists`): 1,000 runs, 1,000 OK (`verify/monkey_TankLab_beta_ver01_output.txt`).
- **The Virtual Calculator 2.4.2** (`verify/round46/vc_record.txt`, 21 captures in `verify/round46/vc/`): Checked ("No errors in the program"), toured, Checked again after help page 2 was rewritten from the paper, and that file collected before anything ran (`candidates/TankLab_beta_ver01_checked.zip`). Two rounds were played and every number on their pages worked again by hand: N = 531, a guess of 560, off by 29 (5.5%), 95 points; m = 473, 58 too low (10.9%); the rule 473 + 468/5 = 566.6, off by 35.6, 93 points; and N = 867, a guess of 900, 96 points, m = 848, the rule 1,016.6, 83 points. A guess below m was refused in a box of four lines. Many rounds (N = 300, k = 5, 1,000 rounds, about 20 seconds) gave the largest an average of 252.4 (exactly 250.8 in theory) and the rule 301.9 (exactly 300), with SDs of 41.1, 77.3 and 49.3 (exactly 42.0, 76.9 and 50.4). The seven help pages, the menu, the settings and the returned line, whole in the Program Catalog's box.

## Device checklist (what to look at first on a calculator)

1. The opening page: "TankLab", "beta ver01".
2. Round 1: five tanks on the line with their numbers above them; "The largest number seen is m = ...".
3. **Tap Guess with a finger**, type a number, OK: the red, green and magenta lines, and five lines of text in their colors.
4. A guess below m: the box that says so, in five lines or fewer.
5. Rounds after two or three rounds: the dots, and the averages.
6. Many: about 20 seconds on the Virtual Calculator; **time it on a G1** (1,000 rounds of 5 draws). The three bar charts and the red line at 300; Esc during the rounds stops them after a hundred or more.
7. Help page 3: the table, in three columns that line up.
8. Quit, and the returned line in five lines or fewer.

## Unresolved

- Not run on a G1 or a G2.
- Which book and chapter the game belongs to is Roger's choice; nothing in the book names it yet.
- The rule's line is drawn at the end of the number line when the rule's estimate is beyond the most that N can be (round 2 of the tour: 1,016.6 on a line that ends at 1,000); the text gives the number.
