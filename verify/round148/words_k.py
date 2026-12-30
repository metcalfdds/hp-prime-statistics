"""words_k.py: the first activities that a program wraps itself or sets with its own helper (the others are in first.py), and the last short forms
on the main pages, found when every program's opening page was followed step by step."""
W = {}


def add(name, *L): W.setdefault(name, []).extend(L)


add('BurrLab', ('Choose Explore the Burr XII. Change one shape setting and watch the right tail.', 'Choose Explore the Burr XII. Drag on the plot to change the shape setting C, and watch the right tail.'),
    ('buProgT + "  (press Esc to stop)"', 'buProgT + ".  Press Esc to stop."'), ('"tap to set C, K"', '"Tap to set C, K."'))
add('ResampLab', ('Use the mock-jury example and tap Once, then x1000.', 'Choose Load a preset, and then MockJury: Unattr. v Beaut. Tap the Once button, and then tap x1000.'))
add('CentralLimit', ('"Try a mean wait of 5 minutes."', '"Tap OK to keep the mean wait of 5 minutes."'), ('"curve off: tap here"', '"Tap here for the curve."'))
add('GaltonBoard', ('"Drop balls through the pegs."', '"Tap Drop to drop one ball, or tap ×100 to drop 100 balls."'), ('"pouring: n = " + poN + ", lift your finger = stop"', '"Pouring: n = " + poN + ".  Lift your finger to stop."'),
    ('"pouring: n = "', '"Pouring: n = "'), ('gbMsg := "dropping "', 'gbMsg := "Dropping "'), ('", the last balls are landing"', '".  The last balls are landing."'))
add('Sudoku', ('"Tap an empty square and select a digit. Try to give each", "row, column and 3-by-3 box one copy of every digit", "from 1 to 9."',
               '"Tap an empty square, and then tap a digit on the pad at", "the right. Try to give each row, column and 3-by-3 box", "one copy of every digit from 1 to 9."'))
add('BayesTree', ('"exact: tap here"', '"Tap here for more."'), ('"Tap for exact."', '"Tap for fractions."', 2), ('"exact: on lift"', '"Lift for fractions."'))
add('CICatcher', ('"no intervals yet: tap +1, +10 or +50"', '"No intervals yet.  Tap +1, +10 or +50 to draw samples."'), ('"the first sample ..."', '"Drawing the first sample ..."'))
add('ChiTable', ('"drag a solid bar"', '"Drag a solid bar."'), ('CHAR(8592) + " drag " + CHAR(8594)', '"Drag this line."'))
add('EpiStats', ('TEXTOUT_P("tap me", G1, 222, y + 2, 1, esORNG, 36)', 'TEXTOUT_P("Tap here", G1, 222, y + 2, 1, esORNG, 42)', 3))
add('FitCheck', ('" E < 5: tap Merge"', '" E < 5.  Tap Merge."'), ('";  tap a bar for P(X = k)"', '".  Tap a bar for P(X = k)."'))
add('FieldLab', ('"Drag a charge.  Tap one to pick it.  Tap empty space for the probe."', '"Drag a charge to move it.  Tap an empty place for the probe."'))
add('DamagesLab', ('djRt("Up or down arrow key"', 'djRt("Press the up or down arrow key."'), ('djRt("Left or right arrow key"', 'djRt("Press the left or right arrow key."'))
add('MatchLab', ('mkRt("Up or down arrow key"', 'mkRt("Press the up or down arrow key."'), ('mkRt("Left or right arrow key"', 'mkRt("Press the left or right arrow key."'))
add('EyewitnessLab', ('eyRt("Up or down arrow key"', 'eyRt("Press the up or down arrow key."'), ('eyRt("Left or right arrow"', 'eyRt("Left or right arrow key"'))
add('DisparityLab', ('"Tap a check for details"', '"Tap a check to see its details."'))
add('FinanceLab', ('"so the last payment is smaller (press Enter, item 6)."', '"so the last payment is smaller.  Press Enter to work it out."'))
add('NetLab', ('nwTtl + ": tap what is known"', 'nwTtl + ".  Tap what is known."'))
add('RegressLab', ('"out of the model: tap to put it in"', '"Not in the model.  Tap it to put it in."'))
add('RankLab', ('"tap the plot to read a probability"', '"Tap the plot to read a probability."'))
add('TestChooser', ('"Tap: go up"', '"Tap to go up."'))

