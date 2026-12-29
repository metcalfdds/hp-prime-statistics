"""The words of MatchLab that make_matchlab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude and edited by ChatGPT, 25 December 2026; five paragraphs of Help from ChatGPT's source audit, 26 December 2026.  The other screens are in MatchLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "The defendant matches a sample from a crime scene. What does that tell you? Start with a city of 1,000,000 other people who could have left it."),
  ("BLUE", "1. Use Up or Down to change the number of people. Use Left or Right to change the match rate. You can also tap the minus or plus boxes or enter values in City."),
  ("BLUE", "2. Tap Claims. Read what the lab, the prosecutor and the defense say. Tap a claim to see the reasoning."),
  ("BLUE", "3. Tap Other to add evidence. Then try the quiz."),
  ("GRAY", "Esc goes back one step. On the first page, Esc quits."),
 ]),
 ('Three Different Questions', [
  ("GRN", "Does the defendant match the sample? A lab can test that."),
  ("BLUE", "Did the defendant leave it? The match helps you weigh that possibility. Who else could have left the sample? What does the other evidence tell you?"),
  ("MAG", "Is the defendant guilty? The judge or jury decides. Someone can leave a sample at a crime scene without committing a crime."),
  ("BLK", "MatchLab asks who left the sample. It shows how the match and other evidence affect that probability. It never calculates a probability of guilt."),
 ]),
 ("The Lab's Number", [
  ("BLK", "“1 in 100,000” is the random match probability. If someone else left the sample, the probability that the defendant would match it is 1 in 100,000."),
  ("BLUE", "To find the expected number of other matches, divide. 1,000,000 ÷ 100,000 = 10 other matches."),
  ("GRN", "Ten is an average. In one city you might find 7 other matches. In another you might find 13."),
  ("MAG", "Even a rare match can turn up many times. With 10,000,000 other people and a rate of 1 in 100,000, expect about 100 other matches."),
 ]),
 ('Two Fallacies', [
  ("BLK", "A fallacy is a mistake in reasoning."),
  ("MAG", "The prosecutor's fallacy reverses the question. “If someone else left it, the match rate is 1 in 100,000” becomes “A match means the probability someone else left it is 1 in 100,000.”"),
  ("DORN", "The defender's fallacy dismisses the match because others might match too. You may also hear it called the defense attorney's fallacy."),
  ("GRN", "Either side can make either mistake. The names tell you whose argument the mistake favors."),
 ]),
 ('Is 1 in 11 Wrong?', [
  ("GRN", "No. We expect 10 other matches. If everyone starts equally likely, the probability that the defendant left the sample is 1 in 11 with the match alone."),
  ("BLK", "The mistake is to say, “So the match tells us nothing.” The probability rose from 1 in 1,000,001 before the match to 1 in 11 afterward."),
  ("BLK", "“It stays 1 in 11, whatever the witness says.” That ignores other evidence. A witness might help distinguish one person who matches from another."),
  ("BLUE", "With the match alone, the odds are 1 to 10. Tap Other, then Moderate. Now the odds are 10 to 1."),
 ]),
 ('Numbers for the Other Evidence', [
  ("BLK", "A likelihood ratio (LR) compares how probable the evidence is if the defendant left the sample with how probable it is if someone else did."),
  ("BLUE", "In our example, the source always matches. Anyone else matches with a probability of 1 in 100,000. Multiply the starting odds by 100,000."),
  ("MAG", "We chose 10 for Weak, 100 for Moderate and 10,000 for Strong. These examples use LRLab's ranges. Each label covers many values."),
  ("MAG", "Points away divides the odds by 100, as an alibi might. We picked 100 for this example."),
  ("GRAY", "Find the LR first. Then choose a label."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "A lab can mix up two samples. The probability of a random match tells you nothing about how often the lab makes mistakes. See ErrorRate."),
  ("BLK", "Close relatives may match more often than strangers."),
  ("BLUE", "In this model the person who left the sample always matches. A real test can miss a match."),
  ("BLUE", "Everyone starts equally likely. In real cases some people could not have been there. We assume the match and other evidence are independent whether the defendant or someone else left the sample."),
  ("GRN", "A database search differs from testing a suspect chosen before the match. See ProfileLab and Volume III, Chapter 9."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "LRLab explains the likelihood ratio, the odds before and after the evidence, and the words for an LR."),
  ("BLUE", "BayesTree shows why reading down a column can give a different answer from reading across a row."),
  ("BLUE", "DNAMixLR has a page on the prosecutor's fallacy for a DNA mixture."),
  ("BLUE", "IDLab shows how the probability changes as the list of possible identities for a skeleton grows."),
  ("GRN", "When you quit, MK_VALS in Home keeps the number of others, match rate, expected other matches, both probabilities, the other evidence's LR and quiz score."),
 ]),
 ('Sources', [
  ("BLK", "W. C. Thompson and E. L. Schumann (1987). Interpretation of statistical evidence in criminal trials. Law and Human Behavior 11(3), 167 to 187. They named both fallacies."),
  ("BLK", "McDaniel v. Brown, 558 U.S. 120 (2010). The U.S. Supreme Court describes the prosecutor's fallacy as a mistake about who left a DNA sample."),
  ("BLK", "ENFSI (2015). Guideline for Evaluative Reporting in Forensic Science, pp. 17 to 18. LRLab adapts the labels."),
  ("BLUE", "Applied Statisticles, Volume III, Chapters 2, 3 and 9."),
  ("GRAY", "The city, the match rate and the quotes are made up. MatchLab beta ver03, December 2026. Roger D. Metcalf."),
 ]),
]
# (who: 1 valid, 2 the prosecutor's fallacy, 3 the defender's fallacy; the quote; why)
QUIZ = [
 (1, "If someone else left the sample, the probability that the defendant would match it is 1 in 100,000.",
     "Start by assuming someone else left the sample. The lab gives the probability of a match on that assumption."),
 (2, "The defendant matches. The probability someone else left the sample must be just 1 in 100,000.",
     "The 1 in 100,000 assumes someone else left the sample. The claim turns the question around."),
 (3, "About 11 people here match. So the match tells us nothing about the defendant.",
     "The match raises the probability from 1 in 1,000,001 to 1 in 11. That's quite a change."),
 (1, "If there is no other evidence, the probability that the defendant left the sample is about 1 in 11.",
     "The key words are “if there is no other evidence.” With equal starting probabilities, the result is 1 in 11."),
 (2, "Only 1% have this blood type. The defendant has it, so we're 99% sure it's the defendant's blood.",
     "The 1% describes how common the blood type is. It cannot tell us whose blood this is."),
 (3, "The defendant is just 1 of 11 people who match. It does not matter what the witness saw.",
     "A witness may help distinguish among people who match. The claim ignores that evidence."),
]
