"""fix_RTMLab.py: RTMLab, the small faults (round 127)"""
from pk import *
S = Prg('RTMLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: after Settings with seed 0, which means
//   no seed, the note no longer speaks of a new seed.
''')
r('''  qkNote := "New places with the new seed.";
''', '''  qkNote := IFTE(seS == 0, "New places, without a seed.", "New places with the new seed.");
''')
S.save()
