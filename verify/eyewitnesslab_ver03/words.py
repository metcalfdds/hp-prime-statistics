"""The words of EyewitnessLab that make_eyewitnesslab.py wraps: the Help pages, (title, [(colour, paragraph), ...]), and the quiz.
Drafted by Claude and edited by ChatGPT (OpenAI), 25 December 2026; six paragraphs corrected from ChatGPT's source audit, 26 December 2026.  The other screens are in EyewitnessLab_template.txt and studies.json."""
HELP = [
 ('Start Here', [
  ("BLK", "A witness picks the suspect. How much weight should you give that choice? Try changing three things."),
  ("BLUE", "1. How sure was the witness right after choosing? Press Left or Right to change the confidence level."),
  ("BLUE", "2. How likely was it that police had the right person before the lineup? Press Up or Down."),
  ("BLUE", "3. Was the lineup fair? Tap Study to compare lineups."),
  ("DGRN", "Tap Chart to compare all three confidence levels. Tap Court to see what happens if confidence grows."),
  ("GRAY", "Esc takes you back. On the first screen, Esc exits."),
 ]),
 ('Three Different Questions', [
  ("BLUE", "Did the witness pick the person they saw? That is the question here. We use “the right person” to mean the person the witness saw."),
  ("MAG", "Is the witness honest? We assume so. Even an honest witness can be sure and still be mistaken."),
  ("BLK", "Is the suspect guilty? That is for the judge or jury. Seeing someone at the scene does not establish what that person did."),
  ("GRAY", "This lab never calculates the probability of guilt."),
 ]),
 ('How to Read the Counts', [
  ("BLK", "Volunteers watched a video of a crime and then saw a lineup. Some lineups included the person in the video. Others did not. The researchers knew which choices were right and which were wrong."),
  ("BLUE", "We use three labels for confidence ratings out of 100. Sure means 90 to 100. Fairly sure means 70 to 80. Not sure means 0 to 60 in the 2025 and 2016 studies. In 2012 it means 10 to 60."),
  ("DGRN", "The likelihood ratio (LR) compares suspect ID rates at this confidence level with and without the right person in the lineup. Odds before × LR = odds after."),
  ("GRAY", "To see the counts and the odds, tap Menu, then Where the number comes from."),
 ]),
 ('Before the Lineup', [
  ("BLK", "About half the study lineups included the right person. In real cases, the percentage is usually unknown."),
  ("BLUE", "The starting probability reflects the other evidence. Strong evidence pointing to the suspect may justify a higher starting value than a hunch would."),
  ("MAG", "Wixted and colleagues (2016) studied 348 photo lineups from Houston robbery cases opened in 2013. One model estimated that 35% included the right person. The true percentage was unknown."),
  ("DGRN", "On the first screen, try 10%. Compare the result for Sure with the result for Not sure. Now switch studies."),
 ]),
 ('When Was the Witness Sure?', [
  ("BLK", "A trial may come months or years after a lineup. Discussing the case or seeing the suspect again can make even an honest witness more confident about a mistaken choice."),
  ("BLUE", "Wixted and Wells (2017) recommend using the confidence stated at the first identification."),
  ("DGRN", "After a lineup ID, Texas police must ask right away how sure the witness is and record the witness's own words (Code of Criminal Procedure, art. 38.20, sec. 3(d))."),
  ("DGRN", "To use that witness's in-court ID against the accused, give details of each earlier photo or live lineup in which the witness identified the accused. Include how each was run (sec. 5(c))."),
 ]),
 ('How the Court Page Works', [
  ("BLK", "Court is a what-if based on the study counts. The researchers did not follow these witnesses to trial."),
  ("BLUE", "Assume those who were sure at the lineup stay sure. You set the percent of the others who now say “I am sure.” Try 0%, then 100%."),
  ("MAG", "At 100%, all sound sure. Saying “I am sure” in court adds nothing to the fact they chose the suspect."),
  ("DGRN", "We assume confidence rises at the same rate after a wrong choice as after a right one. If “I am sure” is more common after mistakes, it carries even less weight."),
  ("BLK", "In this model, if you know the first confidence rating, the later one adds no information. Up and Down change the probability before the lineup."),
 ]),
 ('What Makes a Lineup Fair?', [
  ("BLK", "Wixted and Wells (2017) recommend five safeguards."),
  ("BLUE", "1. There is one suspect in the lineup."),
  ("BLUE", "2. The suspect does not stand out."),
  ("BLUE", "3. Tell the witness the person may be absent."),
  ("BLUE", "4. The officer running it does not know who the suspect is."),
  ("BLUE", "5. Ask about confidence right after the choice."),
  ("MAG", "In 2012, researchers altered a photo of the person in the video to make a look-alike. A suspect ID at the highest confidence level multiplied the odds by only @LR3."),
 ]),
 ('What This Lab Leaves Out', [
  ("BLK", "Volunteers saw a video. A real witness may have been frightened or waited weeks to see a lineup."),
  ("BLK", "Few witnesses are sure after a very poor view. How often those few are right remains unsettled."),
  ("BLUE", "The lab leaves out witnesses who know the suspect. It also leaves out single-person showings and repeat lineups that include the same suspect."),
  ("DGRN", "Choosing nobody or picking someone else in the lineup can point away from the suspect."),
  ("MAG", "These rates describe groups. They cannot tell you whether any one witness is right."),
 ]),
 ('What Courts Look At', [
  ("BLK", "In Neil v. Biggers (1972), the U.S. Supreme Court gave five factors for weighing the risk of a mistaken ID."),
  ("BLUE", "Consider the witness's view, attention, accuracy of the earlier description, certainty at the identification and time from the crime to the identification."),
  ("DGRN", "Manson v. Brathwaite (1977) weighs these against the effect of a suggestive procedure."),
  ("BLK", "Under Perry v. New Hampshire (2012), this preliminary check under federal due process applies only if police arranged an unnecessarily suggestive procedure."),
 ]),
 ('Where to Go Next', [
  ("BLUE", "LineupLab compares two types of lineups. Help page 1 tells how one witness grew more confident about a mistaken choice."),
  ("BLUE", "LRLab explains likelihood ratios and their labels. MatchLab asks how much weight to give a lab match."),
  ("DGRN", "In Home, EY_VALS stores the starting percent, confidence (1 to 3), study, LR, updated percent, both Court percentages and your quiz score."),
 ]),
 ('Sources for the Numbers', [
  ("BLK", "2025: N. T. Ayala, A. M. Smith and G. L. Wells, Journal of Experimental Psychology: Applied 31, 204 to 227. The counts are from J. T. Wixted and L. Mickes, Cognitive Research 10, 60, Table 3."),
  ("BLK", "2016: T. M. Seale-Carlisle and L. Mickes, Royal Society Open Science 3, 160300. US lineups."),
  ("BLK", "2012: L. Mickes, H. D. Flowe and J. T. Wixted, Journal of Experimental Psychology: Applied 18, 361 to 376. We reconstructed the counts from Table 3, Experiment 2, all photos at once."),
  ("BLK", "2003: G. L. Wells, E. A. Olson and S. D. Charman, Journal of Experimental Psychology: Applied 9, 42 to 52."),
 ]),
 ('More Sources', [
  ("BLK", "J. T. Wixted and G. L. Wells (2017), Psychological Science in the Public Interest 18, 10 to 65."),
  ("BLK", "J. T. Wixted and others (2016), Proceedings of the National Academy of Sciences 113, 304 to 309. Houston."),
  ("BLK", "Neil v. Biggers, 409 U.S. 188. Manson v. Brathwaite, 432 U.S. 98. Perry v. New Hampshire, 565 U.S. 228."),
  ("BLK", "ENFSI (2015), Guideline for Evaluative Reporting in Forensic Science, pp. 17 to 18. LRLab adapts the labels. It uses weak support even for LRs just above 1."),
  ("GRAY", "The quotes in the quiz are made up. EyewitnessLab beta ver03, December 2026. Roger D. Metcalf."),
 ]),
]
# (what the quote does: 1 fair, 2 too much weight, 3 too little; the quote; why)
QUIZ = [
 (1, "The witness was sure right away. That carries weight, but it doesn't settle the case.",
     "A sure choice multiplies the odds of a correct ID by @LR1. That leaves room for error and says nothing about guilt."),
 (2, "The witness was 100% sure. That means there's a 100% probability the choice was right.",
     "Even some very confident witnesses picked the wrong person. Confidence alone cannot guarantee accuracy."),
 (3, "Witnesses make mistakes. Ignore this one, even though the witness was sure right away.",
     "In this study a sure choice was much more likely when the right person was present. It deserves weight."),
 (1, "The witness was unsure at the lineup. Give the choice some weight and look for other evidence.",
     "A choice in the lowest confidence group multiplies the odds by @LR2. Other evidence still matters."),
 (2, "At the lineup the witness said, “Maybe.” Today the witness is sure. So the witness must be right.",
     "The first report matters. A witness can grow more confident about a mistaken choice."),
 (3, "The witness was unsure at first. That means the choice tells us nothing.",
     "At low confidence the odds still rose by a factor of @LR2. The choice deserves some weight."),
]
