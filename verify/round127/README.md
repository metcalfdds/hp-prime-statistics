# Round 127 (22 and 23 December 2026): the small faults of the check, mended in 38 programs

The check of all 91 programs on the Virtual Calculator (rounds 124 to 126) also left a list of small faults: a line cut at the edge, a label on a curve, a sentence that was not true in one case, a number that did not fit the two numbers beside it. Most are about words, labels and edges; a few gave a wrong number, or none, in one special case. This round mends them, in 28 of the Statisticles and extras, five of the Math Labs, and the five parts of CipherLab.

| Program | How it is now |
|---|---|
| AgreeLab beta ver05 | "pe" and "po" under the bar no longer lie on each other when both are near 1; the number of a category with a negative kappa stands above the zero line and not inside its bar; Clear the table takes the names of the example's raters and categories away with its counts; the line "magenta = trend" stands only when there is a trend line; and the three lines under the null curve stand further apart. |
| BayesLab beta ver04 | While cases were added one at a time, which is what the opening page asks for, the sentence that says what the picture means never showed. It now stands there after each case: "+1 success: with 95% probability p is ... to ... (shaded)." |
| BiNorm3D beta ver05 | The sentence under the slice left the signs out: with a negative rho it said "average y only 1.13" under a top at y = -1.13. It now gives both numbers with their signs. And a line of help page 3 lost its full stop at the edge. |
| BurrLab beta ver08 | The red line of "How rare is this?" no longer runs through its own label: near the right edge the label stands on the line's other side. |
| CheckLab beta ver03 | A p-value that four decimals would show as 0.0500 has as many decimals as it takes to see on which side of 0.05 it lies ("0.05004"); and help page 3 names the magenta line, which is not the last one of the page. |
| ChiTable beta ver04 | A negative ad - bc is written in brackets before it is squared; page 3 calls V large "in this sample" when the test does not reject, as page 5 does; the page with a tenth of the data no longer speaks of the same percentages when rounding has changed them; and a line of help page 8 lost its full stop at the edge. |
| CICatcher beta ver04 | For a proportion the line under the chart says what each of the three intervals does with the level (Wald often catches fewer, Exact never fewer, Wilson about so many on average); with a large n the tiles for yes and no can be told apart; a line that just misses has as many decimals as it takes to see it; and help page 4 no longer tears "87.6 %" apart. |
| ConfoundLab beta ver04 | With Hold on, the three lines keep their ends while a finger drags a slider (they went a little longer and came back when the finger lifted). |
| DescribeLab beta ver04 | Under the histogram a boundary's label was left out though there was room for it (13.5 between 11.5 and 15.5); s corrected for grouping (Sheppard) is right to its last digit, and so is the interquartile range, because the lines of their work take one decimal more when rounding would change that digit; and the title of page 1 no longer says "Table: Table C2, C3". |
| DrugSampLab beta ver04 | The green line of the Tables page says "N = 1,000 needs 28" (it read "N = 1,000 28", like one number); the Weight page names the orange bar and the red line only when they are drawn; a posterior with a comma for thousands reads "Beta(6,753 and 3)"; and help page 3 says "Bayesian page" where it said "this page". And when every bar of the hypergeometric plot lies far out in the tail, the plot says so; its axis had labels of 200 zeros, cut at the edge. |
| FieldLab beta ver03 | After Delete the note says that the letters after the charge that went have moved up; a letter beside a disc stands on a white ground, so that it can be read on field lines; and Help in the menu opens at the page about the screen, as the touch key does. |
| FitCheck beta ver08 | Under the bars of the chi-square on bins the number of a cell is called what it is, the middle of the bin (merged bins say "middles" since beta ver07). |
| GraphLab beta ver03 | Right after Worst or Honest the note took the place of the sentence that says what the axis does to the bars. The note says both now. |
| HotSpotLab beta ver04 | "The red square is the busiest one" was not true when several squares shared the highest count, which happens in two random maps of five. All of them now have the red edge, and the line says how many. With seed 0 the note no longer speaks of a new seed. |
| Keno beta ver05 | The numbers under the ends of the chart are nets that a player can have ("-51" stood there for 50 games). |
| LorenzLab beta ver04 | The first line of help page 3 was one pixel too long. |
| NetLab beta ver05 | Two message boxes needed six lines and the calculator shows five, so what to do next was cut off; and Help in the menu opens at the page about the screen, as the touch key does. |
| OCLab beta ver04 | Find n says "β < 0.0001", not "β = < 0.0001"; and the last help page no longer offers a next one. |
| RateLab beta ver04 | After Settings with seed 0, which means no seed, the note no longer speaks of a new seed. |
| RiskLab beta ver04 | On the page of the fitted curve the red line of a predictor with few values, such as 0 and 1, starts at a value that occurs, and Left and Right go from one such value to the next (it stood at -0.06, 0.94 and 1.06, never at 0 or 1). While Rossi's data are fitted, the page says "6 steps and a last look", as the table does after it. |
| RRLab beta ver04 | With a true proportion of 100% the page said "about 100% have the trait" and, below it, "Nobody can tell why a person said yes". It now says that a yes hides nothing when all have the trait. With seed 0 the note no longer speaks of a new seed. |
| RTMLab beta ver04 | After Settings with seed 0, which means no seed, the note no longer speaks of a new seed. |
| SampDist beta ver04 | Under Compare sample sizes the three probabilities belong to the x that is shown (they belonged to the x before it was rounded); and with n = 1 the last picture says that the two curves are the same, where it spoke of a gray one that nobody could see. |
| SampleLab beta ver04 | "Off by" is now the difference of the two means as they stand on the page (4.54 and 4.36 gave +0.19). |
| SeriesLab beta ver04 | "Change" is now the average after less the average before as they stand on the page (98.7 and 108.7 gave +10.1). With seed 0 the note no longer speaks of a new seed. |
| SurvLab beta ver04 | In the life table's plot the tallest bar covered the feet of the line above it; the sentence under the table says that its percentage is an estimate when people left the study before the end; one person still followed "counts", not "count"; and on the median page a tap on the plot speaks of the bars only when there are bars. |
| TrendTest beta ver05 | With very large tables: the numbers on the axis of the OR plot keep clear of each other; the last score under a plot stays on the screen; an odds ratio from 10,000,000 up is shown as 1.2E9, one from 100,000 up without decimals; and two long lines (Pearson = trend + departure, and an exact fraction) are whole. Scores that stand close together (1, 2 and 1,000) are no longer written on each other under the plots. |
| TrussLab beta ver03 | Beside the plot stand the largest pull and the largest push of the picked bar, each at its own height (both numbers were the larger of the two); and the forces of the two supports add up to the load in every place (28.13 and 21.88 made 50.01). |
| CipherLab1_Claude 1.05 | Homophonic Code, codes of your own: the divide key makes a fraction in the form, so "15 03 / 24" came in as "15 (03/24)" and lost two letters. A dot or a / now ends a word wherever it stands. Weigh the Evidence keeps the word "decibans" whole when letters are taken back; the Enigma touch keys Message and Machine, too wide for their keys, are Text and Lamps; and Slide says "moved back 1 place". |
| CipherLab2_Claude 1.07 | A small lock: when the program itself has to choose m, it takes 65, but 64 when one prime is 13. 65 is 5 x 13, and an m that shares a factor with n never comes round to 1. |
| CipherLab3_Claude 1.04 | A small key, Rho: under a walk with a tail of 0 the words no longer promise a tail. |
| CipherLab4_Claude 1.05 | The Birthday Surprise with 80 people said "fill more" for the interval, but only 1 room in 11,700 has no shared day, and the interval needs 10 of them; the page says that now. Sign It: Up and Down move the message and the signature when they are longer than their boxes; the small arrow for "more below" stands in the margin and not on the last letter. |
| CipherLab5_Claude 1.04 | How Much Damage with a code of version 20: from the second run on, Python ran out of memory and the chart came back with "0 patches" and no reason. The lists are made in their full size now, once, and if Python still ends early the Lab says so. Its random numbers start from PPL's RANDOM and the clock. Digits lists all eight parts; Up and Down move the boxes that hold more than they show; the touch key Numbers, too wide for its key, is called Stats. |
| FirstDigitLab_Claude 1.04 | An empty D1 is filled in the Statistics 1Var app, and the box says so now (it named the List Editor, which holds L0 to L9 only). |
| LogicLab_Claude 1.04 | With many rows, the list of rows beside a table stops after some and says how many more there are (it ran into the line below it). A typed line that was refused still says why after Help and Back. Venn: Syllogisms with two Some premises writes x? for the first and y? for the second. |
| PiDigitsLab_Claude 1.03 | Random Walk: the verdict is whole with 10,000 digits too (its end ran off the screen); where a walk ends where it began, the green square is seen round the red one. |
| PvsNPLab_Claude 1.02 | Watch the Search: after a match, Enter and the Right key go on with the search (they started it over from group 0). |
| TwinPrimeLab_Claude 1.04 | Number Grid from 10,001 on: the columns are shaded in turn, so that a row of five-digit numbers no longer reads like one long number, and the last digits are whole. |

