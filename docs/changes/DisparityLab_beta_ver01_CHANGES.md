# DisparityLab beta ver01: three checks on one gap (25 December 2026)

*From one line of Gemini's "Volume III Legal & Court Statistics Suite" of 25 December 2026: "Castaneda '2 to 3 standard deviations' benchmark vs. the Four-Fifths (80%) rule and Fisher's exact p-value, highlighting sample-size sensitivity." There was no design, so this one is Claude's, in MatchLab's shape. Roger, 25 December 2026: "Start the other four".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the idea is from Gemini (Google); the design, the program, the reading of the sources and the checks were done with Claude (Anthropic).*

DisparityLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation on a PC only.** It has not been Checked or run on the Virtual Calculator, a G1, a G2 or an iPhone or iPad.

## Please read first: the four-fifths rule is being withdrawn

On 8 December 2026 the EEOC voted 2 to 1 to rescind the selection standards in the Uniform Guidelines, the four-fifths rule among them. The change takes effect 30 days after it is published in the Federal Register. I found no publication date. The EEOC says that liability for disparate impact under Title VII is not changed. The program says all of this on the page of the rule and in Help, with the date, and tells the student to look up what has happened since. **This wording needs another look before a class uses it.**

## What it teaches

Two groups are picked at different rates. Three checks can disagree about the same gap, because they ask different questions. Four-fifths asks how large the gap is. The other two ask whether it could be a coincidence, and that depends on the number of people.

| Page | What the student does and sees |
|---|---|
| **First page** | Two groups with their rates and bars, and the three checks, each with its number, its line, and Flag or No flag. It opens on 10 of 20 against 7 of 20, where only four-fifths flags the gap. Right makes the groups larger at the same rates, and at 100 people each all three flag it. Up and Down pick one more or one fewer in group 2. |
| **Each check** (a tap, or 1, 2, 3) | The arithmetic with the numbers of the page, where the check comes from, and what it cannot tell. |
| **Sizes** | The same rates at up to seven sizes in one table, with the flags in orange. |
| **Cases** | A made-up example, the agencies' own example of 1979, *Connecticut v. Teal* (all three flag), *Waisome v. Port Authority* (four-fifths does not, the others do) and *Jones v. City of Boston* (99%, and more than 7 SDs), each with what happened. |
| **Quiz** | Six quotes to sort: valid, too far (it turns a flag, or no flag, into proof), mix-up (it reads a number as something it does not measure). |
| **Help** | 11 pages, with what we chose, what the lab leaves out, where to go next, and the sources. |

The first page always says both sentences: **"A flag does not prove discrimination." "No flag does not prove that the process was fair."**

`DY_VALS` in Home keeps the four counts, the percent, the SDs, Fisher's p in both directions and in one, the number of flags, and the quiz score.

## Choices, all said on the screen or in Help

1. **The flag for SDs is at more than 2.** The Court wrote "two or three", for large samples. The page quotes that. When fewer than 5 people are expected to be picked, or not picked, in a group, the page says that the sample is small.
2. **0.05 for Fisher's p.** Help calls it a custom, not a law. The p is the one in both directions. The page of the check also gives one direction.
3. **SDs are the pooled z of two proportions**, written as people: expected 8.5, real 7, SD 1.563. *Castaneda* itself compared one group with a county. Help says so and sends the student to FitCheck, which has *Castaneda's* own numbers.
4. **A number exactly at its line gets no flag**, and no number is rounded onto its line.
5. **"No flag" is blue and not green**, because green reads as "fair".

## What was there already

FitCheck has *Castaneda v. Partida* as an exact binomial test, one group against a known proportion. TTestLabG tests two proportions. EpiStats draws Fisher's test. RiskLab looks at fairness of risk scores. None has the four-fifths rule, the three checks side by side, or the same rates at different sizes. DisparityLab's help points to them and does not repeat them. Volume III, Draft 28a, has no chapter on this subject. Jury pools and strikes are left to JuryLab.

## The sources, and how much of each was read

