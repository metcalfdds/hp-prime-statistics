"""fix_RRLab.py: RRLab, the small faults (round 127)"""
from pk import *
S = Prg('RRLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: with a true proportion of 100% the page
//   said "about 100% have the trait" and, below it, "Nobody can tell why a person said yes".  It now says that a yes hides
//   nothing when all have the trait.  With seed 0 the note no longer speaks of a new seed.
''')
r('''"Blue: said yes.  With no coin, a yes gives the person away.", "Blue: said yes.  Nobody can tell why a person said yes.")''', '''"Blue: said yes.  With no coin, a yes gives the person away.", IFTE(qyPi == 100, "Blue: said yes.  All have the trait, so a yes hides nothing.", "Blue: said yes.  Nobody can tell why a person said yes."))''')
r('''  qyNote := "New people with the new seed.";
''', '''  qyNote := IFTE(seS == 0, "New people, without a seed.", "New people with the new seed.");
''')
S.save()
