# BetaDistLab beta ver01: every text on its screens (round 140, 24 December 2026)

Written by `verify/round140/make_wording.py` from the program's text, routine by routine. `<number>` stands where the program puts a number, and `<text>` where it puts another of these texts. The wording is Claude's first draft to the first-run standard of 23 December 2026, for ChatGPT to copyedit. A changed line must still fit its place: the lines under a plot have 308 pixels of the small font, a help line 296, and a message box five lines.

## The opening page

- BetaDistLab
- beta ver01
- Can a normal curve fit scores that have a lowest
- and a highest possible value?
- The first example is supplied: GRE verbal scores
- of 1975-76, on a scale from 200 to 800.
- Read the two percents at the cutoff of 700, and
- the percent of the normal curve outside the scale.
- Preset has four more examples, and Edit takes your numbers.
- Items compares two models for number-correct scores.
- A teaching aid: every percent is an estimate from a model.
- Any key or tap = start

## The main page, the curves: title and the line under it

- BetaDistLab:  <text> Blue: normal curve.  Green: beta curve.  Orange: the cutoff.

## The main page, the running totals (CDF)

- BetaDistLab:  <text> Proportion at or below each score.  Black steps: your scores.
- BetaDistLab:  <text> Each curve: the proportion of scores at or below a score.
- 100%
- 50%

## The main page: the lines that change with the fit

- Scores from <number> to <number>.  Mean <number>, SD <number>.
- Beta curve: shapes a = <number> and b = <number>.
- Normal curve outside <number> to <number> (red): <number>.

## The main page: the lines at the cutoff, the last two lines, and the soft keys

- At or below <number>:  normal <number>,  beta <number>
- Above <number>:  normal <number>,  beta <number>
- In D1: <number> of <number> scores (<number>%) at or below <number>.
- A shape below 1 makes the beta curve pile up at that end.
- No score can be there, and the beta curve puts none there.
- A model's estimates, not real counts.  Drag the orange line.
- CDF
- Curves
- Preset
- Edit
- Items
- Help
- Menu

## The titles of the presets

- GRE verbal, 1975-76
- GRE quantitative, 1975-76
- GRE V + Q, assumed r = 0.55
- IQ scale, an example test
- an easy quiz (made-up)

## Preset: the menu and its note

- Presets
- GRE verbal, 1975-76
- GRE quantitative, 1975-76
- GRE V + Q, assumed r = 0.55
- IQ scale, an example test
- Easy quiz, made-up numbers
- Fitting the two curves ...
- The preset's numbers are in place.  Its percents are estimates.

## Edit: the form, its notes

- Scores on a bounded scale
- Lowest:
- Highest:
- Mean:
- SD:
- Cutoff:
- Lowest possible score: -1,000 to 9,999
- Highest possible score: up to 10,000
- Mean of the scores, inside the scale
- Standard deviation of the scores
- A score at which to compare the curves
- Nothing was changed, because <number>.
- Numbers are kept to 2 decimals, so yours were rounded.
- Your D1 scores were set aside, because the numbers changed.
- Rounded to 2 decimals, and your D1 scores were set aside.
- your numbers
- Fitting the two curves ...

## Edit: the refusals (each follows "Nothing was changed, because " and ends with a full stop)

- the lowest score must be from -1,000 to 9,999
- the highest score must be at least 1 above the lowest score, and at most 10,000
- on a scale from <number> to <number> the mean must be from <number> to <number>
- with this scale and a mean of <number>, the SD must be from <number> to <number> for a beta curve to fit
- the cutoff must be from <number> to <number>, the scores that the plot shows

## Number-correct scores: title and the line under it

- BetaDistLab: number-correct scores <text> Bars: the probability of each number correct.  Orange: the cutoff.

## Number-correct scores: the lines and the soft keys

