# CheckLab_beta_ver02: changes (22 December 2026)

Round 115: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `CheckLab_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round115/fix_CheckLab.py` builds this version from beta ver01.

## What changed

1. **A printed p = .05 counts as rejecting at the 0.05 level.** The usual rule rejects at p of 0.05 or less. t(20) = 2.20 with p = .05 printed gave, in red, "It does not agree, and the verdict changes"; both p-values reject, so the page now says that both give the same verdict.
2. **When a t or a z would agree with one tail, the page says so.** z = 1.70, p = .05: "A one-tailed p-value (half of it) would agree: see help 2." The program had no word for a paper that used one tail.
3. **A p-value too small to print reads "below 0.0001",** and an upper tail too small to print "less than 0.0000001". They read 0.0000 and 0.0.
4. **A statistic off the picture, and an area too small to see, are named.** For t(1) = 12.71 the page said "Blue: the area beyond the statistic" over a curve with nothing blue. The picture of a t with 1 or 2 df now reaches to 40.
5. **An F with few second degrees of freedom is no longer a spike.** The axis ran to the 0.001 point, which is 999 for F(2, 2). It now ends at 5 times the statistic or at 10.
6. **The form for a table's value starts with a right value of the chosen kind:** 1.725 for t, 2.124 for F, 31.410 for chi-square, 1.645 for z. It started with 1.725 for every kind.
7. **The forms give their limits and come back after a refusal,** with what was typed.
8. **A new help page explains df, the two numbers of an F, and the upper tail.** Help opens at the page about the screen, and Left goes back a page.
9. **The opening page says what to do first.** A key or a tap without a job draws nothing, so a note stays until something changes.

No p-value and no table value changed for the same entries.

## For the book and the pages

- If the text says that p = .05 does not reject, or that the verdict changes for it, the program now says the opposite.
- The help has 5 pages, not 4; the sources are on page 5.
- A picture of the result page needs a new capture: its lines moved.
- The version number `beta ver01` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_CheckLab.py`: 233 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round115/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round115/calculator_check.md` has the steps.
- Limits: Degrees of freedom stop at 200. A result printed only as p < .05 cannot be typed. The three misprints and the count of 2,834 wrong values rest on the project's own check of 15 and 16 November 2026 and were not checked again. The title of the article of Nuijten and others is from memory.

## Choices that the screen explains

- A t and a z are judged with two tails: help page 2 says so, and the page says when one tail would agree.
- A printed p-value is taken to be rounded, as the statcheck program of Nuijten and others (2016) does: help page 2 explains it.
