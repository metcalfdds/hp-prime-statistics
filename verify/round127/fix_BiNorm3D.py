"""fix_BiNorm3D.py: builds BiNorm3D beta ver05 from beta ver04 (round 127)"""
from pk import *
S = Prg('BiNorm3D', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: the sentence under the slice left the
//   signs out: with a negative rho it said "average y only 1.13" under a top at y = -1.13.  It now gives both numbers with
//   their signs.  And a line of help page 3 lost its full stop at the edge.
''')
r('''"REGRESSION TO THE MEAN: x is " + bnCm(bnF(ABS(bnX0), 2)) + " SD out, average y only " + bnAvY(ABS(bnRho * bnX0));''', '''"REGRESSION TO THE MEAN: x is at " + bnCm(bnF(bnX0, 2)) + ", average y only at " + bnAvY(bnRho * bnX0) + ".";''')
r('''bnRS + bnX0S + ", and narrower unless " + bnRS + " = 0."''', '''bnRS + bnX0S + "; narrower unless " + bnRS + " = 0."''')
S.save()
