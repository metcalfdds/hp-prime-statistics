# ConfoundLab_beta_ver03: changes (22 December 2026)

Round 117: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ConfoundLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round117/fix_ConfoundLab.py` builds this version from beta ver02.

## What changed

1. **The people of the districts now show what the page says.** The page asks whether a person with a higher income suffers more thefts, and answers that the districts' pattern is not the people's pattern. Beside it stood "All 60 people: r = 0.76": person by person, higher income did go with more thefts. The districts now lie closer together (0.5 d where it was 1.2 d) and their people farther apart (1 where it was 0.7), so all 60 people have r = −0.16. The averages still have r = 1.00, and inside a district r is still −0.80.
2. **"Because town size moves both numbers" stands only where that is so.** With a pull of 0.1 and a real tie of 0.90 the page said it of an r of 0.90, though the r inside one size was 0.90 too. Where the two differ by less than 0.10 it now says "nearly the same: town size explains little".
3. **Help page 1 says what a minus sign means.** The tie slider goes down to −0.90, and no page said that the line then goes downhill.
4. **A dragged slider follows the finger faster.** While the finger is down, the r's and the lines come from the formulas in the program's header, which give the same numbers; when it lifts they are worked out from the towns.
5. **The soft key "Distr." is "Groups",** the word that opened the page.
6. **The opening page comes at once,** and says what to do first. A box says "Making 60 towns and 60 people ..." while they are made (about 1.3 s), and also after New and Settings.
7. **Seed 0 starts the random numbers from the clock,** and its note no longer says "with the new seed".
8. **Help opens at the page about the screen in sight,** and the left key goes back. The form comes back with what was typed after a refusal. A key or a tap without a job draws nothing.

The towns, their r's and the lines of best fit are the same as before.

## For the book and the pages

- The page People shows "All 60 people: r = −0.16" where it showed 0.76. If the text quotes 0.76 or shows that page, it needs the new number and a new capture.
- The soft key "Distr." is "Groups".
- With a seed, the people of the districts stand elsewhere than in beta ver02; the towns are the same.
- A picture of the opening page or of help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ConfoundLab.py`: 73 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round117/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round117/calculator_check.md` has the steps.
- Limits: Robinson's and Selvin's papers and the textbook were not opened again. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- The towns are made so that r inside one size is exactly the real tie: help page 3 says so.
- The averages of the districts lie exactly on a line: help page 5 says so.