# the help lines of the forms (the line at the bottom that says what to type) and the refusals that were written as a formula
add('BayesTree', ('"P(D+), in (0,1)", "P(T+|D+)", "P(T−|D−)"', '"Proportion with the condition, 0 to 1", "Sensitivity: P(T+|D+), from 0 to 1", "Specificity: P(T−|D−), from 0 to 1"'),
    ('"true positives", "false negatives", "false positives", "true negatives"', '"How many true positives", "How many false negatives", "How many false positives", "How many true negatives"'),
    ('"P(T+|D+) of test 2", "P(T−|D−) of test 2"', '"Sensitivity of test 2, from 0 to 1", "Specificity of test 2, from 0 to 1"'))
add('EpiStats', ('"Cases among exposed", "Cases among unexposed"', '"How many of the exposed are cases", "How many of the unexposed are cases"'), ('"Total exposed", "Total unexposed"', '"How many are exposed, in all", "How many are unexposed, in all"'),
    ('"Cases exposed", "Cases unexposed"', '"How many cases among the exposed", "How many cases among the unexposed"'),
    ('"Error: All values must be ≥ 0"', '"Each count must be 0 or more."'), ('"Error: Values must be ≥ 0"', '"Each count must be 0 or more."', 2), ('"Error: Table cannot be empty"', '"The table is empty.  Type at least one count above 0."', 3),
    ('"Error: Person-time cannot be zero"', '"The person-time must be greater than 0."'), ('"Error: Strata cannot be empty"', '"Each stratum needs at least one person."'), ('"Error: Proportions must be between 0 and 1"', '"Each proportion must be between 0 and 1."'),
    ('"Error: Proportions must differ"', '"The two proportions must be different."'), ('"Error: Difference must be non-zero"', '"The difference must not be 0."'))
add('DNAMixLR', ('"1 = yes, 0 = no"', '"Type 1 for yes or 0 for no"', 6), ('"Typed persons (1 = yes, 0 = no)"', '"Typed persons: 1 for yes, 0 for no"'))
add('StudRange', ('"k from 2 to 20"', '"How many group means, from 2 to 20"'))
add('ResampLab', ('"0.5 to 0.999 (0.95 = 95%)"', '"From 0.5 to 0.999; 0.95 means 95%"'), ('between 0.5 and 0.999 (0.95 = 95%)."', 'from 0.5 to 0.999, where 0.95 means 95%."'))
add('PhotoGramLab', ('"The other point, far from the first", "Its row"', '"The other point, far from the first", "The row of the other point"', 2))
_e = [('"Error: %s must be > 0"' % v, '"%s must be greater than 0."' % v.replace('Std Dev', 'The standard deviation'), n) for v, n in (('λ', 4), ('σ', 2), ('α', 2), ('x', 2), ('s', 2), ('k', 2), ('df', 2), ('b', 2), ('θ', 1), ('η', 1), ('β', 1), ('x_m', 1), ('scale', 1), ('df2', 1), ('df1', 1), ('a', 1), ('S', 1), ('K', 1), ('C', 1))]
add('StatDist', *_e, ('"Error: α and β must be > 0"', '"α and β must each be greater than 0."'), ('"Error: x must be ≥ 0"', '"x must be 0 or more."', 9), ('"Error: k must be ≥ 0"', '"k must be 0 or more."', 2), ('"Error: k must be ≥ 1"', '"k must be 1 or more."', 2),
    ('"Error: r must be ≥ 1"', '"r must be 1 or more."'), ('"Error: n must be ≥ 1"', '"n must be 1 or more."'), ('"Error: x must be ≥ x_m"', '"x must be x_m or more."'), ('"Error: b must be > a"', '"b must be greater than a."'), ('"Error: 0 < p < 1"', '"p must be between 0 and 1."', 3),
    ('"Error: 0 ≤ k ≤ n"', '"k must be from 0 to n."', 2), ('"Error: 1 ≤ n ≤ N"', '"n must be from 1 to N."'), ('"Error: 0 ≤ K ≤ N"', '"K must be from 0 to N."'), ('"Error: 0 ≤ x ≤ 1"', '"x must be from 0 to 1."'), ('"Error: N from 1 to 1,000"', '"N must be from 1 to 1,000."'),
    ('"Error: need min ≤ mode ≤ max, min < max"', '"The likeliest value must lie from the minimum to the maximum, and the minimum must be below the maximum."'),
    ('"Positives in N, 0 to N", "Drawn, 1 to N"', '"Positives among the N, from 0 to N", "How many are drawn, from 1 to N"', 2), ('"Positives drawn, 0 ≤ k ≤ n"', '"Positives among those drawn, 0 to n"'), ('"0.05 to 100 (mean needs α > 1)"', '"From 0.05 to 100; the mean needs α > 1"', 2))
