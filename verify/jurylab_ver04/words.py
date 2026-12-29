"""The words of JuryLab that make_jurylab.py wraps: the Help pages and the pages about the cases, (title, [(colour, paragraph), ...]), and the quiz.
ChatGPT's wording of 25 December 2026, with the source corrections of 26 December (source_corrections.json).  The other screens are in JuryLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "Does the jury pool resemble the community? Did a lawyer strike one group at a higher rate? Compare the counts with what you would expect from random selection."),
  ("BLUE", "1. Tap Pool, Strikes or Jury to see each step in jury selection. You can also use Left and Right."),
  ("BLUE", "2. Change the observed count with Up and Down or tap the minus or plus box. Watch the probability change."),
  ("BLUE", "3. Tap Deal, then 500. How often does a random draw give the observed count or one farther out on that side?"),
  ("BLUE", "4. Tap Menu to explore court cases, enter your own numbers or take the quiz."),
  ("GRAY", "Esc goes back one step. On a main page it ends the program."),
 ]),
 ('Three Steps to a Jury', [
  ("BLUE", "The pool. The court calls people from the community. Another name for this group is the venire."),
  ("GRAY", "A judge may excuse people who cannot be impartial. The lab calls those who remain eligible."),
  ("MAG", "The strikes. Each side can remove some eligible people without first giving a reason. These are peremptory strikes."),
  ("GRN", "The jury. The people who are seated decide the case."),
  ("BLK", "A group's representation can change at each step. Look at all three steps separately."),
 ]),
 ('What “If Random” Means', [
  ("BLK", "Imagine mixing the names in a box and drawing them without looking. Each name has an equal probability."),
  ("BLUE", "The observed count is the number you saw. How often would a random draw give that count or one farther out?"),
  ("BLUE", "If the count is below the expected count, we add the probabilities for that count and all lower counts. At or above the expected count, we include it and all higher counts. Tap the probability box for the two-sided result."),
  ("MAG", "The count sets the side we show. For a one-sided test, choose the side before seeing the count. We flag rounded results below 5% as “unusual” and below 1% as “very unusual.” These are classroom choices."),
 ]),
 ('What It Cannot Show', [
  ("RED", "A small probability means a result this far out on this side would be unusual in a random draw. The number alone cannot explain why it happened."),
  ("BLK", "We assumed the draw was random. We did not find the probability that it was random. MatchLab shows how easy it is to reverse a probability with DNA evidence."),
  ("BLK", "A result that looks ordinary cannot prove the process was fair. An unfair selection process can also produce a count close to what you would expect."),
  ("GRN", "Use the result to decide what to ask next. Who was eligible? Who was struck? What do the records and the lawyers' explanations tell you?"),
 ]),
 ('Look at the Strikes, Too', [
  ("BLK", "Choose Menu, Cases, Flowers and then Jury. Only 1 of 12 jurors was Black. Drawing 12 at random from 26 gives 0 or 1 Black juror about 12% of the time."),
  ("MAG", "Tap Strikes. The State struck 5 Black people in 6 strikes. About 1 in 1,900 random sets of strikes would remove 5 or 6."),
  ("BLK", "A jury is small, and both sides help select it. The jury alone can hide a pattern in one side's strikes."),
  ("GRN", "Try 10 random strikes among 36 people. If only 2 are in the group, both are struck about 7% of the time."),
 ]),
 ('Dealing at Random', [
  ("BLK", "For Strikes and Jury, imagine drawing names from a box without putting any back. For Pool, the probability of drawing a group member stays the same on each draw."),
  ("BLUE", "Each bar shows how many deals gave that count. Magenta marks the counts in the one-sided result. The green lines show how many deals to expect at each count."),
  ("BLUE", "Tap 500 several times. The percentage tends toward the exact probability, but it can move away on any one tap."),
  ("GRAY", "The page keeps up to 5,000 deals. A large pool takes longer. Esc stops a long deal."),
 ]),
 ('What Judges Do With It', [
  ("BLK", "For jury pools, a defendant must first show that a distinctive group's proportion is unfairly low compared with its proportion of the community and that systematic exclusion caused the gap (Duren, 1979, and Berghuis, 2010)."),
  ("BLK", "Batson v. Kentucky (1986) gives three steps for strikes. First, do the facts suggest racial discrimination? If so, the prosecutor must give a race-neutral reason. Then the judge decides if there was intentional discrimination."),
  ("BLK", "The jury itself need not mirror the community (Taylor v. Louisiana, 1975)."),
  ("RED", "This page is a short summary for a class. It is not legal advice."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Lawyers may strike people one at a time and never reach the end of the list. We give each set of the same size an equal probability."),
  ("BLK", "A judge's decisions to excuse people can also change who remains. This lab does not model those decisions."),
  ("BLK", "For the community percentage, use adults who can serve on a jury. A count of all residents also includes children and others who may be ineligible."),
  ("BLUE", "We assume the community is large enough that each draw barely changes the percentage. That lets us use a fixed probability and the binomial distribution for Pool."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "In FitCheck, try Castaneda v. Partida (1977). The Court used standard deviations to examine the selection of 870 people called for grand jury service."),
  ("BLUE", "Use EpiStats to try Fisher's exact test on a table with two rows and two columns."),
  ("BLUE", "DrugSampLab uses the same hypergeometric distribution to find how many units to test."),
  ("BLUE", "MatchLab shows how easy it is to reverse a conditional probability."),
  ("GRN", "On exit, JB_VALS in Home saves the step, observed count, total selected, expected count, one-sided probability, deal counts and quiz results."),
 ]),
 ('Sources', [
  ("BLK", "U.S. Supreme Court: Whitus v. Georgia, 385 U.S. 545 (1967). Taylor v. Louisiana, 419 U.S. 522 (1975). Castaneda v. Partida, 430 U.S. 482 (1977). Duren v. Missouri, 439 U.S. 357 (1979). Batson v. Kentucky, 476 U.S. 79 (1986). J.E.B. v. Alabama ex rel. T.B., 511 U.S. 127 (1994). Miller-El v. Cockrell, 537 U.S. 322 (2003). Miller-El v. Dretke, 545 U.S. 231 (2005). Berghuis v. Smith, 559 U.S. 314 (2010). Flowers v. Mississippi, 588 U.S. 284 (2019)."),
  ("BLUE", "The binomial and hypergeometric distributions: Applied Statisticles, Volume III, Chapter 11."),
  ("GRAY", "The first county is made up. JuryLab beta ver04, December 2026. Roger D. Metcalf."),
 ]),
]
CASES = [
 ('A Made-Up County', [
  ("BLK", "Women make up half of those eligible for jury service. The court calls 60 people for jury service. Only 21 are women."),
  ("BLK", "After some people are excused, 14 women and 22 men remain eligible. One lawyer uses 7 of 10 strikes on women."),
  ("BLK", "Three of the 12 jurors are women."),
  ("GRAY", "We made up the county and its numbers."),
 ]),
 ('Whitus v. Georgia (1967)', [
  ("BLK", "At least 7 of 90 people called were Black. Black people made up 27.1% of county taxpayers. The jury list drew on tax records kept by race. The Court assumed 27% of the list was Black. We use 7 as an example."),
  ("GRN", "The Supreme Court reversed the judgments. The State had failed to explain the gap."),
  ("MAG", "The Court reported 0.000006 for 7. It gave no calculation and did not need that number to decide the case. Our binomial model gives about 0.0000035 for exactly 7 and 0.0000045 for 7 or fewer."),
  ("GRAY", "385 U.S. 545, footnote 2"),
 ]),
 ('J.E.B. v. Alabama (1994)', [
  ("BLK", "Alabama sought to establish paternity and collect child support. After the court excused three people, 10 men and 23 women remained eligible."),
  ("BLK", "The State used 9 of 10 strikes on men. The man's lawyer used all but one strike on women. Every juror selected was a woman."),
  ("GRN", "The Court held that neither side may strike a prospective juror solely because of gender."),
  ("GRAY", "511 U.S. 127. The opinion gives no jury size. The Jury screen therefore has no counts for this case."),
 ]),
 ('Miller-El v. Dretke (2005)', [
  ("BLK", "In a 1986 Dallas County, Texas, murder trial, 11 Black people and 31 others were eligible. Prosecutors used 10 of their 14 strikes on Black people and 4 on the others. One Black juror served."),
  ("MAG", "The Court wrote, “Happenstance is unlikely to produce this disparity.”"),
  ("GRN", "The Supreme Court ruled for Miller-El. Beyond the counts, it compared the reasons for striking Black people with the answers of white people the prosecutors kept."),
  ("GRAY", "545 U.S. 231. For counts, see Miller-El v. Cockrell, 537 U.S. 322 (2003). We assume a jury of 12."),
 ]),
 ('Berghuis v. Smith (2010)', [
  ("BLK", "In Kent County, Michigan, 7.28% of those eligible for jury service were Black. Smith's panel had 60 to 100 people. At most 3 were Black."),
  ("MAG", "We use 3 of 100 as one example. In 100 random draws at 7.28%, the probability of 3 or fewer is about 6.1%."),
  ("GRN", "The Supreme Court ruled against Smith. The state court could reasonably find the evidence insufficient."),
  ("BLK", "Smith had to show systematic exclusion. Each measure of the gap has limits, the Court noted."),
  ("GRAY", "559 U.S. 314"),
 ]),
 ('Flowers v. Mississippi (2019)', [
  ("BLK", "Mississippi tried Curtis Flowers six times for the same murders. At trial 6, the State considered 26 prospective jurors, 6 Black and 20 white. The State used 5 of its 6 strikes on Black prospective jurors. One Black juror and 11 white jurors served."),
  ("GRN", "The Court ruled for Flowers. The majority said the State tried to strike 41 of the 42 Black prospective jurors it could have struck. The record lacks race data on prospective jurors in trial 5. At trial 6 the State questioned Black and white prospective jurors differently."),
  ("GRAY", "588 U.S. 284"),
 ]),
]
# (1 OK, 2 it goes too far; the statement; why)
QUIZ = [
 (1, "If the strikes were random, 7 or more women would be struck about 2 times in 100.",
     "The key word is “if.” If the strikes were random, the probability of striking 7 or more women would be about 2.4%."),
 (2, "There is only a 2.4% probability that the strikes were random.",
     "It reverses the question. We assumed random strikes to get 2.4%. That number cannot tell us how likely random selection was."),
 (2, "The lawyer struck these 7 women because they were women.",
     "The count alone cannot tell us why the lawyer struck anyone. What reasons did the lawyer give?"),
 (1, "Striking 7 or more women would be unusual at random. We should ask why.",
     "It identifies an unusual result and asks for an explanation. It leaves the reason open."),
 (2, "If random selection gives a result like this 20% of the time, the selection must be fair.",
     "A result that occurs 20% of the time may look ordinary. An unfair process can also produce it."),
 (1, "If just 2 of the 36 were women, 10 random strikes would remove both about 7% of the time.",
     "With just 2 women in a group of 36, even striking both occurs about 7% of the time at random. Small groups can hide a pattern."),
]