- <number> items.  Mean <number> correct, SD <number>.
-   (Made-up numbers.)
- Binomial (blue): every student has p = <number>; its SD is <number>.
- Beta-binomial (green): p differs by student, Beta(<number>, <number>).
- <number> or more: binomial <number>, beta-binomial <number>
- Fewer than <number>: binomial <number>, beta-binomial <number>
- Students differ, so scores spread more than one p allows.
- Drag the orange line to move the cutoff.  Edit changes the test.
- Edit
- Help
- Back

## Number-correct scores: the form

- Number-correct scores
- Items:
- Mean:
- SD:
- Cutoff:
- How many items the test has: 5 to 60
- Mean number of items correct
- Standard deviation of the scores
- A score: this many correct, or more
- Nothing was changed, because <number>.
- Numbers are kept to 2 decimals, so yours were rounded.

## Number-correct scores: the refusals (each follows "Nothing was changed, because ")

- the number of items must be a whole number from 5 to 60
- with <number> items the mean must be from <number> to <number> correct
- with <number> items and a mean of <number>, the SD must be from <number> to <number>, which is above the binomial model's own SD
- the cutoff must be a whole number from 0 to <number>, the scores that this test can give

## Floor and ceiling: title and the line under it

- BetaDistLab: floor and ceiling <text> Drag a limit, or tap Edit.  Try a ceiling of 130.
- 100

## Floor and ceiling: the lines and the soft keys

- Ability as modeled: a normal curve, mean 100, SD 15.
- This example test reports scores only from <number> to <number>.
- Below <number>: <number> of people.   Above <number>: <number>.
- Censored: they are tested, and reported as <number> or as <number>.
- All reported scores: mean <number>, SD <number>.
- Truncated: they are left out of the data altogether.
- The scores that remain: mean <number>, SD <number>.
- The range of the test is not the range of ability.
- Far tails of a normal curve are a model's guess, not counts.
- Trunc
- Censor
- Edit
- Help
- Back

## Floor and ceiling: the form and its refusals

- Floor and ceiling
- Floor:
- Ceiling:
- Lowest reported score: 40 to 95
- Highest reported score: 105 to 160
- Nothing was changed, because the floor must be a whole number from 40 to 95.
- Nothing was changed, because the ceiling must be a whole number from 105 to 160.

## Your own scores (list D1): the refusals and the note

- List D1 could not be read, so nothing was changed. Open the Statistics 1Var app once, and put your scores in D1.
- D1 does not hold a list of scores, so nothing was changed.
- List D1 must hold from 2 to 1,000 scores, and it holds <number>, so nothing was changed.
- Value <number> of list D1 is not a plain number, so nothing was changed.
- Value <number> of list D1 is outside the scale on the page, <number> to <number>, so nothing was changed. Set the scale with Edit first.
- the SD must <text> D1 was not used: its scores have an SD of <number>, and <number>.
- D1 was not used: its scores have a mean of <number>, and <number>.
- your scores in D1
- Fitting the two curves ...
- Mean and SD are from your <number> scores in D1.  Tap CDF.

## The menu

- BetaDistLab
- Presets
- Edit the numbers
- Curves or running totals
- Number-correct scores
- Floor and ceiling
- Your own scores (list D1)
- Help
- Quit

## A box while a job runs

- Working out the two running totals ...

## Help: the first page

- Help: reading the result
- The red area is the part of the normal curve that
- lies below the lowest score or above the highest
- score, where no score can be. The beta curve stays
- inside the scale, so the two curves give different
- percents at a cutoff, most of all near an end of the
- scale. Each percent is an estimate from a model.
- Any key or tap = Help pages, Esc = back

## Help: pages 1 to 6