add('GaltonBoard', ('"3 to 12 rows; the bins are 0 .. R right bounces"', '"How many rows of pegs, from 3 to 12"'))
add('PvsNPLab_Claude', ('"3 to 15 whole numbers, 1 to 999, as {3,34,4,12}"', '"Type 3 to 15 numbers, 1 to 999, as {3,34,4,12}"'))
add('BloodLab', ('"1 to 9,999 repeats a set. 0 starts a new one."', '"0 makes a new set; 1 to 9,999 repeats a set"'))
add('BurrLab', ('"0 = fresh numbers; 1 to 9,999 repeats a run"', '"0 makes new numbers; 1 to 9,999 repeats a run"'))
add('ResampLab', ('"0 = fresh; 1 to 9,999 repeats a run"', '"0 makes new numbers; 1 to 9,999 repeats a run"'))
add('SampleLab', ('"0 = new numbers each time, or 1 to 9,999"', '"0 makes new samples; 1 to 9,999 repeats them"'))
add('DNAMixLR', ('"0 = product rule; 0.01 usual; 0.03 conservative"', '"0 is the product rule, 0.01 usual, 0.03 cautious"'))
add('MatchLab', ('"0.0001 to 1,000,000. Below 1 points away."', '"From 0.0001 to 1,000,000; below 1 lowers odds"'))
add('CorrLab', ('"20 to 200; times points, to 6,000"', '"From 20 to 200; at most 6,000 points in all"'))
add('EpiStats', ('"Top-left (Exposed+/Outcome+)"', '"Exposed people with the outcome"'), ('"Top-right (Exposed+/Outcome-)"', '"Exposed people without the outcome"'), ('"Bottom-left (Exposed-/Outcome+)"', '"Unexposed people with the outcome"'), ('"Bottom-right (Exposed-/Outcome-)"', '"Unexposed people without the outcome"'),
    ('"a: Exposed AND has outcome"', '"Exposed people with the outcome"'), ('"b: Exposed AND no outcome"', '"Exposed people without the outcome"'), ('"c: Not exposed AND has outcome"', '"Unexposed people with the outcome"'), ('"d: Not exposed AND no outcome"', '"Unexposed people without the outcome"'),
    ('"Exp+/Case (this stratum)"', '"Exposed cases in this stratum"'), ('"Exp+/Control (this stratum)"', '"Exposed controls in this stratum"'), ('"Exp-/Case (this stratum)"', '"Unexposed cases in this stratum"'), ('"Exp-/Control (this stratum)"', '"Unexposed controls in this stratum"'),
    ('"TP: Disease+ & Test+"', '"People with the disease who test positive"'), ('"FP: Disease- & Test+"', '"People without the disease who test positive"'), ('"FN: Disease+ & Test-"', '"People with the disease who test negative"'), ('"TN: Disease- & Test-"', '"People without the disease who test negative"'))
