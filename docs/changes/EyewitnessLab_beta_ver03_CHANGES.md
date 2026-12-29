# EyewitnessLab beta ver03: its sources, checked by a second reader (26 December 2026)

*From ChatGPT's "Research Source Audit for the Five Court Programs" of 26 December 2026, posted in the shared log. Roger, 26 December 2026: "Start all three".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the sources were audited and the new wording was written by ChatGPT (OpenAI); each correction was checked at its source, put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/EyewitnessLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/EyewitnessLab_beta_ver03_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 5. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

EyewitnessLab is still a candidate for Volume III. It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches is in [the note of beta ver01](EyewitnessLab_beta_ver01_CHANGES.md).

## What the audit found

**The counts, the likelihood ratios and the intervals stand.** ChatGPT recalculated all nine ratios with their intervals and 15 court examples, and rebuilt the 2012 counts from the published rates. All 18 ends of its intervals and all 15 court ratios are what the program shows.

**One label was wrong.** The lowest rating in the 2012 study was 10 and not 0. The first page and the counts page said "0 to 60" for its lowest group.

## What changed

| Where | Before | After |
|---|---|---|
| First page and counts page, 2012 study, Not sure | "0 to 60" | "10 to 60". The 2025 and 2016 studies keep "0 to 60". |
| Help 3 | "Not sure means 0 to 60." | "Not sure means 0 to 60 in the 2025 and 2016 studies. In 2012 it means 10 to 60." |
| Help 4 | "analyzed 348 photo lineups from Houston police cases opened in 2013. Their model estimated that 35% of those lineups included the right person. No one could check each ID." | "studied 348 photo lineups from Houston robbery cases opened in 2013. One model estimated that 35% included the right person. The true percentage was unknown." |
| Help 5 | "If that witness identifies the accused again in court, include details of each earlier lineup ID (sec. 5(c))." | "To use that witness's in-court ID against the accused, give details of each earlier photo or live lineup in which the witness identified the accused. Include how each was run (sec. 5(c))." |
| Help 9 | "In Perry v. New Hampshire (2012), this review turns on police arranging an unduly suggestive procedure." | "Under Perry v. New Hampshire (2012), this preliminary check under federal due process applies only if police arranged an unnecessarily suggestive procedure." |
| Help 11 | "Experiment 2, all photos at once." | "We reconstructed the counts from Table 3, Experiment 2, all photos at once." |
| Help 12 | "ENFSI (2015), ... page 17. Labels for likelihood ratios." | "ENFSI (2015), ... pp. 17 to 18. LRLab adapts the labels. It uses weak support even for LRs just above 1." |

The range of the lowest group now comes from `studies.json` with the study's counts, so it changes whenever the study does. The new texts of Help 5 and Help 9 also settle the two lines that [the note of beta ver02](EyewitnessLab_beta_ver02_CHANGES.md) had marked for another look.

**What did not change:** no count, calculation, rounding, quiz answer, color, control or number in `EY_VALS`.

## Each correction, checked at its source

| Correction | What was read here on 26 December 2026 |
|---|---|
| 10 is the lowest rating of 2012 | Mickes, Flowe and Wixted (2012), a copy on a Carnegie Mellon course page: the scale runs from 10, "guessing", to 100. Experiment 2's procedure "was identical to that used in Experiment 1". Table 3 has no row for 0. |
| 0 to 60 for 2025 | Wixted and Mickes (2025), full text, the note under Table 3: "Low = confidence ratings of 0–60". |
| Robbery cases, one model | Wixted and others (2016), a copy at eScholarship: the study was in the Robbery Division, and the 0.35 is a parameter of the equal-variance model. The article does not say in so many words that the true percent is unknown; it says that a field study cannot know which identified suspects are guilty. |
| Section 5(c) | The Texas Legislature's own text: each prior photograph or live lineup identification of the accused by the witness, "including the manner in which the identification procedure was conducted". |
| *Perry* | U.S. Reports, 565 U.S. at 248: "unnecessarily suggestive circumstances arranged by law enforcement". |
| *Biggers* | U.S. Reports, 409 U.S. at 199-200: the five factors, as Help 9 gives them. Earlier versions had them from *Manson* only. |
| ENFSI | Pages 17 and 18: weak support is 2 to 10, and the ranges are "indicative". `programs/LRLab_beta_ver06.txt` gives weak support to every LR above 1 up to 10. |

These came through a web reading tool, which returns passages and not the printed page. A person has not held them against the program.

## Left out, or done another way

Nothing was left out. Two small things differ from the audit's text:

- **Help 3 keeps its first sentence**, "We use three labels for confidence ratings out of 100." The audit's paragraph began with "Sure means 90 to 100", and a student could not tell 90 to 100 of what.
- **Help 11 keeps "2012:" with a colon**, like the three other sources on that page.

A repair apart from the wording: the program that wraps Help no longer puts two spaces after "pp."

## Checks

All of these ran in simulation on a PC.

- **The four-point standard**, `verify/standard/tests/test_EyewitnessLab.py`: 66 checks, 0 failed. Three are new: the lowest group's range on both pages after switching studies in five orders, the ranges of the two surer groups in 2012, and the audit's 15 court ratios.
- **`verify/verify_EyewitnessLab_beta_ver03.py`**: 24 checks, 0 failed, with 60 random students. The checks of beta ver01 and beta ver02 still pass from their folders.
- **`verify/eyewitnesslab_ver03/only_label.py`** (new): with the texts and the Help pages apart, no line of code of beta ver02 is gone and three are new, one for each study's range. The same 30 random students used both versions, 7,530 keys, taps and numbers in each, and met the same numbers and drawings.
- **The gate**: steps 2, 3 and 5 pass, and no name clashes with another program.
- **All 12 Help pages and the changed pages were looked at** as pictures.

**Not run on this version:**

- **The Virtual Calculator.** Beta ver02 passed all 15 of its steps on it. The nine steps for what changed are in [`verify/eyewitnesslab_ver03/calculator_check.md`](../../verify/eyewitnesslab_ver03/calculator_check.md). The calculator's files were not in the workspace that made this version. **Run since, on 28 December 2026:** EyewitnessLab beta ver03 on the Virtual Calculator on Roger's PC, all 9 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure. Its checked file is `candidates/EyewitnessLab_beta_ver03_checked.zip`.
- **Two of the gate's five steps and the monkey test.** They need hp-prime-kit. Beta ver02 passed them.
- **A G1, a G2, an iPhone or an iPad.** No version has run on one.

## Files

`candidates/` holds beta ver03 only, with no checked file yet. Beta ver02 and its checked file have moved, unchanged, to `verify/eyewitnesslab_ver02/`, and its scripts look for it there. Round 141 has `programs/`, the starter pack, the Prime Loader and the shared lists locked, so they were left alone.
