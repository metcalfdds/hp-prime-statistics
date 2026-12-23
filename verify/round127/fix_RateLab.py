"""fix_RateLab.py: RateLab, the small faults (round 127)"""
from pk import *
S = Prg('RateLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: after Settings with seed 0, which means
//   no seed, the note no longer speaks of a new seed.
''')
r('''  qjNote := "New towns with the new seed.";
''', '''  qjNote := IFTE(seS == 0, "New towns, without a seed.", "New towns with the new seed.");
''')
S.save()
