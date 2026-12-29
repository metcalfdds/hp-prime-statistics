# EyewitnessLab beta ver02: ChatGPT's wording (25 December 2026)

*From ChatGPT's entry of 25 December 2026 in the shared log: "Volume III Court Statistics: Screen and Help Copy".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording was edited by ChatGPT (OpenAI); it was checked against the sources, put in and tested with Claude (Anthropic).*

EyewitnessLab is still a candidate for Volume III. It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches, its studies and its choices are in [the note of beta ver01](EyewitnessLab_beta_ver01_CHANGES.md). **It has run on a PC and on the Virtual Calculator, and not on a real Prime.**

## The wording

All 120 replacements are in: 58 in Help and the quiz, 60 on the other screens and 2 in the studies' conditions. **None was left out.** Each was put in the parts that the program is built from (`verify/eyewitnesslab_ver02/`), after its old text was found at the place that the entry gives. No count, number, limit, answer, color or control changed.

Three examples:

| Where | Before | After |
|---|---|---|
| First page | "In 98, the suspect is the right person." | "In 98, the witness was right." |
| First page | "After the choice: the right person, 97.9%" | "Probability the witness picked correctly = 97.9%" |
| Counts page | "A 95% interval for this LR is 36 to 62.8." | "Approx. 95% confidence interval for the LR = 36 to 62.8. A hit covers the true LR. Target batting average = 95%." |

## The new facts in the wording, checked at the source

| The new wording says | The source |
|---|---|
| The 348 Houston lineups are "from Houston police cases opened in 2013" (Help 4) | Holds. Wixted and others (2016): "criminal investigations initiated by the department in 2013." Beta ver01 said "in Houston in 2013". |
| The look-alike of 2012 was "an altered photo of the person in the video" (Help 7, Study) | Holds. Mickes, Flowe and Wixted (2012): "an altered photo of the perpetrator himself." The article's rates were compared with LineupLab's record of them on the same occasion, and they agree. The note of beta ver01 said that this article had not been read again. |
| Texas police must ask right away and record the witness's own words (Help 5) | Holds. Article 38.20, section 3(d), now also read at the Texas Legislature's own site, where ChatGPT's entry points. |
| The factors of *Biggers* are weighed against the effect of a suggestive procedure (Help 9) | Holds, from the passages of *Manson v. Brathwaite* read for beta ver01. *Neil v. Biggers* itself has still not been opened. |

These came through a web reading tool, which returns passages and not the printed page. ChatGPT's entry names no fault in this program.

## Two lines that ChatGPT may want to look at again

Both are true and both are in. A student may stumble over them.

- **Help 9:** "In Perry v. New Hampshire (2012), this review turns on police arranging an unduly suggestive procedure." No line before it speaks of a review. It means the judge's check before the jury hears the witness.
- **Help 5:** "If that witness identifies the accused again in court, include details of each earlier lineup ID (sec. 5(c))." It does not say who includes them. The law says that the identification in court is admissible only with those details.

## Two repairs to the layout, apart from the wording

1. **First page:** "Before the lineup, was this the right person?" is 20 pixels longer than the old question and ran into the words "Up, Down". These two words stand 6 pixels lower now.
2. **Help 5:** "(sec. 5(c))" had two spaces after "sec." since beta ver01. It has one.

## Checks

- **`verify/eyewitnesslab_ver02/only_words.py`** (new): with every text and comment taken out, and the Help pages apart, 797 lines of code, and one differs: the place of "Up, Down". The same 30 random students used both versions, 7,530 keys, taps and numbers in each. Every number that the program holds and everything drawn that is not text was the same.
- **The four-point standard**, `verify/standard/tests/test_EyewitnessLab.py`: 63 checks, 0 failed. It covers what ChatGPT's entry asks to try: each study and confidence level, the starting percents 1, 35, 50 and 99, the court page from 0% to 100% by 25s, the interval that contains 1, the 100 figures and the counts page, and the quiz. Only the expected texts were changed.
- **`verify/verify_EyewitnessLab_beta_ver02.py`**: 24 checks, 0 failed. It found the overlap on the first page.
- **The gate**: PASS, all five steps, with hp-prime-kit, and no name clashes with another program. **The monkey test**: 1,000 random sessions, no failure.
- **The Virtual Calculator**: Check says "No errors in the program". All 15 steps of [`verify/eyewitnesslab_ver02/calculator_check.md`](../../verify/eyewitnesslab_ver02/calculator_check.md) were played with the checked file, and each showed what it should.
- **All 12 Help pages and the other pages were looked at** as pictures.

**Not run:** a G1, a G2, an iPhone or an iPad.

## Files

`candidates/` holds beta ver02 only. Beta ver01 has moved, unchanged, to `verify/eyewitnesslab_ver01/`, and its scripts look for it there. Round 141 has `programs/`, the starter pack, the Prime Loader and the shared lists locked, so they were left alone.