- BetaDistLab help 1/6: The question
- Many scores have a lowest and a highest possible value: a
- quiz from 0 to 100, or the old GRE from 200 to 800.
- A normal curve has no ends.  It always puts some scores
- below the lowest value and above the highest one.  The page
- shades that part red: it is a probability of the model
- that no real score can have.
- A beta curve lives between two ends, and it can lean to
- one side.  This program fits it to the same mean and SD.
- Drag the orange line, or tap Edit, to set a cutoff.  The
- page gives the percent of scores at or below the cutoff,
- and above it, under each curve.
- CDF shows each curve as a running total, from 0% to 100%.
- BetaDistLab help 2/6: Fitting the beta curve
- Put the scores on a scale from 0 to 1: take away the lowest
- score, and divide by the width of the scale.  Call the mean
- there m and the variance there v.  The shapes are then
- a = m t and b = (1 - m) t, where t = (m (1 - m) / v) - 1.
- This is the method of moments: the beta curve gets the same
- mean and the same SD as the scores.
- It works only when the SD fits between the two ends.  So
- Edit takes an SD from 1% of the width of the scale up to
- 90% of the largest SD that the mean allows, and a mean at
- least 1% of the width inside each end.  These limits are
- this program's own, to keep a curve that it can draw.
- Numbers are kept to 2 decimals.  With a shape below 1 the
- beta curve piles up at that end of the scale.
- BetaDistLab help 3/6: The examples
- GRE verbal and quantitative, 1975-76: scores from 200 to
- 800; verbal mean 492, SD 127; quantitative mean 510, SD 138
- (National Center for Education Statistics, Digest of
- Education Statistics 2021, Table 327.10, the row for 1976).
- GRE V + Q: the two added, from 400 to 1,600, mean 1,002.
- Its SD, 233.35, ASSUMES a correlation of 0.55 between the
- two scores.  That 0.55 is an assumption, not a published
- figure.
- The cutoffs are examples.  Every percent here is an estimate
- from a model, not a historical percentile rank.
- IQ scale: a model with mean 100 and SD 15, and an example
- test that reports 40 to 160.  Easy quiz: made-up numbers.
- BetaDistLab help 4/6: Number-correct scores
- Tap Items.  A test has n items, each right or wrong, and the
- score is the number right.
- Binomial model: every student has the same probability p
- of answering an item correctly.  Its SD can then only be
- the square root of n p (1 - p).
- Beta-binomial model: each student has a p of their own, and
- the p's follow a beta curve.  The program finds the beta
- curve that gives the mean and the SD that you entered, so
- Edit takes only an SD above the binomial model's own.
- Lord, F. M. (1964). True-score theory: The four-parameter
- beta model with binomial errors (Research Bulletin RB-64-06).
- Educational Testing Service.  This page is a simpler case
- of that model, with a beta curve from 0 to 1.
- BetaDistLab help 5/6: Floor and ceiling
- Menu, Floor and ceiling.  A test reports scores only inside
- a range: its lowest reported score is the floor, and its
- highest is the ceiling.
- Censored: a person beyond a limit is still tested, and the
- report shows the limit.  Those people pile up at the limit
- (the orange bar), and the test cannot tell them apart.
- Truncated: a person beyond a limit is left out of the data.
- Green is the curve of the scores that remain.
- Either way, the range of the test is not the range of
- ability: a ceiling of 160 does not say that nobody is above it.
- Far out in its tails a normal curve is a model's guess, and
- its tiny percents there are not counts of real people.
- BetaDistLab help 6/6: Your scores, and limits
- Menu, Your own scores: put 2 to 1,000 scores in list D1 of
- the Statistics 1Var app, all inside the scale on the page.
- The program takes their mean and their SD (the sample SD,
- which divides by (n - 1)), and CDF draws them as black steps.
- When the program ends, the list BD_VALS in Home holds: the
- lowest and highest score, mean, SD, cutoff, the shapes a and
- b, the normal and the beta proportions at or below the
- cutoff, and the normal proportion outside the scale.
- A percent shows 2 decimals (4 for a small one on the floor
- page).  A censored limit's orange bar is 4 pixels for each 1%.
- It has run only in a model on a PC so far, and not yet on
- a calculator.  A teaching aid: not validated for forensic,
- clinical or legal use.
- /6, right or tap = next page, left = the one before, Esc = back

## A box at the start, and the line that the program returns

- Fitting the two curves ...
- BetaDistLab: at or below <number>, normal <number>, beta <number>; see BD_VALS
