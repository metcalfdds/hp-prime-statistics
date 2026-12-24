# BetaDistLab beta ver01: every text on its screens (round 140, 24 December 2026)

Written by `verify/round140/make_wording.py`, for copyediting. The program is run on a PC, and each page is listed as it was drawn there, line by line from the top, with the numbers of its examples. Pages that differ only in their numbers are listed once. The soft keys are in square brackets. These are pages of the PC runner, not pictures of a calculator; the pictures are in `vc/`. The wording is a first draft.

A changed line must still fit its place. A line under a picture has 310 pixels of the small font, and a message box holds five lines. `verify/round140/widest_lines.py` measures every line again after a change.

## The opening page

```
BetaDistLab
beta ver01
Is the normal curve the right model for test scores?
A test's scores have a lowest and a highest value.  The
normal curve has neither.  A beta curve keeps to the scale.
The first page shows both for the GRE verbal scores of
1975-76.  Move the cutoff with the arrow keys and compare.
Preset has more examples; Set takes your own numbers.  Menu
has percentiles, number-correct scores, floor and ceiling.
Every number is an estimate from a model, not a published
norm.  A teaching aid, not for judging a person's score.
Any key or tap to begin
```

## The main page

```
GRE verbal 1975-76: mean 492, SD 127
200   700   800
P(X ≤ 700)   P(X > 700)   off the scale
Normal curve   0.9493   0.0507   0.0184
Beta curve   0.9477   0.0523   0
The normal curve puts 184 of 10,000 people off the scale.
Beta curve: a = 2.227, b = 2.349; all of it is on the scale.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
GRE verbal 1975-76: mean 492, SD 127
1
0
200   700   800
P(X ≤ 700)   P(X > 700)   off the scale
Normal curve   0.9493   0.0507   0.0184
Beta curve   0.9477   0.0523   0
The normal curve puts 184 of 10,000 people off the scale.
Beta curve: a = 2.227, b = 2.349; all of it is on the scale.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | Curve | Math | Help | Menu]
```

```
GRE quantitative 1975-76: mean 510, SD 138
200   660   800
P(X ≤ 660)   P(X > 660)   off the scale
Normal curve   0.8615   0.1385   0.0301
Beta curve   0.8346   0.1654   0
The normal curve puts 301 of 10,000 people off the scale.
Beta curve: a = 1.922, b = 1.798; all of it is on the scale.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
GRE combined (r = 0.55 assumed): mean 1,002, SD 233.35
400   1,360   1,600
P(X ≤ 1,360)   P(X > 1,360)   off the scale
Normal curve   0.9375   0.0625   0.0101
Beta curve   0.9342   0.0658   0
The normal curve puts 101 of 10,000 people off the scale.
Beta curve: a = 2.815, b = 2.796; all of it is on the scale.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
An IQ test, 40 to 160: mean 100, SD 15
40   130   160
P(X ≤ 130)   P(X > 130)   off the scale
Normal curve   0.9772   0.0228   0.0001
Beta curve   0.9795   0.0205   0
The normal curve puts 1 of 10,000 people off the scale.
Beta curve: a = 7.500, b = 7.500; all of it is on the scale.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   18   20
P(X ≤ 18)   P(X > 18)   off the scale
Normal curve   0.7282   0.2718   0.1341
Beta curve   0.6359   0.3641   0
The normal curve puts 1,341 of 10,000 people off the scale.
Beta curve: a = 2.578, b = 0.733; below 1, so it climbs at an end.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   20
P(X ≤ 20)   P(X > 20)   off the scale
Normal curve   0.8660   0.1340   0.1341
Beta curve   1   0   0
The normal curve puts 1,341 of 10,000 people off the scale.
Beta curve: a = 2.578, b = 0.733; below 1, so it climbs at an end.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   20
P(X ≤ 20)   P(X > 20)   off the scale
Normal curve   0.8660   0.1340   0.1341
Beta curve   1   0   0
The normal curve puts 1,341 of 10,000 people off the scale.
Beta curve: a = 2.578, b = 0.733; below 1, so it climbs at an end.
The cutoff is at the end of the scale.
[Preset | Set | CDF | Math | Help | Menu]
```

