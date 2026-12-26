# BetaDistLab beta ver02: every text on its screens (25 December 2026)

Written by `verify/betadistlab_ver02/make_wording.py`. The program is run on a PC, and each page is listed as it was drawn there, line by line from the top, with the numbers of its examples. Pages that differ only in their numbers are listed once. The soft keys are in square brackets. These are pages of the PC runner, not pictures of a calculator; the pictures are in `vc/`. The words are the ones that ChatGPT approved on 24 December 2026.

A changed line must still fit its place. A line under a picture has 310 pixels of the small font, and a message box holds five lines. `verify/betadistlab_ver02/widest_lines.py` measures every line again after a change.

## The opening page

```
BetaDistLab
beta ver02
What fraction of GRE verbal scores would be 700 or less?
The 1975-76 scale ran from 200 to 800. A normal curve
extends past both ends. A beta curve stays within them.
Start with the example provided. Read the first column.
The beta model gives 0.9477, or 94.77% at or below 700.
Move the cutoff with the arrows. Compare the two rows.
Try Preset for more examples or Set for your own values.
These estimates come from models. Use published norms
for individual scores. This lab is for practice only.
Teaching aid only. Not validated for clinical,
forensic or legal use.
Tap or press any key to begin
```

## The main page

```
GRE verbal 1975-76: mean 492, SD 127
200   700   800
P(X ≤ 700)   P(X > 700)   off the scale
Normal curve   0.9493   0.0507   0.0184
Beta curve   0.9477   0.0523   0
The normal model puts 184 in 10,000 scores off the scale.
The beta curve (a = 2.227, b = 2.349) stays on the scale.
Model estimates, not norms. Arrows move the cutoff.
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
The normal model puts 184 in 10,000 scores off the scale.
The beta curve (a = 2.227, b = 2.349) stays on the scale.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | Curve | Math | Help | Menu]
```

```
GRE quantitative 1975-76: mean 510, SD 138
200   660   800
P(X ≤ 660)   P(X > 660)   off the scale
Normal curve   0.8615   0.1385   0.0301
Beta curve   0.8346   0.1654   0
The normal model puts 301 in 10,000 scores off the scale.
The beta curve (a = 1.922, b = 1.798) stays on the scale.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
GRE combined (assumed r = 0.55): mean 1,002, SD 233.35
400   1,360   1,600
P(X ≤ 1,360)   P(X > 1,360)   off the scale
Normal curve   0.9375   0.0625   0.0101
Beta curve   0.9342   0.0658   0
The normal model puts 101 in 10,000 scores off the scale.
The beta curve (a = 2.815, b = 2.796) stays on the scale.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
IQ example, 40 to 160: mean 100, SD 15
40   130   160
P(X ≤ 130)   P(X > 130)   off the scale
Normal curve   0.9772   0.0228   0.0001
Beta curve   0.9795   0.0205   0
The normal model puts 1 in 10,000 scores off the scale.
The beta curve (a = 7.500, b = 7.500) stays on the scale.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   18   20
P(X ≤ 18)   P(X > 18)   off the scale
Normal curve   0.7282   0.2718   0.1341
Beta curve   0.6359   0.3641   0
The normal model puts 1,341 in 10,000 scores off the scale.
The beta curve (a = 2.578, b = 0.733) rises at one end.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   20
P(X ≤ 20)   P(X > 20)   off the scale
Normal curve   0.8660   0.1340   0.1341
Beta curve   1   0   0
The normal model puts 1,341 in 10,000 scores off the scale.
The beta curve (a = 2.578, b = 0.733) rises at one end.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
A made-up quiz: mean 15.57, SD 4
0   20
P(X ≤ 20)   P(X > 20)   off the scale
Normal curve   0.8660   0.1340   0.1341
Beta curve   1   0   0
The normal model puts 1,341 in 10,000 scores off the scale.
The beta curve (a = 2.578, b = 0.733) rises at one end.
The cutoff has reached one end of the scale.
[Preset | Set | CDF | Math | Help | Menu]
```

