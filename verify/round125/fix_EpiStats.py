"""fix_EpiStats.py: builds EpiStats beta ver06 from beta ver05 (round 125)"""
from pk import *
S = Prg('EpiStats', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 125: A HELP LINE CUT INSIDE A NUMBER.  The form for one cell read "Exposed+ and Outcome+:
//   a whole number, 0 to 10" on the Virtual Calculator, where 100,000 was meant.  It now says "0 to 100,000", whole.
//   A number with decimals is still refused in words.  Nothing else changed.
''')
r('": a whole number, 0 to 100,000";', '": 0 to 100,000";')
S.t = S.t.replace('EpiStats beta ver05', 'EpiStats beta ver06')
S.save()
