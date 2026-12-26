"""The words of JuryLab that make_jurylab.py wraps: the Help pages and the pages about the cases, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude, 25 December 2026, for ChatGPT's copyedit.  The other screens are in JuryLab_template.txt."""
HELP = [
 ('Start Here', [
  ("BLK", "Is a jury pool like its community? Did a lawyer strike one group more than another? This lab compares the real numbers with random picking."),
  ("BLUE", "1. Tap Pool, Strikes and Jury, or use Left and Right. Each page is one step on the way to a jury."),
  ("BLUE", "2. Change the real number with Up and Down, or tap the boxes with a minus and a plus. Watch the probability change."),
  ("BLUE", "3. Tap Deal. The calculator picks at random up to 500 times in a row, and you see how often it does what really happened."),
  ("BLUE", "4. Tap Menu for real court cases, your own numbers and a quiz."),
  ("GRAY", "Esc goes back one step. On a main page it ends the program."),
 ]),
 ('Three Steps to a Jury', [
  ("BLUE", "The pool. The court calls people from the community. Lawyers also call this group the venire."),
  ("GRAY", "The judge excuses some people, such as a person who cannot be fair. The people who are left are the eligible people."),
  ("MAG", "The strikes. Each side may remove some eligible people without giving a reason at first. These are peremptory strikes."),
  ("GRN", "The jury. The people who are seated decide the case."),
  ("BLK", "A group can lose people at each step, so look at each step by itself."),
 ]),
 ('What “If Random” Means', [
  ("BLK", "Picture the names in a box. Somebody mixes them and picks without looking. That is random picking."),
  ("BLUE", "The probability tells how often random picking would give the real number, or a number even farther from what you expect."),
  ("BLUE", "We look only at the side where the real number fell. If it is low, we add up the low numbers. If it is high, we add up the high ones. Tap the box with the probability to see both sides together."),
  ("MAG", "We say “unusual” below 5% and “very unusual” below 1%. We chose these two limits. A judge does not have to use them."),
 ]),
 ('What It Cannot Show', [
  ("RED", "It cannot show why. A small probability says that random picking is a poor explanation. It does not say what the right explanation is."),
  ("BLK", "It is not the probability that the picking was random. That is a different question. MatchLab shows the same mistake with DNA."),
  ("BLK", "An ordinary number does not prove that the picking was fair. Someone can choose unfairly and still get a number that looks ordinary."),
  ("GRN", "So the number is a reason to ask questions. The answers come from the people, the records and the reasons that the lawyers give."),
 ]),
 ('Look at the Strikes, Too', [
  ("BLK", "Open the Menu and choose the Flowers case. The jury had 1 Black person of 12. If you deal 12 people from the 26, you get 0 or 1 about 12% of the time. That is not unusual."),
  ("MAG", "Now tap Strikes. The State used 5 of its 6 strikes on Black people. Random strikes would do that about 1 time in 1,900."),
  ("BLK", "The jury alone can hide what the strikes show. A jury is small, and both sides shape it."),
  ("GRN", "Small numbers can hide a lot. If only 2 people of a group are in the pool, even striking both of them is not very unusual."),
 ]),
 ('Dealing at Random', [
  ("BLK", "On the Deal page, the calculator picks the people one by one, like cards from a mixed deck. For a pool, each person comes from the community."),
  ("BLUE", "Each bar counts the deals that gave one number. The magenta bars are as far out as the real number, or farther. The small green lines show what to expect from the exact probability."),
  ("BLUE", "Tap 500 more than once. The percent moves a little each time, and it comes closer to the exact one."),
  ("GRAY", "The page keeps up to 5,000 deals. A large pool takes longer. Esc stops a long deal."),
 ]),
 ('What Judges Do With It', [
  ("BLK", "Pools: a defendant has to show that a distinctive group is underrepresented and that the way of choosing people keeps the group out (Duren v. Missouri, 1979; Berghuis v. Smith, 2010)."),
  ("BLK", "Strikes: Batson v. Kentucky (1986) has three steps. First, the facts must suggest discrimination. A pattern of strikes can help. Next, the lawyer must give a neutral reason. Then the judge decides if there was discrimination."),
  ("BLK", "Juries: a jury does not have to mirror the community (Taylor v. Louisiana, 1975)."),
  ("RED", "This page is a short summary for a class. It is not legal advice."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Real strikes come one at a time. A lawyer may never get to the last people in line. This lab treats every eligible person as equally likely to be struck."),
  ("BLK", "People who are excused by the judge are not counted. That step can also change who is left."),
  ("BLK", "The community should be the adults who may serve on a jury. A census of everyone also counts children and people who are not citizens."),
  ("BLUE", "The community is much larger than the pool, so picking one person does not change the percent for the next. That is why the pool page uses the binomial distribution."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "FitCheck has Castaneda v. Partida (1977), with 870 people called for grand juries, and counts the standard deviations as the Court did."),
  ("BLUE", "EpiStats has Fisher's exact test for any table of two rows and two columns."),
  ("BLUE", "DrugSampLab uses the same hypergeometric distribution to pick bags of drugs to test."),
  ("BLUE", "MatchLab shows what goes wrong when someone turns a probability around."),
  ("GRN", "When the program ends, JB_VALS in Home holds the step, the real number, how many were picked, the number to expect, the probability, your deals and your quiz score."),
 ]),
 ('Sources', [
  ("BLK", "U.S. Supreme Court: Whitus v. Georgia, 385 U.S. 545 (1967). Taylor v. Louisiana, 419 U.S. 522 (1975). Duren v. Missouri, 439 U.S. 357 (1979). Batson v. Kentucky, 476 U.S. 79 (1986). J.E.B. v. Alabama ex rel. T.B., 511 U.S. 127 (1994). Miller-El v. Cockrell, 537 U.S. 322 (2003). Miller-El v. Dretke, 545 U.S. 231 (2005). Berghuis v. Smith, 559 U.S. 314 (2010). Flowers v. Mississippi, 588 U.S. 284 (2019)."),
  ("BLUE", "The binomial and hypergeometric distributions: Applied Statisticles, Volume III, Chapter 11."),
  ("GRAY", "The first county is made up. JuryLab beta ver01, December 2026. Roger D. Metcalf."),
 ]),
]
CASES = [
 ('A Made-Up County', [
  ("BLK", "Half of the adults in this county are women. The court calls a pool of 60 people. Only 21 of them are women."),
  ("BLK", "Some people are excused. That leaves 36 eligible people: 14 women and 22 men. One lawyer has 10 strikes and uses 7 of them on women."),
  ("BLK", "The jury has 12 people. Three of them are women."),
  ("GRAY", "We made up the county and its numbers."),
 ]),
 ('Whitus v. Georgia (1967)', [
  ("BLK", "A Georgia court called 90 people for a trial jury. At least 7 of them were Black. In the county, 27.1% of the taxpayers were Black, and the Court used 27% for its number. The jury list came in part from tax records that were kept separate by race."),
  ("GRN", "The Supreme Court reversed the judgments. The State had not explained the gap."),
  ("MAG", "The Court gave .000006 as the probability of 7, and said that it did not need this number to decide the case. We get .0000045 for 7 or fewer. The Court did not show its steps, so we cannot say why the two differ. Both are far below 1 in 100,000."),
  ("GRAY", "385 U.S. 545, footnote 2"),
 ]),
 ('J.E.B. v. Alabama (1994)', [
  ("BLK", "Alabama sued a man to show that he was a child's father and to collect child support. After three people were excused, 33 were left: 10 men and 23 women."),
  ("BLK", "The State used 9 of its 10 strikes on men. The man's lawyer used all but one of his strikes on women. Everyone on the jury was a woman."),
  ("GRN", "The Supreme Court held that the State may not strike a person because of gender."),
  ("GRAY", "511 U.S. 127. The opinion does not say how many people sat on the jury, so the Jury page is empty."),
 ]),
 ('Miller-El v. Dretke (2005)', [
  ("BLK", "In 1986, prosecutors in Dallas County, Texas, chose a jury for a murder trial. Of the eligible people, 11 were Black and 31 were not. The prosecutors used 14 strikes: 10 on Black people and 4 on the others. One Black person served on the jury."),
  ("MAG", "The Court wrote, “Happenstance is unlikely to produce this disparity.”"),
  ("GRN", "The Supreme Court ruled for Miller-El. It did not stop at the numbers. It also compared the reasons for the strikes with the answers of people who were not struck."),
  ("GRAY", "545 U.S. 231. The counts are in Miller-El v. Cockrell, 537 U.S. 322 (2003). We take a jury of 12."),
 ]),
 ('Berghuis v. Smith (2010)', [
  ("BLK", "In Kent County, Michigan, 7.28% of the people who could serve on a jury were Black. Smith's pool had between 60 and 100 people. At most 3 of them were Black."),
  ("MAG", "We use 3 of 100, the widest gap that these numbers allow. Random picking would do this about 6% of the time."),
  ("GRN", "The Supreme Court ruled against Smith. He had not shown that the way of choosing people kept Black people out."),
  ("BLK", "The Court also wrote that each way of measuring a gap is imperfect."),
  ("GRAY", "559 U.S. 314"),
 ]),
 ('Flowers v. Mississippi (2019)', [
  ("BLK", "Mississippi tried Curtis Flowers six times for the same murders. At the sixth trial there were 26 possible jurors: 6 Black and 20 white. The State used 6 strikes, 5 of them on Black people. The jury had 11 white people and 1 Black person."),
  ("GRN", "The Supreme Court ruled for Flowers. It looked at much more than these numbers. In the six trials together, the State struck 41 of the 42 Black people that it could have struck. It also questioned Black and white people very differently."),
  ("GRAY", "588 U.S. 284"),
 ]),
]
# (1 OK, 2 it goes too far; the statement; why)
QUIZ = [
 (1, "If the strikes were random, 7 or more women would be struck about 2 times in 100.",
     "It starts with “if the strikes were random.” That is just what the 2.4% tells."),
 (2, "There is only a 2.4% probability that these strikes were random.",
     "It turns the sentence around. 2.4% is the probability of 7 or more women if the strikes were random. It is not the probability that they were random."),
 (2, "The lawyer struck these 7 people because they are women.",
     "The number cannot show why. The judge has to hear the lawyer's reasons and decide."),
 (1, "This many women would be unusual with random strikes. It makes sense to ask for reasons.",
     "It says what the number shows and then asks a question. It does not claim to know the answer."),
 (2, "Random picking would give a number like this 20% of the time. So this jury was picked fairly.",
     "20% says that the number is not unusual. Someone can choose unfairly and still get an ordinary number."),
 (1, "If only 2 of the 36 people were women, random strikes would take both about 7% of the time.",
     "With so few women, even the largest possible number is not very unusual. Small groups can hide a lot."),
]