```
Your numbers: mean 50, SD 35
0   50   100
P(X ≤ 50)   P(X > 50)   off the scale
Normal curve   0.5000   0.5000   0.1531
Beta curve   0.5000   0.5000   0
The normal model puts 1,531 in 10,000 scores off the scale.
The beta curve (a = 0.520, b = 0.520) rises at both ends.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

```
Your numbers: mean 2, SD 3
0   100
P(X ≤ 5)   P(X > 5)   off the scale
Normal curve   0.8413   0.1587   0.2525
Beta curve   0.8798   0.1202   0
The normal model puts 2,525 in 10,000 scores off the scale.
The beta curve (a = 0.416, b = 20.362) rises at one end.
Model estimates, not norms. Arrows move the cutoff.
[Preset | Set | CDF | Math | Help | Menu]
```

## Math: fitting the beta curve

```
Fitting the Beta Curve
L = 200, U = 800. Range = 600.
The mean of 492 is 292 above the low end
and 308 below the high end. SD = 127.
t = 292 × 308/127^2 − 1 = 4.5760
a = t × 292/600 = 2.227
b = t × 308/600 = 2.349
Use the displayed a and b to check the mean and SD.
Mean = L + (U − L) a/(a + b) = 492
SD = (U − L) (ab/((a + b)^2 (a + b + 1)))^0.5 = 127
For this mean and scale, the SD cannot exceed
(292 × 308)^0.5 = 299.89.
A beta curve requires an SD below the exact bound.
Both a and b exceed 1. The curve has one peak inside.
Before rounding, t = a + b. Tap or press a key to return.
```

```
Fitting the Beta Curve
L = 0, U = 20. Range = 20.
The mean of 15.57 is 15.57 above the low end
and 4.43 below the high end. SD = 4.
t = 15.57 × 4.43/4^2 − 1 = 3.3109
a = t × 15.57/20 = 2.578
b = t × 4.43/20 = 0.733
Use the displayed a and b to check the mean and SD.
Mean = L + (U − L) a/(a + b) = 15.57
SD = (U − L) (ab/((a + b)^2 (a + b + 1)))^0.5 = 4
For this mean and scale, the SD cannot exceed
(15.57 × 4.43)^0.5 = 8.31.
A beta curve requires an SD below the exact bound.
If a or b is 1 or less, there is no single peak inside.
Before rounding, t = a + b. Tap or press a key to return.
```

## Percentiles

```
Estimated Scores by Percentile
% at or below   Normal curve   Beta curve
0.1%   99.5   *   214.1
1%   196.6   *   240.5
5%   283.1   286.3
25%   406.3   394.4
50%, the median   492.0   490.7
75%   577.7   588.5
95%   700.9   702.0
99%   787.4   752.2
99.9%   884.5   *   782.4
* The normal model gives a score outside the scale.
The beta model stays within the score limits.
GRE verbal 1975-76. Estimates, not norms.
Tap or press a key to return.
```

## Number-correct scores

```
Number right on 40 questions. Mean 26, SD 7.5
0   32   40
P(X ≥ 32)   P(X < 32)   SD
Binomial   0.0303   0.9697   3.02
Beta-binomial   0.2646   0.7354   7.50
The binomial model uses p = 0.65 for every student.
Beta-binomial lets p vary by student as Beta(4.243, 2.284).
Made-up test. p is the probability of a correct answer.
[Set | Reset | Help | Back]
```

## Floor and ceiling

```
Normal model with mean 100 and SD 15
55   100   145
Mean   SD   Beyond a limit
No limits   100.00   15.00   Keep the score
Censored   100.00   15.00   Use that limit
Truncated   100.00   14.99   Omit the score
The model puts 0.0032% below the floor of 40.
The model puts 0.0032% above the ceiling of 160.
A test's score limits do not define the limits of ability.
[View | Set | Narrow | Widen | Help | Back]
```

```
Normal model with mean 100 and SD 15
55   100   145
Mean   SD   Beyond a limit
No limits   100.00   15.00   Keep the score
Censored   100.00   15.00   Use that limit
Truncated   100.00   15.00   Omit the score
The model puts 0.0003% below the floor of 32.5.
The model puts 0.0003% above the ceiling of 167.5.
Each limit can be at most 4.5 SDs from the mean.
[View | Set | Narrow | Widen | Help | Back]
```

## Your own scores

```
Scores: a made-up quiz, n = 30
1
0
0   20
Mean 15.57, SD 4.00. Scale 0 to 20
Largest gap   off the scale
Normal curve   0.176   0.1341
Beta curve, a = 2.578, b = 0.733   0.131   0
Black steps show the fraction at or below each score.
The largest gap is the greatest vertical distance from
a curve to the steps. This comparison gives no p-value.
[Data | Help | Back]
```

## Help, pages 1 to 11

```
BetaDistLab help 1/11: What Does the Lab Compare?
What proportion of test takers score 700 or lower?
Start with the 1975-76 GRE verbal example. The scale
runs from 200 to 800. The cutoff starts at 700.
Both models use the same mean and standard deviation
(SD). The normal curve extends beyond the score limits.
The beta curve stays within them. Compare the first
column. How much do the estimates differ?
Blue shows the normal model. Magenta shows the beta
model. The green line marks the cutoff. Light red
shading shows normal probability outside the scale.
The models give estimates. For published percentile
ranks, use the test publisher's tables.
1/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 2/11: Entering Scores
Use Preset for an example or Set for your own values.
Enter the lowest and highest possible scores, at least
1 point apart. Their difference is the range.
Keep the mean at least 1% of the range from each end.
The SD must be at least 1% of the range. Its upper
limit depends on the mean and scale. If the SD is
out of range, the lab shows the allowed SDs.
Choose any cutoff from the lowest to the highest score.
Set rounds to two decimal places. If an entry is out of
range, the lab keeps your previous settings.
Left and Right move one step. Up and Down move five.
On the GRE verbal scale, one step is 10 points.
Tap the graph to move to the nearest step.
2/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 3/11: Reading the Main Screen
X is the score and c is the cutoff. P(X ≤ c) is the
fraction at or below c. P(X > c) is the fraction above.
For GRE verbal at 700, beta gives 0.9477, or 94.77%.
Off the scale means below the minimum or above the
maximum. For GRE verbal, the normal model puts 0.0184
outside, about 184 in 10,000. Beta puts 0 outside.
Read < 0.0001 as less than 1 in 10,000 and > 0.9999
as more than 9,999 in 10,000. The beta CDF is 0 at
the lowest possible score and 1 at the highest.
CDF means cumulative distribution function. Its height
at x is P(X ≤ x). Red bars show normal probabilities
beyond each end. Curve returns to the density graph.
3/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 4/11: Why Compare Models?
A normal curve can fit the middle of a set of scores
well and still give poor estimates near the ends.
Choose the made-up quiz from Preset. The highest
possible score is 20. Move the cutoff to 20. Look at
P(X > 20). The normal model puts 13.40% above 20.
Could anyone score more than 20 on a 20-point quiz?
The beta model gives 0 above 20. It stays on the scale,
but it cannot show two separate peaks inside the scale
or give a single exact score a positive probability.
Move back to 18. Compare the proportions above 18.
They differ even though the models use the same mean
and SD. The score limits alone cannot tell us which fits.
4/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 5/11: The Beta Curve
On a scale from 0 to 1, height at u is proportional to
u^(a − 1) (1 − u)^(b − 1). The mean is a/(a + b).
At a fixed mean, a larger sum a + b gives a smaller SD.
The method of moments chooses a and b to match the mean
and SD on your scale. Math shows the steps and enough
decimals to check the result. L and U are the limits.
If a and b both exceed 1, the curve has one peak.
If a < 1, the curve rises without limit near the low end.
If b < 1, it does so near the high end. The graph cuts
off the tops of these curves to fit the screen.
Maximum likelihood is another way to fit a beta curve.
This lab uses only the method of moments.
5/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 6/11: Percentiles
Choose Menu, then Percentiles. Each row gives two
estimated scores. In the 95% row, each model places
95% of scores at or below the score in its column.
A red star marks a displayed normal estimate below
the lowest or above the highest possible score.
Beta estimates always fall within the scale.
For GRE verbal, compare the median (50%) with the
99.9% row. Which model goes above 800?
These models allow fractions of a point. The old GRE
reported scores in steps of 10. For actual percentile
ranks, use published norms for that test and group.
6/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 7/11: Number-Correct Scores
X counts correct answers to n questions. The binomial
assumes independent answers and the same probability
p of a correct answer. Its SD is (n p (1 − p))^0.5.
The beta-binomial lets p vary across students. Each
student's answers are independent for a given p.
This allows more spread. Set requires an SD above the
binomial SD. An error message gives the allowed range.
Blue shows the binomial. Filled beta-binomial bars
start at the cutoff. P(X ≥ 32) includes 32 right.
Tap a bar or use Left or Right to move the cutoff.
Reset restores the made-up 40-question test.
Lord (1964) used a four-parameter beta model. Here
p follows a two-parameter beta distribution on 0 to 1.
7/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 8/11: Floor and Ceiling
The floor is the lowest score a test reports. The ceiling
is the highest. What happens outside those limits?
Censoring keeps everyone. A score below the floor is
recorded at the floor. The ceiling works the same way.
Each orange bar's area gives the fraction at that limit.
Truncation drops scores beyond the limits and rescales
the curve so the area between the limits equals 1.
View cycles through all three graphs. Compare the SDs.
Narrow and Widen move each limit by about a third of
an SD per step, within the allowed range.
The far tails are estimates. Actual counts may differ.
A test's score limits do not define the limits of ability.
8/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 9/11: Your Own Scores
Fill the lists before you start. Use Set for the scale.
Choose Menu, Your own scores, then Data.
Put 3 to 100 scores in D1 (Statistics 1Var) or C1
(Statistics 2Var). Give each score a count of 1 to 9,999
in D2 or C2. Leave it empty for one person per row.
Use scores on the scale. The lab leaves lists unchanged.
The black steps show the fraction at or below each score.
The fit uses the mean and sample SD rounded to two
decimals. Sample variance uses (n − 1) as its divisor.
The lab checks the gap just before and at each step.
A smaller maximum gap means a closer fit by this
measure. There is no statistical test or p-value.
9/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 10/11: The Examples
GRE 1975-76, 299,292 test takers, scale 200 to 800.
Verbal mean 492, SD 127. Quantitative mean 510, SD 138.
NCES, Digest of Education Statistics 2021, Table 327.10.
The example cutoffs are 700 and 660, respectively.
The combined GRE SD of 233.35 assumes a correlation
of 0.55 between sections. The table gives no combined SD.
The IQ example uses mean 100, SD 15 and limits of 40
and 160 from the NIH WAIS-IV full scale entry. These
limits apply to this example. Other tests may differ.
The quiz for 30 students and the 40-question test
both use made-up data.
See the program header for sources.
10/11   Tap or press a key to continue. Esc goes back.
```

```
BetaDistLab help 11/11: What the Lab Cannot Tell You
Two groups can have the same mean and SD but different
score distributions. Neither curve has to fit the data.
The lab cannot tell you which model is correct.
Use the publisher's tables for actual percentile ranks.
These estimates cannot tell you how to interpret
one person's score.
Main scores range from −99,999 to 99,999. The SD
must be at least 1% of the range. Use 2 to 100 questions
for number right or 3 to 100 scores in a list.
In December 2026, versions 01 and 02 were checked against
SciPy on a PC and run on the HP Prime Virtual Calculator.
G1, G2 and iOS tests and hardware timing are pending.
11/11   Tap or press a key to return.
```

## The menus

**BetaDistLab**

- Percentiles
- Number-correct scores
- Floor and ceiling
- Your own scores
- Math step by step
- Help
- Quit

**Choose a Score Scale**

- GRE verbal, 1975-76
- GRE quantitative, 1975-76
- GRE combined, assumed r = 0.55
- IQ example, 40 to 160
- Made-up quiz, 0 to 20
- Your own numbers

**Choose Scores**

- Made-up quiz for 30 students
- D1 scores, D2 counts optional
- C1 scores, C2 counts optional

## The forms

Each field with the line that the calculator shows at the bottom while the field is being filled in.

**Score Scale and Cutoff**

- Lowest score: Lowest possible score on this test
- Highest score: Highest possible score on this test
- Mean: Average score in points
- SD: Standard deviation of scores in points
- Cutoff: What proportion scores at or below this value?

**Number-Correct Scores**

- Questions: Whole number of questions from 2 to 100
- Mean right: Average number of correct answers
- SD: SD of number right, above the binomial SD
- Cutoff: Whole number right, from 0 to the test total

**Normal Model and Score Limits**

- Mean: Mean score before applying the limits
- SD: Standard deviation before applying the limits
- Floor: Lowest score the test reports
- Ceiling: Highest score the test reports

## The line that comes back to Home

- BetaDistLab at or below 700, normal 0.9493, beta 0.9477. See BD_VALS

## Message boxes that came up on this tour

- Use scores from −99,999 to 99,999. The highest must be at least 1 above the lowest. Nothing was changed.
- For this mean and scale, the lab accepts an SD from 1 to 49.75. Nothing was changed.
- Enter a mean from 1 to 99, at least 1% of the range from each end. Nothing was changed.
- Enter an SD from 1.59 to 4.97. The beta-binomial needs more spread than the binomial (SD 1.58). Nothing was changed.
- Set the ceiling at least half an SD (7.5 points) above the floor. Nothing was changed.
- Use 3 to 100 scores in D1. You have 0 entries. Counts in D2 are optional. Nothing was changed.

## Every message box and note in the program's text

`<...>` stands for a number or a name that the program fills in.

- The cutoff has reached one end of the scale.
- Use scores from <...> to 99,999. The highest must be at least 1 above the lowest. Nothing was changed.
- Enter a mean from <...> to <...>, at least 1% of the range from each end. Nothing was changed.
- For this mean and scale, the lab accepts an SD from <...> to <...>. Nothing was changed.
- Enter a cutoff from <...> to <...>. Nothing was changed.
- Enter a whole number of questions from 2 to 100. Nothing was changed.
- Enter a mean from <...> to <...> correct answers, 1% to 99% of the questions. Nothing was changed.
- Enter an SD from <...> to <...>. The beta-binomial needs more spread than the binomial (SD <...>). Nothing was changed.
- Enter a whole number of correct answers from 0 to <...>. Nothing was changed.
- Keep the floor and ceiling at least half an SD apart.
- Each limit can be at most 4.5 SDs from the mean.
- Enter a mean from <...> to 9,999. Nothing was changed.
- Enter an SD from 0.1 to 999. Nothing was changed.
- Set both limits within 4.5 SDs of the mean, from <...> to <...>. Nothing was changed.
- Set the ceiling at least half an SD (<...> points) above the floor. Nothing was changed.
- Use 3 to 100 scores in <...>. You have <...> entries. Counts in <...> are optional. Nothing was changed.
- <...> has <...> scores and <...> has <...> counts. Use one count per score or leave <...> empty. Nothing was changed.
- Enter numbers from <...> to <...> in <...>. Use Set on the main screen to change the scale. Nothing was changed.
- Enter whole numbers from 1 to 9,999 for counts in <...>. Nothing was changed.
- The SD rounds to 0.00. The scores need more spread to fit a curve. Nothing was changed.
- The cutoff is already at the highest possible score.<...>
- The cutoff is at 0 correct answers.
