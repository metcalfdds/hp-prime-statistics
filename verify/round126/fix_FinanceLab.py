"""fix_FinanceLab.py: builds FinanceLab beta ver14 from beta ver13 (round 126)"""
from pk import *
S = Prg('FinanceLab', 13); r = S.r
r('''// beta ver13 (22 Dec 2026): Round 107:''', '''// beta ver14 (22 Dec 2026): Round 126: THE MODEL MENU STOPPED THE PROGRAM with "Error: Invalid input" when the x's
//   differ by too little for 12 digits.  There is then no reason in words, and INSTRING refuses an empty first text;
//   the test for it stood after the three INSTRINGs.  It stands in front of them now.  Found by reading, after the
//   same stop in ResampLab.  No number changed.
// beta ver13 (22 Dec 2026): Round 107:''')
r('''  fsS := fyFcNo(fsM);
  IF INSTRING(fsS, "x above")''', '''  fsS := fyFcNo(fsM);
  // beta ver14: first, because INSTRING refuses an empty first text
  IF DIM(fsS) == 0 THEN RETURN "x too close for 12 digits"; END;
  IF INSTRING(fsS, "x above")''')
r('''  IF INSTRING(fsS, "ln x") > 0 THEN RETURN "every ln x is the same"; END;
  IF DIM(fsS) == 0 THEN RETURN "x too close for 12 digits"; END;
''', '''  IF INSTRING(fsS, "ln x") > 0 THEN RETURN "every ln x is the same"; END;
''')
r('TEXTOUT_P("beta ver13", G1', 'TEXTOUT_P("beta ver14", G1')
S.save()
