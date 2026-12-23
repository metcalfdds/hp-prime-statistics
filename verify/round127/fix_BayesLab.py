"""fix_BayesLab.py: builds BayesLab beta ver04 from beta ver03 (round 127)"""
from pk import *
S = Prg('BayesLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: while cases were added one at a time,
//   which is what the opening page asks for, the sentence that says what the picture means never showed.  It now stands
//   there after each case: "+1 success: with 95% probability p is ... to ... (shaded)."
''')
r('LOCAL byAU, byXB, byNote, byNot2, byMn, byLvT;', 'LOCAL byAU, byXB, byNote, byNot2, byMn, byLvT;\nLOCAL byAdd;')
r('''      syA := "With " + byLvN(byLv) + " probability p lies"; syB := "from " + byIv2(byCLo, byCHi) + " (shaded).";
    END;
  END;
''', '''      syA := "With " + byLvN(byLv) + " probability p lies"; syB := "from " + byIv2(byCLo, byCHi) + " (shaded).";
      // beta ver04: right after a case was added, the case and the sentence
      IF byAdd > 0 THEN syA := IFTE(byAdd == 1, "+1 success: with ", "+1 failure: with ") + byLvN(byLv) + " probability"; syB := "p is " + byIv2(byCLo, byCHi) + " (shaded)."; END;
    END;
  END;
  byAdd := 0;
''')
r('''  IF acS == 1 THEN
    byNote := "One more success: the blue"; byNot2 := "curve moved towards 1.";
  ELSE
    byNote := "One more failure: the blue"; byNot2 := "curve moved towards 0.";
  END;
''', '''  byAdd := 2 - acS;
''')
r('''  byNote := ""; byNot2 := "";
  byLX := {};''', '''  byNote := ""; byNot2 := ""; byAdd := 0;
  byLX := {};''')
S.save()
