"""fix_ChiTable.py: builds ChiTable beta ver04 from beta ver03 (round 127)"""
from pk import *
S = Prg('ChiTable', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: a negative ad - bc is written in
//   brackets before it is squared; page 3 calls V large "in this sample" when the test does not reject, as page 5 does; the
//   page with a tenth of the data no longer speaks of the same percentages when rounding has changed them; and a line of
//   help page 8 lost its full stop at the edge.
''')
r('''      pxS := "  = " + pxN + pxQ + csXAd + csSqS + " / " + csXPr;
''', '''      pxS := "  = " + pxN + pxQ + IFTE(INSTRING(csXAd, "-") > 0, "(" + csXAd + ")", csXAd) + csSqS + " / " + csXPr;
''')
r('''" (" + csVWord(csV) + ")", G1, 12, 155, 1, csBLUE, 296);''', '''" (" + csVWord(csV) + IFTE(csP >= csAlpha AND csV >= 0.1, " in this sample)", ")"), G1, 12, 155, 1, csBLUE, 296);''')
r('"  1935; Freeman and Halton 1951; Newcombe 1998 (RD interval)."', '"  1935; Freeman-Halton 1951; Newcombe 1998 (RD interval)."')
r('''      IF csP > scP THEN
        scS := "With fewer data the same percentages give a"; scY := "larger p. Restore (Menu) = your counts.";
      END;
''', '''      IF csP > scP THEN
        IF ABS(csV - scV) > 0.02 THEN
          scS := "p is larger with fewer data; the changed %"; scY := "moved it too. Restore (Menu) = your counts.";
        ELSE
          scS := "With fewer data the same percentages give a"; scY := "larger p. Restore (Menu) = your counts.";
        END;
      END;
''')
S.save()
