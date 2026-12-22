"""fix_TTestLab.py: builds TTestLab beta ver05 from beta ver04 (round 123)"""
from pk import *
S = Prg('TTestLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 123: THE PRINTED TABLE'S ROW IS THE NEXT SMALLER ONE.  Roger, 22 Dec 2026, of the
//   eleven changes that the testing had brought up: "Make all 11".  A df that the printed t table lacks took the
//   closest row, the lecture's rule; when that row had the larger df, its t crit was a little too small.  It now takes
//   the next smaller row, the safer rule and the one TTestLabG gives (36 to 39 take 30, and 51 to 59 take 40).  Step 3
//   and help page 2 say so.  The exact t crit, p and the decision never came from the table and are the same.
''')
r('''// rows are 1-30, 40, 60 and 120 (the lecture's appendix 1; no
// infinity row).  The rule is the lecture's, "the value that is
// closest to it" (df 73 -> row 60).  A tie goes to the smaller row,
// which is the safer one (its t critical is larger): 35 -> 30, 4.5 -> 4.
// Past 120, row 120.
''', '''// rows are 1-30, 40, 60 and 120 (the lecture's appendix 1; no
// infinity row).  beta ver05: a df the table lacks takes the next
// smaller row (df 73 -> row 60, 39 -> 30, 4.5 -> 4), whose t critical
// is a little larger, so it never rejects too easily.  Until beta
// ver04 it was the closest row.  Past 120, row 120.
''')
r('''LOCAL tt_TabDF(tdf)
BEGIN
 LOCAL tdr;
 IF tdf <= 30 THEN RETURN MAX(1,CEILING(tdf-0.5)); END;
 IF tdf >= 120 THEN RETURN 120; END;
 tdr := 30;
 IF tdf - 30 > 5 THEN tdr := 40; END;      // nearer 40 than 30
 IF tdf - 40 > 10 THEN tdr := 60; END;     // nearer 60 than 40
 IF tdf - 60 > 30 THEN tdr := 120; END;    // nearer 120 than 60
 RETURN tdr;
END;
''', '''LOCAL tt_TabDF(tdf)
BEGIN
 tdf := tdf + 0.000000001;                 // 30 may come as 29.9999999999
 IF tdf >= 120 THEN RETURN 120; END;
 IF tdf >= 60 THEN RETURN 60; END;
 IF tdf >= 40 THEN RETURN 40; END;
 IF tdf >= 30 THEN RETURN 30; END;
 RETURN MAX(1,FLOOR(tdf));
END;
''')
r('"t-table, row df = "+tt_Cm(STRING(ttDFT,1,0))+":  t crit = "+tt_CritS(ttTB)', '"t-table, row df = "+tt_Cm(STRING(ttDFT,1,0))+":  t crit = "+tt_CritS(ttTB)+IFTE(ABS(ttDF-ttDFT) > 0.000001,"  (next smaller row)","")')
r('"df it lacks takes the closest row; a tie, the lower: 35 takes 30)"', '"df it lacks takes the next smaller row: 39 takes 30, the safer rule)"')
S.save()
META = dict(changed=[('The printed table takes the next smaller row.', 'A df that the table lacks used to take the closest row. When that row had the larger df, the table\'s t crit was a little too small. Now 39 takes row 30 and 59 takes row 40, as in TTestLabG. Step 3 says "(next smaller row)" when the df is not in the table, and help page 2 gives the rule and its reason.')],
  same='The exact t crit, p, the decision, the steps, the forms and the examples are as they were.',
  book=['Where the book or the lecture says "the closest row" for TTestLab, it now needs "the next smaller row". TTestLabG already says that.'],
  choice={'A df that the printed table lacks takes the closest row': ('A df that the printed table lacks takes the next smaller row', 'Step 3: (next smaller row). Help page 2: 39 takes 30, the safer rule')},
  limits='The t values of the printed table were not read again.',
  steps=['Pooled test, typed numbers, N 20 and 21 (df 39): step 3 reads "row df = 30: t crit = ... (next smaller row)" and is whole.', 'N 30 and 31 (df 59): row 40.', 'Help page 2: the second line is whole.'])
