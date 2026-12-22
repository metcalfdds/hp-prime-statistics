# PowerViz_beta_ver03: changes (22 December 2026)

Round 110: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `PowerViz_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round110/fix_PowerViz.py` builds this version from beta ver02.

## What changed

1. **The 0 key works.** It refits the window, as the help says. The program asked for key 42, which is the 1 key; the 0 key is 47 (Virtual Calculator, 22 December 2026).
2. **What a p-value says.** The data page called a small p "likely to be real". It says now how rarely a gap this big would turn up if the population means were equal.
3. **The power in a sentence** under the title: "If H₁ is true, about 57 of 100 such studies reject H₀."
4. **Proportions with few cases are marked "rough"** when n·p or n·(1 − p) is below 5, where the normal curve is a poor stand-in; proportions print as typed.
5. **α stops at 0.2 when it is dragged,** as in the form; it went to 0.5.
6. **Right names.** The effect page of two proportions says p₁, not p₀, and "per group" appears only with two groups.
7. **Levene by simulation: 100 pairs of samples** instead of 400, about 17 s on a G1 instead of 67, with its margin, and "above 0.97" or "below 0.03" where it read 1.00 ± 0.00.
8. **Faster pictures.** Each picture is drawn in one pass, and a drag draws every second column until the finger lifts.
9. **The forms name every limit; an opening page; nine help pages with the words, the limits and the sources; Quit in the menu.** Esc leaves the help at once, and the version is on the screen.

No power, n₈₀, t, Welch or Levene number of the formula changed.

## For the book and the pages

- A picture of the power page needs a new capture: a sentence stands under the title.
- Words that say the data page calls a result "likely to be real" must go.
- The program opens with a page before the menu.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_PowerViz.py`: 106 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round110/calculator_check.md` has the steps.
- Limits: The times are worked out from the number of statements, not measured on a calculator. A drag was tried by sending positions, not with a finger.

## Choices that the screen explains

- Power from the normal curve, not from the t distribution: one formula for five tests that a student can follow; at n = 30 it reads 0.572 where R gives 0.555, and help 9 says so.
- 100 simulated pairs for Levene: a compromise between time and margin.
