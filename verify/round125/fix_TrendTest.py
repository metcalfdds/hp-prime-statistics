"""fix_TrendTest.py: builds TrendTest beta ver04 from beta ver03 (round 125)"""
from pk import *
S = Prg('TrendTest', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 125: A SHORTER HELP LINE under the form of the group sizes.  It was a little wider than
//   what the calculator is known to show, and its last digits could be cut.  Found by looking for EpiStats's cut help
//   line in every program.  Nothing else changed.
''')
r('How many people are at this level, at most 99,999', 'People at this level: at most 99,999', S.t.count('How many people are at this level, at most 99,999'))
r('"TrendTest beta ver03, December 2026', '"TrendTest beta ver04, December 2026'); r('"TrendTest beta ver03", G1', '"TrendTest beta ver04", G1')
S.save()
