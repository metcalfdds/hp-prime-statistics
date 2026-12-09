# CheckLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/CheckLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/CheckLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The third optional program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 22:52: "go!".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

CheckLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. **The plan lists CheckLab as optional, and whether it is in is Roger's decision.**

## What it is

Is a published number right? CheckLab works a printed number out again, on two pages.

- **A result of a paper.** A paper prints a result such as t(28) = 2.20, p = .04. The statistic is 2.20, it has 28 degrees of freedom (the count that picks the right curve), and the p-value is .04. The p-value follows from the other two numbers, so CheckLab works it out again. A curve is drawn, and the blue area under the curve beyond the statistic is the p-value.
- **The verdict.** A printed statistic was rounded, so the p-value worked out again is a small range, and the page shows the two ends of that range. A printed p-value was rounded too. The page says "The printed p-value agrees." when the two ranges meet, "The printed p-value does not agree." when they do not, and "It does not agree, and the verdict changes." when, beside that, one p-value is below 0.05 and the other is not. When the printed p-value does not agree, magenta dashes show where the statistic would have to be for the printed p-value.
- **Four kinds of statistic**: t and z (two tails), F and chi-square (the upper tail).
- **Cases** (a soft key) opens five made-up results: one t that agrees, one t and one F whose verdict changes, one chi-square that does not agree, and one z that agrees. **Type** takes a result of the student's own.
- **A value of a table**: a second page (the soft key Table). The student gives the table's kind, its degrees of freedom, the upper tail's area, and the value as printed. The page shows the printed value beside the value worked out again, and says whether the printed value is right, off by one in its last place, or wrong, and by how many units of its last place. A last line says which upper tail the printed value really cuts off, and that line is what shows a column that stands under a wrong heading.
- **Cases** on the second page opens three misprints of real books of tables (below).
- **Four help pages**: is a published number right; when a p-value agrees; tables can be wrong too; Home, and sources.
- **CK_VALS** in Home: {the kind, the statistic, the two degrees of freedom, the p-value as printed, the p-value worked out again, the verdict, the table's right value, its units off, its verdict}.

## The numbers

- The p-value of a t and of a z is twice the lower tail below the negative of the statistic (`STUDENT_CDF`, `NORMALD_CDF`). The p-value of an F is the lower tail of the F with its two degrees of freedom exchanged, at 1 divided by the statistic (`FISHER_CDF`). The p-value of a chi-square is a finite sum of positive terms (`kzChiQ`; the header has the two sums). No tail is worked out as 1 less a CDF, because the Prime's 12 digits would then give 0 for a small tail.
- The rule for "agrees" is the rule of the program statcheck (Nuijten and others, 2016), as the article's page describes it: the p-value is worked out again from the statistic and its degrees of freedom, with allowance for rounding, and a disagreement is "gross" when the two p-values lie on different sides of 0.05.
- The rule for a table's value is the rule of the project's own check of the CRC tables (15 November 2026): right when the printed value is the true value rounded to the places printed, off by one when it misses by one unit of its last place, wrong otherwise.
- With 1 degree of freedom, a chi-square curve and an F curve climb without limit toward 0. Drawn whole, the curve left a shaded tail only 1 or 2 pixels high. The curve is therefore cut off at the top of the frame, at 8 times its height at the statistic, for these two cases only.
- A table's cell whose right value is 10,000 or more is refused with a sentence, because the page cannot show such a value.

## The three misprints

| The table | As printed | Right | Where it was found |
| --- | --- | --- | --- |
| Student's t, 100 degrees of freedom, upper tail 0.1 | 0.290 | 1.290 | Zwillinger and Kokoska (2000), page 166 |
| Student's t, 27 degrees of freedom, the column headed 0.001 | 3.690 | 3.421 | The same page. The last two columns stand under wrong headings: 3.690 is the right value for an upper tail of 0.0005. CheckLab's last line shows that: "The printed value cuts off an upper tail of 0.0004995." |
| Student's t, 7 degrees of freedom, upper tail 0.0000005 | 15.764 | 15.767 | Abramowitz and Stegun (1972), Table 26.10 |

All three are from the project's own checks of those books (the project documents `claude/CRC_table_check_2026-11-15.md` and `claude/Table_checks_2026-11-16.md`), which are the material of *Crisis in Calculations?*.

## The sources

- **Nuijten, M. B., Hartgerink, C. H. J., van Assen, M. A. L. M., Epskamp, S., & Wicherts, J. M. (2016).** *Behavior Research Methods, 48*(4), 1205–1226. The numbers on help page 1 (16,695 articles; 49.6% with at least one p-value that did not agree; 12.9% with one that changed a verdict) were read on the publisher's page of the article on 5 December 2026. **The article's title, "The prevalence of statistical reporting errors in psychology (1985–2013)", is given from memory and was not read on that page.** It should be checked against the article before the book cites it. No web page was fetched while CheckLab was written.
- **Zwillinger, D., & Kokoska, S. (2000).** *CRC standard probability and statistics tables and formulae.* Chapman & Hall/CRC. Help page 3 gives the project's own count: 39,164 printed values checked, 2,834 wrong.
- **Abramowitz, M., & Stegun, I. A. (Eds.). (1972).** *Handbook of mathematical functions* (10th printing). National Bureau of Standards.
- The five results of the menu "Made-up results" are made up.
- The record is `verify/round55/source_facts_CheckLab.json`.

## Credits

Written new. The helpers are FishLab's, word for word except for the prefix. CheckLab does for one result what the program statcheck does for the results of a whole article; none of statcheck's code was read or used.

## Checks

- **The gate**: PASS (`verify/round55/gate_CheckLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_CheckLab_beta_ver01.py`**: 43 checks, 0 failed, with the checked file. Among them: the chi-square sums against SciPy for 540 pairs; the four p-values and the values with a given tail against SciPy; the verdict against a replica for 4,000 random results; both forms with Cancel and 25 refusals.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 33 captures (`verify/round55/vc_record_CheckLab.txt`). `verify/round55/read_check.py` reads 13 of the captures: the blue columns and the magenta dashes are where SciPy puts them, and every number in the pages' words is the number that SciPy gives. This is where the Prime's own commands were compared with SciPy, and they agree, the inverse t at an upper tail of 0.0000005 included (15.76701).
- Two faults were found and fixed before the tour: a result that is not an F kept 20 as its second degrees of freedom, and the label "Example" was wider than a soft key's slot, so the soft key reads "Cases". One fault was found by the first tour: the shaded tail of a curve with 1 degree of freedom could hardly be seen (above).

## Device checklist

1. Cases on the first page: each of the five results; the blue area and the magenta dashes.
2. Type: a result from a real paper of the student's field.
3. Table; Cases: the three misprints; the last line of the second misprint.
4. Type on the second page: a value from the back of any statistics textbook.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Whether CheckLab is in the book is Roger's decision (the plan's question 2).
- The title of the article by Nuijten and others was not read on a page.
- The soft key reads "Cases" because "Example" did not fit. Roger may prefer another short word.
- A result that a paper prints only as "p < .05", with no number of its own, cannot be typed. statcheck handles such results; CheckLab does not.
- A one-tailed t-test or z-test cannot be chosen: the page always takes two tails for a t and a z.
- The F table with an infinite number of degrees of freedom (the CRC book's 6336 for 6366) cannot be typed, because the degrees of freedom stop at 200.
