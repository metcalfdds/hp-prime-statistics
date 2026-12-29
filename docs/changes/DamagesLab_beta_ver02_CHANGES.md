# DamagesLab beta ver02: ChatGPT's wording, and "no change" where nothing changes (26 December 2026)

*From ChatGPT's entry of 25 December 2026 in the shared log, "Screen and Help copy for the five Volume III court candidates".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording was copyedited by ChatGPT (OpenAI); it was put in and tested with Claude (Anthropic).*

DamagesLab is still a candidate for Volume III. It is in no starter pack, in no Sample of the Prime Loader, and not on the website. **It has run on a PC and on the Virtual Calculator, and not on a real Prime.** What it teaches, the math and the choices are in [the note of beta ver01](DamagesLab_beta_ver01_CHANGES.md), and they stand.

## The wording

**All 112 of ChatGPT's replacements are in**: 49 in Help and the quiz, 63 on the other screens. None was left out. Each one was held against the numbers of the program and looked at on its page, and every line fits. Some examples:

| Where | Before | After |
|---|---|---|
| The first page | "The pay, added up: $1,383,824" | "Total lost pay = $1,383,824" |
| The first page | "Magenta: the pay. Green: what it is worth today. Tap a bar." | "Full bar = lost pay. Green = value today. Tap a bar." |
| Experts, two boxes | "One rate of each", twice | "A with B's discount" and "A with B's growth" |
| Bank | "In the bank when the year begins" | "Starting balance" |
| A refused entry | "Nothing was changed." | "Settings unchanged." |

The order, the colors, the answers of the quiz, the numbers, the limits, the keys, both warnings and the credits are as they were.

## Changes that are not wording

1. **"No change".** With one year of pay that is paid at the start of the year, the lump sum is today's pay at any rate. The page Rates then wrote "up 0.0%", twice. ChatGPT saw this in the text, and it was so. It now writes "no change" (`djChg`, one line).
2. **One space after "Sec.", "Ry." and "Pa."** in Help, where the script had put two, as after a sentence.

**Not done:** ChatGPT also asked for "up <0.1%" or "down <0.1%" where a real change rounds to 0.0. There is no such case. Away from the one above, one more point on a rate changes the lump sum by 0.39% or more at the ends and in the middle of every range that was tried (224 cases), and the test now checks this.

## The Texas source

Beta ver01 said that the state's own site did not show Section 18.091. ChatGPT pointed to the official text. It was read whole on 26 December 2026, on the site of the Texas Legislature: evidence of lost earnings "must be presented in the form of a net loss after reduction for income tax payments or unpaid tax liability pursuant to any federal income tax law". Help 7 says the same and now names the section. Subsection (b) is about what the jury is told on taxes, and the program does not use it. `verify/damageslab_ver02/source_facts.json` is brought up to date. The other sources stand as they were read, in passages.

## Checks

- **Old and new side by side**, `verify/damageslab_ver02/old_and_new.py`: 7 checks, 0 failed. The code of the two versions is the same, apart from the texts, the lines of Help and the quiz, and the one line in `djChg`. The same keys and numbers go into both: 53 cases, with ChatGPT's list among them (one year, equal rates, falling pay, 0% interest, the three times of payment), 12 quizzes and 7 entries in the forms. They give the same dollars, bars, scores and the same `DMG_VALS`.
- **The four-point standard**, `verify/standard/tests/test_DamagesLab.py`: 109 checks, 0 failed. Two are new, for "no change", and one for a sentence of Help. No check of a number was dropped.
- **`verify/verify_DamagesLab_beta_ver02.py`**: 23 checks, 0 failed, with 60 random students.
- **The gate**: PASS, all five steps, with hp-prime-kit, and no name clashes with another program. **The monkey test**: 1,000 random sessions, no failure.
- **The Virtual Calculator**: Check says "No errors in the program". All 16 steps of [`verify/damageslab_ver02/calculator_check.md`](../../verify/damageslab_ver02/calculator_check.md) were played with the checked file, and each showed what it should.
- **All 10 Help pages, all six questions and every other page were looked at** as pictures.

**Not run:** a G1, a G2, an iPhone or an iPad.

## Files

`candidates/` holds beta ver02 only. Beta ver01 has moved, unchanged, to `verify/damageslab_ver01/`, and its scripts look for it there.

`candidates/README.md`, the front README and the other shared lists still wait for round 141.