add('CICatcher', ('"Whole, " + cqCm', '"A whole number, " + cqCm'), ('"0.50 to 0.999 (or 95 for 95 %)"', '"From 0.50 to 0.999, or type 95 for 95 %"'))
add('DNAMixLR', ('" = its place in the list, 0 = not there"', '" is its place in the list, 0 if not there"'))
add('FitCheck', ('"The success probability under " + fcH0 + ", 0 < p" + CHAR(8320) + " < 1"', '"The probability if " + fcH0 + " is true, between 0 and 1"'), ('"The proportion under " + fcH0 + ": 0 < p" + CHAR(8320) + " < 1"', '"The proportion if " + fcH0 + " is true, between 0 and 1"'))
add('StudRange', ('"df error, 1 to 1,000 (0 = ∞; PPL: 3+)"', '"Error df, 1 to 1,000, or type 0 for infinity"', 4), ('"df error, 1 to 1,000 (0 = auto: k(m-1))"', '"Error df, 1 to 1,000, or type 0 to use k(m-1)"'), ('"Number of means (2-20)"', '"Number of means, from 2 to 20"'),
    ('"Observed q, 0 to 60 (0 = none)"', '"Observed q, 0 to 60, or 0 for none"'), ('or 0 for auto: k(m-1)."', 'or 0 to use k(m-1)."'),
    ('"df below 3 is not supported: using df = 3."+CHAR(10)+"(PPL engine: MicroPython did not answer)"', '"This answer is for df = 3, because the calculator\'s Python did not start, and without it the program works from df = 3 up."', 4))
add('StatDist', ('"Above 0, at most 1,000 (any)"', '"Above 0, at most 1,000; decimals are allowed"', 4))
add('StatDist', ('"Error: Std Dev must be > 0"', '"The standard deviation must be greater than 0."'))
add('AnovaLab', ('"0.001 to 0.2, up to 4 decimals; 0.05 is usual"', '"From 0.001 to 0.2, 4 decimals; 0.05 is usual"'))
add('BayesLab', ('"0.0001 to 1,000, and at least mean/100,000"', '"From 0.0001 (or mean/100,000) to 1,000"', 2))
add('BenfordLab', ('"0 to 9,999; 0 gives new amounts every time"', '"From 0 to 9,999; 0 gives new amounts"'))
# help pages that named a place in the menu in the short form ("Menu, Settings: a seed.")
_sd = ('Menu, Settings: a seed.  A seed above 0 gives the same"', 'Choose Settings in the menu, and type a seed above 0, to get"')
add('ConfoundLab', _sd, ('"towns and the same people every time.  The people are made so"', '"the same towns and people every time.  The people are made so"'))
add('HotSpotLab', _sd, ('"dots every time."', '"the same dots every time."'))
add('MeasureLab', _sd, ('"shots and the same people every time."', '"the same shots and people every time."'))
add('RRLab', _sd, ('"people every time."', '"the same people every time."'))
add('RTMLab', _sd, ('"places every time."', '"the same places every time."'))
add('RateLab', _sd, ('"towns every time.  A rate above 1,200 is drawn at the top edge."', '"the same towns every time.  A rate over 1,200 is at the top edge."'))
add('SeriesLab', _sd, ('"counts every time."', '"the same counts every time."'))
add('CorrLab', ('"Menu, Settings: plots whose r runs from 0 to 1 only, or"', '"Choose Settings in the menu for plots whose r runs from 0 to"'), ('"from " + gqMn + "1 to 1; from 10 to 100 points in a plot; and a seed."', '"1 only, or from " + gqMn + "1 to 1, for 10 to 100 points, and for a seed."'))
add('CoinLab', ('"Settings, in Menu: how often the made-up list switches"', '"Choose Settings in the menu to set how often the made-up"'), ('"sides (7, 6 or 5 times in 10), and a seed from 0 to 9,999."', '"list switches sides (7, 6 or 5 times in 10), and a seed from"'),
    ('"A seed gives the same rounds every time, so that a class can"', '"0 to 9,999.  A seed gives the same rounds every time, so a"'), ('"play the same game; 0 gives new lists.  New settings start"', '"class can play the same game; 0 gives new lists.  New"'), ('"a new game."', '"settings start a new game."'))
add('DiceLab', ('"Settings, in Menu: how heavily a loaded die is loaded (its"', '"Choose Settings in the menu to set how heavily a loaded die"'), ('"face comes up 1 time in 5, 4 or 3), and a seed from 0 to"', '"is loaded (its face comes up 1 time in 5, 4 or 3), and a seed"'),
    ('"9,999.  A seed gives the same dice every time, so that a"', '"from 0 to 9,999.  A seed gives the same dice every time, so a"'))
