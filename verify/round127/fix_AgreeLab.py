"""fix_AgreeLab.py: builds AgreeLab beta ver05 from beta ver04 (round 127)"""
from pk import *
S = Prg('AgreeLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: "pe" and "po" under the bar no longer
//   lie on each other when both are near 1; the number of a category with a negative kappa stands above the zero line and not
//   inside its bar; Clear the table takes the names of the example's raters and categories away with its counts; the line
//   "magenta = trend" stands only when there is a trend line; and the three lines under the null curve stand further apart.
''')
r('''  ag_Tx(tbNe, MIN(296, tbLa), tbY + 11, agMAG);
  ag_Tx(tbNo, MIN(296, tbLb), tbY + 11, agGRN);
''', '''  // beta ver05: at the right end the two keep their 16 pixels too
  IF tbLb >= tbLa THEN tbLb := MIN(296, tbLb); tbLa := MIN(tbLa, tbLb - 16); ELSE tbLa := MIN(296, tbLa); tbLb := MIN(tbLb, tbLa - 16); END;
  ag_Tx(tbNe, tbLa, tbY + 11, agMAG);
  ag_Tx(tbNo, tbLb, tbY + 11, agGRN);
''')
r('''        ag_Tx(ag_Cm(ag_Fx(fcV, 2)), fcX1, MIN(agPB - 10, fcY + 2), agGCol(fcJ));
''', '''        // beta ver05: no room under the bar: above the zero line
        ag_Tx(ag_Cm(ag_Fx(fcV, 2)), fcX1, IFTE(fcY + 2 > agPB - 10, fcY0 - 12, fcY + 2), agGCol(fcJ));
''')
r('''      agT := MAKELIST(0, tvI, 1, agK*agK);
      ag_TCompute();
''', '''      agT := MAKELIST(0, tvI, 1, agK*agK);
      // beta ver05: the example's names go with its counts
      agCN := {};
      FOR tvI FROM 1 TO agK DO agCN := CONCAT(agCN, {"category " + ag_I(tvI)}); END;
      agRA := "Rater A"; agRB := "Rater B";
      ag_TCompute();
''')
r('''one-sided", 4, 175, agBLUE);''', '''one-sided", 4, 173, agBLUE);''')
r('''gray = kappa max", 4, 185, agGRN);''', '''gray = kappa max", 4, 184, agGRN);''')
r('''    ag_Tx("magenta = trend of d on the mean (Stats page)", 4, 190, agMAG);
''', '''    IF agBSe1 >= 0 THEN ag_Tx("magenta = trend of d on the mean (Stats page)", 4, 190, agMAG); END;
''')
S.save()
