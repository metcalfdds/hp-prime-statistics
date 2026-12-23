"""fix_SampDist.py: SampDist, the small faults (round 127)"""
from pk import *
S = Prg('SampDist', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: under Compare sample sizes the three
//   probabilities belong to the x that is shown (they belonged to the x before it was rounded); and with n = 1 the last
//   picture says that the two curves are the same, where it spoke of a gray one that nobody could see.
''')
r('''        tmp := xlo + (cx - LFT)/W*(xhi - xlo);
        RECT_P(G1, 5, 210, 314, 221, RGB(255,240,220));
''', '''        tmp := ROUND(xlo + (cx - LFT)/W*(xhi - xlo), nfrac+1);
        RECT_P(G1, 5, 210, 314, 221, RGB(255,240,220));
''')
r('''  s4 := "The bars follow the narrow blue curve, not the wide gray one.";
''', '''  s4 := "The bars follow the narrow blue curve, not the wide gray one.";
  IF nn == 1 THEN s4 := "With n = 1 both curves are the same: each mean is one value."; END;
''')
S.save(label=False)