add('FishLab', ('"Settings, in Menu: the largest pond (250, 500 or 1,000 fish),"', '"Choose Settings in the menu to set the largest pond (250, 500"'), ('"the two nets (10 to 50 fish each), and a seed from 0 to"', '"or 1,000 fish), the two nets (10 to 50 fish each), and a seed"'),
    ('"9,999, which gives the same ponds every time; 0 gives new"', '"from 0 to 9,999.  A seed gives the same ponds every time, and"'), ('"ones.  New settings start a new game."', '"0 gives new ones.  New settings start a new game."'))
add('MontyLab', ('"Settings, in Menu: the host who knows or the host who"', '"Choose Settings in the menu to set the host (who knows, or"'), ('"guesses, the doors (3 to 10), and a seed from 0 to 9,999."', '"who guesses), the doors (3 to 10), and a seed, 0 to 9,999."'))
add('TankLab', ('"Settings, in Menu: the tanks seen each round, k, from 2 to"', '"Choose Settings in the menu to set the tanks seen each round"'), ('"10; the least and the most that N can be, from 10 to 10,000;"', '"(k, from 2 to 10), the least and the most that N can be (from"'),
    ('"and a seed from 0 to 9,999.  A seed gives the same rounds"', '"10 to 10,000), and a seed from 0 to 9,999.  A seed gives the"'), ('"every time, so that a class can play the same game; a seed"', '"same rounds every time, so a class can play the same game; a"'), ('"of 0 gives new rounds.  New settings start a new game."', '"seed of 0 gives new rounds.  New settings start a new game."'))
add('BiNorm3D', ('"Menu, or Enter: set " + bnRS + " exactly, the views, the slice, reset, the grid"', '"Tap Menu or press Enter to set " + bnRS + " exactly, and for the views,"'), ('"while dragging, timing, HP\'s examples, help, quit. Esc quits."', '"the grid, timing, HP\'s examples, help, and Quit. Esc quits too."'))
add('TDist3D', ('"Menu, or Enter: " + tdNS + " exactly, the views, the slice, reset, the grid"', '"Tap Menu or press Enter to set " + tdNS + " exactly, and for the views,"'), ('"while dragging, frame timing, help, quit.  Esc quits."', '"the slice, the grid, timing, help, and Quit.  Esc quits too."'),
    ('"For a value in between, use Menu > Set " + tdNS + " exactly."', '"For a value in between, choose Set " + tdNS + " exactly in the menu."'), ('"Arrow keys: left and right turn it; up, down look from higher or"', '"The left and right arrow keys turn it; up and down look from"'), ('"lower; 10" + tdDg + " a press."', '"higher or lower, 10" + tdDg + " a press."'))
add('CentralLimit', ('"Menu (or Enter): settings, the CAS (computer algebra) pages, Help."', '"Tap Menu (or press Enter) for settings, CAS (algebra) pages, Help."'), ('"Menu, Exact curve: the CAS\'s polynomial and its"', '"Choose Exact curve in the menu for the CAS\'s"'), ('"  peak as an exact fraction, for your n."', '"  polynomial and its exact peak, for your n."'),
    ('"Menu, Why the bell?: coin flips, cosh(t/√n)^n, and its limit"', '"Choose Why the bell? there for coin flips, cosh(t/√n)^n, its limit"'))
