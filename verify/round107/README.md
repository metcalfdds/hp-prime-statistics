# Round 107 (22 December 2026): the four-point standard, for the 26 programs of round 105 and the five Labs of round 104

Roger approved one written standard for every program ("Yes, use that standard"; `../standard/README.md`): unusual entries tried, the screen matches the math, choices explained on the screen, saved tests. This round holds the first 31 programs to it. Every form and page was given the unusual entries of its kind in a PPL runner on a PC, every number on the screen was worked out again from the numbers beside it or with R or Python, and each limit and rule was looked for on the screen.

**Result: 30 of the 31 pass all four points, in simulation.** DNAMixLR does not pass point 2 (below). `../standard/RESULTS.md` has the table of all 101 programs: 30 of the repo's own 91 pass so far.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. After that check, and before a release, the starter pack, the Prime Loader, the Data Loader, `MathLabs_hpprgm.zip` and `program-index/` need the new files.

## Why the version numbers went up again

The versions of rounds 104 and 105 were merged on 22 December before this round was finished. A version that is live never changes under the same number, so each of the 31 programs has the next one: 26 with their own change note, and the Labs with "New in version" in their notes.

## DNAMixLR

One fault is left, because its words are Roger's to choose. When both alleles of the suspect are in the mixture and only the number of contributors is too small, the page says "Excluded" and that a dropout model is needed, though one more unknown gives an LR (2.879 in the example of its change note). The suggested words are in `../standard/RESULTS.md`. The version that is live now (beta ver05) also calls a locus that fits neither hypothesis "Combined LR = 1.000, about equal support"; beta ver06 mends that. **Until beta ver06 is checked and merged, DNAMixLR should stay out of class.**

## After the calculator check of the versions before these

On 22 December 2026 the versions of round 105 were walked through on the Virtual Calculator (comment on pull request 125): all 26 pass Check, and 126 of 134 steps gave what the list says. The walk also showed faults that the runner on the PC could not see, because the runner made the same mistake or knew nothing of the matter. They are mended here, in the same versions, by `fix_vc.py`:

| Program | What was wrong | Why it happened |
|---|---|---|
| DNAMixLR | On a freshly started calculator the page "Plot: LR against θ" never came: "Working out the curves ..." stayed on the screen | The hidden picture that the page is drawn in has no size until a program gives it one; the runner on the PC did not know that |
| FinanceLab | Just after the start, Amortization said that PMT is 0 where Classic 12C shows "?" | The test for 0 stood before the test for "?" |
| BurrLab | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| BurrLab | Back from the explorer, the results page showed the explorer's touch keys, which still did the work of its own | The names were set once, before the page was first drawn |
| BurrLab | In the explorer the words mode, median and mean lost letters to the lines beside them | Each word was drawn before the next line |
| StudRange | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| StudRange | The simulation never ran where MicroPython answers | 2,000 reached Python a little too small, and the part after the point was cut off, which left 1,999 |
| StudRange | The labels .025 and .01 above the plot ran into each other | The room for a label was counted for three characters |
| EpiStats | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| EpiStats | On the page of PPV against prevalence, the numbers under the plot and the sentence below lay on top of each other | They were 7 pixels apart |
| EpiStats | Half of a heading stood out above the box of worked arithmetic | The box began below the top of the heading |
| StatDist | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| StatDist | The touch keys "Numbers" and "Formula" lost their last letter; they are "Values" and "Math" now | The words are wider than a key |
| CentralLimit | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| Norm3 | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| ScatterLab | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| RankLab | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number |
| RankLab | The tallest stack of the Rossi data hid a letter of the line above the strip | The line was drawn before the stacks |
| AnovaLab | The help line of the form for alpha ended "0.05 is usua" | The line is wider than the screen |
| BenfordLab | On the page of units, a tap on the printed 10 gave a factor of 9.27 or 9.50 | The 10 stands left of the end of the track |
| FitCheck | With one value left out, a box said "1 of the values are below 10" | One sentence for every count |
| Roulette | Many players: the numbers at the ends of the picture could be nets that no player can have, such as +80 with 10 spins on one number | They were the edges of the bars |
| Blackjack | Help page 5 said to stand on 17 or more without saying that this is for hands with no ace counted as 11 | A condition was left out |

