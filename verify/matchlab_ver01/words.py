"""The words of MatchLab that make_matchlab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude, 25 December 2026, for ChatGPT's copyedit.  The other screens are in MatchLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "A lab says that a defendant matches a sample from a crime scene. How much does that tell you? This lab shows you with one city."),
  ("BLUE", "1. Change the city with Up and Down. Change the match rate with Left and Right. You can also tap the boxes with a minus and a plus, or tap City to type your own numbers."),
  ("BLUE", "2. Tap Claims. Compare what the lab, the prosecutor and the defense say. Tap one of them to see why it is right or wrong."),
  ("BLUE", "3. Tap Other to add other evidence. Then take the quiz."),
  ("GRAY", "Esc goes back one step. On the first page it ends the program."),
 ]),
 ('Three Different Questions', [
  ("GRN", "Does the defendant match the sample? A lab can test that."),
  ("BLUE", "Did the defendant leave the sample? A match helps to answer that. You also need to know who else could have left it, and what the other evidence says."),
  ("MAG", "Is the defendant guilty? That is for the judge or the jury. A person can leave a sample at a place and commit no crime there."),
  ("BLK", "MatchLab stops at the second question. Every probability in this lab is about who left the sample. None of them is about guilt."),
 ]),
 ("The Lab's Number", [
  ("BLK", "“1 in 100,000” is the random match probability. Of the people who did not leave the sample, about 1 in 100,000 would match it by coincidence."),
  ("BLUE", "To find how many other matches to expect, divide. 1,000,000 other people ÷ 100,000 = 10 other matches."),
  ("GRN", "Ten is an average. One city of this size may have 7 other matches and another may have 13."),
  ("MAG", "A smaller match rate does not always settle the question. If 10,000,000 other people could have left the sample, 1 in 100,000 means about 100 other matches."),
 ]),
 ('Two Fallacies', [
  ("BLK", "A fallacy is a mistake in reasoning."),
  ("MAG", "The prosecutor's fallacy swaps two sentences. “If someone else left it, a match has a probability of 1 in 100,000” becomes “If there is a match, someone else left it with a probability of 1 in 100,000.”"),
  ("DORN", "The defender's fallacy says that other people match, too, so the match is worth nothing. It is also called the defense attorney's fallacy."),
  ("GRN", "Either side can make either mistake. The names tell whom the mistake helps, not who makes it."),
 ]),
 ('Is 1 in 11 Wrong?', [
  ("GRN", "No. If you expect 10 other matches and there is no other evidence, the probability that the defendant left the sample is 1 in 11."),
  ("BLK", "The mistake is what comes next. “So the match is worth nothing” is wrong. The match took the defendant from 1 of 1,000,001 people to 1 of about 11."),
  ("BLK", "“So it is 1 in 11, whatever the witness says” is wrong, too. The 11 people are equally likely only until you hear the other evidence."),
  ("BLUE", "Tap Other and choose Moderate. The odds go from 1 to 10 up to 10 to 1."),
 ]),
 ('Numbers for the Other Evidence', [
  ("BLK", "Each kind of evidence has a likelihood ratio (LR). It tells how many times more probable the evidence is if the defendant left the sample than if someone else did."),
  ("BLUE", "Odds after = odds before × LR. In this lab a 1 in 100,000 match has an LR of 100,000."),
  ("MAG", "We chose 10 for Weak, 100 for Moderate and 10,000 for Strong. Each is the top of the word's range on LRLab's scale (ENFSI, 2015). Weak covers LRs up to 10, so its number could also be 2."),
  ("MAG", "Points away divides by 100, as an alibi might. We chose that number, too."),
  ("GRAY", "In real work the number comes first and the word follows."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Laboratories make mistakes. A mix-up can be far more common than 1 in 100,000, and then the match rate is not the number to worry about. See ErrorRate."),
  ("BLK", "Relatives match more often than strangers do."),
  ("BLUE", "The person who left the sample always matches here. A real test can miss."),
  ("BLUE", "Before the match, everyone in the city is equally likely. In a real case some people could not have been there."),
  ("GRN", "If the police found the defendant by searching a database, the other evidence matters even more. See Chapter 9 of Volume III and ProfileLab."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "LRLab explains the likelihood ratio, the odds before and after the evidence, and the words for an LR."),
  ("BLUE", "BayesTree shows the two parts that the prosecutor swaps as a row and a column of one table."),
  ("BLUE", "DNAMixLR has a page on the prosecutor's fallacy for a DNA mixture."),
  ("BLUE", "IDLab draws how the answer changes with the number of people a skeleton could be."),
  ("GRN", "When the program ends, MK_VALS in Home holds your city, the match rate, the other matches to expect, both probabilities and your quiz score."),
 ]),
 ('Sources', [
  ("BLK", "W. C. Thompson and E. L. Schumann (1987). Interpretation of statistical evidence in criminal trials. Law and Human Behavior 11(3), 167 to 187. They named both fallacies."),
  ("BLK", "McDaniel v. Brown, 558 U.S. 120 (2010). The U.S. Supreme Court describes the prosecutor's fallacy as a mistake about who left a DNA sample."),
  ("BLK", "ENFSI (2015). Guideline for Evaluative Reporting in Forensic Science, page 17. The words for a likelihood ratio."),
  ("BLUE", "Applied Statisticles, Volume III, Chapters 2, 3 and 9."),
  ("GRAY", "The city, the match rate and the quotes are made up. MatchLab beta ver01, December 2026. Roger D. Metcalf."),
 ]),
]
# (who: 1 valid, 2 the prosecutor's fallacy, 3 the defender's fallacy; the quote; why)
QUIZ = [
 (1, "If someone else left the sample, the probability that the defendant would match it is 1 in 100,000.",
     "It supposes that someone else left the sample, and then asks how probable a match is. That is what the lab found."),
 (2, "The defendant matches. So there is only a 1 in 100,000 probability that someone else left the sample.",
     "1 in 100,000 is the probability of a match if someone else left it. About 10 other people match, too."),
 (3, "About 11 people in this city match. So the match tells you nothing about the defendant.",
     "The match ruled out all but about 10 of the 1,000,000 other people. That is a lot to learn."),
 (1, "If there is no other evidence, the probability that the defendant left the sample is about 1 in 11.",
     "It says “if there is no other evidence.” Then all 11 people are equally likely, and 1 in 11 is right."),
 (2, "Only 1% of people have this blood type. The defendant has it. So we are 99% sure who left the blood.",
     "1% tells how many people have the blood type. It does not tell how probable it is that someone else left the blood."),
 (3, "The defendant is just 1 of 11 people who match. It does not matter what the witness saw.",
     "The 11 people are equally likely only when nothing else is known. What the witness saw can tell them apart."),
]