add('ChiTable', ('"page (or go to the next plot);"', '"page, or go to the next plot.  Bars, Mosaic, Curve open a plot."'), ('"Bars, Mosaic, Curve jump there.  Menu: "', '"Menu has "'))
add('DataLoad', ('"Menu: Columns, or Scores by group, puts"', '"In the menu, choose Columns or Scores by group, to put"'))
add('DescribeLab', ('"Menu: the classes typed, Sturges\' rule, a percent for the"', '"The menu has classes you type, Sturges\' rule, a percent for"'), ('"ogive, Help and Quit.  Esc leaves DescribeLab."', '"the ogive, Help and Quit.  Press Esc to leave DescribeLab."'))
add('ErrorRate', ('"Menu, Engines checks that the CAS and Python are working, and"', '"Choose Engines in the menu to check that the CAS and Python"'), ('"says which one ran last."', '"are working, and to see which one ran last."'))
add('GaltonBoard', ('"5,000 balls: the board is full (Menu, Reset)"', '"5,000 balls: the board is full. Choose Reset in the menu."'), ('"Menu, Overlay: once more adds the normal curve, in green."', '"Choose Overlay in the menu again for the normal curve, in green."'), ('"Rows changes the number of rows. Menu, or Enter, has the rest."', '"Rows changes the number of rows. Tap Menu for the rest."'), ('"Menu, Help has six pages."', '"Choose Help in the menu for six pages of help."'))
add('IDLab', ('"numbers.  The title then says \'your numbers\'.  Menu, W."', '"numbers.  The title then says \'your numbers\'.  To get the"'), ('"Johnson\'s case brings back the paper\'s numbers and N."', '"paper\'s numbers back, choose W. Johnson\'s case in the menu."'))
add('JuryLab', ('"Choose Menu, Cases, Flowers and then Jury.  Only 1 of 12"', '"Tap Menu, choose Cases, choose Flowers, and tap Jury.  Only 1"'), ('"jurors was Black.  Drawing 12 at random from 26 gives 0 or 1"', '"of 12 jurors was Black.  Drawing 12 at random from 26 gives"'), ('"Black juror about 12% of the time."', '"0 or 1 Black juror about 12% of the time."'))
add('BetaDistLab', ('"Choose Menu, then Percentiles. Each row gives two"', '"Tap Menu, and choose Percentiles. Each row gives two"'), ('"Choose Menu, Your own scores, then Data."', '"Tap Menu, choose Your own scores, and then choose Data."'))
add('NetLab', ('"its numbers.  Every: each row and each sum.  Menu: the other"', '"its numbers.  Every: each row and each sum.  The menu has the"'), ('"network, a row of Table 13.8, help, and Quit."', '"other network, a row of Table 13.8, help, and Quit."'))
add('NetworkLab', ('"Menu, Delete every tie, then build your own.  A star: one"', '"To build your own, choose Delete every tie in the menu.  In a"'), ('"person tied to all the others is between 100% of the pairs."', '"star, the person in the middle is between 100% of the pairs."'), ('"A ring: everyone has 2 ties, and nobody is more of a"', '"In a ring, everyone has 2 ties, and nobody is more of a"'))
add('PowerViz', ('"Levene\'s test compares σ₁ with σ₂: choose the test \'Two Means, unequal σ & n\' first (Menu, Change test)."', '"Levene\'s test compares σ₁ with σ₂, so first choose Change test in the menu, and then Two Means, unequal σ & n."'),
    ('"To see a Levene F worked out from data, use"', '"To see a Levene F worked out from data, choose"'), ('"Menu > Two samples: data (built-in examples,"', '"Two samples: data in the menu (it has examples,"'), ('"or a short list of your own in D1 and D2)."', '"or takes a short list of your own in D1 and D2)."'),
    ('"  they are equal (Menu, Would Levene notice?)."', '"  they are equal. See Would Levene notice? in the menu."'), ('"Tap that line (or Menu, Sample-size formula):"', '"Tap that line, or choose Sample-size formula in the menu:"'))
add('ProfileLab', ('"  So the group was not changed.  Common types (Menu, Load an example) works with every NIST group."', '"  So the group was not changed.  Common types, under Load an example in the menu, works with every NIST group."'))
add('RegressLab', ('"Menu, or Enter: a curve or several, level, every number."', '"Menu has a curve, several predictors, the level, every number."'), ('"under Menu, Level of the intervals."', '"with Level of the intervals in the menu."'), ('"under Menu, Load an example, and each one opens on a page"', '"under Load an example in the menu, and each opens on a page"'))
add('OCLab', ('"Their two worked examples are under Menu, Load an"', '"Choose Load an example in the menu for their two worked"'), ('"example, with two more from HP\'s old books.  Each opens"', '"examples, and for two from HP\'s old books.  Each opens"'))
add('ScatterLab', ('"can change r a lot (Menu > far-out point)."', '"can change r a lot.  The menu can add one."'), ('"Menu, Inference: a 95% interval for the population\'s r (" + CHAR(961) + "),"', '"Choose Inference in the menu for a 95% interval for " + CHAR(961) + ", the"'), ('"by Fisher\'s z: close when x and y vary normally together."', '"population\'s r (Fisher\'s z; close when x and y vary normally)."'),
    ('"Menu, Least squares as calculus: the derivation."', '"Choose Least squares as calculus in the menu for the derivation."'), ('"Menu, far-out point puts one on the line, 3 SDs right of"', '"Choose Add a far-out point in the menu: it goes 3 SDs right of"'),
    ('"this far from 0?  Menu, Inference answers with a t-test:"', '"this far from 0?  Inference in the menu answers with a t-test:"'), ('"Menu, Bands draws two 95% bands around the line:"', '"Bands in the menu draws two 95% bands around the line:"'), ('"Data, Anscombe\'s quartet: four sets of points"', '"Tap Data, and choose Anscombe\'s quartet: four sets"'), ('"with nearly the same r and line, and four very"', '"with nearly the same r and line, and with very"'))
