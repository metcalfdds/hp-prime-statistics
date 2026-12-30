# The faults that taught the most: notes for programmers

The list in `verify/standard/RESULTS.md`, under "Faults found and mended", has 550 rows for our 92 programs, each with its cause. (One row can stand for several small faults.) This page picks the ones with a lesson that reaches past one program. For each: what a student saw, why it happened, why the tests had missed it, and how it was solved. [How the programs were tested](HowTheProgramsWereTested.md) tells the story around them.

All of these were mended on 22, 23, or 24 December 2026.

## A search that gave its last guess

**StudRange.** With 40 means, 120 degrees of freedom, and an alpha of 0.01, the page gave 7.0748 as the critical value of q. The right value is 6.3156.

- **Why:** the search followed a straight line through its last two tries. With many means it could leave the curve, and after 30 rounds it handed back its last guess without a word.
- **Why the tests missed it:** they went up to 20 means, because the usual tables stop there. No wrong value was found with 34 means or fewer.
- **How it was solved:** the new search keeps the answer between two values and needs at most 15 rounds. The tests now go to 100 means.
- **The lesson:** test to the end of what the form takes. And a search that did not finish must say so.

## The right number worked out, and another one shown

**AnovaLab.** "Tukey p for this pair" worked for a while and then showed 0.6601. Tukey's *p* for that pair is 0.8985. The page had come back with Holm's method.

- **Why:** the page opened with the method that it had before.
- **Why the tests missed it:** Tukey's *p* itself was tested, and it was right. No test looked at the page that comes up after that one menu item.
- **How it was solved:** the page changes to Tukey's method, and after Esc the method stays as it was.
- **The lesson:** a test ends on the screen, not at the return value.

## The test that shared the mistake

**Twelve programs,** among them StatDist, PowerViz, and ScatterLab. The 0 key did nothing, and the 1 key did its work.

- **Why:** the programs asked `GETKEY` for 42, which is the 1 key. The 0 key is 47. Our own notes had listed 42 as the 0 key.
- **Why the tests missed it:** the runner on the PC had the same wrong number, so it pressed "0" and sent 42.
- **How it was solved:** the programs and the runner, and one test that looks for the number in every program.
- **The lesson:** a number that the program and its test both take from one belief is not tested.

## A simulation that was kinder than the calculator

**ResampLab, FinanceLab, TDist3D, and StatDist** each stopped with "Error: Invalid input". The first two looked for a word in an empty text with `INSTRING`. The other two asked `STUDENT_CDF` for fewer than 1 degree of freedom, though StatDist's form says "Above 0".

- **Why the tests missed it:** the runner gave an answer in both cases.
- **How it was solved:** the runner was made to refuse first, and then the old versions failed. After that the programs were mended. Below 1 degree of freedom they use their own incomplete beta function.
- **The lesson:** where a simulation is more patient than the machine, it hides stops. Teach it to refuse before you mend the program.

## An eighth box on a form with seven

**DNAMixLR.** A student who typed eight alleles one after the other lost the first. The eighth number replaced it, and the eighth allele kept its default.

- **Why:** the calculator shows seven boxes to a page. After the seventh, Enter goes back to the first.
- **Why the tests missed it:** the runner showed all eight.
- **How it was solved:** no form of any program has more than seven boxes now, and a test looks at every one.

## A picture that never came

**DNAMixLR.** On a freshly started calculator, the plot of LR against theta said "Working out the curves ..." and stayed there.

- **Why:** the page is drawn in the hidden picture `G1`, which has no size until a program gives it one with `DIMGROB_P`. Any page that had been open before did that by accident.
- **How it was solved:** the page gives `G1` its size itself, and the runner stops when a program draws in a picture without one.
- **The lesson:** open every page first, on a calculator that was just started.

## The same random numbers for everybody

**StudRange, ErrorRate, NormExplorer, and GaltonBoard.** The first simulation after each start of the calculator was always the same. In a class, every student would have had the same "random" sample.

- **Why:** MicroPython's `urandom` starts at the same place at each start. PPL's own `RANDOM` does so on a new calculator, or on one that was reset.
- **How it was solved:** without a seed from the student, the start comes from `RANDOM` and the clock `TICKS` together. It was tried on two factory-clean Virtual Calculators, and the first runs differ.
- **The lesson:** one calculator cannot show this fault. It takes two.

## Rounding taken for scatter

**TTestLab.** Seven equal values such as 1/3 could give a *t* of about 400,000,000,000. AnovaLab gave an *F* of about 1E22 for groups that are each constant, and RegressLab a slope of 2.530E-12 for a line that is level.

- **Why:** the calculator keeps 12 digits. Values that are equal can differ in the twelfth, and the SD of that difference is not 0.
- **How it was solved:** TTestLab compares the smallest difference with the largest. When they are the same number the spread is 0, whatever the sum of squares says. The other programs have a test of the same kind, fitted to their own sums.
- **The lesson:** never ask whether a computed spread equals 0.

