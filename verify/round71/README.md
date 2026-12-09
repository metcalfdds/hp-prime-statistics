# Round 71 (8 December 2026, night): what our Virtual Calculator said about the programs of a new book on the Prime

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

No program changed in this round. Lessons Learned is now v7zzzj.

## Why

On 8 December 2026 (19:50) Roger put three new books into `D:\HP-Prime` and asked what in them would help us and what errors they hold: Larry Schroeder's *HP Prime Guide: The Silver-Burdett Arithmetics (Annotated), Selected Exercises* (2022), Richard Murdoch Montgomery's *The HP Prime Mathematical Laboratory* (Enhanced Second Edition, 2026) and the same author's *The HP 50g Complete Treatise (Unofficial Guide)* (2026). The three reviews are in the claude.ai Project (`claude/Silver_Burdett_Schroeder_review_2026-12-08_v1.md`, `claude/Prime_Mathematical_Laboratory_Montgomery_review_2026-12-08_v1.md` and `claude/HP50g_Complete_Treatise_Montgomery_review_2026-12-08_v1.md`) and beside each book on Roger's computer. They are not in this repository, because they are about other people's books, and no code of those books is copied here.

## What was run

The Prime book prints about 70 short programs in HP PPL. Nine of them were typed into files, Checked in the Program Catalog of our Virtual Calculator 2.4.2 (build 2026-09-09), and run where Check passed, with `tools/vc_cloud_v2/check_all.py` and the driver. Two small programs of our own, kept here, measured the length of a LOCAL statement:

| File | What it holds | What the Virtual Calculator did |
|---|---|---|
| `MMLL8_beta_ver01.txt` | one LOCAL with 8 names | passed Check; ran and returned 8 |
| `MMLL9_beta_ver01.txt` | one LOCAL with 9 names | "Syntax Error" at Check |

What the book's programs showed (the book's laboratory or section numbers, and the pages of the scan):

| Program | What happened |
|---|---|
| `RK4ODE` (section 15.14, page 322) | "Syntax Error": 10 names in one LOCAL |
| `SQRTNEWTON(A,TOL,MAX)` (laboratory 33.14, page 646) | "Syntax Error": a parameter named MAX, a built-in command |
| `SAFEPIX35(X,Y,DEBUG)` (laboratory 35.16, page 692) | "Syntax Error": a parameter named DEBUG, a built-in command |
| `SCOPEDEMO` with `EXPORT G;` (laboratory 33.9, page 642) | "Syntax Error": G is one of Home's variables A to Z |
| `MEANSD` (laboratory 34.9, page 665) | ran; gave 0.264575131106 as the standard deviation of {1000000.1, 1000000.2, 1000000.3}, which is 0.1, because it works from the sum of squares |
| `QUADSTABLE40` (laboratory 40.7, page 774) | ran; for b = -100,000 its "big" root is the small one, and for b = -100,000,000 it stopped with "Error: X/0" |
| An Euler program with `LOCAL ...,STEP` | passed Check and ran |
| `SIR39(BETA,GAMMA,DT,STEPS)`, `BISROOT`, and a quiz with `LOCAL ANS` | passed Check |
| `RANDOMWALK`, with `RANDINT()` and no arguments | passed Check and ran |

Typed into Home, 1.99999999999999 (a 1 and fourteen 9s) showed as 2: a number with more than 12 digits is rounded, not cut off.

## What changed

- `docs/lessons-learned_v7zzzi.md` became `docs/lessons-learned_v7zzzj.md` (`make_round71.py`, every replacement counted): its header and "What changed" block; §2's LOCAL bullet now gives the ceiling of 8 (the rule of 6 stands); §5's bullet on STEP says what firmware 2.4.2 did (the rule stands); §11 gains the bullet on rounding; §14 gains rule 137 (no parameter named after a built-in command, and no variable EXPORTed under a Home letter) and rule 138 (a program printed in a book is Checked and run before anything is taken from it).
- The links to the newest letter in `README.md`, `START_HERE.md`, `docs/README.md` and `CLAUDE.md`.

The gate already holds rule 137 and the LOCAL limit: `ppl_check` scans parameter names against the built-in names, ignoring case, and `lint_ppl.py` holds every LOCAL to 6 names. So `tools/prime_facts_v1.py` needed no new fact.
