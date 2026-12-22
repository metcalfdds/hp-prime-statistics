"""fix_BurrLab.py: builds BurrLab beta ver06 from beta ver05 (round 125)"""
from pk import *
S = Prg('BurrLab', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 125: A SHORTER HELP LINE under "How rare is this?".  With data in the millions the line
//   "The value to judge: above 0, at most 1,000,000,000" was wider than the screen, and its last digits were cut.
//   Found by looking for EpiStats's cut help line in every program.  Nothing else changed.
''')
r('"The value to judge: above 0, at most "', '"Above 0, at most "')
r('"BurrLab beta ver05: the long right tail"', '"BurrLab beta ver06: the long right tail"')
S.save()