## A small number written as 0

**DNAMixLR** printed a factor of 0.000 where it is 0.000157. **BetaDistLab** printed b = 0.000, which no beta curve can have. **RegressLab** printed R² as 1.0000 for a fit that misses a little.

- **Why:** a fixed number of decimals.
- **How it was solved:** the program picks its decimals by the size of the number, or by the arithmetic on the page: enough of them that the lines come out as printed.
- **The lesson:** 0 and 1 are statements. Print them only when they are true.

## The end of a number cut off at the edge

**DNAMixLR** wrote "P = 3.177" for a probability of 3.178E-4. **PowerViz** wrote "^2/2" for "^2/22". **EpiStats** said "0 to 10" for 0 to 100,000. In **NormExplorer** a red line ran through the first digit of 124.67, so it read as 24.67.

- **Why:** the lines are put together while the program runs, and the check of the widths read only fixed texts. Nothing measured a line drawn across a text.
- **How it was solved:** the width is measured with the final text, thousands commas included, and a line that is too wide goes on below.
- **The lesson:** a cut word looks cut. A cut number looks like another number.

## A sentence that was written for the example

"The risk falls" stood where BurrLab's curve only rises. RegressLab said that a power which adds nothing means that the degree before it is enough; for an S-shaped curve that is false. DNAMixLR called every LR of 0 an exclusion, though with one more unknown person the same data gave an LR of 2.879.

- **Why:** the sentence was written while looking at one result, and then printed for all.
- **How it was solved:** each sentence about a result has a condition of its own, and the tests bring up the results on both sides of it.
- **The lesson:** a fixed sentence is a claim about every result that can bring it up.

## A number changed without a word

DNAMixLR used 2.7 alleles as 2. BayesTree used a count of 8.7 as 8. StatDist answered 25 to 30 successes in 20 trials as "exactly 20". StudRange drew 60 when 100 was typed.

- **Why:** the program cut or moved the number to fit, so that nothing would stop.
- **How it was solved:** it refuses, and the refusal names the numbers that are allowed. Or it changes the number and says so.

## No answer shown as an answer

EpiStats used 999 as its code for "undefined", so an odds ratio of exactly 999 read "undefined", and on one page a stratum without an odds ratio read "OR = 999.000". Several programs gave the SD of a single value as 0. DNAMixLR gave a combined LR of 1.000, "about equal support", when no locus could be used at all.

- **Why:** a number stood in for "there is none".
- **How it was solved:** whether an answer exists is kept apart from the answer.

## A curve that missed its own peaks

**GlassLab.** With narrow bumps the picture lost spikes, and the highest one shown was not the highest. The first mend added the tops. Back on the Virtual Calculator, the valleys between them were gone.

- **Why:** the curve was worked out at 95 points, and the bumps are narrower than the gaps between the points.
- **How it was solved:** the tops and the valleys are both worked out now.
- **The lesson:** look at a mend with the same care as at the fault. This one took two rounds.

## One stream of random numbers for two pages

**FishLab, CorrLab, and CoinLab.** In a game with a seed, opening the page Many changed the rounds that came next, so two students with one seed no longer had the same game. **MontyLab** had it in another form: the games differed when students picked different doors.

- **Why:** both pages drew from one stream, or a page drew only in some games.
- **How it was solved:** each round sets `RANDSEED` from the student's seed and the number of the round, so nothing done in between can move it. BloodLab was built that way from the start.

## A margin tested where it is easy

**PhotoGramLab.** Its 95% ellipse passed 400 random markers. All of them stood near the baseline. Far off to one side the ellipse held the right place only 69% to 85% of the time.

- **How it was found:** a film of a marker that was dragged far away.
- **How it was solved:** the program judges how far the formula can be trusted along the ellipse's thin side. Where it cannot, no ellipse is drawn, and the page says "No margin here:" and why.
- **The lesson:** test a margin of error where it is hardest, not where the examples are.

## A tool that said nothing

**The gate.** Two of its runs at once wrote the same small file. The checker stopped with an error, the gate found no error code in what it had printed, and it reported "tally: clean" (`verify/round138/gate_race.py`).

- **How it was solved:** each run has a file of its own, and a tool that stops is "DID NOT RUN", which fails the gate.
- **The lesson:** a tool that says nothing must not count as a tool that found nothing.

## Two sessions, one program

On 22 December two sessions mended the same nine programs at the same time, and until the second pull request was renumbered, two different files could carry one name. On 24 December BetaDistLab was built twice. Roger kept the version that had been through the Virtual Calculator.

- **How it was solved:** for the nine, the two versions were compared fix by fix, and every program got a number of its own (`verify/round126b/README.md`).
- **The lesson:** one session for one program, and a look at the open pull requests and the shared log before the first line is changed.
