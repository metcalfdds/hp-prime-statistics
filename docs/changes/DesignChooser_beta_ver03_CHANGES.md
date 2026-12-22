# DesignChooser_beta_ver03: changes (22 December 2026)

Round 120: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DesignChooser_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round120/fix_DesignChooser.py` builds this version from beta ver02.

## What changed

1. **A new law in one city with a similar city beside it leads to a quasi-experiment.** After "not mine to give" the only ways led to a long record, the same people, or one measurement. Question 5 is now "What do you have from before the change and from after it?", with the answers "A long record", "A few counts, and a similar group that it did not happen to" and "Neither of these."
2. **The page of the interrupted time series says that it is one kind of quasi-experiment.** Campbell and Stanley, the program's own source, put it there.
3. **Places that enter a program at their worst "tend to get better anyway".** The page said that they get better.
4. **On the first question the keys Back and Start are empty.** They did nothing there.
5. **Help opens at page 2 (the letters R, O and X) from a page whose diagram uses them,** and the left key goes back.
6. **The opening page says what to do first,** and a key or a tap without a job draws nothing.

The nine designs, their diagrams and the other five questions are the same as before.

## For the book and the pages

- Where the text gives question 5 or its answers, they read otherwise now, and the answer "a similar group" is new.
- A picture of the first question, of question 5, of the interrupted time series, of the evaluation or of the opening page needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DesignChooser.py`: 25 checks, 0 failed. Its numbers are worked out apart from the program.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round120/calculator_check.md` has the steps.
- Limits: Bachman and Schutt (2024) and Campbell and Stanley (1963) were not opened again.

## Choices that the screen explains

- The questions are this program's own, a guide and no rule: help pages 1 and 3 and the opening page say so.
