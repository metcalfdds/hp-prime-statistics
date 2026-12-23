"""fix_FitCheck.py: FitCheck, the small faults (round 127)"""
from pk import *
S = Prg('FitCheck', 7); r = S.r
S.head('''// beta ver08 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: under the bars of the chi-square on bins
//   the number of a cell is called what it is, the middle of the bin (merged bins say "middles" since beta ver07).
''')
r('''  TEXTOUT_P(fcVL(dbI) + ":  O = " + fc_Num(''', '''  dbS := "";
  IF fcKind == 6 THEN
    dbS := "middle ";
    IF fcMrg == 1 THEN IF fcME(dbI) > fcMS(dbI) THEN dbS := ""; END; END;
  END;
  TEXTOUT_P(dbS + fcVL(dbI) + ":  O = " + fc_Num(''')
S.save()
