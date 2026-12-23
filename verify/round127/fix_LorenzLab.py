"""fix_LorenzLab.py: LorenzLab, the small faults (round 127)"""
from pk import *
S = Prg('LorenzLab', 3, 'extras/showcase'); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: the first line of help page 3 was one
//   pixel too long.
''')
r('starts 20 points, each less than 0.002"', 'starts 20 points, each under 0.002"')
S.save()
