"""The words of DisparityLab that make_disparitylab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), the pages about
the examples, and the quiz.  Drafted by Claude and copyedited by ChatGPT, 25 and 26 December 2026 (source_corrections.json).  The other screens are in
DisparityLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "A company hires applicants from two groups at different rates. How large is the gap? How unusual would it be if group membership made no difference?"),
  ("BLUE", "1. Which checks flag the gap? A flag tells you to look closer."),
  ("BLUE", "2. Press Right to make the groups larger. The rates stay the same. Do the same checks flag the gap?"),
  ("BLUE", "3. Press Up or Down to change the number picked in group 2 by one. Or tap the plus or minus box."),
  ("BLUE", "4. Tap a check to see the arithmetic. Tap Cases for examples from court decisions. Then try the quiz."),
  ("GRAY", "Esc goes back one step. On the first page, Esc quits."),
 ]),
 ('Three Different Questions', [
  ("BLK", "Four-fifths compares rates. Divide the lower rate by the higher one. A ratio below 80% gets a flag."),
  ("BLUE", "How far is the count from what we'd expect if both groups had the same selection probability? We flag a gap of more than 2 standard deviations (SDs)."),
  ("MAG", "Fisher's exact test asks how unusual this split would be if we drew names at random. We flag a two-sided p-value below 0.05."),
  ("GRN", "The first check measures relative size. The other two also take the number of people into account."),
 ]),
 ('Why They Disagree', [
  ("BLK", "Keeping both selection rates fixed leaves the ratio unchanged. Compare 7 of 20 with 10 of 20. The ratio is 35% / 50% = 70%."),
  ("BLUE", "With 20 people per group the gap is 0.96 SDs. With 200 per group at the same rates, the ratio is still 70%, but the gap is now 3.03 SDs."),
  ("MAG", "In small groups, random draws can give large gaps. Sometimes only four-fifths flags the difference."),
  ("MAG", "With many people, even a small gap can be unusual under random selection. The SD and Fisher checks may flag it even when the ratio exceeds 80%."),
 ]),
 ('What a Flag Cannot Tell', [
  ("RED", "A flag does not prove discrimination. The groups may differ in training, for example. The numbers alone cannot tell you what caused the gap."),
  ("RED", "A process can be unfair even if no check flags it. Small groups can make a difference hard to detect."),
  ("BLK", "Suppose one group has 9 hires in 10 applicants and the other has 10 in 10. The 90% ratio gets no flag."),
  ("BLUE", "In court, the judge or jury can also consider how people were selected and why."),
 ]),
 ('The Four-Fifths Rule', [
  ("BLK", "The 1978 federal hiring guidelines included this rule of thumb (29 CFR 1607.4(D)). The agencies used it to identify differences worth examining."),
  ("BLUE", "Smaller gaps could matter if statistically and practically significant. A larger gap based on few cases might lack statistical significance."),
  ("MAG", "On Dec. 8, 2026, the Equal Employment Opportunity Commission (EEOC) voted to rescind its selection standards, effective 30 days after publication in the Federal Register. Check the current status."),
  ("GRN", "Title VII still covers disparate impact."),
 ]),
 ("The SD Check and Castaneda", [
  ("BLK", "In Castaneda v. Partida (1977), a county called 870 people for grand jury service. About 688 Mexican Americans were expected. Only 339 were called."),
  ("BLUE", "The gap was about 29 SDs. The Supreme Court said more than two or three SDs would cast doubt on random selection in a large sample."),
  ("MAG", "We chose 2 as the cutoff for this lab. The Court did not set a single cutoff for every case."),
  ("GRN", "Castaneda compared a group with a county population. This lab compares two groups. To try the original example, open FitCheck."),
 ]),
 ("Fisher's Exact Test", [
  ("BLK", "Imagine drawing the same number of names at random without replacement. Find the probability of the observed split between the two groups."),
  ("BLUE", "Add the probabilities of equally rare or rarer splits."),
  ("RED", "That sum is the two-sided p-value. It cannot tell you the probability that the process was fair."),
  ("MAG", "We use 0.05 by convention. Tap the third check to compare one direction with both directions."),
 ]),
 ('What We Chose and Left Out', [
  ("BLUE", "Exactly 80%, 2 SDs or 0.05 gives no flag for that check. Near a cutoff, you may see extra digits to show which side you're on."),
  ("BLUE", "A small-sample warning means at least one expected count, selected or left out, is below 5."),
  ("BLK", "Which people belong in each group? The lab cannot tell who applied or who qualified. That choice can change your comparison."),
  ("BLK", "The lab compares two groups at one step. It treats each entry as a different person."),
  ("GRAY", "Rates can change over time. Combining years can hide a difference."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "FitCheck uses an exact binomial test to compare the grand jury count in Castaneda with the county."),
  ("BLUE", "TTestLabG compares two proportions. The size of its pooled z, ignoring the sign, gives the gap in SDs."),
  ("BLUE", "EpiStats graphs Fisher's test for totals up to 2,000."),
  ("BLUE", "RiskLab asks whether a risk score treats two groups alike."),
  ("BLUE", "PowerViz explores how sample size affects the probability of detecting a difference."),
  ("GRN", "After you quit, DY_VALS in Home keeps the four counts, rate ratio as a percent, gap in SDs, both p-values, flag count and quiz score."),
 ]),
 ('Sources for the Checks', [
  ("BLK", "Uniform Guidelines on Employee Selection Procedures (1978), 29 CFR 1607.4(D), and the agencies' Questions and Answers (1979), numbers 11 and 18 to 24."),
  ("BLK", "EEOC news release, December 8, 2026: a final rule to withdraw the selection standards in the Guidelines."),
  ("BLK", "Castaneda v. Partida, 430 U.S. 482, 496 to 497, note 17 (1977)."),
  ("BLK", "Watson v. Fort Worth Bank and Trust, 487 U.S. 977 (1988), note 3, by four justices: four-fifths is no more than a rule of thumb for the courts."),
 ]),
 ('Sources for the Cases', [
  ("BLK", "Connecticut v. Teal, 457 U.S. 440 (1982)."),
  ("BLK", "Waisome v. Port Authority of New York and New Jersey, 948 F.2d 1370 (2d Cir. 1991)."),
  ("BLK", "Jones v. City of Boston, 752 F.3d 38 (1st Cir. 2014)."),
  ("BLUE", "Tap Cases to see how the courts used these numbers."),
  ("GRAY", "The first example and the quiz are made up. DisparityLab beta ver03, December 2026. Roger D. Metcalf."),
 ]),
]
# (line of the menu, title over the page, name of group 1, of group 2, verb, picked 1, people 1, picked 2, people 2, paragraphs)
CASES = [
 ("First example (made up)", "First example", "Group 1", "Group 2", "hired", 10, 20, 7, 20, [
  ("BLK", "In this example, a company hires 10 of 20 applicants from group 1 and 7 of 20 from group 2. The rates are 50% and 35%. We made up this example."),
  ("BLUE", "Only the four-fifths rule flags the gap. With groups this small, random draws often give gaps this large."),
  ("GRN", "Press Right a few times. The rates stay at 50% and 35%. When do the other checks flag the gap?"),
 ]),
 ("Four people hired (EEOC, 1979)", "Four people hired", "Men", "Women", "hired", 3, 20, 1, 10, [
  ("BLK", "In a 1979 example, federal agencies described an employer who hired 3 of 20 men and 1 of 10 women."),
  ("BLUE", "The women's hiring rate is 66.7% of the men's rate. Four-fifths flags the gap, but the agencies cautioned against drawing conclusions from just four hires."),
  ("GRN", "Press Up once. If one more woman gets a job, which group now has the higher hiring rate?"),
  ("GRAY", "Source: Questions and Answers on the Uniform Guidelines (1979), number 20."),
 ]),
 ("Connecticut v. Teal, 1982", "Connecticut v. Teal", "White candidates", "Black candidates", "passed", 206, 259, 26, 48, [
  ("BLK", "Connecticut used a written test for promotion to supervisor. Of the candidates who took it, 206 of 259 white candidates and 26 of 48 Black candidates passed."),
  ("BLUE", "All three checks flag the gap."),
  ("BLK", "The state pointed to the final promotion rates. It promoted 22.9% of Black candidates and 13.5% of white candidates."),
  ("MAG", "The Supreme Court held that the final rates did not bar a challenge to the test that screened people out."),
  ("GRAY", "Source: 457 U.S. 440, note 4 for the counts."),
 ]),
 ("Waisome v. Port Auth., 1991", "Waisome, 1991", "White candidates", "Black candidates", "passed", 455, 508, 50, 64, [
  ("BLK", "Police officers took a written test to become sergeants. 455 of 508 white candidates and 50 of 64 Black candidates passed."),
  ("BLUE", "Four-fifths does not flag the gap. The other two checks do. The court also reported a gap of 2.68 SDs."),
  ("MAG", "The appeals court found little practical difference in pass rates. Press Up twice. If two more Black candidates pass, does the gap still exceed 2 SDs?"),
  ("BLK", "The court sent the case back to consider how scores affected rank on the list and who got promoted."),
  ("GRAY", "Source: 948 F.2d 1370 (2d Cir. 1991)."),
 ]),
 ("Jones v. City of Boston, 2014", "Jones v. Boston, 2014", "White group", "Black group", "passed", 10805, 10835, 4167, 4222, [
  ("BLK", "Boston police tested officers' and cadets' hair for drugs. In 1999-2006, 30 of 10,835 tests in the white group and 55 of 4,222 in the Black group were positive."),
  ("BLUE", "The pass rate ratio is about 99%. Only the SD and Fisher checks flag the gap. The court reported 7.14 SDs. Our two-group calculation gives 7.55."),
  ("MAG", "The appeals court said the plaintiffs made an initial showing of disparate impact. It sent the case back to weigh job needs and less harmful alternatives. That ruling left liability undecided."),
  ("BLK", "The same person could appear in several years. The lab treats each test as a separate person."),
  ("GRAY", "Source: 752 F.3d 38 (1st Cir. 2014)."),
 ]),
]
# (who: 1 valid, 2 too far, 3 mix-up; the quote; why)
QUIZ = [
 (1, "Group 2's rate is 70% of group 1's rate. So the four-fifths rule flags this gap.",
     "The ratio is 70%, below the 80% cutoff. That is enough for this flag."),
 (1, "With just 20 per group, a gap like 7 versus 10 could easily occur in a random draw.",
     "For 10 of 20 versus 7 of 20, p = 0.5231. Random draws give a split at least this unusual about half the time."),
 (2, "p is 0.003. That proves the company intended to discriminate.",
     "A small p-value tells us the split would be unusual under random selection. It cannot establish intent."),
 (2, "None of the checks flags this gap. That proves the company hired people fairly.",
     "Small groups can give no flags even when the process is unfair."),
 (3, "p is 0.04. The probability that hiring was fair must be 4%.",
     "The test assumes equal selection probabilities. It cannot tell you the probability that assumption is true."),
 (3, "One rate is 99% of the other. That tells us the gap must be due to random variation.",
     "A 99% ratio compares two rates. Without group sizes, it tells us little about how unusual the gap is."),
]
