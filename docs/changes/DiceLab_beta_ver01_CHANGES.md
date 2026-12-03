# DiceLab beta ver01: a new candidate (3 December 2026)

*The second of six games that show principles of statistics. Roger, 3 December 2026, 07:40: "Shoot--lets do them all".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

DiceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Which book and chapter it belongs to is Roger's choice.

## What it is

A detective's game with a die. Each case is one die: fair with a chance of 1/2, or loaded with a chance of 1/2, one face (picked at random) coming up 1 time in 4 and the other five sharing the rest. The student rolls it, one roll or ten at a time (or 100 from Menu), and watches six bars beside a dashed magenta line at a fair die's count, n/6, with chi-square and its p-value under the chart ("Under 30 rolls, the p-value is only a rough guide"). Then the student calls the die **Fair** or **Loaded**. Each roll costs a point, a right call wins 50 and a wrong call costs 50, so the student weighs evidence against its cost. After the call, the true die is shown (its loaded face in red).

- **Record**: the four outcomes in a table (a fair or a loaded die, called fair or loaded), the false accusations (fair dice called loaded) and the misses (loaded dice called fair) as shares, and the average rolls before a call.
- **Many**: the rule "roll n times, and call the die loaded if its p-value is below α", tried on 200 fair and 200 loaded dice (n, α and the number in a form): the share of fair dice accused, which stays near α (a mark on its bar), and the share of loaded dice caught, the rule's power. At the start (60 rolls, α = 0.05, a face 1 time in 4) the power is only about 23%, which is the lesson: a die loaded this lightly needs far more rolls.
- **Settings** (Menu): how heavily a die is loaded (1 time in 5, 4 or 3) and a seed.
- **Six help pages**: the game; chi-square and the p-value; two kinds of mistakes (false positive and Type I error, false negative and Type II error, and a court's choice between them); many dice, α and power; Weldon's dice; settings, Home and sources.
- **DI_VALS** in Home: {cases, points, fair called fair, fair called loaded, loaded called fair, loaded called loaded}. The program returns "DiceLab: 3 cases; points 82; false accusations 1; misses 0; see DI_VALS".

## The history

Labby, Z. (2009), "Weldon's dice, automated", *Chance* 22(4), 6–13, read from the article (`verify/round47/source_facts.json`): in a letter to Francis Galton of 2 February 1894 the English biologist W. F. R. Weldon reported 26,306 throws of 12 dice, a five or a six counted as a success; Karl Pearson used them in 1900 in the paper that introduced the chi-square test and found p = 0.000016, "62,499 to 1" against fair dice, and put the excess of fives and sixes down to the hollowed-out pips; Labby's machine threw 26,306 more in 2009, and his dice were not quite fair either, though not in the way that Pearson had guessed.

## Credits

Written new. The helpers are TankLab's (round 46) and the chi-square tail is BenfordLab's `bjUpper`, word for word but the prefix.

## Checks

- **The gate**: PASS (`verify/round47/gate_DiceLab_beta_ver01.txt`). `case_scan_v3 --strict`: nothing (the first draft had a parameter `miN`, which is `MIN`). `fleet_names_v2` over `programs/`, `candidates/` and DiceLab: 0 collisions. `screen_text_v1`: 0 places.
- **`verify/verify_DiceLab_beta_ver01.py`**: 44 checks, 0 failed. **S** static, with help page 5 against `source_facts.json` and the helpers against TankLab's and BenfordLab's; **A**: `dzUpper` against SciPy's chi-square at 5 df to 11 digits from 0 to 700, `dzChi` exactly, the die (a fair die's faces alike, a loaded face 1 time in q, the others alike), the four outcomes and their points, every line of 251 main pages worked from the case's own numbers, the rule of many dice (α 0 accuses none, α 1 nearly all, α 0.05 within the binomial range, the power near the noncentral chi-square's), and the claim "about α of the fair dice are accused, whatever n is" by counting every outcome for 6, 9 and 12 rolls and by simulation for 30, 60 and 300; **B**: every soft key in both states, the 1,000-roll limit, the put-away, Record, Many with Cancel, three refusals and Esc in the middle, Settings with Cancel twice and the refusal, the seed, the menu, the help pages, DI_VALS and the returned line, and the pages at their widest numbers; **D** layout; **Z** the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_DiceLab_beta_ver01_output.txt`).
- **The Virtual Calculator 2.4.2** (`verify/round47/vc_record.txt`, 21 captures): Checked, toured (three cases, every chi-square and p-value worked again with SciPy; many dice: 4.5% of fair dice accused and 22.5% of loaded dice caught, where the noncentral chi-square gives about 23%), Checked again after one line was reworded, and that file collected before anything ran.

## Device checklist

1. Case 1: **tap Roll and Roll 10 with a finger**; the bars grow, the last face's number on an orange patch, chi-square and the p-value under the chart.
2. Fair or Loaded: the die revealed, its loaded face red, the points.
3. Record after a few cases: the table, the shares.
4. Many: **time it on a G1** (200 + 200 dice of 60 rolls took about 30 seconds on the Virtual Calculator); Esc during it stops after 20 dice of each kind or more.
5. The six help pages; Quit and the returned line in five lines or fewer.

## Unresolved

- Not run on a G1 or a G2.
- Which book and chapter it belongs to is Roger's choice.
