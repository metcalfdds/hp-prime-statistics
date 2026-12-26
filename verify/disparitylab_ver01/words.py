"""The words of DisparityLab that make_disparitylab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), the pages about
the examples, and the quiz.  Drafted by Claude, 25 December 2026, for ChatGPT's copyedit.  The other screens are in
DisparityLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "Two groups applied. One group was picked more often. Is the gap large? Could it be a coincidence? This lab runs three checks."),
  ("BLUE", "1. Look at the first page. Which checks flag the gap? A flag means: look closer."),
  ("BLUE", "2. Press Right. The rates stay the same, but there are more people. Watch which checks change."),
  ("BLUE", "3. Press Up or Down to pick one more or one fewer in group 2. You can also tap the boxes with a minus and a plus."),
  ("BLUE", "4. Tap a check to see how it works. Tap Cases for real court cases. Then take the quiz."),
  ("GRAY", "Esc goes back one step. On the first page it ends the program."),
 ]),
 ('Three Different Questions', [
  ("BLK", "The four-fifths rule asks how large the gap is. It divides the lower rate by the higher one. It flags a gap under 80%."),
  ("BLUE", "Castaneda's standard deviations (SDs) ask how far the count is from what you would expect if the group made no difference. This lab flags more than 2 SDs."),
  ("MAG", "Fisher's exact test asks how often picks that ignore the group would give a gap at least this unusual. This lab flags a p under 0.05."),
  ("GRN", "The first question is about size. The other two are about coincidence. That is why the answers can differ."),
 ]),
 ('Why They Disagree', [
  ("BLK", "The four-fifths rule does not look at the number of people. 7 of 20 against 10 of 20 gives 70%. So does 700 of 2,000 against 1,000 of 2,000."),
  ("BLUE", "The other two checks do look at it. With 20 in each group the gap is 0.96 SDs. With 200 in each group the same rates give 3.03 SDs."),
  ("MAG", "A few people: a large gap can be a coincidence. Four-fifths may flag it when the other two do not."),
  ("MAG", "Many people: a small gap can be hard to explain by coincidence. The other two may flag it when four-fifths does not."),
 ]),
 ('What a Flag Cannot Tell', [
  ("RED", "A flag does not prove discrimination. The gap may have another cause, such as different training. The numbers cannot tell you which."),
  ("RED", "No flag does not prove that the process was fair. With few people, even an unfair process can go without a flag."),
  ("BLK", "Four-fifths gives no flag even when a rule keeps out one person in ten from one group and nobody from the other."),
  ("BLUE", "In court, numbers can start the inquiry. The judge or the jury also looks at how the picks were made and at the reasons."),
 ]),
 ('The Four-Fifths Rule', [
  ("BLK", "It comes from federal guidelines for hiring tests, written in 1978 (29 CFR 1607.4(D)). The agencies called it a rule of thumb, not a legal definition."),
  ("BLUE", "The same guidelines said that a smaller gap can matter if it is significant, and that a larger gap may not if the numbers are small."),
  ("MAG", "On December 8, 2026, the U.S. Equal Employment Opportunity Commission (EEOC) voted to withdraw it, with effect 30 days after the new rule is published. The law itself, Title VII, was not changed. Look up what has happened since."),
  ("GRN", "You will still meet the rule in older cases and in books."),
 ]),
 ("Castaneda's SDs", [
  ("BLK", "In Castaneda v. Partida (1977) a county had called 870 people for grand juries. About 688 Mexican Americans were expected and 339 were called. The gap was about 29 SDs."),
  ("BLUE", "The Supreme Court wrote that, for such large samples, a gap of more than two or three SDs would make a social scientist doubt a random drawing."),
  ("MAG", "The Court gave a range, not one number. We chose 2 for the flag."),
  ("GRN", "Castaneda compared one group with a whole county. This lab compares two groups, as later courts have done. FitCheck runs Castaneda's own numbers."),
 ]),
 ("Fisher's Exact Test", [
  ("BLK", "Put every name in a hat. Draw as many as were picked, without looking at the group. Count how often the split is at least as unusual as the real one. That is p."),
  ("BLUE", "It counts every possible split, so it also works with few people."),
  ("RED", "p is not the probability that the process was fair. It is worked out as if the group made no difference."),
  ("MAG", "0.05 is a custom, not a law. This p counts unusual splits in both directions. Tap the third check to see one direction alone."),
 ]),
 ('What We Chose and Left Out', [
  ("BLUE", "We chose 80%, 2 SDs and 0.05. A gap at the line itself gets no flag. The lab works with every digit and rounds only what it shows."),
  ("BLUE", "The lab warns you when a sample is small: when fewer than 5 people are expected to be picked, or not picked, in a group."),
  ("BLK", "The lab does not ask who was qualified or who applied. In court, choosing the right people to compare can decide the case."),
  ("BLK", "It treats each person as picked separately. It looks at one step only, and at two groups only."),
  ("GRAY", "A gap can also differ from year to year. Adding years together can hide that."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "FitCheck has Castaneda v. Partida: one group against a county, with an exact test."),
  ("BLUE", "TTestLabG takes you through the test of two proportions in five steps. Its z is the number of SDs in this lab."),
  ("BLUE", "EpiStats draws every split behind Fisher's exact test."),
  ("BLUE", "RiskLab asks whether a risk score treats two groups alike."),
  ("BLUE", "PowerViz shows how many people a study needs to notice a gap."),
  ("GRN", "When the program ends, DY_VALS in Home holds the four counts, the percent, the SDs, both p-values, the number of flags and your quiz score."),
 ]),
 ('Sources: the Rules', [
  ("BLK", "Uniform Guidelines on Employee Selection Procedures (1978), 29 CFR 1607.4(D), and the agencies' Questions and Answers (1979), numbers 11 and 18 to 24."),
  ("BLK", "EEOC news release, December 8, 2026: a final rule to withdraw the selection standards in the Guidelines."),
  ("BLK", "Castaneda v. Partida, 430 U.S. 482, 496 to 497, note 17 (1977)."),
  ("BLK", "Watson v. Fort Worth Bank and Trust, 487 U.S. 977 (1988), note 3, by four justices: four-fifths is no more than a rule of thumb for the courts."),
 ]),
 ('Sources: the Cases', [
  ("BLK", "Connecticut v. Teal, 457 U.S. 440 (1982)."),
  ("BLK", "Waisome v. Port Authority of New York and New Jersey, 948 F.2d 1370 (2d Cir. 1991)."),
  ("BLK", "Jones v. City of Boston, 752 F.3d 38 (1st Cir. 2014)."),
  ("BLUE", "Tap Cases, choose one, and read what happened."),
  ("GRAY", "The first example and the quiz are made up. DisparityLab beta ver01, December 2026. Roger D. Metcalf."),
 ]),
]
# (line of the menu, title over the page, name of group 1, of group 2, verb, picked 1, people 1, picked 2, people 2, paragraphs)
CASES = [
 ("First example (made up)", "First example", "Group 1", "Group 2", "hired", 10, 20, 7, 20, [
  ("BLK", "A company hires 10 of 20 people from group 1 and 7 of 20 people from group 2. The company and the numbers are made up."),
  ("BLUE", "The four-fifths rule flags the gap. The other two checks do not. With so few people, a gap like this is often a coincidence."),
  ("GRN", "Now press Right a few times. The rates stay at 50% and 35%. When do the other two checks flag the gap, too?"),
 ]),
 ("Four people hired (EEOC, 1979)", "Four people hired", "Men", "Women", "hired", 3, 20, 1, 10, [
  ("BLK", "The federal agencies used this example in 1979 to explain their own rule. 3 of 20 men and 1 of 10 women were hired."),
  ("BLUE", "The women's rate is 66.7% of the men's rate, so four-fifths flags it. The agencies answered that four hires are too few to decide anything."),
  ("GRN", "Try it. Press Up once. One more woman turns the whole picture around."),
  ("GRAY", "Source: Questions and Answers on the Uniform Guidelines (1979), number 20."),
 ]),
 ("Connecticut v. Teal, 1982", "Connecticut v. Teal", "White candidates", "Black candidates", "passed", 206, 259, 26, 48, [
  ("BLK", "Connecticut gave a written test to employees who wanted to become supervisors. 206 of 259 white candidates and 26 of 48 Black candidates passed."),
  ("BLUE", "All three checks flag the gap."),
  ("BLK", "In the end the state promoted a larger part of the Black candidates (22.9%) than of the white ones (13.5%). It said that this settled the matter."),
  ("MAG", "The Supreme Court disagreed. A good final result did not stop those who failed the test from bringing their case."),
  ("GRAY", "Source: 457 U.S. 440, note 4 for the counts."),
 ]),
 ("Waisome v. Port Auth., 1991", "Waisome, 1991", "White candidates", "Black candidates", "passed", 455, 508, 50, 64, [
  ("BLK", "Police officers took a written test to become sergeants. 455 of 508 white candidates and 50 of 64 Black candidates passed."),
  ("BLUE", "Four-fifths does not flag the gap. The other two checks do. The court wrote 2.68 SDs, too."),
  ("MAG", "The court of appeals agreed that the gap in passing was too small to matter in practice. With two more Black candidates passing, it would not have been significant. Press Up twice."),
  ("BLK", "The case went on. The scores also set each person's place on the list, and the court sent that question back."),
  ("GRAY", "Source: 948 F.2d 1370 (2d Cir. 1991)."),
 ]),
 ("Jones v. City of Boston, 2014", "Jones v. Boston, 2014", "White officers", "Black officers", "passed", 10805, 10835, 4167, 4222, [
  ("BLK", "Boston tested its police officers' hair for drugs every year from 1999 to 2006. 30 of 10,835 white results and 55 of 4,222 Black results were positive."),
  ("BLUE", "Almost everybody passed, so four-fifths sees 99% and gives no flag. The other two checks do. The court wrote more than 7 SDs."),
  ("MAG", "The court of appeals would not let the four-fifths rule outweigh the other evidence. It sent back the question whether the test was needed for the job. It did not decide that the city had discriminated."),
  ("BLK", "The city said that many people were counted in several years. The checks take every result as a different person."),
  ("GRAY", "Source: 752 F.3d 38 (1st Cir. 2014)."),
 ]),
]
# (who: 1 valid, 2 too far, 3 mix-up; the quote; why)
QUIZ = [
 (1, "Group 2's rate is 70% of group 1's rate. So the four-fifths rule flags this gap.",
     "70% is under 80%. The quote says which check it used and stops there."),
 (1, "With only 20 people in each group, a gap like this could easily be a coincidence.",
     "With 10 of 20 against 7 of 20, p is 0.5231. Picks that ignore the group give a gap like this about half the time."),
 (2, "p is 0.003. That proves that the company meant to discriminate.",
     "The gap is hard to explain by coincidence. But the numbers do not show why it is there, or what anyone meant."),
 (2, "None of the three checks flags the gap. That proves that the hiring was fair.",
     "With few people, even an unfair process can go without a flag. No flag means only that these numbers do not show it."),
 (3, "p is 0.04. So there is a 4% probability that the hiring was fair.",
     "p is worked out as if the group made no difference. It cannot also tell how probable that is."),
 (3, "One rate is 99% of the other. So the gap must be a coincidence.",
     "Four-fifths measures how large a gap is. It cannot tell a coincidence. With thousands of people, even 99% can be hard to explain."),
]
