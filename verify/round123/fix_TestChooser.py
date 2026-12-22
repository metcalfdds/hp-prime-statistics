"""fix_TestChooser.py: builds TestChooser beta ver05 from beta ver04 (round 123)"""
from pk import *
S = Prg('TestChooser', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 123: CASE 7 OF THE QUIZ TAKES MANN-WHITNEY TOO.  Roger, 22 Dec 2026, of the eleven
//   changes that the testing had brought up: "Make all 11".  The blood alcohol of stopped drivers has many zeros and a
//   long tail, so a rank test is a fair answer beside the t-test.  Help page 2 now says that four cases take a second
//   test (it said three).
''')
r('''    IF qbI == 7 THEN RETURN {1, 2, 0,
''', '''    IF qbI == 7 THEN RETURN {1, 2, 32,
''')
r('"BAC is measured; 2 groups.  Only the t-test counts here."', '"BAC is measured (interval); 2 separate groups"')
r('// scale * 10 + design, or 0: a skewed sentence length may fairly go\n// to Kruskal-Wallis,', '// scale * 10 + design, or 0: a skewed sentence length may fairly go\n// to Kruskal-Wallis, a skewed blood alcohol to Mann-Whitney,')
r('"  Three of the 20 cases accept a second test and say why; the rest,"', '"  Four of the 20 cases accept a second test and say why; the rest,"')
S.save()
META = dict(changed=[('Quiz case 7 accepts Mann-Whitney too.', 'The blood alcohol of stopped drivers has many zeros and a long tail, so a rank test is a fair answer beside the t-test. Picking it now counts as right, and a green line says why: skewed measurements may go to ranks. Help page 2 says that four cases accept a second test.')],
  same='The other 19 cases, the guide, the table and the details pages are as they were.',
  book=['An answer key for the quiz needs Mann-Whitney as a second answer for case 7.'],
  choice={'Quiz case 7 (blood alcohol of stopped drivers) accepts only the t-test': ('Quiz case 7 (blood alcohol of stopped drivers) accepts the t-test and Mann-Whitney', 'Accepted too: skewed measurements may go to ranks. Help page 2: Four of the 20 cases accept a second test')},
  limits='Whether the suggested test is the best choice for a real study was judged by reading, not by a calculation.',
  steps=['Quiz: go on until the case about blood alcohol comes up. Pick Mann-Whitney (ordinal, 2 groups): it counts, and the green line under the table is whole.', 'Help page 2: "Four of the 20 cases accept a second test".'])
