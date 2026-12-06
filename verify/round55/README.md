# Round 55 (5 December 2026, near midnight): CheckLab, the third candidate that the plan lists as optional

**Why.** Roger, 5 December 2026, 22:52: "go!", in answer to the statement that CheckLab was the one program of the plan for the research methods part (the plan *Statisticles III*, Draft 4) that was not yet written. **Whether CheckLab is in the book is Roger's decision** (the plan's question 2). This round ends task T-014 of the work queue: every program of that plan is now written.

**What was done.** One new candidate, `candidates/CheckLab_beta_ver01.txt`, with its checked file beside it, a change note in `docs/changes/`, a verify script and its saved output in `verify/`, the saved output of its monkey test, and in this folder its gate's output, the record of its sources, a reader of its captures, the captures, and the record of its Check and its tour on the Virtual Calculator.

| Program | Its verify script | What the script checks beside the fleet's static and layout checks | Sources | Captures and their reader | The record |
| --- | --- | --- | --- | --- | --- |
| CheckLab | 43 checks, 0 failed | the chi-square tail's finite sums against SciPy for 540 pairs; the four p-values and the values with a given tail against SciPy; the verdict on a printed p-value against a replica for 4,000 random results; the three misprints; both pages as drawn; both forms with Cancel and 25 refusals | `source_facts_CheckLab.json` | `vc_checklab/` (33 captures), `read_check.py` | `vc_record_CheckLab.txt` |

The gate is PASS, and the monkey test is 1,000 runs, 1,000 OK.

**What the Virtual Calculator showed.** In the harness the normal, t, F and chi-square commands are SciPy's own functions, so the verify script shows that CheckLab's formulas are right and not that the Prime's commands are. The tour is where the Prime's commands were used, and `read_check.py` compares the numbers on 13 captures with SciPy: every one agrees, and so do the blue columns under each curve and the places of the magenta dashes.

**What the first tour found.** With 1 degree of freedom a chi-square curve and an F curve climb without limit toward 0, and the shaded tail that is the p-value was 1 or 2 pixels high on the page, behind the curve's own outline. The curve is now cut off at the top of the frame, at 8 times its height at the statistic, in those two cases. The program was Checked again and toured again after that change, and the captures here are the second tour's.

**No web page was fetched in this round.** Roger's application asked him for an approval when a page was fetched from a new address, and he had said that he wanted no more requests. Every number in CheckLab was in hand before: the article's numbers from the page read earlier that evening, and the misprints from the project's own checks of the two books. One thing was therefore not read on a page: the title of the article by Nuijten and others (2016), which the program's fourth help page gives from memory. The change note and `source_facts_CheckLab.json` say so.

**Not done, and for Roger.** CheckLab has not run on a G1 or a G2. The article's title should be checked before the book cites it. The soft key for the examples reads "Cases", because "Example" is wider than a soft key's slot.
