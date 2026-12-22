"""fix_RankLab.py: builds RankLab beta ver05 from beta ver04 (round 123)"""
from pk import *
S = Prg('RankLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 123: THE JUDGES' P IS ROUGH, AND THE PAGE SAYS SO.  Roger, 22 Dec 2026, of the eleven
//   changes that the testing had brought up: "Make all 11".  The example "US judges: 3 criteria" treats the 43 judges
//   as independent blocks, but the values are lawyers' mean ratings, and one lawyer may have rated several judges.
//   The result page and help 5/10 say so now.  No number changed.
''')
r('''      ELSE
        rk_Ln(13, "Assumes independent blocks (ranks within each).", rkGRAY);
''', '''      ELSE
        // beta ver05: the judges' example
        IF rkFLab == "Blocks: 43 judges; values = mean ratings" THEN
          rk_Ln(13, "One lawyer may have rated several judges: p is rough.", rkRED);
        ELSE
          rk_Ln(13, "Assumes independent blocks (ranks within each).", rkGRAY);
        END;
''')
r('''        "Judges: 43 judges (blocks) x 3 criteria. Halo preset: the first 8",
        "of those judges on 11 criteria; W only, no p (the same lawyers",
        "rated every criterion).",
''', '''        "Judges: 43 blocks x 3 criteria, taken as independent; one lawyer",
        "may have rated several, so p is rough.  Halo: the first 8 judges",
        "on 11 criteria; W only, no p (the same lawyers rated them all).",
''')
r('"RankLab - rank tests, beta ver04"', '"RankLab - rank tests, beta ver05"')
r('// RANKLAB - beta ver04  (22 Dec 2026)', '// RANKLAB - beta ver05  (22 Dec 2026)')
S.save()
META = dict(changed=[('The judges\' p is called rough.', 'The example "US judges: 3 criteria" treats the 43 judges as independent blocks. The values are lawyers\' mean ratings, and one lawyer may have rated several judges, so the blocks are not quite independent. The result page now says in red: One lawyer may have rated several judges: p is rough. Help page 5 says the same.')],
  same='No statistic, p-value or other example changed.',
  book=['An example that reports the p-value of "US judges: 3 criteria" needs the same sentence.'],
  choice={'The "3 criteria" preset takes the 43 judges as independent blocks, though the same pool of lawyers rated them': ('The "3 criteria" example takes the 43 judges as independent blocks', 'The result page: One lawyer may have rated several judges: p is rough. Help page 5 says the same')},
  limits='How far the lawyers overlap was not looked up.',
  steps=['Friedman, example "US judges: 3 criteria": the last line of the result page is red, "One lawyer may have rated several judges: p is rough.", and is whole.', 'Friedman, the draft example: the last line is the old gray one.', 'Help page 5: every line is whole.'])
