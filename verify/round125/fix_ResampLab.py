"""fix_ResampLab.py: builds ResampLab beta ver05 from beta ver04 (round 125)"""
from pk import *
S = Prg('ResampLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 125: A SHORTER LINE AFTER QUIT.  The calculator shows what the program returns in a box
//   of five lines.  With an exact p, or a long statistic, the line took six or seven, and the end was cut: the exact p
//   or the interval.  The line now has short names, the exact p in place of the plus-one p when both are there, and the
//   interval without B.  Found by looking for FDAES's cut warning in every program.  No number changed.
''')
S.cut('''  IF rsMode <= 2 THEN
    smS := rs_Title() + ": observed "''', '''  rsSum := smS;
''', '''  // beta ver05: five lines of the calculator's box at most
  IF rsMode <= 2 THEN
    smS := IFTE(rsMode == 1, "permutation, " + IFTE(rsSt == 4, "trimmed mean", rs_StName(rsSt)) + "s, A - B: ", "paired sign flips: observed ") + rs_Cm(rs_FmtS(rsObs, rsDec));
    IF rsXOK == 2 THEN
      smS := smS + ", exact " + rs_PFr(rs_XCnt(), rsXC);
    ELSE
      IF rsB > 0 THEN smS := smS + ", plus-one " + rs_Cm(rs_PEq((rs_Cnt() + 1) / (rsB + 1))) + " (B = " + rs_Int(rsB) + ")"; END;
    END;
  ELSE
    smD := rsDec;
    IF rsB >= 100 THEN rs_BtCI(); END;
    // values of 100,000 or more: whole numbers have digits enough here
    IF ABS(rsObs) >= 100000 THEN smD := 0; END;
    smS := "bootstrap, " + IFTE(rsSt == 4, "trimmed mean", rs_StName(rsSt)) + IFTE(rsMode == 4, ", A - B", "") + ": " + rs_Cm(rs_Fmt(rsObs, smD));
    IF rsB >= 100 THEN
      IF MAX(ABS(rsCI(1)), ABS(rsCI(2))) >= 100000 THEN smD := 0; END;
      smS := smS + ", " + rs_LevS() + "% CI (" + rs_Cm(rs_Fmt(rsCI(1), smD)) + ", " + rs_Cm(rs_Fmt(rsCI(2), smD)) + ")";
    END;
  END;
''')
r('2026 Roger D. Metcalf; beta ver04 22 Dec 2026"', '2026 Roger D. Metcalf; beta ver05 22 Dec 2026"')
r('''rs_Sum()
BEGIN
  LOCAL smS;
''', '''rs_Sum()
BEGIN
  LOCAL smS, smD;
''')
S.save()
