"""The words of EyewitnessLab that make_eyewitnesslab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude, 25 December 2026, for ChatGPT's copyedit.  The other screens are in EyewitnessLab_template.txt and studies.json."""
HELP = [
 ('Start Here', [
  ("BLK", "A witness chose the suspect in a lineup. How much should that choice count? It depends on three things."),
  ("BLUE", "1. How sure was the witness right after choosing? Press Left or Right."),
  ("BLUE", "2. Before the lineup, how probable was it that the police had the right person? Press Up or Down."),
  ("BLUE", "3. Was the lineup fair? Tap Study."),
  ("DGRN", "Then tap Chart to see every percent at once. Tap Court to see what happens when a witness gets surer later."),
  ("GRAY", "Esc goes back one step. On the first page it ends the program."),
 ]),
 ('Three Different Questions', [
  ("BLUE", "Did the witness choose the person they saw? This is the question in this lab. “The right person” always means the person whom the witness saw."),
  ("MAG", "Is the witness honest? This lab takes an honest witness. An honest witness can be sure and still be wrong."),
  ("BLK", "Is that person guilty? That is for the judge or the jury. The witness may have seen the right person, and that person may still have a defense."),
  ("GRAY", "So no percent in this lab is a probability of guilt."),
 ]),
 ('How the Studies Count', [
  ("BLK", "In a lineup study, volunteers watch a video of a crime. Then they see a lineup. Some lineups hold the person from the video. The others do not. The researchers know which is which, so they can count."),
  ("BLUE", "Each volunteer says how sure they are, from 0 to 100. The articles make three groups. We call 90 to 100 sure, 70 to 80 fairly sure, and 0 to 60 not sure."),
  ("DGRN", "The likelihood ratio (LR) tells how many times as often witnesses make this choice when the right person is there as when an innocent suspect is there. Odds after = odds before × LR."),
  ("GRAY", "To see the counts, open the Menu. Tap Where the number comes from."),
 ]),
 ('Before the Lineup', [
  ("BLK", "In the studies, about half of the lineups hold the right person. In real cases nobody knows the percent."),
  ("BLUE", "Think of it as the other evidence. If the police had good reasons to suspect this person, the percent is higher. If they had only a hunch, it is lower."),
  ("MAG", "One study looked at 348 police lineups in Houston in 2013. A model estimated that 35% of them held the right person (Wixted and others, 2016). It is an estimate. Nobody could check who was right."),
  ("DGRN", "Go down to 10% on the first page. A sure witness still counts for a lot. A witness who is not sure leaves much more doubt."),
 ]),
 ('First Words, Not Last Words', [
  ("BLK", "A trial can come months or years after the lineup. By then the witness has thought and talked about it, and sees the suspect again as the defendant. Even honest witnesses can get surer that way."),
  ("BLUE", "So researchers say to use what the witness said at the first lineup, not in court (Wixted and Wells, 2017)."),
  ("DGRN", "Texas law asks for those first words. Right after the lineup, the police must ask how sure the witness is and keep a record of the answer (Code of Criminal Procedure, art. 38.20, sec. 3(d))."),
  ("DGRN", "When the witness picks out the defendant again in court, the details of each earlier lineup must come with it (sec. 5(c))."),
 ]),
 ('How the Court Page Works', [
  ("BLK", "The Court page is a what-if. We made it from the counts of the study. Nobody followed these witnesses to a trial."),
  ("BLUE", "At the lineup, only some witnesses are sure. In court they are still sure. You choose how many of the others now say “I am sure,” too."),
  ("MAG", "At 100%, every witness is sure in court. Then “I am sure” tells you only that the witness chose the suspect."),
  ("DGRN", "We let right and wrong witnesses get surer equally often. If wrong ones do it more often, “I am sure” in court counts even less."),
  ("BLK", "If you know the first words, use them. In this what-if, the words in court add nothing to them. On that page, Up and Down change the percent before the lineup."),
 ]),
 ('What Makes a Lineup Fair?', [
  ("BLK", "Wixted and Wells (2017) ask for five things."),
  ("BLUE", "1. There is one suspect in the lineup."),
  ("BLUE", "2. The suspect does not stand out."),
  ("BLUE", "3. The witness hears that the person may not be there."),
  ("BLUE", "4. The officer who runs it does not know who the suspect is."),
  ("BLUE", "5. The witness says right away how sure they are."),
  ("MAG", "In the 2012 study, the innocent suspect was made to look like the person in the video. Sure witnesses were still often wrong. Their choice multiplies the odds by only @LR3."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Volunteers watched a video. A real witness may have been afraid, or may have waited weeks for the lineup."),
  ("BLK", "With a poor view, few witnesses are sure. How often those few are right is not settled when the view was very poor."),
  ("BLUE", "It does not cover a witness who knows the suspect, a witness who is shown only one person, or a second lineup with the same suspect."),
  ("DGRN", "A witness who chooses nobody, or someone else in the lineup, is evidence, too. It can point away from the suspect."),
  ("MAG", "These numbers describe many witnesses. They cannot tell whether one witness is right."),
 ]),
 ('What Courts Look At', [
  ("BLK", "In Neil v. Biggers (1972), the U.S. Supreme Court listed five things to weigh when a witness identifies a suspect."),
  ("BLUE", "They are the view of the crime, how much attention the witness paid, how well an earlier description fits, how certain the witness was when shown the suspect, and the time in between."),
  ("DGRN", "The fourth one is about the moment of the identification, not the trial. Manson v. Brathwaite (1977) kept the list."),
  ("BLK", "Perry v. New Hampshire (2012) says that the jury, not the judge, usually decides how reliable evidence is."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "LineupLab compares two kinds of lineup with the same kind of counts. Its first help page tells the story of a witness who got surer and was wrong."),
  ("BLUE", "LRLab explains the likelihood ratio and its words. MatchLab does for a lab's match what this lab does for a witness."),
  ("DGRN", "When the program ends, EY_VALS in Home holds the percent before, how sure (1 to 3), the study, the LR, the percent after, your what-if for court with its percent, and your quiz score."),
 ]),
 ('Sources for the Numbers', [
  ("BLK", "2025: N. T. Ayala, A. M. Smith and G. L. Wells, Journal of Experimental Psychology: Applied 31, 204 to 227. The counts are from J. T. Wixted and L. Mickes, Cognitive Research 10, 60, Table 3."),
  ("BLK", "2016: T. M. Seale-Carlisle and L. Mickes, Royal Society Open Science 3, 160300. US lineups."),
  ("BLK", "2012: L. Mickes, H. D. Flowe and J. T. Wixted, Journal of Experimental Psychology: Applied 18, 361 to 376. Experiment 2, all photos at once."),
  ("BLK", "2003: G. L. Wells, E. A. Olson and S. D. Charman, Journal of Experimental Psychology: Applied 9, 42 to 52."),
 ]),
 ('More Sources', [
  ("BLK", "J. T. Wixted and G. L. Wells (2017), Psychological Science in the Public Interest 18, 10 to 65."),
  ("BLK", "J. T. Wixted and others (2016), Proceedings of the National Academy of Sciences 113, 304 to 309. Houston."),
  ("BLK", "Neil v. Biggers, 409 U.S. 188. Manson v. Brathwaite, 432 U.S. 98. Perry v. New Hampshire, 565 U.S. 228."),
  ("BLK", "ENFSI (2015), Guideline for Evaluative Reporting in Forensic Science, page 17. The words for an LR."),
  ("GRAY", "The quotes in the quiz are made up. EyewitnessLab beta ver01, December 2026. Roger D. Metcalf."),
 ]),
]
# (what the quote does: 1 fair, 2 too much weight, 3 too little; the quote; why)
QUIZ = [
 (1, "The witness was sure right after choosing. That is good evidence, but it does not prove the case.",
     "A sure choice multiplies the odds by @LR1. That is a lot, but it is not proof, and it does not speak of guilt."),
 (2, "The witness was 100% sure. So the probability that this is the right person is 100%.",
     "100% sure is not 100% right. A few sure witnesses chose the wrong person."),
 (3, "Eyewitnesses make mistakes. So ignore this one, who was sure right after choosing.",
     "Some do make mistakes. But sure witnesses in a fair lineup are right far more often than wrong."),
 (1, "The witness was not sure at the lineup. The choice counts a little. Look for other evidence.",
     "A choice by a witness who is not sure multiplies the odds by @LR2. That is a little, not nothing."),
 (2, "At the lineup the witness said, “Maybe.” Today the witness is sure. So the witness must be right.",
     "The first words count. Witnesses can get surer later without being right more often."),
 (3, "The witness was not sure at the lineup. So the choice tells us nothing at all.",
     "Even these witnesses chose the right person about @LR2 times as often as an innocent suspect."),
]