add('EuclidLab_Claude', ('rough. For other numbers: Menu, then this screen again."', 'rough. For other numbers, tap Menu and open this again."'))
add('Keno', ('"The bet is more than your chips: Menu, Settings."', '"The bet is over your chips.  Tap Menu, and choose Settings."'), ('"99,999 games: Menu, then Start a new game."', '"99,999 games.  Tap Menu, and choose Start a new game."'))
add('Blackjack', ('"99,999 hands: Menu, then Start a new game."', '"99,999 hands.  Tap Menu, and choose Start a new game."'))
add('ChaosLab', ('"Menu, Probabilities: load corner A gives A the probability 1/2."', '"Choose Probabilities: load corner A in the menu, and A gets 1/2."'))
add('FieldLab', ('"Menu, Other charges: between two + charges is a point with"', '"Choose Other charges in the menu.  Between two + charges is a"'), ('"no push at all.  Between two rows of charges the lines run"', '"point with no push.  Between two rows of charges the lines run"'))
add('LorenzLab', ('"Menu, A cloud of 20 paths starts 20 points, each under 0.002"', '"A cloud of 20 paths, in the menu, starts 20, each under 0.002"'), ('"Menu, rho = 14 makes the heating weaker. Now each path"', '"Choose rho = 14 in the menu for weaker heating. Now each path"'))
add('MandelLab', ('"Menu, Places to visit: Seahorse Valley, Elephant Valley, a"', '"Places to visit, in the menu: Seahorse Valley, Elephant Valley, a"'), ('"Menu, Places to visit, has six famous spots."', '"Choose Places to visit in the menu for six famous spots."'))
add('SpatterLab', ('"angle, and its string passes above the source. Menu, Paths: add"', '"angle, and its string passes above the source. To see it, choose"'), ('"gravity shows this. With no measuring error, each string is too"', '"Paths: add gravity in the menu. With no measuring error, each"'),
    ('"high by the distance that gravity pulled its drop down, 1/2 g t^2"', '"string is too high by the distance that gravity pulled its drop"'), ('"for a flight of t seconds."', '"down, 1/2 g t^2 for a flight of t seconds."'))
add('SampDist', ('"Drag to move the cursor.  Tap a curve to pick it.  Esc: menu."', '"Drag the cursor.  Tap a curve to pick it.  Press Esc for the menu."'))
add('ScatterLab', ('"0 fits the window.  Enter: the menu.  Esc quits (it asks before it"', '"0 fits the window.  Enter opens the menu.  Esc quits (it asks first"'), ('"drops points of yours that are not saved)."', '"when points of yours are not saved)."'), ('"Data, Save puts x in C1 and y in C2.  Then open"', '"Tap Data, then Save, to put x in C1 and y in C2.  Then open"'))
add('FDAES', ('"Help: main menu > How to use."', '"Help: How to use, in the main menu."', 3), ('"Instructions and assumptions: main"', '"For instructions, choose How to use"'), ('"menu > How to use / assumptions."', '"/ assumptions in the main menu."'))
add('PowerViz', ('"MENU, Would Levene notice? (unequal σ test):"', '"In the menu, Would Levene notice? (unequal σ test):"'), ('"MENU, Two samples: data:"', '"In the menu, Two samples: data:"'))
add('CipherLab1_Claude', ('"New, or Enter: type a key, a whole number from 1 to 9999."', '"Tap New, or press Enter, to type a key, a number from 1 to 9999."'), ('"Enter: type codes, 2 digits each; . or / ends a word."', '"Press Enter to type codes, 2 digits each; . or / ends a word."'))
add('NetworkLab', ('"Look at the example network.  Tap the circles"', '"Look at the example network.  Tap the squares"'))
