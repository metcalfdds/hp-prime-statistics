# MontyLab_beta_ver03: changes (22 December 2026)

Round 119: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `MontyLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round119/fix_MontyLab.py` builds this version from beta ver02.

## What changed

1. **A seed gives a class the same games, whatever door each student picks.** With seed 42, students who always picked door 1 met the car behind 3, 1, 3, 2, and those who always picked door 2 behind 3, 1, 1, 2. The car is now behind the same door in the same game for all of them, and also after a look at Many. Game 1 of a seed is the same as in beta ver02; the later games are others.
2. **Again on Many plays new games with a seed too.** It played the same ones, so the key looked dead.
3. **"Clear the record" asks first.** It was named "Start a new game", stood near "Next game", and emptied the whole record at once.
4. **"When staying wins a game, switching loses it, and the reverse."** The page said "Staying wins this game if and only if switching loses it."
5. **Help page 5 says that the answer depends on what the host must do** (Gardner and Diaconis, in Tierney, 1991, as the header had it). It said that Monty Hall agreed that vos Savant was right, for which the header has no record.
6. **"1 game", not "1 games",** when a host who guesses showed the car once.
7. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
8. **Help opens at the page about the screen in sight,** page 4 from Many, page 2 after a game and page 3 with a host who guesses; the left key goes back. Forms come back with what was typed after a refusal, and a key or a tap without a job draws nothing.
9. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The doors, the host who knows, the host who guesses, the exact probabilities and the chart are the same as before.

## For the book and the pages

- Where the text says "Start a new game" in the menu, it is "Clear the record" now.
- Where the text gives the second or a later game of a seed, or its many games, they are others now.
- Where the text says that Monty Hall agreed, help page 5 no longer does.
- A picture of a decided game, of the opening page, of the menu or of help pages 5 and 6 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_MontyLab.py`: 41 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round119/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round119/calculator_check.md` has the steps.
- Limits: Selvin's letters and Tierney's article were not opened again; the sentence about Gardner and Diaconis is from the header's record of the article.

## Choices that the screen explains

- The host always opens doors and always offers the switch: help page 5 says that the answer depends on it.
- A game in which the guessing host shows the car does not count: the page and help page 3 say so.