They were read on 25 December 2026 through a web reading tool, which returns passages and summaries, not the printed page. **Please have somebody hold the opinions and the regulation against the program before a class relies on them.** Details are in `verify/disparitylab_ver01/source_facts.json`.

| Source | Read | Used for |
|---|---|---|
| 29 CFR 1607.4(D) (1978) | the section | the rule and its two exceptions |
| Questions and Answers on the Uniform Guidelines (1979) | numbers 11, 18 to 22 and 24 | "rule of thumb"; the example of four people hired |
| EEOC release, 8 December 2026, and two summaries of it | the release's main points | the vote to withdraw the rule |
| *Castaneda v. Partida*, 430 U.S. 482 (1977) | footnote 17, in passages | "two or three standard deviations", and its numbers |
| *Watson v. Fort Worth Bank & Trust*, 487 U.S. 977 (1988) | footnote 3, in passages | no more than a rule of thumb for the courts (four justices) |
| *Connecticut v. Teal*, 457 U.S. 440 (1982) | footnote 4 and the holding | the counts and what happened |
| *Waisome v. Port Authority*, 948 F.2d 1370 (2d Cir. 1991) | the passages on pass rates and the outcome | the counts and what happened |
| *Jones v. City of Boston*, 752 F.3d 38 (1st Cir. 2014) | passages, the table's totals and the outcome | the counts and what happened |

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_DisparityLab.py`: 74 checks, 0 failed. 561 tables, from 1 person to 50,000 in a group, on every page against exact whole-number counts (sums of logarithms above 3,000 people); 110 of them again with 12-digit numbers; 90 tables on or beside the lines; unusual entries in every field; 24 quizzes.
- **The courts' own figures**: 87.23% and 2.68 SDs in *Waisome*, 54.17%, 79.54% and 68 percent in *Teal*, about 29 SDs in *Castaneda*. For *Jones* the lab gives 7.55 SDs, and the court wrote 7.148. The court's figures for single years are what one gets by turning Fisher's one-sided p into SDs. The page says "more than 7". **Corrected on 26 December 2026:** the court wrote 7.14 (the 8 is a footnote's number), and its yearly figures do not all follow from Fisher's p. See [the note of beta ver03](DisparityLab_beta_ver03_CHANGES.md).
- **Do the tests notice a fault?** Six faults were put into copies of the program, one at a time. The standard test failed on each.
- **`verify/verify_DisparityLab_beta_ver01.py`**: 25 checks, 0 failed. Names, layout at the calculator's measured letter widths on 306 pages, message boxes, contrast, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer. The random students above are a like test in the other runner.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/disparitylab_ver01/calculator_check.md`](../../verify/disparitylab_ver01/calculator_check.md). So there is no checked file yet.

## Faults that the checks found, mended before this version

1. Two names, `caT` and `roW`, are read by the calculator as CAT and ROW.
2. The last line of a page of reasons ran into the footer at large numbers. The verdict is one line now.
3. A help title was cut at its right end, and a line of the list of examples was too long.
4. "14,972 of 15,057 were passed" is wrong for a test that people pass. Those pages have their own words.

## For ChatGPT, who copyedits the wording

All of the words are new. Help, the pages about the cases and the quiz are in `verify/disparitylab_ver01/words.py`, in plain sentences. The other screens are in `verify/disparitylab_ver01/DisparityLab_template.txt`, in the lines with `dyWr`, `dySay`, `TEXTOUT_P`, `dyCard` and `dyMsg`. These carry the most weight:

- The opening page (`dyWelcome`), and "A flag means: look closer."
- The two red sentences of the first page (`dyDraw`).
- The names of the three checks and their questions (`dyDraw`), and "Line" for the number at which a check gives a flag.
- The three pages of reasons (`dyWhyA`, `dyWhyB`, `dyWhyC`).
- The help page on the four-fifths rule, with the vote of December 2026.
- What each court did, on the pages of the cases.

A line on a page holds about 58 letters, and a quote takes at most three lines. After a change, `python3 verify/disparitylab_ver01/make_disparitylab.py` writes the program again and wraps the text.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for DisparityLab later.
