# MatchLab beta ver01: what does a "1 in 100,000" match mean? (25 December 2026)

*From Gemini's "MatchLab: Candidate Design Spec" of 25 December 2026, the first of five court statistics programs for Volume III. Roger, 25 December 2026: "Start MatchLab now".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the design was written with Gemini (Google); the program, the reading of the sources and the checks were done with Claude (Anthropic).*

MatchLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation on a PC only.** It has not been Checked or run on the Virtual Calculator, a G1, a G2 or an iPhone or iPad.

## What it teaches

One person left a sample at a crime scene. The defendant matches it. The lab says that 1 in 100,000 people who did not leave it would match, too. In a city with 1,000,000 other people, that is about 10 other matches.

| Page | What the student does and sees |
|---|---|
| **The city** (first page) | Changes the city (10,000 to 10,000,000 other people) and the match rate (1 in 100 to 1 in 1,000,000) with the arrow keys or by touch. The other matches are counted and drawn as small figures. |
| **Claims** | Three statements about the same match, side by side: the lab's (correct), the prosecutor's fallacy, and the defender's fallacy. A tap on one explains it with this city's numbers. |
| **Other** | Adds other evidence: none, weak, moderate, strong, evidence that points away, or the student's own number. The odds and the probability before and after stand one above the other. |
| **Quiz** | Six quotes to sort: valid, prosecutor's fallacy, defender's fallacy. Two of each, in a new order each time. |
| **Help** | 9 pages, with what the lab leaves out, where to go next, and the sources. |

`MK_VALS` in Home keeps the city, the match rate, the other matches to expect, the probability before and after the other evidence, its likelihood ratio, and the quiz score.

## Where it differs from the design, and why

1. **"1 in 11" is right.** The design calls the defense's mistake "the match is worth almost nothing (1 in 11)". With 10 other matches to expect and no other evidence, the probability that the defendant left the sample is exactly 1 in 11. The mistake is to call the match worthless and to skip the other evidence. The page on the defender's fallacy begins with what is right. A help page is named "Is 1 in 11 Wrong?", and one of the valid quotes in the quiz says 1 in 11.
2. **It asks who left the sample, not who is guilty.** The design counts "1 guilty person". A match can only help to tell who left a sample, and a person can leave one without a crime. The Supreme Court words the fallacy the same way (*McDaniel v. Brown*, 2010), and Volume III, Chapter 3 keeps the two apart.
3. **The numbers for weak, moderate and strong are our choice, and the page says so.** The design gives no numbers. They are 10, 100 and 10,000, the top of each word's range on the scale that LRLab uses (ENFSI, 2015). The same guideline says that a word is chosen from the number, not the number from the word, and Chapter 3 warns of that, too. So the page says that the words do not come with a number, and the student can type another one.
4. **Evidence can point away.** A line divides the odds by 100, as an alibi might. With only weak, moderate and strong, other evidence could only count against the defendant.
5. **"Probability" stands where the design has "chance"**, as on the other programs' screens since round 81.
6. **Two soft keys have other names.** "Compare", "City/Rate" and "Evidence" are wider than a key. They are **Claims**, **City** and **Other**.
7. **The book's name is used**, "defender's fallacy". Help gives the other name, "defense attorney's fallacy".

## The math

Everyone in the city is equally likely at first, so the odds that the defendant left the sample are 1 to N, where N is the number of *other* people. The match multiplies the odds by X, for a match rate of 1 in X. The odds are then 1 to N/X, and the probability is 1/(1 + N/X). N/X is also the number of other matches to expect. This is exact in the model. Other evidence multiplies the odds by its likelihood ratio, if it is independent of the match.

Each number on a page is worked out from the rounded ones that the page shows (four significant digits), so a student who repeats a line gets the same answer.

## What was there already

LRLab's help page 7 describes both fallacies in words. DNAMixLR has a page on the prosecutor's fallacy for a DNA mixture. BayesTree shows the swap as a row and a column of a table, IDLab draws the probability against the number of people, and ProfileLab counts matches in a database. None has the three statements side by side with one city, the defender's fallacy with numbers, or a quiz. MatchLab's help points to all of them but does not repeat them.

## The sources, and how much of each was read

They were read on 25 December 2026 through a web reading tool, which returns passages and not the printed page. **Please have somebody hold the article and the guideline against the program before a class relies on them.** What was taken from each is in `verify/matchlab_ver01/source_facts.json`.

| Source | Read | Used for |
|---|---|---|
| Thompson and Schumann (1987). *Law and Human Behavior* 11(3), 167–187 | passages: the two definitions and the argument against the second | the two names, and why the second one is a mistake |
| *McDaniel v. Brown*, 558 U.S. 120 (2010) | the passage that defines the fallacy | the source of a sample, not guilt |
| ENFSI (2015). *Guideline for Evaluative Reporting in Forensic Science* | the table on page 17 with its notes, and section 3.14 | the ranges for the words |
| *Applied Statisticles*, Volume III, Draft 28a | Chapter 3, and parts of Chapters 2 and 9 | the book's terms |

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_MatchLab.py`: 62 checks, 0 failed. All 130 cities and match rates of the arrow keys, and 17 typed ones, against exact fractions, page by page; the same with 12-digit numbers; the model played out person by person; unusual entries in every field; 24 quizzes.
- **`verify/verify_MatchLab_beta_ver01.py`**: 23 checks, 0 failed. Names, layout at the calculator's measured letter widths, message boxes, contrast on the tinted boxes, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer. The random students above are a like test in the other runner.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/matchlab_ver01/calculator_check.md`](../../verify/matchlab_ver01/calculator_check.md). So there is no checked file yet.

## Faults that the checks found, mended before this version

1. Text on the tinted boxes was too light (3.1 to 1 for the orange). It is darker now, 5.7 to 1 or more.
2. With a very rare match, a page said that the match ruled out "all but about 0.01" people. It has a sentence of its own now.
3. The pages of claims took about 1.6 seconds on a G1 by count. They measure whole words now and take about 0.3.
4. One line was 1 pixel wider than its space at the largest numbers.
5. Two names differed only in their capitals, and a parameter was named `maX`, which the calculator reads as MAX.

## For ChatGPT, who copyedits the wording

All of the words are new. Help and the quiz are in `verify/matchlab_ver01/words.py`, in plain sentences. The other screens are in `verify/matchlab_ver01/MatchLab_template.txt`, in the lines with `mkWr`, `mkSay`, `TEXTOUT_P`, `mkCard` and `mkMsg`. These carry the most weight:

- The opening page (`mkWelcome`).
- The three claims and the lines under them (`mkCmpDr`).
- The three reasons (`mkWhyL`, `mkWhyP`, `mkWhyD`), above all "Here is what is right" and the two mistakes.
- On the page of evidence: "We chose 10, 100 and 10,000, the top of each word's range on LRLab's scale. The words themselves do not come with a number."
- The six quotes and their reasons.

A line on a page holds about 58 letters, and a quote takes at most three lines. After a change, `python3 verify/matchlab_ver01/make_matchlab.py` writes the program again and wraps the text.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for MatchLab later.
