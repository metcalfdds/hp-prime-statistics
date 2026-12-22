"""fix_RankLab.py -- round 105: RankLab beta ver03 from beta ver02, by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/RankLab_beta_ver02.txt', 'programs/RankLab_beta_ver03.txt')
b.r('// RANKLAB - beta ver02  (13 Dec 2026)\n', '// RANKLAB - beta ver03  (22 Dec 2026)\n')
b.r('"RankLab - rank tests, beta ver02"', '"RankLab - rank tests, beta ver03"')
b.r('// beta ver02 (13 Dec 2026): Round 81:', '''// beta ver03 (22 Dec 2026): Round 105: faults that a reading of the whole program found.  Spearman's exact null
//   with ties in both variables is not symmetric, and its two-sided p is twice the smaller tail; the Null page
//   colored both tails, whose bars did not add up to the p (0.125 for a p of 0.1500).  It colors the smaller
//   tail now and says so, as the runs test does.  The runs test said "like values cluster" or "the kinds
//   alternate" from the ratio alone, also beside a p of 0.23; it says "fewer" or "more runs than expected".
//   The Enter that closed a message could open the menu of actions; the keys are emptied after every action.
//   The rank strip's caption says that a midrank stands where there is room; the sign test's picture, which
//   has no ranks, is named "the differences"; and a negative median stands in parentheses: D1 - (-5).  A key
//   or a tap that does nothing no longer draws the page again (2.2 seconds for the Rossi strip on a G1), and
//   "Working ..." shows while a strip of more than 150 values is drawn.  No statistic and no p changed.
// beta ver02 (13 Dec 2026): Round 81:''')
# ---- 1: the tail that the two-sided p of a tied Spearman doubles
b.r('''  itM := 2 * rkNMu - rkNObs;
  IF itV <= MIN(rkNObs, itM)''', '''  // beta ver03: nor is Spearman's null when x and y both have ties
  IF rk_SpTie() == 1 THEN
    IF rkSpL <= rkSpU THEN RETURN IFTE(itV <= rkNObs + 1E-9, 1, 0); END;
    RETURN IFTE(itV >= rkNObs - 1E-9, 1, 0);
  END;
  itM := 2 * rkNMu - rkNObs;
  IF itV <= MIN(rkNObs, itM)''')
b.r('''// rk_InTail: is value v in the p tail(s) of the exact null?''', '''// rk_SpTie (beta ver03): 1 when the bars are the exact null of Spearman's
// rs with ties in x and in y: it need not be symmetric (with ties in one
// of them only, turning the order of the other round shows that it is).
rk_SpTie()
BEGIN
  IF rkTest == 6 AND rkCWh == 1 AND rkTXn > 0 AND rkTYn > 0 THEN RETURN 1; END;
  RETURN 0;
END;

// rk_InTail: is value v in the p tail(s) of the exact null?''')
b.r('''    IF rkTest == 8 AND rkTail == 0 THEN nlS := "magenta = the smaller tail; two-sided p = twice it"; END;
''', '''    // (beta ver03: and Spearman's, with ties in x and in y)
    IF (rkTest == 8 OR rk_SpTie() == 1) AND rkTail == 0 THEN nlS := "magenta = the smaller tail; two-sided p = twice it"; END;
''')
# ---- 2: the runs counted over the runs expected
b.r('" (below 1: like values cluster)"', '" (below 1: fewer runs than expected)"')
b.r('" (above 1: the kinds alternate)"', '" (above 1: more runs than expected)"')
# ---- 3, 5: the view's loop
b.r('''  LOCAL vwK, vwM, vwM1, vwGo, vwSl, vwA;
  vwGo := 1;
''', '''  LOCAL vwK, vwM, vwM1, vwGo, vwSl, vwA;
  LOCAL vwDr, vwS, vwN;
  vwGo := 1; vwDr := 1;
''')
b.r('''  WHILE vwGo == 1 DO
    rk_Draw();
''', '''  WHILE vwGo == 1 DO
    // beta ver03: drawn again after an action or a tap that picked
    // something else, not after a key or a tap that does nothing
    IF vwDr == 1 THEN rk_Draw(); END;
    vwDr := 0; vwN := rkNSel;
    vwS := rkSel + rkKSel + rkFSel + rkCSel + rkLSel + rkUSel + rkDSel;
''')
b.r('''      IF rk_Act(vwA) == 0 THEN vwGo := 0; END;
    END;
''', '''      vwDr := 1;
      IF rk_Act(vwA) == 0 THEN vwGo := 0; END;
      // beta ver03: the key or the finger that closed a message or a menu
      // must not count as the next action
      REPEAT vwK := GETKEY; UNTIL vwK == -1;
      rk_Drain();
    END;
    IF rkNSel <> vwN OR rkSel + rkKSel + rkFSel + rkCSel + rkLSel + rkUSel + rkDSel <> vwS THEN vwDr := 1; END;
''')
b.r('''  LOCAL dwA, dwB;
  CASE
''', '''  LOCAL dwA, dwB;
  // beta ver03: a strip of many dots takes about two seconds on a G1
  IF rkPg == 2 AND rkTest <= 3 THEN
    IF SIZE(rkV) > 150 THEN
      RECT_P(G0, 90, 100, 230, 124, rkORNG, rkLORN);
      TEXTOUT_P("Working ...", G0, 132, 107, 1, #000000h, 96);
    END;
  END;
  CASE
''')
# ---- 4, 6: the strip's words
b.r('  rk_Frame(rk_TSh() + ": rank strip");\n', '  rk_Frame(rk_TSh() + IFTE(rkTest == 1, ": the differences", ": rank strip"));\n')
b.r('"midrank above each value; orange mark = tied"', '"midrank above a value where there is room; orange mark = tied"')
# ---- 7: a negative median
b.r('    rkPLab := "D1 - " + rk_Cm(rk_Num(myM)); rkPNa', '    rkPLab := "D1 - " + IFTE(myM < 0, "(" + rk_Cm(rk_Num(myM)) + ")", rk_Cm(rk_Num(myM))); rkPNa')
b.write()
