# SurvLab_beta_ver03: changes (22 December 2026)

Round 111: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `SurvLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round111/fix_SurvLab.py` builds this version from beta ver02.

## What changed

1. **Each page says in a sentence what its numbers mean:** "S is the proportion not yet re-arrested: 90% (aid), 85% (no aid)." S(t) was on every page and explained nowhere.
2. **The life-table form names the smallest and the largest width** and both are taken. "The width must be more than 0." was not the whole rule: 0.5 was refused for the Rossi data without a reason.
3. **The opening page is there at once** and shows that it is working. Until now "Any key or tap = menu" stood on the screen for about 4 s while every key was thrown away.
4. **The median page works its numbers out again only after a change.** With 500 rows any key took 4.6 s, even one without a job.
5. **The CI key says that it belongs to the S(t) view** when the cumulative hazard is on the screen. It drew the page again and nothing changed.
6. **Times below 1 get the decimals that they need,** so 0.012 is not shown as 0.01.
7. **Help from every page,** with that page's own explanation. There are seven help pages; the words, the limits and the sources are new.

No survival probability, interval, test, hazard ratio or life-table number changed.

## For the book and the pages

- A picture of the opening page, of any result page or of the help needs a new capture.
- If the text quotes "The width must be more than 0.", it needs the new wording.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_SurvLab.py`: 60 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round111/calculator_check.md` has the steps.
- Limits: At most 500 rows; the times are worked out from the number of statements, not measured on a calculator.

## Choices that the screen explains

- The plot shows S(t) from 0 to 1, so the two Rossi curves fill its upper part: the Zoom key shows the upper part larger.
