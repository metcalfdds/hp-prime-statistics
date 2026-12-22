# Round 125 (22 December 2026): what the second look showed

The seven programs of round 124 that were mended first went back to the Virtual Calculator. 26 of their 28 steps came out as listed, no program stopped, and every number that was worked out again was right. DNAMixLR beta ver08, BayesTree beta ver07 and DiceLab beta ver07 need nothing more. What was not right in the others is mended here, and so is one point of EpiStats that was sent ahead from the second batch.

Two of the faults were then looked for in all 91 programs:

- **The box after a program ends shows five lines** and drops the rest without a mark. FDAES lost its warning there. All 91 programs were used at random (eight sessions each), and everything they returned was measured: RankLab and ResampLab could lose their last words too, and are mended. The Math Labs return no text.
- **A help line under a form is cut at the edge of the screen.** EpiStats put its line together while it ran, and the old check read only fixed texts. The test runner now measures every help line that any test brings up. TrendTest had one a little too wide, and BurrLab lost the end of a number when the data are in the millions.

Left as they are, as matters of taste: in DiceLab the question "Is this die fair, or loaded?" stays under the title after the case is decided, and in DNAMixLR's waterfall plot the first letter of "EXCLUDED" stands on the edge of its column.

**The eight new versions are not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. FDAES and GlassLab stay out of class until that is done.

| Program | What changed | How it is now |
|---|---|---|
| GlassLab | The valleys of narrow bumps | Beta ver05 found every spike of the sum of bumps, but it joined their tops with a line. At λ = 0.01 the true curve falls almost to 0 between two values and rises again, dozens of times. Now every pixel column goes from the lowest to the highest point of the curve inside it. |
| GlassLab | Every number, with small or very large concentrations | Values below 0.01, and from 1E10 up, ran into the next column. They have a power of ten now, and never more than 8 characters. |
| FDAES | The warning comes first | After Exit the calculator shows the result in a box of five lines, and "THE METHODS DISAGREE" stood in the sixth. The text is now: "FDAES (teaching aid; not for legal use): THE METHODS DISAGREE; age 14.4 yr, 95% [13.0, 15.9]". The page of the pooled estimate and the report still give the SD and P(age ≥ 18). |
| FDAES | A high age could cut the text too | Without the warning, "95% interval" there is now "95%", so P(age ≥ 18) always fits. |
| FDAES | One tooth, one SE | on the tooth chart too. |
| TestChooser | The soft keys after a right answer in the quiz | Any tap opened the details, a tap on Back, Quit, Guide or Table too. Those keys now do what they say. |
| TestChooser | The orange frame | of the chosen path has no inner line any more; it touched the tall letters. |
| EpiStats | The help line of the form for one cell | read "Exposed+ and Outcome+: a whole number, 0 to 10" on the calculator, where 100,000 was meant. It now says "Exposed+ and Outcome+: 0 to 100,000", whole. |
| RankLab | A shorter text after Quit | For the rank correlation it took six lines, and the calculator shows five, so "(two-sided)" was cut. It no longer says "rank correlation": rs and tau-b say it. |
| RankLab | The red line of the null distribution | no longer runs through its own label. |
| RankLab | The title of the Friedman grid | says "the values" when the grid shows the values. |
| RankLab | "purposes." on the opening page | stands inside its box. |
| ResampLab | A shorter text after Quit | With an exact p, or a long statistic, it took six or seven lines, and the calculator shows five, so the end was cut: the exact p or the interval. It now has short names, the exact p in place of the plus-one p when both are there, and the interval as "95% CI". |
| TrendTest | The help line under the group sizes | was a little wider than what the calculator is known to show. It now says "People at this level: at most 99,999". |
| BurrLab | The help line under "How rare is this?" | was cut when the data are in the millions: "The value to judge: above 0, at most 1,000,000,000". It now says "Above 0, at most 1,000,000,000". |

`fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

Every saved test after these changes: 120 tests, 9,834 checks passed, 0 failed. This is a simulation, not the calculator.
