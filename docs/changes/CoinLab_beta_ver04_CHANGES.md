# CoinLab_beta_ver04: changes (22 December 2026)

Round 116: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `CoinLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round116/fix_CoinLab.py` builds this version from beta ver03.

## What changed

1. **Help says what the made-up list is, and which clue is the better one.** Help told the student that a made-up list seldom has a run of six. That is so for lists that people write, but 71 in 100 of the program's own made-up lists have one at the usual setting (6 switches in 10), and Many showed it. Help 3 now says so, and that the real list has fewer switches in about 98 of 100 pairs, while the rule is right in about 84.
2. **After a pick the page says that a real coin switches about 100 times in 200 flips,** above the two lists with their own counts.
3. **Many also counts the pairs in which the real list had fewer switches.** The exact probability stands on the line of the real lists.
4. **With a seed every round has its own random numbers.** A look at Many set the numbers back, so a student who opened it got another round 2 than a classmate who did not, and Again drew the same picture. Round 1 of a seed gives the same lists as in beta ver03; later rounds give others.
5. **Seed 0 after a seed starts the random numbers from the clock.** They went on from the seed, the same on every calculator.
6. **Many is faster.** It starts with 30 pairs (about 9 s by the count of steps; 50 took about 15), and the exact probability is worked out once, not at every key (0.9 s at 200 flips, 1.7 s at 400).
7. **A box says "Making two new lists ..."** while a round is made (about 1.4 s).
8. **Help opens at the page about the screen in sight,** the left key goes back, and page 7 says what the program does not do.
9. **Forms come back with what was typed after a refusal.** A key or a tap without a job draws nothing.

The real and the made-up lists, the rule, the longest runs, the switches and the exact probability are worked out as before.

## For the book and the pages

- With a seed, rounds after the first, and Many, give other lists than beta ver03 did.
- Many starts with 30 pairs, not 50.
- Help has seven pages, not six.
- A picture of Many, of the opening page, of a decided round or of help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_CoinLab.py`: 75 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round116/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round116/calculator_check.md` has the steps.
- Limits: Hill's article was not opened again. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- The made-up list only switches too often; it does not copy a person: help pages 1, 3 and 7 say so.
- The rule looks at runs first, though switches are the better clue here: help page 3 gives both results.