```
Your numbers: mean 50, SD 35
0   50   100
P(X ≤ 50)   P(X > 50)   off the scale
Normal curve   0.5000   0.5000   0.1531
Beta curve   0.5000   0.5000   0
The normal curve puts 1,531 of 10,000 people off the scale.
Beta curve: a = 0.520, b = 0.520; it climbs at both ends.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
Your numbers: mean 2, SD 3
0   100
P(X ≤ 5)   P(X > 5)   off the scale
Normal curve   0.8413   0.1587   0.2525
Beta curve   0.8798   0.1202   0
The normal curve puts 2,525 of 10,000 people off the scale.
Beta curve: a = 0.416, b = 20.362; below 1, so it climbs at an end.
Estimates from two models, not norms.  Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

## Math: the beta curve, step by step

```
The beta curve, step by step
The scale: 200 to 800, a range of 600.
The mean, 492, is 292 above the lowest score
and 308 below the highest.  The SD is 127.
t = 292 × 308/127^2 − 1 = 4.5760
a = t × 292/600 = 2.227
b = t × 308/600 = 2.349
Check, with a and b as shown: the curve's mean is
L + (U − L) a/(a + b) = 492, and its SD is
(U − L) (ab/((a + b)^2 (a + b + 1)))^0.5 = 127.
No curve on this scale with this mean has an SD above
(292 × 308)^0.5 = 299.89.
A beta curve needs a smaller SD than that.
a and b are both above 1, so the curve has one peak.
t is a + b, before rounding.  tap or key = back
```

```
The beta curve, step by step
The scale: 0 to 20, a range of 20.
The mean, 15.57, is 15.57 above the lowest score
and 4.43 below the highest.  The SD is 4.
t = 15.57 × 4.43/4^2 − 1 = 3.3109
a = t × 15.57/20 = 2.578
b = t × 4.43/20 = 0.733
Check, with a and b as shown: the curve's mean is
L + (U − L) a/(a + b) = 15.57, and its SD is
(U − L) (ab/((a + b)^2 (a + b + 1)))^0.5 = 4.
No curve on this scale with this mean has an SD above
(15.57 × 4.43)^0.5 = 8.31.
A beta curve needs a smaller SD than that.
a or b is 1 or below, so the curve has no peak inside.
t is a + b, before rounding.  tap or key = back
```

## Percentiles

```
Percentiles: estimates from the two models
At or below it   Normal curve   Beta curve
0.1%   99.5   *   214.1
1%   196.6   *   240.5
5%   283.1   286.3
25%   406.3   394.4
50%, the median   492.0   490.7
75%   577.7   588.5
95%   700.9   702.0
99%   787.4   752.2
99.9%   884.5   *   782.4
* a score that the test cannot give: the normal curve does
not know where the scale ends.
GRE verbal 1975-76: model estimates, not norms.
tap or key = back
```

## Number-correct scores

```
Number right: 40 questions, mean 26, SD 7.5
0   32   40
P(X ≥ 32)   P(X < 32)   SD
Binomial   0.0303   0.9697   3.02
Beta-binomial   0.2646   0.7354   7.50
Binomial: every student has the same p, 0.65.
Beta-binomial: p differs by student, as Beta(4.243, 2.284).
A made-up test.  p: the probability of a right answer.
[Set | Reset | Help | Back]
```

## Floor and ceiling

```
Floor and ceiling: a normal model, mean 100, SD 15
55   100   145
mean   SD   scores past a limit
No limits   100.00   15.00   are all kept
Censored   100.00   15.00   count as the limit
Truncated   100.00   14.99   are left out
Floor 40: the model puts 0.0032% below it.
Ceiling 160: the model puts 0.0032% above it.
A test's limits are not the limits of ability.
[View | Set | Narrow | Widen | Help | Back]
```

```
Floor and ceiling: a normal model, mean 100, SD 15
55   100   145
mean   SD   scores past a limit
No limits   100.00   15.00   are all kept
Censored   100.00   15.00   count as the limit
Truncated   100.00   15.00   are left out
Floor 32.5: the model puts 0.0003% below it.
Ceiling 167.5: the model puts 0.0003% above it.
The limits are 4.5 SDs from the mean, the edge of the picture.
[View | Set | Narrow | Widen | Help | Back]
```

## Your own scores

```
Scores: a made-up quiz, n = 30
1
0
0   20
Mean 15.57, SD 4.00; scale 0 to 20
largest gap   off the scale
Normal curve   0.176   0.1341
Beta curve, a = 2.578, b = 0.733   0.131   0
Black steps: the scores' own CDF.  A gap is the most that
a curve's CDF differs from the steps.  It describes the fit;
it is not a test.
[Data | Help | Back]
```

## Help, pages 1 to 11

```
BetaDistLab help 1/11: What it does
Test scores have a lowest and a highest value.  The normal
curve has neither: it runs on for ever in both directions,
so it puts some people at scores that the test cannot give.
A beta curve ends where the scale ends.  This program fits
one to the same mean and SD, draws both, and shows how the
choice of model changes the answer to one question: what
proportion of people score at or below a cutoff?
Blue is the normal curve, magenta the beta curve, green the
cutoff, and light red the part of the normal curve that
lies off the scale.
Every number here is an estimate from a model.  None is a
published norm of any test.
1/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 2/11: What you enter
Preset brings an example.  Set opens a form:
Lowest and highest score: the two ends of the scale, at
least 1 apart.
Mean: at least 1% of the range inside each end.
SD: from 1% of the range up to a limit that depends on the
mean; the form names it.  No curve between two ends can
spread more than that.
Cutoff: any score on the scale.
Numbers are kept to two decimals.  A number out of its
range is refused with a sentence, and nothing changes.
Left and Right move the cutoff one step, about a 60th of
the scale; Up and Down move it five steps.  A tap in the
picture puts the cutoff there, at the nearest step.
2/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 3/11: Reading the main page
P(X ≤ c) is the proportion at or below the cutoff c, and
P(X > c) the proportion above it, under each model.  As a
percentile: 0.9477 at or below c is the 94.77th percentile.
Off the scale: the proportion that the normal curve puts
below the lowest score or above the highest.  For the beta
curve it is 0.
A value that would round to 0 or 1 is written < 0.0001 or
> 0.9999.  Only at the very ends of the scale is a
proportion exactly 0 or 1.
CDF draws both curves of P(X ≤ x).  Its red bars show what
the normal curve has used up before the scale starts, and
what it still has left when the scale ends.
3/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 4/11: Why not the normal curve
For scores far from both ends of a scale the normal curve
is a good model, and the beta curve agrees with it.
It fails when the mean is near an end, or the SD is large
for the scale.  Then it puts people where there are no
scores, and its percentiles near that end are off; a high
one can even pass the top of the scale (see Percentiles).
The beta curve is one model that keeps to the scale.  It is
not the truth either: two numbers set its shape, and it
cannot show two peaks or a pile of scores at one value.
The lesson is not that the beta curve is right.  It is that
the model you choose changes the tails, and the cutoffs
that matter are in the tails.
4/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 5/11: The beta curve
On a scale from 0 to 1, the beta curve's height at u is in
proportion to u^(a − 1) (1 − u)^(b − 1).  Its mean is
a/(a + b); the larger a + b is, the narrower the curve.
The method of moments: choose a and b so that the curve's
mean and SD are the ones you entered.  Math shows the
steps, with as many decimals as its check needs.
With a and b above 1 the curve has one peak.  With a or b
below 1 it climbs without limit at that end: scores crowd
against the end of the scale.  The picture cuts such a
curve off at the top.
There are other ways to fit a beta curve, such as maximum
likelihood.  This program uses the method of moments only.
5/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 6/11: Percentiles
Menu, Percentiles: nine percentiles under each model, from
0.1% to 99.9%.  The line 95% gives the score that has 95%
of the people at or below it.
A red star marks a percentile of the normal curve that is
not a score the test can give.  The beta curve's
percentiles always stay on the scale.
The two columns are close in the middle and differ in the
tails: that is where the choice of model matters.
A real test reports whole steps (the GRE used steps of 10),
and its published percentile ranks come from counts of
real test takers.  These are estimates from models.
6/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 7/11: Number-correct scores
A test of n questions, each right or wrong.  If every
student had the same probability p of a right answer, the
number right would be binomial, with SD (n p (1 − p))^0.5.
Real classes spread more than that, because students
differ.  The beta-binomial lets p differ from student to
student along a beta curve, so it can match the SD as well
as the mean.
Bars: the beta-binomial, filled from the cutoff up.  Blue
line: the binomial.  Set opens the form; the SD must be
above the binomial's own, and the form names the range.
Reset brings the made-up test back.
Lord (1964) used a beta curve between two limits for the
true scores.  This page uses the plain one, from 0 to 1.
7/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 8/11: Floor and ceiling
A test cannot record a score below its floor or above its
ceiling.  What happens to a person beyond a limit?
Censored: the person is in the data, with the limit as the
score.  Scores pile up at the limit: the orange bars.  A
bar's area is the proportion piled up there.
Truncated: the person is not in the data at all.  The rest
of the curve is scaled up to hold everyone who is left.
Both change the mean and the SD, each in its own way; the
table shows all three.  View changes the picture.  Narrow
and Widen move both limits by a third of an SD.
The model's far tails are an extrapolation, not a count of
people; and a test's limits are not the limits of ability.
8/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 9/11: Your own scores
Menu, Your own scores: the scores' own CDF in black steps,
with the CDFs of the two fitted curves.
Put 3 to 100 scores in the list D1 (Statistics 1Var) or C1
(Statistics 2Var).  D2 or C2 can hold how many students
had each score; leave it empty for one student each.
Every score must lie on the scale of the main page, so set
the scale first.  The lists are read and never changed.
The curves are fitted to the mean and the SD as shown, to
two decimals.  The SD divides by (n − 1).
Largest gap: the most that a curve's CDF differs from the
steps, at any score.  Smaller is closer.  It describes the
fit and is not a test of it.
9/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 10/11: The examples
GRE verbal and quantitative, 1975-76: scale 200 to 800,
means 492 and 510, SDs 127 and 138, from 299,292 test
takers (NCES, Digest of Education Statistics 2021, Table
327.10).  The cutoffs 700 and 660 are examples only.
GRE combined: no source gives its SD.  233.35 assumes a
correlation of 0.55 between the two sections.
IQ test: 40 and 160 are the limits of one test's reported
scores (NIH, WAIS-IV full scale), on a normal model with
mean 100 and SD 15.  Ability has no such limits.
The quiz of 30 students and the test of 40 questions are
made up.
The program's header lists the sources in full.
10/11, tap or key = next page, Esc = back
```

```
BetaDistLab help 11/11: What it cannot tell you
It cannot tell which model is right.  Both are fitted to
two numbers, the mean and the SD, and the real scores may
have a shape that neither curve has.
It does not give a test's real percentile ranks.  Those
come from the publisher's tables.  It is not for judging
one person's score.
Limits: scores from −99,999 to 99,999; an SD of at least
1% of the range; 2 to 100 questions; 3 to 100 scores in a
list.
Checked against SciPy on a PC, and run on the Virtual
Calculator, in December 2026.  Not yet run on a G1 or G2:
there the CDF and the percentiles will take some seconds.
11/11, tap or key = back
```

## The menus

**BetaDistLab**

- Percentiles
- Number-correct scores
- Floor and ceiling
- Your own scores
- The math, step by step
- Help
- Quit

**Which scores?**

- GRE verbal, 1975-76
- GRE quantitative, 1975-76
- GRE combined, r = 0.55 assumed
- An IQ test, 40 to 160
- A made-up quiz, 0 to 20
- Your own numbers

**Whose scores?**

- A made-up quiz of 30 students
- Your lists D1 and D2
- Your lists C1 and C2

## The forms

Each field with the line that the calculator shows at the bottom while the field is being filled in.

**The scale and the scores**

- Lowest score: The lowest score the test can give
- Highest score: The highest score the test can give
- Mean: The mean of the scores, between the two
- SD: The standard deviation of the scores
- Cutoff: A score: what proportion is at or below it?

**Number-correct scores**

- Questions: A whole number from 2 to 100
- Mean right: The mean number of right answers
- SD: More than the binomial's own SD
- Cutoff: A whole number of right answers

**The model and the test's limits**

- Mean: The mean of the normal model
- SD: The SD of the normal model
- Floor: The lowest score the test can record
- Ceiling: The highest score the test can record

## The line that comes back to Home

- BetaDistLab: at or below 700, normal 0.9493, beta 0.9477; see BD_VALS

## Message boxes that came up on this tour

- The lowest score must be −99,999 or more, and the highest at least 1 above it and 99,999 or less, so nothing was changed.
- The SD must be from 1 to 49.75: with this mean no beta curve on this scale has a larger one, so nothing was changed.
- The mean must be from 1 to 99: at least 1% of the range inside each end, so nothing was changed.
- The SD must be from 1.59 to 4.97.  The binomial's own SD here is 1.58, and the beta-binomial needs more.  Nothing was changed.
- The ceiling must be at least half an SD, 7.5, above the floor, so nothing was changed.
- Put 3 to 100 scores in D1.  D2 can hold how many students had each score, or stay empty.  D1 holds 0, so nothing was changed.

## Every message box and note in the program's text

`<...>` stands for a number or a name that the program fills in.

- The cutoff is at the end of the scale.
- The lowest score must be <...> or more, and the highest at least 1 above it and 99,999 or less, so nothing was changed.
- The mean must be from <...> to <...>: at least 1% of the range inside each end, so nothing was changed.
- The SD must be from <...> to <...>: with this mean no beta curve on this scale has a larger one, so nothing was changed.
- The cutoff must be a score from <...> to <...>, so nothing was changed.
- The number of questions must be a whole number from 2 to 100, so nothing was changed.
- The mean must be from <...> to <...>, 1% to 99% of the questions, so nothing was changed.
- The SD must be from <...> to <...>.  The binomial's own SD here is <...>, and the beta-binomial needs more.  Nothing was changed.
- The cutoff must be a whole number from 0 to <...>, so nothing was changed.
- The limits stay at least half an SD apart.
- The limits are 4.5 SDs from the mean, the edge of the picture.
- The mean must be from <...> to 9,999, so nothing was changed.
- The SD must be from 0.1 to 999, so nothing was changed.
- The floor and the ceiling must lie within 4.5 SDs of the mean, from <...> to <...>, so nothing was changed.
- The ceiling must be at least half an SD, <...>, above the floor, so nothing was changed.
- Put 3 to 100 scores in <...>.  <...> can hold how many students had each score, or stay empty.  <...> holds <...>, so nothing was changed.
- <...> has <...> scores and <...> has <...> counts.  Each score needs one count, or empty <...>.  Nothing was changed.
- Every score in <...> must be a number on the scale of the main page, <...> to <...> (Set changes it), so nothing was changed.
- Every count in <...> must be a whole number from 1 to 9,999, so nothing was changed.
- The scores have next to no spread (their SD rounds to 0.00), so no curve can be fitted and nothing was changed.
- The cutoff is at the last question.<...>
- The cutoff is at 0.