Two of them were in the runner itself, so it knows better now: key 47 is the 0 key, drawing in G1 to G9 before `DIMGROB_P` has given it a size stops the run, and so does a help line of a form that is wider than the screen. `verify/standard/tests/test_VCCheck.py` looks for the same faults in the source of every program of the repo. Known and not mended yet, because their round has not come: the 0 key in GaltonBoard, TrendTest, NormExplorer and PowerViz; whole numbers that MicroPython cuts in ErrorRate, GaltonBoard, NormExplorer and MandelLab; a long touch key in DrugSampLab.

## The faults of this round, and why each happened

The three drawing faults that the Virtual Calculator found in the Labs (two touch keys, "Pattern" and "Formula", without their last letter, and a red line through the label of the Zoom view) are in the table too. The smaller ones are in the change notes.

| Program | What was wrong | Why it happened |
|---|---|---|
| AnovaLab | Groups that are each constant, or blocks that differ by a constant, gave an F of about 1E22 | Rounding in the twelfth digit was taken for scatter |
| AnovaLab | Values near 1,000,000 with a spread of 0.001 gave F = 2.510 where R gives 2.500 | The large common part of the values used up the digits |
| AnovaLab | Means, differences and SDs below 0.001 read 0.0000 | A fixed number of decimals |
| AnovaLab | A probability that rounds to alpha was printed as equal to it beside a verdict of "less" | A fixed number of decimals |
| AnovaLab | The s of a single value read 0.0000; it does not exist | An undefined result was stored as 0 |
| AnovaLab | The Checks page sent the student to a Welch test that could not be made with such groups | The sentence did not look at the groups |
| BayesTree | The sentence "if prior < 36 %" was false for a prior of 35.8 %; the true limit is 35.7 % | The limit was rounded to a whole percent |
| BayesTree | With forensic labels, "below 1 in 12, most matches are not the source" was false for 1 in 12.1; the true limit is 1 in 12.4 | The N of "1 in N" was rounded to a whole number |
| BayesTree | A count of 8.7 was used as 8, and 1000.7 people as 1000, without a word | Decimals were cut off instead of refused |
| BayesTree | The tree's counts did not give its PPV: 10 of 60 is 0.167, but the tree said 0.161 | The PPV comes from the counts before rounding, and nothing said so; now the screen does |
| BayesTree | The odds line did not multiply out: 0.010 times 19.000 was given as 0.192 | Odds below 1 had too few digits |
| BayesTree | A number needed to diagnose of 2,000 or more was called undefined, and the 0.999 limit was named for values only near it | The tests for the two notes were too wide |
| BayesTree | On the ROC page the Left key moved a specificity of 0.999 down to 0.990, the wrong way | The step stopped at 0.99 even when the value was already above it |
| BayesTree | With two nearly certain tests the page read "prior < 0.0001 = 0.0056 %" | A small number was cut to four decimals |
| BenfordLab | The page that changes the units showed the bars of a slightly different factor than its title (1.0233 under 1.02) | The factor was rounded for the title only |
| BenfordLab | A product that ends exactly on a digit, such as 4 times 1.25, could be counted one digit too low | A rounding in the twelfth digit |
| BenfordLab | A MAD just below a limit was printed as the limit itself, beside the words for below it | It was rounded to four decimals |
| BenfordLab | A z shown as 1.96 could be orange under the words above 1.96 | The colour used more decimals than the page |
| BenfordLab | The page that changes the units gave p without the caution about small expected counts | Only the main page had it |
| BurrLab | A student's own values that lie close together could get a fit that does not exist, with a K in the trillions and a far too good AIC | The logarithm of a number just above 1 lost its digits in the twelfth place |
| BurrLab | Values very close together were said to have a Pareto floor | The limit of the search was read as a kind of data |
| BurrLab | At the Weibull limit the fit could differ a little from the Weibull it was said to equal | The search stops at the edge of its range |
| BurrLab | Standard errors were called impossible for values close together where they exist | The step used to work them out was wider than the data |
| BurrLab | The page of exact moments stopped the program after a fit to values near 0.0001, and could give a moment of 0 | The scale was rounded to 0.000 |
| BurrLab | How rare is this? refused the value it opened with when the data were above 10,000 | A fixed upper limit |
| BurrLab | "1 in N" gave 1 in 3 for a probability of 0.4 | N was rounded to a whole number |
| BurrLab | "K×C = 2.00" could stand beside a sentence for a value above 2 | Two decimals, however near the limit |
| BurrLab | Values such as 0.00015 read 0.0002 | A fixed number of decimals |
| BurrLab | C, K or S beyond the ends of Explore moved the wrong way at a step | The limit was applied to values that a fit had put beyond it |
| CentralLimit | A population size or a number of samples typed with decimals was cut to a whole number without a word | The decimals were dropped before the check |
| CentralLimit | A list that holds something that is not a number stopped the program | The check compared it with a number |
| CentralLimit | The box of an end bar gave only that bar's own range, though the bar also counts every mean beyond it | The bars stop at 4 standard errors from the mean |
| CentralLimit | The opening page said that the means form a bell, whatever n is; with a skewed population and n = 1 they do not | The words when n is large were missing |
| CentralLimit | On the square-root plot a large SD was drawn at the top edge | The scale ended 15% above the population's SD |
| CentralLimit | After a stopped run the page could read 201 of 200 samples | Single samples added later were not thought of |
| CentralLimit | What the two SDs divide by, and the most members of a run, were not named | No line said so |
| DNAMixLR | A locus that is impossible under both hypotheses gave a combined LR of 1.000, "about equal support for Hp and Hd", when there is no LR at all | A product of no loci was printed as 1 |
| DNAMixLR | Beside other loci, such a locus was left out of the combined LR without a word; dropping every locus by hand gave the same false 1.000 | Only loci dropped by hand were counted as left out |
| DNAMixLR | Numbers were changed without a word: 2.7 alleles was used as 2, allele number 1.5 as 1, and 1.5 unknown people as 1 | Decimals were cut off instead of refused |
| DNAMixLR | In the custom hypotheses a contributor who had not been typed was dropped without a word | The answer was set to no instead of refused |
| DNAMixLR | The probabilities shown did not give the LR shown: 1/0.018 is 55.6, but the page said 56.793 | They were rounded to three decimals; they now have the digits the sum needs |
| DNAMixLR | A frequency of 0.1081 stood as 0.108 in the formula, and an allele named 14.35 as 14.3 or 14.4 | Fixed numbers of decimals |
| DataLoad | Values that lie close together all read alike: 1000.001 and 1000.009 both read 1,000, and so did every mark of the axis | Numbers of 1,000 or more kept one decimal only |
| DataLoad | Very large and very small numbers were cut at the edge of their place | They were written with up to 12 digits |
| DataLoad | Column 1.5 was taken as column 2 without a word | The number was rounded before it was checked |
| DataLoad | Loading a matrix of blank cells emptied the lists | Nothing checked that there was a value to load |
| DataLoad | Two groups numbered 1.23456 and 1.23457 had the same name on the screen | The group number was shown with four figures |
| DiceLab | The page of many dice said that more rolls catch more loaded dice; with 7 rolls fewer are caught than with 6 | Whole-number counts make the test jump when there are few rolls; the sentence now speaks of 20 rolls or more |
| DiceLab | Help said that a fair die gives a p-value below 0.05 only 1 time in 20; it is about 1 in 20 | The exact rate is 4.3% to 5.1% |
| DiceLab | Stopping early and the reason for the limit of 1,000 rolls were not explained | No line said so |
| EpiStats | A stratum without an odds ratio showed "OR = 999.000" | One page still used the old code for "undefined" |
| EpiStats | A number needed to treat of exactly 6 was rounded up to 7 | Rounding in the twelfth digit, then rounding up |
| EpiStats | A table with an empty row or column gave chi-square 0 and p = 1; nothing can be tested there | 0 divided by 0 was stored as 0 |
| EpiStats | A risk ratio or difference could have an interval with two equal ends | A standard error of 0 was not thought of |
| EpiStats | A kappa of exactly 0.20, 0.40, 0.60 or 0.80 got another word than the help page gives | Two lists of limits did not agree at the edges |
| EpiStats | A very small p read 0.00000 | A fixed number of decimals |
| EpiStats | Counts of 100,000 and very large ratios lost their last digits at the edge of their places | The places were measured for ordinary numbers |
| EpiStats | A person-time of 2.25 was shown rounded, and "protective effect" stood for a lower risk (wording) | Text written for the usual case |
| FDAES | The forest plot said that the methods share root transparency, which is false when the methods are Willems and Liversidge | One reason was written for every pool |
| FDAES | A length of 9.004 mm was shown as "9.00 mm, > 9.0" | Typed lengths were shown with two decimals only |
| FDAES | The threshold line could be moved past 110 years with the Right key or a finger | Only a typed threshold was checked |
| FDAES | A typed threshold of 18.25 became 18.3, and a score of 0.5004 was used, without a word | The rounding was not announced, and the check on scores was too loose |
| FDAES | A student could not get the table's probability from the mean shown: 1.1% from 15.4 years, where the table said 0.9% | The mean had one decimal; it now has two, and the table says that it uses the unrounded numbers |
| FDAES | The pages did not say that 95% means 2 SD, that no prior age is used, or whose choice the cut-points are | These rules were known to the author only |
| FinanceLab | An amount with more than two decimals was shown rounded and used as typed | Classic 12C did not ask for whole cents |
| FinanceLab | An answer of exactly half a cent lost its cents: -100.625 read -101 | The cents were dropped when the last one could not be decided |
| FinanceLab | The page spoke of a smaller last payment when there was no payment at all | The sentence was written with a loan in mind |
| FinanceLab | Tiny rates and amounts read 0.00 with a sentence about money received or paid | A fixed number of decimals |
| FinanceLab | A profit of exactly 0 read "?" and, on the chart, a loss of 1.00002E-10; a slope of exactly 0 read "?" | Rounding in the 12th digit was not taken as 0 |
| FinanceLab | CORR read 1.00 when it was 0.999993 | Rounded up |
| FinanceLab | With two pairs the best fit was chosen by the 12th digit | Equal values were compared without room for rounding |
| FinanceLab | With every y the same, the page said that no model can be fitted, though a level line can | No CORR was taken as no fit |
| FinanceLab | Bonds called a price a premium or a discount against the call value, while help measured from 100 | Two meanings of the words |
| FinanceLab | A typed bond price, the payments in each bar and the year shown could change without a word | They were fitted to the new numbers silently |
| FinanceLab | TOTAL disappeared from the cash flows page when the numbers were long | No place was kept for it |
| FinanceLab | With a price below cost the page said that each unit earns -2.00 | The sentence was written with a gain in mind |
| FitCheck | Samples of small values lost their digits: an SD of 0.0002 read 0.000, and all bins were labeled 0 | A fixed number of decimals was used whatever the size of the numbers |
| FitCheck | Arithmetic shown on a page did not give the answer beside it: (339 - 688.2)/11.99 is not -29.11 | The two numbers were rounded too far |
| FitCheck | A p of 0.04996 read 0.0500 beside the word reject | Four decimals hid which side of 0.05 it lies on |
| FitCheck | The page said 20% of the cells beside a broken rule of at most 20%; it was 20.4% | The percentage was rounded to a whole number |
| FitCheck | After a fit that was refused, the words of the last fit changed | The new entry was stored before it was checked |
| FitCheck | With the finger on the plot, the proportion shown belonged to a slightly different x | x was rounded after the proportion had been read |
| FitCheck | All marks of an axis read 1E6 for values such as 1,000,001 and 1,000,002 | Large numbers were shortened even when they differed only in the last digit |
| FitCheck | Counts of 10,000 or more were cut at the axis and in the table | The room was made for four digits |
| FitCheck | A probability just below 1 read 1.0000 | It was rounded to four decimals like any other number |
| FitCheck | The page said that points on a plot bend a certain way; they tend to | A tendency was written as a rule |
| Norm3 | The title rounded the mean and SD so far that the z on the screen did not follow from them (an SD of 0.4096 read 0.410) | The title always had three decimals |
| Norm3 | A far tail read 0.0000 or 1.0000, and no normal probability is 0 or 1 | It was rounded to four decimals like any other number |
| Norm3 | Half the area on the S-curve could show x as "> -0.01" where it is 0 | The inverse left a trace of rounding |
| Norm3 | Very long numbers ran off the screen | Numbers of up to 50 digits were taken; the limits are now 1E12 and 1,000,000 SDs from the mean, and the refusal says so |
| RankLab | A p of 0.049996 read 0.0500 beside "p < 0.05" | p was rounded to four decimals also at the border |
| RankLab | 0.00001 read 0, and a typed median of 0.123456 read 0.1235 | Four decimals for every number, however small |
| RankLab | In the runs test two kinds such as 0.12345 and 0.12346 had one name | Names were cut to four decimals |
| RankLab | Near 100,000,000 the runs test could leave out a value as equal to the median when it was not | The sum of the two middle values needs 13 digits |
| RankLab | Axis numbers of 10,000 and more were cut, so 20,000 read 20,00 | The margin was made for four digits |
| RankLab | Values that differ only in the ninth digit made a picture draw without end | The step of the axis was too small for 12 digits |
| RankLab | More than 10,000 values in the groups stopped the program | A list on the Prime holds 10,000; it is refused with a sentence now |
| RankLab | A range from -5 to 0 read -5-0 | A dash between two numbers |
| RegressLab | A slope that is exactly 0 was printed as a tiny number such as 2.530E-12, with a test beside it | Rounding in the last of 12 digits was printed as if it were a result |
| RegressLab | With y near 1,000,000 a perfect straight line was tested as if it had scatter, and other fits could be off in the fourth digit | The mean of y was carried through the fit and used up the digits |
| RegressLab | A 95% band could print two equal ends, 100.0 to 100.0 | Four digits were kept however narrow the band was |
| RegressLab | y less the fitted value, as shown, did not give the residual shown (90.00 less 90.00 beside 0.0002) | Each number was rounded without regard to the difference |
| RegressLab | A typed x for the marker was rounded without a word, and at the edges the fit belonged to another x than the one shown | The marker moved in steps of one pixel, also for typed numbers |
| RegressLab | All marks of an axis could read 1E6 | Large numbers were shortened to three digits even when they differed in the seventh |
| RegressLab | The page said that x has too few different values for x = 1, 2, 3, 4, 5, 1000 | The same refusal also comes when values lie too close together for 12 digits |
| RegressLab | Help said that adding a term always raises R squared; it never lowers it | A term with a coefficient of 0 was not thought of |
| ResampLab | Equal values such as 1/3, seven times, were tested as if they differed, and some runs did not end | Rounding in the last of 12 digits was taken for a spread |
| ResampLab | A BCa interval was shown that was made only of rounding | The same: leave-one-out values that were equal but for the last digit |
| ResampLab | A page stopped by Esc said that every leave-one-out value is equal | Stopped and equal were treated alike |
| ResampLab | One value alone was given s = 0.0 | There is no s for one value |
| ResampLab | A tap on tied values named one group only, and a tap on a stack did not count all of it | Only the first value found was told |
| ResampLab | Values beyond 100,000,000 were cut on the page | The page has no room for them; they are refused now |
| ResampLab | The bars at the two ends hold everything further out and did not say so | The label gave only the bar's own range |
| ResampLab | The median of values near 100,000,000 could be off in the last digit | The sum of the two middle values needs 13 digits |
| ScatterLab | A word or a list among the numbers of C1 or C2 stopped the program | The numbers were compared before anyone asked whether they were numbers |
| ScatterLab | When C1 and C2 had different lengths, the end of the longer one was left out without a word | The shorter length was taken silently |
| ScatterLab | SSE read 0.00 for data of about 0.0001, though the points were not on the line | Two decimals were kept for every small number |
| ScatterLab | r read 1.000 for points that are not on a line | Rounded up |
| ScatterLab | A selected point was shown rounded beside a residual worked out from the full numbers | The number of decimals followed the plot's grid, not the point |
| ScatterLab | "Low leverage: little pull" stood beside points with more leverage than the average | There were only two words, high and low |
| ScatterLab | "The line barely moves" stood beside a point near the mean, also with 4 points, where the line follows a quarter of its move | The sentence was written with many points in mind |
| ScatterLab | With every y equal the text left in Home gave r = 0.0000; r does not exist there | 0 was used as a stand-in |
| ScatterLab | Guess showed a least-squares number after so many points were deleted that no line was left | The note did not ask whether there was still a line |
| StatDist | A count that cannot happen was moved to the nearest one, and the answer belonged to another question: 25 to 30 successes in 20 trials was answered as exactly 20 | The number was pushed back inside the range without a word |
| StatDist | The variance of a Burr distribution with large shapes was wrong in the fifth digit: 147.1242 for 147.1212 | Two nearly equal numbers were subtracted, and the first digits cancelled; only the digits that are right are shown now |
| StatDist | The height of the curve at the edge of its range read 0 where it is 0.5, or infinite (chi-square with 2 or 1 degrees of freedom at 0) | Every edge was given a height of 0 |
| StatDist | An x with more than four decimals was rounded on the screen beside the probability of the number typed (3.10015 read 3.1002) | The label had room for four decimals only |
| StatDist | A probability in a far tail read 0.000000 though it is not 0 | It was rounded to six decimals like any other number |
| StatDist | -0.5 typed for a count was taken as 0 | The fraction was cut off toward 0; it is now rounded down, said in a box, and refused |
| StatDist | Two ends typed the wrong way round were swapped without a word | The program put them in order and did not say so |
| StatDist | With large shapes the sixth decimal of a Gamma, Beta or F probability, and the seventh figure of a Gompertz or LogNormal variance, could be one off | Large numbers that nearly cancel use up some of the calculator's 12 digits |
| StatDist | The page could call a bar "the red bar" when it was not on the plot | The words were always the same |
| StatDist | Degrees of freedom of 6,000 were refused with a limit of 5,000; the limit is 1,000 | A sentence was left from an older version |
| StatDist | "Working ..." stayed on the screen behind the next form | Nothing wiped it off |
| StudRange | Without Python, the p-value for more than 10 means could be wrong in the fourth decimal: 0.00012 for a true 0.00001 | The grid was too coarse; it is finer there now |
| StudRange | A df typed with decimals was cut to a whole number without a word | The decimals were dropped after the check |
| StudRange | A small MSE and a small HSD were printed as 0.0000 | Four decimals, whatever the size |
| StudRange | The yardstick could print a difference that looked smaller than the HSD beside the word significant | Three decimals beside four |
| StudRange | Alpha was shown rounded, and the plot also used it rounded | Three or four decimals only |
| StudRange | Duncan's rule was written with an n that the page does not have | It is the number of means spanned |
| StudRange | The warning about the slower engine did not say how large a miss can be, and did not come for 11 to 40 means | Its size had not been measured |
| TTestLabG | Seven equal values such as 1/3 could give a t of about 400,000,000,000 | Rounding in the last of 12 digits was taken for a spread |
| TTestLabG | A typed N of 10.5 was used as 10 without a word | The number was cut to a whole one instead of being refused |
| TTestLabG | "Pooled or separate?" said that only df differs; t crit and p differ too | The sentence was written with df alone in mind |
| TTestLabG | With an alpha of 0.0005, "p < 0.001" stood beside "RETAIN" and did not show why | The digits of p stopped at 0.001 |
| TTestLabG | A t beyond the end of the picture was marked at its edge as if it lay there | The mark was moved to the edge with no word |
| TTestLabG | A claimed proportion with more than 5 decimals was shown rounded, so the products on step 2 did not check | Nothing said that the program uses all the decimals |
| TTestLabG | Sums and means of very large scores were cut at the edge of their column | The column was made for shorter numbers |
| TTestLabG | Some refusals did not name the numbers that are allowed | The sentence said only what was wrong |
| TTestLab | Seven equal values such as 1/3 could give a t of about 400,000,000,000 | Rounding in the last of 12 digits was taken for a spread |
| TTestLab | A typed N of 10.5 was used as 10 without a word | The number was cut to a whole one instead of being refused |
| TTestLab | "Pooled or separate?" said that only df differs; t crit and p differ too | The sentence was written with df alone in mind |
| TTestLab | With an alpha of 0.0005, "p < 0.001" stood beside "RETAIN" and did not show why | The digits of p stopped at 0.001 |
| TTestLab | A t beyond the end of the picture was marked at its edge as if it lay there | The mark was moved to the edge with no word |
| TTestLab | A claimed proportion with more than 5 decimals was shown rounded, so the products on step 2 did not check | Nothing said that the program uses all the decimals |
| TTestLab | Sums and means of very large scores were cut at the edge of their column | The column was made for shorter numbers |
| TTestLab | Some refusals did not name the numbers that are allowed | The sentence said only what was wrong |
| TankLab | Help said that the largest number seen is almost always below N; with 10 tanks and 5 captured it is N half of the time | Only large factories were thought of |
| TankLab | A guess or estimate past the end of the number line was drawn at its end without a word, and so was an error above 50% on the page of rounds | The scale stops at the largest N allowed |
| TankLab | The rounding of points and the divisor of the SD were not named | No line said so |
| TestChooser | In three quiz cases a second right answer was praised with the reason for the first one, for example "interval" beside a rank test | The page had one reason for each case, whatever was answered |
| TestChooser | The quiz did not say that some cases accept two tests, or where its marks come from (wording) | The choices were known only to the program |
| GoldbachLab | The number expected had too few digits to give the ratio shown beside it | It was rounded to one decimal, whatever its size |
| GoldbachLab | The smallest ratio of the comet from 4 to 5,000 read 0.71; it is 0.72 | The expected numbers are read off a table between 41 points, and the table was a little too coarse |
| PerfectNumberLab | "2.000 times n" stood beside a number that is not perfect, such as 8,192 | A ratio just under 2 rounds to 2.000 |
| PerfectNumberLab | A touch key lost its last letter on the calculator: "Pattern" | The word was wider than the key |
| PrimeRaceLab | With Zoom a red line ran through the label "3s ahead by 4" | The label has one place for all views |
| PrimeRaceLab | Neighbor Pairs gave a p for N = 100 without saying that it is only rough | No test for small expected counts |
| PrimeRaceLab | Neighbor Pairs said "a prime and the next one" and did not say that 2 and 5 are left out | No line said so |
| PrimeSpiralLab | A formula with large answers got fewer values than were asked for, without a word | The number was cut to keep every answer below 100,000,000, and only the title showed it |
| PrimeSpiralLab | The number expected had too few digits to give the ratio shown beside it | It was rounded to one decimal, whatever its size |
| PrimeSpiralLab | The formula of 1923 could predict 15.9 primes among 10 values with no comment | It is meant for many values, and nothing said so |
| PrimeSpiralLab | A touch key lost its last letter on the calculator: "Formula" | The word was wider than the key |
| TwinPrimeLab | The number predicted had too few digits to give the ratio shown beside it | It was rounded to one decimal, whatever its size |
| TwinPrimeLab | For a small N the page named one most common gap when two were equally common | The first of the largest counts was taken |
| Blackjack | The table and three pages said that the house keeps 1.09% of every chip bet; it is 1.09% of the first bets, and the count of chips bet left out the second bet of a double | The strategy's value is worked out for each hand, not for each chip |
| Blackjack | With half a chip left the note said that no chips were left | The note was written for 0 chips |
| Blackjack | Help did not say what it costs to have no chips for a double (2.42% in place of 1.09%), how the other two strategies play, or how the interval is made | No line said so |
| Blackjack | Help said that about 95 runs in 100 hold the expected net; with few players it is 93 | The usual 95% needs many players |
| Keno | The pay table called the return the sum of its column, but the rounded numbers of the column can add up to 0.0001 more or less | The sum is taken before rounding, and the page now says so |
| Keno | Help named only one of the three limits that decide where the chart stops, and not the gray bars or how the interval is made | No line said so |
| Roulette | Help said that every bet loses 2.70% of its stake; on the American wheel it is 5.26% | The sentence was written for one wheel |
| Roulette | The page of many players said that over thousands of spins the edge wins; on one number 32% of players are still ahead after 10,000 spins | A bet on one number spreads the players far more |
| Roulette | The right end of the chart could read +11 where 10 is the most that can be won | It was the edge of a bar |
| Roulette | Help gave the degrees of freedom and the long run for one wheel only, and no reason for the rough guide | No line said so |

