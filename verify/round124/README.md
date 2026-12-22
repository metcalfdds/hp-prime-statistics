# Round 124 (22 December 2026): what the Virtual Calculator showed in the first eleven programs

Roger asked for all 91 current versions to be checked on the Virtual Calculator ("Check all 91"). The first of five batches had FDAES, DNAMixLR, GlassLab and the eight other programs of round 123: 58 of 67 steps came out as listed, and no program stopped. Every likelihood ratio, age, test result and p-value that was worked out again was right. What was not right is mended here, in seven programs. CentralLimit, ScatterLab, TTestLab and Blackjack needed nothing.

Each point has its own check in `../standard/tests/`, so it cannot come back unnoticed. One of them looks at every program: no form may have more than the seven boxes that the calculator shows on a page.

Four more programs (FishLab, TDist3D, AnovaLab and StatDist) and one line in TestChooser have small mistakes in words that ChatGPT found in its review of the book.

**The eleven new versions are not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. FDAES, DNAMixLR and GlassLab stay out of class until that is done.

| Program | What changed | How it is now |
|---|---|---|
| DNAMixLR | Too few people under both hypotheses | Five or more alleles with "victim + suspect" against "victim + 1 unknown" gave "Hd cannot produce this mixture (P = 0) ... Check the genotypes." The genotypes were right. A third person is needed on both sides. Every page and Home now say so and say what to try: "try one more unknown under Hp and Hd." The number of people named is the smallest that gives an LR. When a known person has an allele that the mixture does not show, the page still says "Check the genotypes." |
| DNAMixLR | Eight alleles in two forms of four | The calculator shows seven boxes on a page of a form. The seventh Enter went back to box 1, so the eighth number replaced the first one and box 8 kept its default, without a word. The names and the frequencies of eight alleles are now asked in two forms of four. |
| DNAMixLR | No probability without its power of ten | With six names in the line "4 unknowns must supply ...: P = 3.178E-4" the end was cut, and it read "P = 3.177". When the names do not fit, the line now gives their number: "4 unknowns must supply 8 alleles: P = 3.178E-4". |
| DNAMixLR | The plot of LR against theta | The two factors have three digits (0.000157, not 0.000). After an LR of 0 the plot says what to try. When no other locus has an LR, there is no curve, and a message says why. |
| DNAMixLR | No LR at all | The ladder says "No combined LR" and marks no step. The waterfall draws no total of 0.00. |
| DNAMixLR | Small words | "Single source: LR = 1/RMP" stands only beside an LR above 0. A frequency below 0.00005 reads "tiny" in a narrow box. The third typed person is in the color key. "1 locus", not "1 loci". |
| GlassLab | The sum of the bumps with narrow bumps | The blue curve is drawn through 95 points at most. From about λ = 0.02 down the bumps are narrower than the space between two points, so whole spikes were missed, and the highest spike drawn was the wrong one. The height above each value is now worked out too, and the nearest point takes it. |
| GlassLab | Width, then OK without a change | Both lines jumped to wrong places, because the axis had moved and the picture had not. The picture is now drawn again. |
| GlassLab | The value that is far from the data is named | "No window lies within 4 bump widths of ȳ" when only the glass found is far off, and "of them" only when both are. |
| GlassLab | One sign, not two | "LR < 1E−999", where it read "LR = < 1E−999". |
| GlassLab | Large concentrations on Every number | From 1,000,000 up the columns show a power of ten. They ran into each other. |
| GlassLab | Help page 10 | The first line is whole. |
| FDAES | 17.96 years is not called 18.0 | A Johanson age of 17.96 was refused with "These scores give 18.0 yr. FDAES gives no Johanson age below 18". An age that rounds to 18.0 is now written with two decimals. |
| FDAES | A refused root no longer ends the person without a word | A wrong X, or the same root twice, at the second or third Bang and Ramm root now brings a menu: "This root was not added": finish with the roots so far, or add another root. |
| FDAES | One tooth, one SE | With one tooth the Liversidge page spoke of teeth that develop together. It now gives the one SE. |
| FDAES | What FDAES is not | The help said that the version had run on a PC only. It now says: "FDAES is tested on a PC and on HP's Virtual Calculator, never on casework: it is not validated." |
| RankLab | Twelve treatments: the mean ranks can be read | With 10 to 12 treatments the numbers under the Friedman grid ran together. Rank sums and mean ranks now stand on two lines each, under seven rows of blocks. |
| RankLab | Whole names | Names over the grid are cut by their width, not by their count of letters, so "Written rulings" and "Oral rulings" are whole. |
| RankLab | The red label | The label of the observed statistic has a white ground, so it can be read where it lies on the bars. |
| RankLab | The χ² curve with 2 df | starts at its true height. Its top was cut flat. |
| BayesTree | Exact answers with two tests: the last sentence is there | The page can have 16 or 17 lines and showed 15. The lines now stand a little closer when there are more than 15. |
| BayesTree | "< 0.001 of N" | A box of the tree read "< 0.001" and its own page "(0.000 of N)". Both now read "< 0.001". |
| DiceLab | A call without a roll | After Fair or Loaded without any roll the page still said "No rolls yet. Tap Roll or Roll 10.", though the case was decided and those keys were gone. It now says "You made this call without a roll." |
| TestChooser | The reason stays | In the quiz the reason for a right answer stood for 0.6 seconds. It now stays until a key or a tap: "Right!  Any key or tap = its details, Back = menu". |
| TestChooser | The orange frame | of the chosen path in the Guide no longer touches the first line of text. |
| TestChooser | Signed ranks need symmetry | The pages of the paired and the one-sample t-test sent skewed data to the Wilcoxon signed-rank test. That test assumes symmetry, as its own page says. The two pages now say: "Signed ranks?  Check symmetry of the diffs." and "Signed ranks?  Check symmetry first." ChatGPT pointed this out in its review of the book. |
| FishLab | No tag in the second net | does not mean a big pond. The page said "So the tagged fish are rare, and the pond must be big." But two nets of 10 in a pond of 100 come back without a tag with a probability of 0.33. It now says: "Small nets can miss the tagged fish, even in a small pond." |
| TDist3D | A number of degrees of freedom above 1,000 | was refused with "past 1,000 it is the normal curve to three decimals". That is not so: at 1,001 the two-sided 5% cut-off is 1.962, and the normal one is 1.960. The message now says: "Enter ν from 0.5 to 1,000. Below 0.5 the curve is all tail. Past 1,000 it looks like the normal curve." |
| AnovaLab | The source of the insect sprays | is Beall (1942), Biometrika volume 32, page 243. The program said volume 29, as the help page of R does. |
| StatDist | The Poisson form | is titled "Poisson". It said "Poisson: calls per shift", which confused a student who counts something else. |

`fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

`python3 verify/standard/run_all.py` on 22 December 2026, after all repairs: 120 tests, 9,811 checks passed, 0 failed. Random key presses, taps and entries, more than 4,700 on each of the programs, gave no error. `tools/current_check_v3.py` was not run, because the kit that it needs was not there.
