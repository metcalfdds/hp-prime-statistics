# MatchLab: notes for programmers

`programs/MatchLab_beta_ver05.txt`. PPL only. One exported routine, `MatchLab()`, one exported list, `MK_VALS`, and 51 private routines, all named `mk...`.

It is a program of Volume III, written on 25 December 2026 from a design by Gemini, and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"). Beta ver02 has run on a PC and on the Virtual Calculator. Beta ver03 has the same code with new words in Help, and has run on a PC and, on 28 December 2026, on the Virtual Calculator on Roger's PC, 6 of 6 steps as listed (`verify/matchlab_ver03/calculator_check.md`). No version has run on a real Prime.

## What it does

It takes one city and one match rate and shows three statements about the same match: what the lab said, the prosecutor's fallacy, and the defender's fallacy. Then it adds other evidence, and a quiz. [The first change note](../changes/MatchLab_beta_ver01_CHANGES.md) has the pages, the math, and the sources. [The second](../changes/MatchLab_beta_ver02_CHANGES.md) has ChatGPT's wording, and [the third](../changes/MatchLab_beta_ver03_CHANGES.md) its audit of the sources.

## How it is built

- **A script writes the file.** `verify/matchlab_ver03/make_matchlab.py` puts it together from a template, a file of words (Help and the quiz), and 13 small helpers taken from PhotoGramLab and renamed.
- **The city counts the *other* people.** With N other people, the odds are exactly 1 to N/X. If N counted everyone, the answer would need N − 1, and the arithmetic on the screen would come out a little off.
- **Odds are kept as one number and a side.** `mkOdds` stores the larger number in `mkK` and who is ahead in `mkSd`. So "1 to 10" and "1,000 to 1" come from the same place, and nothing is ever divided by a number near 0.
- **The two percents always add up to 100.** `mkPc` works out the smaller one and takes it from 100 for the other. Neither is shown as 0% or 100%: below 0.0001% the page says "under 0.0001%".
- **Lines with numbers in them are wrapped while the program runs.** `mkWr` draws each word into the hidden picture `G3`, and `TEXTOUT_P` returns where the word ends. A sentence with "10,000,000" in it needs another line break than one with "100".
- **The clock is mixed into the random order of the quiz**, because `RANDOM` starts at the same place on every new calculator.

## Decisions, and why

- **A valid quote says "1 in 11".** Otherwise a student could learn that the number is wrong, when the conclusion is.
- **The word "guilt" stands only where the page says that a match does not show it.** A check looks for that.
- **The other evidence must be independent of the match under both hypotheses**, the defendant and someone else. Help says so, and a simulation in the saved test shows what goes wrong otherwise: the rule gives too high a probability.
- **The quiz has its own fixed city**, so its quotes stay true whatever the student has set.

## What we learned

- **Measure a word by drawing it.** The first version added up a table of letter widths, one letter at a time. By count, a page took 1.6 seconds on a G1. Drawing whole words takes 0.3, and it uses the calculator's own widths.
- **A sentence that is right for 10 can be silly for 0.01.** "About 1.01 people match" was correct arithmetic and no help. Each page was read at the smallest and the largest numbers, and four sentences got a second form.
- **A color that is fine on white can be too light on a tint.** The house orange has 3.1 to 1 on its own pale box. Small text there has a darker orange now.

- **New words can need new code.** The edited sentence "Expect about 10 other matches" was right for 10 and wrong for 1. The number and its word come from one routine now, `mkOth`.
- **Compare a new wording with the old version by machine.** `only_words.py` takes all texts out of both files and compares the rest, and a test runs both with the same keys and random numbers.

## Limits, and what is not done

- Not run on a real Prime. The wrapping rests on `TEXTOUT_P` returning the end of its text, which other programs of ours use, but none for whole paragraphs. On the Virtual Calculator every wrapped line stayed inside its page.
- The model leaves out laboratory mistakes, relatives, tests that miss, and people who could not have been there. A help page says so.
