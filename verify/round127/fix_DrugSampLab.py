"""fix_DrugSampLab.py: builds DrugSampLab beta ver04 from beta ver03 (round 127)"""
from pk import *
S = Prg('DrugSampLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: the green line of the Tables page says
//   "N = 1,000 needs 28" (it read "N = 1,000 28", like one number); the Weight page names the orange bar and the red line
//   only when they are drawn; a posterior with a comma for thousands reads "Beta(6,753 and 3)"; and help page 3 says
//   "Bayesian page" where it said "this page".  And when every bar of the hypergeometric plot lies far out in the tail, the
//   plot says so; its axis had labels of 200 zeros, cut at the edge.
''')
r('''" of 10, N = 1,000 " + sz_NStr(szTbH9(7)) + ":"''', '''" of 10, N = 1,000 needs " + sz_NStr(szTbH9(7)) + ":"''')
r('''    sz_Ln("Bayesian (this page): a statement about this seizure, the", 92, szBLUE);
''', '''    sz_Ln("Bayesian (Bayesian page): about this seizure, the", 92, szBLUE);
''')
r('''  bdS := "posterior Beta(" + sz_G(szA + bdX, 0) + ", " + sz_G(szB + szJ, 0) + ")";
''', '''  // beta ver04: a comma for thousands and one between the two numbers would read as three numbers
  bdS := "posterior Beta(" + sz_G(szA + bdX, 0) + IFTE(szA + bdX > 999 OR szB + szJ > 999, " and ", ", ") + sz_G(szB + szJ, 0) + ")";
''')
r('''  sz_Show("orange = CI, red = at least this, Enter = menu",''', '''  // beta ver04: without a spread there is no orange bar and no red line to name
  sz_Show(IFTE(wdR(9) < 2, "orange = CI, red = at least this, Enter = menu", "Enter = menu"),''')
r('''  IF hdMx <= 0 THEN
    TEXTOUT_P("Every bar in view is 0 (X can be at most " + szKZ + ")", G1, 36, 130, 1, szRED, 270);
''', '''  // beta ver04: bars far out in the tail had an axis with labels of 200 zeros
  IF hdMx < 0.003 THEN
    TEXTOUT_P(IFTE(hdMx <= 0, "Every bar in view is 0 (X can be at most " + szKZ + ")", "Every bar in view is below 0.003, far out in the tail."), G1, 36, 130, 1, szRED, 270);
''')
S.save()
