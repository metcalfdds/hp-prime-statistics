# DamagesLab beta ver03: corrections from the check of its sources (26 December 2026)

*From ChatGPT's "Research Source Audit for the Five Court Programs" of 26 December 2026.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the sources were checked and the new wording was written by ChatGPT (OpenAI); it was checked again, put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/DamagesLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/DamagesLab_beta_ver03_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 6. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

DamagesLab is still a candidate for Volume III. It is in no starter pack, in no Sample of the Prime Loader, and not on the website. **Beta ver02 passed all its steps on the Virtual Calculator. Beta ver03 had run in simulation on a PC only when this note was written, and passed all 16 steps on the Virtual Calculator on 28 December 2026.** What it teaches, the math and the choices are in [the note of beta ver01](DamagesLab_beta_ver01_CHANGES.md), and the wording of the other pages is in [that of beta ver02](DamagesLab_beta_ver02_CHANGES.md).

## What the check found

**The calculations stand.** The check worked out the first worker, the two experts, the three times of payment and the quiz again, and got the same amounts. The corrections are about how Help explains the rates, what the courts decided, and one question of the quiz.

## What changed on the screens

| Where | Before | After |
|---|---|---|
| Help 5 | "To remove 2% inflation from both rates, use 1.03 ÷ 1.02 and 1.05 ÷ 1.02." | "With 2% inflation, real pay growth is 1.03 ÷ 1.02 − 1, about 0.98%. The real discount rate is 1.05 ÷ 1.02 − 1, about 2.94%." The divisions alone give growth factors and not rates. |
| Help 7, opening | "Rules vary by court. These examples illustrate the differences." | "These examples illustrate court rules." |
| Help 7, Morgan | "a judge told the jury ... it could skip discounting future losses" | "the judge imposed a zero discount rate. The U.S. Supreme Court said the jury had to choose the rate in that railroad case." |
| Help 7, Pennsylvania | "A 2002 law sets a different rule for medical malpractice." | "A 2002 Pennsylvania law requires present value for future lost earnings in medical malpractice cases." |
| Help 7, Texas | "(Sec. 18.091)" | "(Sec. 18.091(a))" |
| Help 8 | "Economists use tables to account for illness, job loss and early retirement." | "Economists can allow for retirement and the probability that a person will be alive and working each year." |
| Quiz, the question on equal rates | "This time both rates rise together from 3% to 5%." | "In one case both rates are 3%. In another both are 5%. Does the lump sum change?" |
| The line above that question | "Year-end pay. Default rates are 3% growth and 5% discount." | "Year-end pay. Compare two pairs of equal rates." |

**One small change from ChatGPT's text:** in Help 8 it wrote "the chance". These programs say "probability", so Help 8 does too. Nothing else was changed, and none of its corrections for DamagesLab was left out.

**The code:** one routine, `djQDraw`, now chooses the line above question 3. No calculation, amount, limit, answer, color or key was changed.

## The sources, held against the corrections

They were read on 26 December 2026 through a web reading tool, which returns passages.

- **Morgan**, Part III: the judge told the jury that a zero discount rate applied as a matter of law, and the Supreme Court held that the rate is for the jury. The decision does not say that a zero rate can never be shown by evidence.
- **Kaczkowski**, the conclusion: future inflation "shall be presumed equal to future interest rates". Productivity may still be shown.
- **Pennsylvania, Act 13 of 2002, Section 510**: now read in the General Assembly's own text and not in a summary. It covers "future damages for loss of earnings or earning capacity" in medical professional liability cases. The trier of fact sets the rate.
- **Texas, Section 18.091(a)**: a net loss after federal income tax, as before.
- **The *Reference Manual*, 3rd ed., Table 2, page 453**: it prints $100, $105 and $110. The test uses exact 5% growth, so its third amount is $110.25. The note on the source and the test now say so. The total of $300 is the same.
- **Not read here:** the manual's pages 472 to 474 and 495 to 496, which ChatGPT cites for working lives and retirement. The tool did not reach them. *Pfeifer* says the same about the probability of still working.

`verify/damageslab_ver03/source_facts.json` has all of this.

## Checks, all in simulation on a PC

- **Beta ver02 and beta ver03 side by side**, `verify/damageslab_ver03/old_and_new.py`: 8 checks, 0 failed. With the same keys and numbers they show the same words, amounts and bars on every page outside Help and the quiz (53 cases, 1,378 pages), keep the same `DMG_VALS` and score 12 quizzes the same. Only Help 5, 7, 8 and the version on page 10 differ. In 24 quizzes in other orders the new line stands above question 3 only, wherever it comes.
- **The four-point standard**, `verify/standard/tests/test_DamagesLab.py`: 113 checks, 0 failed. It works out the 0.98% and the 2.94% again, and that the lump sum stays at $822,186 with them.
- **`verify/verify_DamagesLab_beta_ver03.py`**: 23 checks, 0 failed, with 60 random students.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 and the monkey test have not been run on this version**: they need hp-prime-kit.
- **The changed pages were looked at** as pictures (`verify/damageslab_ver03/screens_simulation.png`). Every line fits.

**Not run on this version:** the Virtual Calculator. HP's installer was not in this workspace. The changed pages are listed in [`verify/damageslab_ver03/calculator_check.md`](../../verify/damageslab_ver03/calculator_check.md). No version has run on a G1, a G2, an iPhone or an iPad. **Run since, on 28 December 2026:** DamagesLab beta ver03 on the Virtual Calculator on Roger's PC, all 16 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure, and with step 10 typed into FinanceLab beta ver18. Its checked file is `candidates/DamagesLab_beta_ver03_checked.zip`.

## Files

`candidates/` holds beta ver03. Beta ver02 and its checked file have moved, unchanged, to `verify/damageslab_ver02/`, and its scripts look for it there. So there is no checked file for beta ver03 yet. The shared lists still wait for round 141.