## Seen on the Virtual Calculator

All 38 new versions were put on Virtual Calculators that held nothing else, and each passes the Check of the program editor ("No errors in the program"). The changed screens were then brought up with the presses that had shown the faults, and looked at one by one. Two changes were not seen there, and only the saved tests vouch for them: CICatcher's extra decimals for a line that just misses, and RiskLab's line "6 steps and a last look", which stands only while Rossi's data are fitted, too short a time on a PC to be filmed.

That look found one more fault, in TrendTest: the scores 1, 2 and 1,000 lay on each other under both plots. It is mended in the same beta ver05, with a saved test that fails on the version before the repair, and the new file was Checked and looked at again.

Not tried on a G1 or a G2.

## Left as it is, on purpose

- DrugSampLab: the caption of the binomial page rubs out a small piece of both curves; the hypergeometric page with n = 1 has a scale up to 1.5. ChiTable: the corner table stands over a tall bar of Fisher's plot. CICatcher: the feet of the letters p and g touch the panel's edge in the closed form. SampDist: the red line can cross a letter of the population's label.
- AgreeLab: when every subject has the same mean, the dot of an ICC of -1 touches the words "no F-interval", and the line at 0 runs through them.
- LogicLab and EpiStats: the box that the calculator itself shows when a program ends. EpiStats: two specks under the box of worked arithmetic, and the box of Fisher's test when a = 2.
- LorenzLab: a tap on the exact middle starts a path that runs straight down. PvsNPLab: fifteen numbers of three digits fill their boxes from edge to edge. RRLab: the page Many speaks of green and orange lines also when all agree. PrimeSpiralLab: a help line about the 1923 formula.
- StudRange: the last decimals at 1 to 3 degrees of freedom. TrendTest: after a wrong total the form for the cases comes back first.

## Files

`fix_<Program>.py` builds each new version from the one before it with counted replacements (they use `pk.py`). `make_notes.py` and `make_lab_notes.py` write the change notes: `docs/changes/` for the Statisticles and extras, `extras/games/` for Keno, and the `_notes.txt` file beside each Math Lab and each part of CipherLab. The starter pack, the Math Labs' and CipherLab's zips and the Prime Loader still hold the versions before these; they take the new ones at the next build. Until then `tools/current_check_v3.py` reports two failures, C3 and C4, which say just that.

Saved tests: 122 tests, 10079 checks passed, 0 failed
