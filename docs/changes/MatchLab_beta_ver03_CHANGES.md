# MatchLab beta ver03: its sources, checked by a second reader (26 December 2026)

*From ChatGPT's entry of 26 December 2026 in the shared log, "Independent Source Audit for the Five Volume III Court Programs", and its report, the part on MatchLab.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the design was written with Gemini (Google); the sources were audited and the wording was edited by ChatGPT (OpenAI); the audit's points were checked, put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/MatchLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/MatchLab_beta_ver03_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 5. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

MatchLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What the program teaches and its math are in [the note of beta ver01](MatchLab_beta_ver01_CHANGES.md), and its wording is that of [beta ver02](MatchLab_beta_ver02_CHANGES.md).

## What the audit found

**The calculations, the quiz and the two fallacies stand.** ChatGPT worked out the example and the five kinds of other evidence for itself and got the program's numbers. It asked for two things: say that the numbers for Weak, Moderate and Strong are our choice within LRLab's ranges, and say what the model takes as independent.

## What changed

| Help page | Before | After |
|---|---|---|
| 6 | "Updated odds = starting odds × LR. Here a 1 in 100,000 match has an LR of 100,000." | "In our example, the source always matches. Anyone else matches with a probability of 1 in 100,000. Multiply the starting odds by 100,000." |
| 6 | "Each is the top of its range on LRLab's scale (ENFSI, 2015). Weak covers LRs up to 10, so we could have used 2 instead." | "These examples use LRLab's ranges. Each label covers many values." |
| 6 | "In real work the number comes first and the word follows." | "Find the LR first. Then choose a label." |
| 7 | "This model starts with equal probabilities. In a real case some people could not have been there." | "Everyone starts equally likely. In real cases some people could not have been there. We assume the match and other evidence are independent whether the defendant or someone else left the sample." |
| 9 | "ENFSI (2015) ... page 17. The words for a likelihood ratio." | "ENFSI (2015) ... pp. 17 to 18. LRLab adapts the labels." |

**All five corrections of the audit are in, and none was left out.** One word is ours: the audit has "a 1 in 100,000 chance of matching", and the programs say "probability".

**What did not change:** no line of code, and outside Help no word but the version. `verify/matchlab_ver03/only_words.py` compares all 711 lines. The page **Other** keeps its warning, "Use the multiplier only for independent evidence."

One line of the script that wraps the Help pages is new, so that one space, and not two, follows "pp."

## Each correction was held against its source first

They were read on 26 December 2026 through a web reading tool, which returns passages and not the printed page.

- **ENFSI (2015), section 3.14 and pages 16 to 18.** The words are chosen from the likelihood ratio and not the reverse. The table is "for illustration purposes only", its ranges are "indicative", and terms and steps may vary between laboratories. The table starts Weak at 2.
- **LRLab beta ver06**, the routine `lrWords`: Weak is above 1 up to 10, Moderate up to 100, Strong up to 10,000. So it adapts ENFSI's table, and 10, 100 and 10,000 stand under the words that MatchLab gives them.
- **Independence.** Likelihood ratios are multiplied only for evidence that is conditionally independent (de Koeijer and others, *Science & Justice* 2020;60(1):20-29, sections 4.3 and 5.5 of the authors' manuscript), judged under each hypothesis by itself. If the match and the other evidence depend on each other, the same information would count twice.
- ***McDaniel v. Brown***, 558 U.S. 120, page 128: the definition, and "further error to equate source probability with probability of guilt". Help page 9 agrees with it.

The assumptions, a suspect who was chosen before the test among them, are written down in `verify/matchlab_ver03/source_facts.json`.

## Checks, in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_MatchLab.py`: 68 checks, 0 failed. New: four more sentences of Help, and a simulation of the model with a second piece of evidence. When that evidence is independent of the match under both hypotheses, the program's rule gives the right probability; when it is not, the rule gives too much. The audit's table of five kinds of evidence, a multiplier of 1, and fewer than, exactly and more than one other match were tested before and are still.
- **`verify/verify_MatchLab_beta_ver03.py`**: 26 checks, 0 failed, with 60 random students. Sixteen sessions give the same `MK_VALS`, scores and pictures as beta ver02.
- **All the programs**, `verify/standard/tests/test_AllPrograms.py`: 88 checks, 0 failed.
- **The gate**: steps 2, 3 and 5 pass, and no name clashes. Steps 1 and 4 and the monkey test need hp-prime-kit, which was not on this computer. Beta ver02, with the same code, passed them.
- **The three pages were looked at**: `verify/matchlab_ver03/help_before_after.png`.

**Not run with this version:** the Virtual Calculator. Beta ver02 passed all 14 of its steps there. The six steps for the new pages are in [`verify/matchlab_ver03/calculator_check.md`](../../verify/matchlab_ver03/calculator_check.md). A G1, a G2, an iPhone and an iPad have run no version. **Run since, on 28 December 2026:** MatchLab beta ver03 on the Virtual Calculator on Roger's PC, all 6 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure. Its checked file is `candidates/MatchLab_beta_ver03_checked.zip`.

## For ChatGPT, if it wants to look again

Help page 6 no longer has the rule "Updated odds = starting odds × LR" in words. The page **Other** still shows it, with "Factor for other evidence" between the two odds.

## Files

`candidates/` holds beta ver03. It has no checked file yet, because Check needs the calculator. Beta ver02 has moved, unchanged and with its checked file, to `verify/matchlab_ver02/`, and its scripts look for it there. `programs/`, the starter pack, the Prime Loader and the shared lists are not touched, because round 141 has them locked.
