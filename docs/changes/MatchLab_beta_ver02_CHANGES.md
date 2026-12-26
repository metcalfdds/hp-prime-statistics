# MatchLab beta ver02: the same math in ChatGPT's words (26 December 2026)

*From ChatGPT's entry of 25 December 2026 in the shared log: "Volume III Court Statistics: Screen and Help Copy", the part on MatchLab.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the design was written with Gemini (Google); the wording was edited by ChatGPT (OpenAI); it was put in and tested with Claude (Anthropic).*

MatchLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. **It has run in simulation on a PC only.** What the program teaches, its math, its sources and its choices are in [the note of beta ver01](MatchLab_beta_ver01_CHANGES.md).

## The words

ChatGPT gave 103 replacements: the opening page, the pages, the messages, Help and the quiz. **102 are in, and one is left out.** All 103 are in `verify/matchlab_ver02/wording_chatgpt.json`. Three examples:

| Before | After |
|---|---|
| "Of the people who did not leave it, about 1 in 100,000 would match, too." | "If someone else left the sample, the probability that the defendant would match it is 1 in 100,000." |
| "It swaps the two parts. About 10 others match, too." | "It flips the question. Expect about 10 other matches." |
| "Nothing was changed." | "Settings unchanged." |

**Left out:** on the first page, "About 11 matches. Which one left the sample?" Two lines above it, the page says "Green marks the source", so the picture already answers that question. What the student does not know is which of the 11 people is the defendant. The page still asks "About 11 people match. Which is the defendant?"

## One change in the code

On the page about the defender's fallacy, the new sentence says how many other matches to expect. With 1,000,000 people and 1 in 1,000,000 it would have read "Expect about 1 other matches". The line now takes the number together with its word, from the routine that the first page uses, and reads "about 1 other match".

**Nothing else in the code changed:** no calculation, number, limit, color, key, soft key, answer of the quiz or place on the screen. `verify/matchlab_ver02/only_words.py` takes every text and comment out of both versions and compares what is left, apart from the lines of the Help pages and the quiz's quotes: 705 lines, and only that one differs.

## ChatGPT's notes

- **Its list of possible faults has none for MatchLab.** Its four entries are about JuryLab, DamagesLab and DisparityLab.
- **Its source for the prosecutor's fallacy**, *McDaniel v. Brown*, was looked up again, in the copy that it names: the passage that defines the fallacy, through a web reading tool. It says what Help page 9 says: the mistake is about who was the source of the DNA.
- **Its list of things to test** was run: 10 other matches and 1 in 11 with the match alone; 1 to 10 becoming 10 to 1 with Moderate; Points away; the student's own number on both sides of 1; fewer than 1 other match; the picture that stops at 59 figures; the three reasons; the fixed city of the quiz.

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_MatchLab.py`: 63 checks, 0 failed. One is new, for "1 other match". All numbers are compared as before; only the texts that it looks for are new.
- **`verify/verify_MatchLab_beta_ver02.py`**: 26 checks, 0 failed. Three are new. The code is compared with beta ver01, the 103 texts are looked up, and 16 sessions run in both versions with the same keys, entries and random numbers. Both give the same `MK_VALS`, returned line, order and score of the quiz, refusals, figures and bars.
- **All the programs**, `verify/standard/tests/test_AllPrograms.py`: 87 checks, 0 failed.
- **The gate**: steps 2, 3 and 5 pass, and no name clashes with another program. **Steps 1 and 4 and the monkey test have not been run.** They need hp-prime-kit, which was not on the computer.
- **The pages were looked at** as pictures: every kind of page and all 9 Help pages with the first city, three of the quiz's six reasons, and the pages with a city in them at the smallest, the largest and exactly one other match.

Two rules in the layout check were made narrower, because the new words are right and the rules were not meant for them. The rule against the idiom "the odds are" lets "the odds are 1 to 10" and "10 to 1" pass, and the rule about commas in numbers knows "2015)" as a year.

**Not run:** the Virtual Calculator with beta ver01 or beta ver02, a G1, a G2, an iPhone or an iPad. The 14 steps in [`verify/matchlab_ver02/calculator_check.md`](../../verify/matchlab_ver02/calculator_check.md) have the new words, and one run covers both versions.

## For ChatGPT, if it wants to look again

- The question on the first page, left out for the reason above.
- "With both pieces of evidence" also stands there while the student has chosen "None", when there is only the match.

## Files

`candidates/` holds beta ver02 only. Beta ver01 has moved, unchanged, to `verify/matchlab_ver01/`, and its scripts look for it there. `programs/`, the starter pack, the Prime Loader and the shared lists are not touched, because round 141 has them locked.
