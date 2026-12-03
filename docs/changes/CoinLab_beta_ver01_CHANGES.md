# CoinLab beta ver01: a new candidate (3 December 2026)

*The third of six games that show principles of statistics. Roger, 3 December 2026, 07:40: "Shoot--lets do them all".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

CoinLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Which book and chapter it belongs to is Roger's choice.

## What it is

Real or fake? Each round shows two lists of 200 coin flips, A and B, as five rows of 40 squares (a filled square is heads, an open square is tails). A real coin made one list. The program made up the other one the way people who fake coin flips tend to write them: after each flip it switches sides with a chance of 0.6, where a real coin switches with a chance of 1/2. The student taps **A real** or **B real**, or taps the list itself. Then the page says which list was real, marks the longest run of each list in red (and underlines it), counts each list's switches, and says what a simple rule picked: the list with the longer longest run is the real one; if the runs are as long, the list with fewer switches.

- **Record**: the rounds, your right picks and the rule's, the real and the made-up lists that had a run of 6 or more, and the average switches of each kind of list.
- **Many**: up to 500 pairs of lists of 20 to 400 flips (100 pairs of 200 at the start), drawn as two bar charts of the longest run (blue real, magenta made up, a dashed red line before 6), with the exact chance that a real list has a run of 6 or more (96.5% for 200 flips, 54.4% for 50), the share of pairs in which the rule picked the real list, and the average switches.
- **Settings** (Menu): how often the made-up list switches (7 times in 10, an easy fake; 6 times in 10; 5 times in 10, a perfect fake, which is a real coin in disguise, so that no rule can do better than half), and a seed.
- **Six help pages**: the game; runs and switches (the 96.5%, and a real coin's 200 flips switching about 100 times, 19 times in 20 from 86 to 113); the fake and the rule, and why nothing beats a guess against a perfect fake; many lists; Hill's homework; settings, Home and sources.
- **CN_VALS** in Home: {rounds, your right picks, the rule's right picks, real lists with a run of 6 or more, made-up lists with a run of 6 or more}. The program returns "CoinLab: 2 rounds; right: you 1, the rule 2; see CN_VALS".

## The numbers

- The chance that n flips have no run longer than r is worked out by `xqExact` from a list of r chances (the chance that the flips so far end in a run of exactly j), every term positive. The verify script checks it against a count of all 2^n lists for n up to 16 and against Python's exact fractions up to 400 flips.
- The switches of n real flips are binomial with (n − 1) and 1/2.

## The history

Hill, T. P. (1999), "The difficulty of faking data", *Chance* 12(3), 27–31 (`verify/round48/source_facts.json`; the citation from the Benford Online Bibliography; the text read from a reprint whose first paragraph is not Hill's, so no page is given): Theodore Hill, a professor of mathematics at the Georgia Institute of Technology, asked his beginning students of probability to flip a coin 200 times and write down the results, or only to pretend and make them up; the next day he sorted nearly all of the lists at a glance, because 200 real flips almost always hold a run of six heads or six tails, and people who fake them seldom write one. People who make up such data avoid long runs and switch too often, and telling real data from fabricated data matters in medical trials, census data and tax returns. Hill gives no number for the chance; CoinLab works it out.

## Credits

Written new. The helpers are DiceLab's (round 47), word for word but the prefix.

## Checks

- **The gate**: PASS (`verify/round48/gate_CoinLab_beta_ver01.txt`). `case_scan_v3 --strict`: nothing (the first draft had a routine `xqGrid` beside the colour `xqGRID`; the routine is `xqCells`). `fleet_names_v2` over `programs/`, `candidates/` and CoinLab: 0 collisions. `screen_text_v1`: 0 places.
- **`verify/verify_CoinLab_beta_ver01.py`**: 47 checks, 0 failed. **S** static, with help pages 2, 5 and 6 against `source_facts.json` and the helpers against DiceLab's; **A**: `xqExact` exact; every number of the help pages worked again (it found the first draft's 30.9% for 50 flips, the chance of a run of 7 or more; the chance of 6 or more is 54.4%); `xqLong` against Python; the flips (heads and switches each 1/2 for the real coin, the made-up lists' switch rates); `xqStat` against the exact chance for both kinds of list; the rule in all 2,304 cases of runs 1 to 8 and switches 0 to 5; forty rounds, each main page worked from the lists themselves; the 400 squares of a decided page, where they belong and in their colours, with the two longest runs red and underlined; the page of many lists; and the claims of help pages 3 and 4 by simulation (the rule right 0.50 of the time against the perfect fake, 0.84 at 0.6, 0.97 at 0.7, and less often with 50 flips than with 200); **B**: every soft key in both states, a tap on each list, the put-away, Record, Many with Cancel, four refusals and Esc in the middle, Settings with Cancel twice and the refusal, the seed, the menu, the help pages, CN_VALS and the returned line, and the pages at their widest numbers; **D** layout; **Z** the checked file.
- **A fault the harness found**: an Esc pressed during the first 10 pairs of many lists was read and thrown away, because the page stops only after 20 pairs; `xqManyRun` now keeps it (`mrEsc`) and stops after the 20th pair (Lessons Learned v7zzz, rule 102).
- **The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_CoinLab_beta_ver01_output.txt`).
- **The Virtual Calculator 2.4.2** (`verify/round48/vc_record.txt`, 24 captures): Checked, and that file collected before anything ran; then toured: three rounds whose 400 squares were read off the captures and whose runs and switches agree with each page, the record worked again by hand, many lists of 200 and of 50 flips (96.5% and 54.4% on the screen, the bars read off their pixels and agreeing with the counts), the six help pages, the perfect fake, and the returned line in four lines of the Program Catalog's box.

## Device checklist

1. Round 1: **tap a list with a finger** to pick it; the longest runs turn red and underlined, and the five lines under the lists.
2. Next, a few rounds; then Record.
3. Many: **time it on a G1** (100 pairs of 200 flips took about 4 seconds on the Virtual Calculator); Esc during it stops after 20 pairs or more.
4. Settings, "5 times in 10 (a perfect fake)": play ten rounds and see the rule fall to about half.
5. The six help pages; Quit and the returned line in five lines or fewer.

## Unresolved

- Not run on a G1 or a G2.
- Which book and chapter it belongs to is Roger's choice.
