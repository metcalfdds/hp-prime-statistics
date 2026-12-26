# JuryLab beta ver03: a repair from the Virtual Calculator (25 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording of the screens was edited with ChatGPT (OpenAI); the repair and the checks were done with Claude (Anthropic).*

JuryLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches, its cases and its sources are in [the note of beta ver01](JuryLab_beta_ver01_CHANGES.md), and ChatGPT's wording is in [the note of beta ver02](JuryLab_beta_ver02_CHANGES.md).

## What was wrong

**1. The program could stop with "Error: Invalid input".** On the Virtual Calculator, 16 presses of Down on the first page ended beta ver02, at 5 women of 60 ([picture](../../verify/jurylab_ver02/vc/stopped.png)). A student can do that in the first minute. Beta ver01 stopped at the same place, and at a pool of 299 people with 188 of the group.

The answer box keeps two significant digits of the probability. For a very small one it asked `ROUND` for 13 decimals or more, and the Prime takes at most 12. The simulations on the PC rounded to any number of decimals, so their checks had passed.

**2. With typed numbers a few words were wrong.** Typed numbers have no name for the group, so the pages said "The community: 33.33% the group."

## What changed

| Line | Before | After |
|---|---|---|
| 309, in `jbRd` | `RETURN ROUND(rdV, rdD);` | `RETURN ROUND(rdV, MIN(12, rdD));` |
| 597 to 602 | | a new routine, `jbGrp`, which gives "in the group" for typed numbers and the group's own name for a case |
| 608, 613, 1019, 1128 | `jbGr(...)` | `jbGrp(...)`: the percents of the pool and of the jury, the page How It Is Calculated, and the page of deals |
| 4, 25 to 27, 69 to 73, 883 and 1380 | beta ver02 | beta ver03, in the header, in Help 10 and on the opening page |

**What did not change:** no other line of code, and no word of the made-up county or of the five court cases.

## The PC tests know the limit now

A small probe asked the calculator (`diagnostics/RoundLimit_beta1.txt`, with its picture beside it).

- **`ROUND(x, d)` takes d from −12 to 12**, whatever x is. 13 and −13 are "Invalid input". `TRUNCATE` stops at 13 as well.
- **A list of lists takes two places in one pair of parentheses**, `L(2, 1)`, in reading and in writing. The harness had refused that, and 77 of 1,000 random sessions of beta ver01 stopped there. Those were not faults of the program.

Both are in `tools/prime_facts_v1.py` now (facts 24 and 25), and the limit is in the second runner (`verify/round105/test/ppl2.py`). So the saved tests and the monkey test of every program meet them. **One other program does not pass: ResampLab beta ver09**, line 474 (`rs_Fmt`), with D1 values like {1E−20, 3E−20, 2E−20}. It is in `programs/`, which round 141 has locked, so it was left alone.

## Checks

- **The Virtual Calculator**: Check says "No errors in the program", and the checked file was collected before anything was run. All 16 steps of [`verify/jurylab_ver03/calculator_check.md`](../../verify/jurylab_ver03/calculator_check.md) were played with it, and one more: the place where beta ver02 stopped, and both ends of the first pool.
- **The four-point standard**, `verify/standard/tests/test_JuryLab.py`: 107 checks, 0 failed. Among them is every number of the first pool from 0 to 60.
- **`verify/verify_JuryLab_beta_ver03.py`**: 30 checks, 0 failed. Part R holds the repairs, and shows that beta ver02 stops in the runner as it did on the calculator.
- **The gate**: PASS, all five steps, with hp-prime-kit. **The monkey test**: 1,000 random sessions, no failure.
- **A G1, a G2, an iPhone or iPad: not run.**

## On a real Prime, please look at

1. The time of 500 deals. By a count of statements a G1 needs about 11 seconds for the first pool and 44 for the largest one that can be typed. The Virtual Calculator takes less than 2 seconds for either.
2. Esc while it deals. The program looks for it after every 50 deals, so a G1 may need up to about 4 seconds with a pool of 300.

## For the copyedit

"33.33% in the group" is new, with typed numbers only.

## Files

`candidates/` holds beta ver03 and its checked file. Beta ver02 has moved, unchanged, to `verify/jurylab_ver02/`, and its scripts look for it there. `programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README and `verify/README.md` were left alone, because round 141 has them locked. The Lessons Learned should get the two facts above with their next letter.
