# GaltonBoard_beta_ver03: changes (22 December 2026)

Round 113: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `GaltonBoard_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round113/fix_GaltonBoard.py` builds this version from beta ver02.

## What changed

1. **A sentence at the top of the board** says what the pile means: "Right bounces per ball: 3.86 on average; theory says 4.00." Until now the main page had letters and numbers only.
2. **An arrow key at the end of its range keeps the balls.** Up at 12 rows, Down at 3, Left at p = 0.05 and Right at 0.95 changed nothing but cleared up to 5,000 balls. They now say "12 rows is the most: nothing changed".
3. **The Poisson page no longer says that a limit does not exist.** With p = 0.3333 it said "there is no exact limit", and printed the limit one line lower. Now: "p has too many decimals for the CAS; the limit is the Poisson formula all the same".
4. **The 0 key pours.** The program looked for key 42, which is the 1 key; the 0 key is 47.
5. **A finger left over from a menu, a form or a message** no longer drops a ball or opens a bar.
6. **A wrong R or p is refused with the limits, and the form comes back with it.** 4.5 rows was taken as 4 without a word. The same R or p again keeps the balls.
7. **A bar's numbers and the Poisson page have soft keys,** Help among them, which opens at the page that explains them. A bar's probability is said in words: "So about 27 of every 100 balls should land in this bin."
8. **The count inside a tall bar stands clear** of the magenta square and of the dotted lines.
9. **Help has six pages, not three,** with every letter of the board, the continuity correction, the limits and the sources. The opening page says what to do first.
10. **p is shown with the decimals it has,** where 0.3333 was shown as 0.33. "1 path leads", not "1 paths lead". MicroPython rounds the numbers it reads from PPL. A key without a job draws nothing.

No probability, area, limit or count changed.

## For the book and the pages

- The title "Galton Board" at the top of the board made room for a sentence.
- Help has six pages, not three.
- A picture of the board, of a bar's numbers, of the Poisson page or of the help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GaltonBoard.py`: 82 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round113/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round113/calculator_check.md` has the steps.
- Limits: The CAS lines and the MicroPython part were not run: the simulation has neither, and showed the decimals and the slower way. They did not change, apart from the rounding of two numbers.

## Choices that the screen explains

- The board holds 5,000 balls at most: the footer and help page 6 say so.
- The usual rule (Rp and R(1-p) both 5 or more) calls the normal curve rough at the start, where it lies within 0.0035 of every bar: help page 2 says that the rule is a cautious one.
