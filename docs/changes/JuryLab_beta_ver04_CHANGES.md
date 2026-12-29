# JuryLab beta ver04: 15 texts corrected against the opinions (26 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the source audit and most of the new words are ChatGPT's (OpenAI); the check of the corrections, the program and its tests were done with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/JuryLab_beta_ver04.txt`. The zip with its checked file is now `verify/round143/checked/JuryLab_beta_ver04_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 6. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

JuryLab is still a candidate for Volume III. It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches is in [the note of beta ver01](JuryLab_beta_ver01_CHANGES.md).

ChatGPT held JuryLab against the opinions and asked for 15 corrections of words. Roger, 26 December 2026: "Start all three", the first of the three being these corrections. **All 15 are in.** No count, no cutoff, no quiz answer and no saved value changes.

## What changed

| Page | Beta ver03 | Beta ver04 |
|---|---|---|
| **Flowers** | "Across six trials, the State struck 41 of the 42 Black people it could have struck." | The majority said so, and the record has no race data on the prospective jurors of trial 5. Trial 6 is named as the source of the counts. |
| **Whitus** | "For 7 or fewer, we get 0.0000045." | Our binomial model gives 0.0000035 for exactly 7 and 0.0000045 for 7 or fewer. The Court *assumed* 27%, and 7 is our example, because the opinion says at least 7. |
| **J.E.B.** | "The State may not strike a person because of gender." | Neither side may, solely because of gender. |
| **Berghuis** | "about 6% of the time" | "about 6.1%", a number of our model. The opinion has another 6%, the pool over six months. |
| A step without numbers | "J.E.B. v. Alabama has no data for the pool." | "This example skips the pool." The opinion does describe that pool. |
| Made-up county, opening page | half of the adults | half of those who can serve on a jury |
| How It Is Calculated | "first rate / second rate" | "using displayed rates", because the page divides the two rounded rates |
| Help 3 | We chose the limits of 5% and 1%. | The count sets the side, a one-sided test needs the side chosen before the count is seen, and the limits apply to the rounded results. |
| Help 7 | the process "systematically underrepresents" a group | all three parts of the first showing in *Duren* |
| Help 8 | every person has the same probability | every set of the same size has the same probability |
| Help 9 | DrugSampLab picks bags of drugs | DrugSampLab finds how many units to test |
| Help 10 | | *Castaneda v. Partida*, 430 U.S. 482 (1977), which Help 9 names |

Each one word for word, with what it was held against: [`source_corrections.json`](../../verify/jurylab_ver04/source_corrections.json).

**Four are not word for word the audit's.** Three said "chance" or "share", and the programs say "probability" and "proportion". *Castaneda* stands in its place by year and not at the end of the list.

## What was checked against the sources, and what was not

The passages behind each correction were read again in *Whitus*, *J.E.B.*, *Berghuis*, *Duren*, *Castaneda* and *Flowers*, through a web reading tool that returns passages and not the printed page. The two *Whitus* numbers and Berghuis's 6.1% were worked out again with exact fractions.

- **The dissent in *Flowers* disputes the majority's 41 of 42.** Justice Thomas writes, "First, the majority is wrong on the numbers." The dissent gives three reasons. In the fourth trial the State did not use the strikes it had left on at least three Black jurors. The majority does not know the race of the people struck in the fifth trial. In the sixth trial the State accepted two Black jurors, one of them an alternate. (*Flowers v. Mississippi*, 588 U.S. 284 (2019), Thomas, J., dissenting, slip opinion pp. 30–31 and n. 11; [PDF pp. 66–67](https://www.supremecourt.gov/opinions/18pdf/17-9572_k536.pdf#page=66).) The page gives the 41 of 42 as the majority's count, and the exercise uses the sixth trial's 5 of 6, so the program does not change. *Corrected on 26 December 2026: this note first said that we had not found the passage. The reading tool stops at page 23 of the dissent. ChatGPT gave the pages, and we read them in the Court's own PDF.*
- **Still open:** how the Court got .000006 in *Whitus*. The article that it cites could not be opened.

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_JuryLab.py`: 108 checks, 0 failed.
- **`verify/verify_JuryLab_beta_ver04.py`**: 31 checks, 0 failed, with 60 random students. New: each of the 15 texts stands on its page, and the old ones nowhere.
- **`verify/jurylab_ver04/only_words.py`**: one line of 899 differs besides the words, the sentence on a step without numbers. 400 random sessions give the same numbers, deals, quiz scores and `JB_VALS` as beta ver03.
- **Every changed page was looked at** as the simulation draws it.
- **Not run on this version: the gate, the monkey test, and the Virtual Calculator.** Beta ver03 passed all three. The 9 steps are in [`verify/jurylab_ver04/calculator_check.md`](../../verify/jurylab_ver04/calculator_check.md). **Run since, on 28 December 2026:** JuryLab beta ver04 on the Virtual Calculator on Roger's PC, all 9 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure. Its checked file is `candidates/JuryLab_beta_ver04_checked.zip`.
- **A G1, a G2, an iPhone or iPad: not run.**

## Files

`candidates/` holds beta ver04. Beta ver03 and its checked calculator file have moved, unchanged, to `verify/jurylab_ver03/`, and its scripts look for it there. There is no checked file of beta ver04 yet. `programs/`, the starter pack, the Prime Loader and the shared lists were left alone, because round 141 has them locked.
