# RTMLab_beta_ver03: changes (22 December 2026)

Round 120: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RTMLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round120/fix_RTMLab.py` builds this version from beta ver02.

## What changed

1. **Help page 3 says when a program worked:** when its half of the places came back "more than luck would explain". It said "more", and by luck alone one half always comes back more than the other.
2. **The sentence under the plot speaks of the group:** "... because bad luck helped to put them at the top." It said that part of every high count was bad luck; some of the picked places are high in spite of good luck, and the dots show it.
3. **Help page 1 says "At the start the magenta dots are the 10 places ...".** After Best, or with another number of places, it was wrong.
4. **The proportion that is luck is one of the variance.** Help page 2 said "of the spread".
5. **The page follows the finger.** The picked places are found with one SORT; with 30 places New, Best and every step of a slider took about 2 s by the count of steps.
6. **The plot has the number 100 at its two middle lines.** It had no numbers.
7. **Seed 0 after a seed starts from the clock.** The numbers went on from the last seed, the same on every calculator that had used it.
8. **Help opens at page 3 after Best, and the left key goes back.** The form comes back with what was typed after a refusal, and a key or a tap without a job draws nothing.
9. **The opening page says what to do first,** and that the program is not validated for forensic or legal use.

The places, the picked places, the averages and the change are the same as before, also with a seed.

## For the book and the pages

- Where the text quotes "part of every high count was bad luck", the page reads otherwise now.
- A picture of the page, of the opening page or of help pages 1 to 3 needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RTMLab.py`: 25 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round120/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round120/calculator_check.md` has the steps.
- Limits: Galton's paper was not read. The time was worked out from the number of steps, not measured.

## Choices that the screen explains

- Best means the fewest crimes: the opening page and the magenta line say so.
- 60 places, normal numbers around 100: help page 4 says that every place is made up.
