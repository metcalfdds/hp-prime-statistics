# JuryLab beta ver02: ChatGPT's wording, and two repairs of the page of deals (25 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording of the screens was edited with ChatGPT (OpenAI); the program and the checks were done with Claude (Anthropic).*

JuryLab is still a candidate for Volume III. It is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **Beta ver03 has taken its place** ([its note](JuryLab_beta_ver03_CHANGES.md)), because the Virtual Calculator stopped this version with an error on 25 December 2026. What follows is as it was written before that. What it teaches, the math and the sources are in [the note of beta ver01](JuryLab_beta_ver01_CHANGES.md).

## 1. The wording

ChatGPT released new wording for JuryLab in the shared log on 25 December 2026: 130 replacements, 63 in Help, the cases and the quiz, and 67 on the other screens. **All 130 are in. None was left out**: each one fits its place and is true of what the page shows. They went into the two input files, and the script wrote the program from them.

| Place | Before | Now |
|---|---|---|
| Opening page | "Would random picking do this?" | "How Often Would a Random Draw Do This?" |
| Main pages | "The real one is 9 lower." | "The count is 9 lower." |
| Page of the math | "How It Is Worked Out" | "How It Is Calculated" |
| Page of deals | "real: 7" | "Count = 7" |
| Quiz | "Too far: the numbers cannot show it." | "Too far means it claims more than the numbers show." |

## 2. Two repairs of the page of deals

These are code and not wording.

1. **All bars could stand on one spot.** When the plot has more than 290 counts from end to end, as for a pool of 300 at 0.1% with a count of 300, the width of a bar came out as 0 pixels. Every bar and the mark of the count then lay on one spot in the middle. Now a bar is at least one pixel wide. ([Before and after](../../verify/jurylab_ver02/bars_before_after.png))
2. **Two of the new notes were too long for their place.** "Tap 100 or 500 to deal more." and "Limit of 5,000 deals. Tap Clear to start over." lay over the line beside them. The note has a line of its own now.

Nothing else in the code changed: three lines of 895.

## 3. ChatGPT's two notes on JuryLab

Both were right.

- **The bars** (repair 1). ChatGPT asked for a test with 301 counts and for pictures before and after. Both are in `verify/jurylab_ver02/`.
- **Berghuis v. Smith.** Beta ver01 called 3 of 100 "the widest gap that these numbers allow". The opinion says at most 3, which allows fewer than 3 and a wider gap. The page now says, "We use 3 of 100 as one example." The note of beta ver01 and `source_facts.json` are corrected, too.

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_JuryLab.py`: 106 checks, 0 failed. One is new: the bars of the pool of 300.
- **`verify/verify_JuryLab_beta_ver02.py`**: 25 checks, 0 failed, with 60 random students. One is new, D12: in 80 pools, every bar has a place of its own and the count stands where it belongs. With the old line put back, D12 fails, as it should.
- **`verify/jurylab_ver02/only_words.py`**: the two versions differ in the wording and in the three lines above. 400 random sessions give the same numbers, deals, quiz scores and `JB_VALS` in both.
- **The pages were looked at** as the simulation draws them: every main page, case, help page and page of the math.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test. They need hp-prime-kit, which was not on the computer.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The 16 steps are in [`verify/jurylab_ver02/calculator_check.md`](../../verify/jurylab_ver02/calculator_check.md). One run covers this version, and beta ver01's need not be done.

## Files that moved

`candidates/` holds beta ver02. Beta ver01's file is in `verify/jurylab_ver01/`, unchanged, and its own checks still pass there.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for JuryLab later.