## Choices that wait for Roger

They are in `../standard/RESULTS.md`, each with what the program does now and suggested words. Nothing was changed on them.

## What was run

- `python3 verify/standard/run_all.py`: 57 tests, 4,250 checks, 0 failed (`run_all_output.txt`). The tests of round 105 run on the new versions too; where wording changed on purpose, they look for the new words.
- `build.py` builds the 26 programs from commit e6c783d with `patch/*.diff` and compares: 0 different. `fix_labs.py` builds the five Labs from the same commit by exact, counted replacements.
- `tools/fleet_names_v2.py`: no routine or exported name shared between two of the 90 files.
- A sample of the mended numbers was worked out again in R by a separate script: AnovaLab's F, BurrLab's variance, StudRange's p, BayesTree's limit, EpiStats's NNT, the chi-square density, DNAMixLR's and FDAES's worked examples. All agree.

## The program index links

`program-index/` links the text of each program on GitHub by the name that the Loader still carries. When rounds 104 and 105 were merged, 23 of those names left `main` and their links stopped working. `tools/make_site_pages_v1.py` now links such a program at the last commit that has it, so each link opens the very version that the Loader installs. When the Loader is rebuilt, the page goes back to `main` by itself.

## What was not run

- Check, the Virtual Calculator, a G1 or a G2.
- The parts in CAS and MicroPython (StudRange's faster engine, FitCheck's and BurrLab's exact parts), which the runner cannot do.
- A person has not checked the results line by line. The reading and testing were done by an AI assistant.
