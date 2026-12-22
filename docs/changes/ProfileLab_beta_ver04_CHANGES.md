# ProfileLab_beta_ver04: changes (22 December 2026)

Round 114: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ProfileLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round114/fix_ProfileLab.py` builds this version from beta ver03.

## What changed

1. **A profile that everyone has no longer stops the program.** One locus with the same allele twice and a frequency of 1 is allowed by the form; the search for matches then took ln(0). The search page now says "1: everyone has it".
2. **The form "1 in" offers the profile's own number,** up to 1E99, and OK alone changes nothing. It offered 1,000,000 for every profile rarer than 1 in 1E12, so a student who opened it to look and pressed OK changed the page from 1 in 1.86E18 to 1 in 1,000,000.
3. **A probability of none that is too small to hold reads "below 1E-99".** It read 0.
4. **A refusal says what to do next.** An allele that a table lacks: "It has 6, 8, 9, 10, 11, 12." A group that lacks one: the example Common types works with every NIST group.
5. **Every form comes back with what was typed,** after a sentence with the limits.
6. **The search page heads its last two numbers "The LR, in two views:"** and names both. They read "NRC (1996): 1/(N p)" and "Others: a little over 1/p".
7. **"Working ..." shows** while a group is changed or the 20 common types are loaded, about 4 to 5 s on a G1 by the count of steps.
8. **Help opens at the page on the screen** (2, 5 or 7), and "Help from page 1" is beside it. A ninth page says what the program does not do.
9. **"Pater." is "Family" and "Prof. p" is "Reset p".** Both short forms were explained nowhere.
10. **The opening page says what to do first.** A key or a tap without a job draws nothing.

No profile probability, LR, paternity index or probability of a match changed for the same entries.

## For the book and the pages

- The keys "Pater." and "Prof. p" are "Family" and "Reset p" now.
- Help has nine pages, not eight.
- A picture of the search page, of the opening page or of the help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ProfileLab.py`: 120 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round114/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round114/calculator_check.md` has the steps.
- Limits: The books were not opened again: Lucy, Aitken and Taroni, Weir and the NRC stand as they were checked for beta ver01. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- An allele that a survey did not find is refused, not given a smallest frequency: help page 9 says so.
- The paternity index uses no theta and no mutation: help pages 5 and 9 say so.
- Two views of the LR after a search stand side by side, with no verdict: help page 7 and the page of every number say who holds which.
