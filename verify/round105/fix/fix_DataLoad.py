"""fix_DataLoad.py -- round 105: programs/DataLoad_beta_ver03.txt from beta ver02, by exact replacements."""
from r105 import B
b = B('programs/DataLoad_beta_ver02.txt', 'programs/DataLoad_beta_ver03.txt')
b.r('// DATALOAD - beta ver02\n', '// DATALOAD - beta ver03\n')
b.r('// beta ver02 (20 Dec 2026): Round 96:', '''// beta ver03 (22 Dec 2026): Round 105: NUMBERS CUT SHORT, AND THINGS LEFT UNSAID.  Under a histogram, values of
//   100,000 or more ran past the right edge ("max 455,2" for 455,250): the numbers now take three lines when two do not
//   hold them, and a label of the axis stays inside the screen.  The lists page cut what a list holds to 14 characters
//   ("M1 col 12 = 100" read "= 10"): it now drops "M1" before it cuts a number.  A list with one value says "s --"
//   and not "s 0", because one value has no SD.  A value of 1,000 or more that is not whole keeps one decimal, and a
//   value below 0.1 keeps four figures (1,240.5 read 1,241).  What a list holds is forgotten when a run starts, so a list
//   that was typed over since reads "(earlier data)".  Columns of different lengths load as before, and a box
//   now says which list is shorter and what that means for pairs.  The numbers of each list are worked out once for each visit
//   to the lists, after "Working ...", and not again after each histogram.  The lists page says what the red line and
//   the green square are.  verify/round105/test/test_DataLoad.py is the check.
// beta ver02 (20 Dec 2026): Round 96:''')
b.r('LOCAL ddCLR:={};         //', '''LOCAL ddSTA:={};         // beta ver03: the summary numbers of lists 1 to 9 while the lists are looked at (dd_Look)
LOCAL ddCLR:={};         //''')
# numbers
b.r('''// 52, 45.85, 0.2639.  Whole numbers print whole.''', '''// 52, 45.85, 0.2639.  Whole numbers print whole; beta ver03: any other
// number has at least one decimal (1240.5, not 1241), and a value below
// 0.1 keeps its four digits (0.01234).''')
b.r(' nd := MAX(0, MIN(4, 3 - FLOOR(LOG(na))));', ' nd := MAX(1, 3 - FLOOR(LOG(na)));')
# lists of different lengths; the note before a long read
b.r(' LOCAL lmo, lho, lfu;\n', ' LOCAL lmo, lho, lfu, lna, lnb;\n')
b.r('''  lho := dd_Holes(lm, lk);''', '''  IF ls(1) * lk > 200 THEN dd_Busy("Reading " + dd_Cm(STRING(ls(1), 2, 0)) + " rows ..."); END;
  lho := dd_Holes(lm, lk);''')
b.r('''rows ...");
 FOR lj FROM 1 TO lk DO''', '''rows ...");
 lna := {0, 1}; lnb := {ls(1) + 1, 1};   // beta ver03: {size, list} of the longest and of the shortest
 FOR lj FROM 1 TO lk DO''')
b.r('''  ddDSC(lj) := IFTE(SIZE(ll) == 0,''', '''  IF SIZE(ll) > lna(1) THEN lna := {SIZE(ll), lj}; END;
  IF SIZE(ll) < lnb(1) THEN lnb := {SIZE(ll), lj}; END;
  ddDSC(lj) := IFTE(SIZE(ll) == 0,''')
b.r('''  ddLAST := ddLAST + " (" + dd_Cm(STRING(ls(1), 2, 0)) + " rows)" + dd_ClearRest(lrc);
 END;''', '''  ddLAST := ddLAST + " (" + dd_Cm(STRING(ls(1), 2, 0)) + " rows)" + dd_ClearRest(lrc);
 END;
 // beta ver03: blanks at the foot of a column only.  Right for separate
 // groups, and for pairs a value is missing: say so
 IF lna(1) <> lnb(1) THEN
  MSGBOX(dd_L() + STRING(lna(2), 2, 0) + " has " + dd_Cm(STRING(lna(1), 2, 0)) + " values and " + dd_L() + STRING(lnb(2), 2, 0) + " has " + dd_Cm(STRING(lnb(1), 2, 0)) + ". That is fine for separate groups. In pairs (before and after) a value is missing: add it or take out its row in M" + STRING(ddSRC, 2, 0) + ", then load again.");
  dd_Settle();
 END;''')
# the lists page
b.r(''' LOCAL sk, sy, sst, srows, sl, sd;
 srows := {};''', ''' LOCAL sk, sy, sst, srows, sl, sd;
 LOCAL snT;
 // beta ver03: the numbers of every list, once for each visit (dd_Look
 // empties ddSTA first); coming back from a histogram reads them again
 IF SIZE(ddSTA) == 0 THEN
  snT := 0;
  FOR sk FROM 1 TO 9 DO snT := snT + dd_Size(sk); END;
  IF snT > 100 THEN dd_Busy("Working ..."); END;
  FOR sk FROM 1 TO 9 DO
   sl := dd_Read(sk);
   IF TYPE(sl) <> 6 THEN sl := {}; END;
   ddSTA := CONCAT(ddSTA, {dd_Stats(sl)});
  END;
 END;
 srows := {};''')
b.r('''  sl := dd_Read(sk);
  IF TYPE(sl) == 6 THEN
   IF SIZE(sl) > 0 THEN srows := CONCAT(srows, {sk}); END;
  END;''', '''  sst := ddSTA(sk);
  IF sst(1) > 0 THEN srows := CONCAT(srows, {sk}); END;''')
b.r('''  sl := dd_Read(srows(sk));
  sst := dd_Stats(sl);
''', '''  sst := ddSTA(srows(sk));
''')
b.r('''  IF DIM(sd) > 14 THEN sd := LEFT(sd, 14); END;
''', '''  // beta ver03: 78 pixels before the n column hold 15 characters ("M1 col
  // 12 = 100").  A longer text loses "M1 ", then "col 12 ", never a digit;
  // the histogram's title says it whole
  IF DIM(sd) > 15 THEN sd := RIGHT(sd, DIM(sd) - 3); END;
  IF DIM(sd) > 15 AND INSTRING(sd, "=") > 1 THEN sd := RIGHT(sd, DIM(sd) - INSTRING(sd, "=") + 1); END;
''')
b.r(''' TEXTOUT_P("tap a row = its histogram, Esc or Enter = menu", G1, 6, 222, 1, ddFOOT);''', ''' TEXTOUT_P("red line = median, green square = mean", G1, 6, 214, 1, ddGRAY);
 TEXTOUT_P("tap a row = its histogram, Esc or Enter = menu", G1, 6, 227, 1, ddFOOT);''')
b.r(''' lgo := 1;
 WHILE lgo DO''', ''' lgo := 1;
 ddSTA := {};
 WHILE lgo DO''')
# the histogram page
b.r(''' LOCAL hlab, hstep, hv, hxm, hd;
''', ''' LOCAL hlab, hstep, hv, hxm, hd;
 LOCAL hle, hlx, hrA, hrB, hrC, hrD;
''')
b.r(' hst := dd_Stats(hl);\n', ' hst := ddSTA(hk);\n')
b.r(''' hstep := MAX(1, CEILING(hnb / 6));
''', ''' hstep := MAX(1, CEILING(hnb / 6));
 hle := -3;   // beta ver03: where the last label ends; one that would touch it is left out, its tick stays
''')
b.r('''  TEXTOUT_P(hlab, G1, MAX(0, hxa - 3 * DIM(hlab)), hy1 + 5, 1, ddGRAY);''', '''  hlx := MAX(0, MIN(318 - 6 * DIM(hlab), hxa - 3 * DIM(hlab)));
  IF hlx >= hle + 3 THEN
   TEXTOUT_P(hlab, G1, hlx, hy1 + 5, 1, ddGRAY);
   hle := hlx + 6 * DIM(hlab);
  END;''')
b.r(''' RECT_P(G1, 2, 184, 317, 216, ddCOL(hk), ddLIG(hk));
''', ''' // beta ver03: two lines when the numbers fit them (a digit is 6 pixels, a
 // space 3, and the panel holds 304), else three, with the bins on the last
 hrA := "n " + dd_Cm(STRING(hst(1), 2, 0)) + "    " + CHAR(57344) + " " + dd_Cm(dd_Num(hst(2))) + "    s " + IFTE(hst(1) < 2, "--", dd_Cm(dd_Num(hst(3))));
 hrB := "    bins of " + dd_Cm(dd_Num(hw));
 hrC := "min " + dd_Cm(dd_Num(hst(4))) + "   Q1 " + dd_Cm(dd_Num(hst(5))) + "   med " + dd_Cm(dd_Num(hst(6)));
 hrD := "   Q3 " + dd_Cm(dd_Num(hst(7))) + "   max " + dd_Cm(dd_Num(hst(8)));
 IF 6 * DIM(hrA + hrB) <= 352 AND 6 * DIM(hrC + hrD) <= 346 THEN   // 16 spaces in the first line, 14 in the second
  RECT_P(G1, 2, 184, 317, 216, ddCOL(hk), ddLIG(hk));
  TEXTOUT_P(hrA + hrB, G1, 8, 187, 1, ddBLK);
  TEXTOUT_P(hrC + hrD, G1, 8, 201, 1, ddBLK);
 ELSE
  RECT_P(G1, 2, 184, 317, 220, ddCOL(hk), ddLIG(hk));
  TEXTOUT_P(hrA, G1, 8, 186, 1, ddBLK, 306);
  TEXTOUT_P(hrC, G1, 8, 197, 1, ddBLK, 306);
  TEXTOUT_P(RIGHT(hrD, DIM(hrD) - 3) + hrB, G1, 8, 208, 1, ddBLK, 306);
 END;
''')
b.r(''' TEXTOUT_P("n " + dd_Cm(STRING(hst(1), 2, 0)) + "    " + CHAR(57344) + " " + dd_Cm(dd_Num(hst(2))) + "    s " + dd_Cm(dd_Num(hst(3))) + "    bins of " + dd_Cm(dd_Num(hw)), G1, 8, 187, 1, ddBLK);
 TEXTOUT_P("min " + dd_Cm(dd_Num(hst(4))) + "   Q1 " + dd_Cm(dd_Num(hst(5))) + "   med " + dd_Cm(dd_Num(hst(6))) + "   Q3 " + dd_Cm(dd_Num(hst(7))) + "   max " + dd_Cm(dd_Num(hst(8))), G1, 8, 201, 1, ddBLK);
''', '')
b.r(' TEXTOUT_P("any key or tap = back to the lists", G1, 6, 222, 1, ddFOOT);', ' TEXTOUT_P("any key or tap = back to the lists", G1, 6, 225, 1, ddFOOT);')
# start of a run
b.r(''' // start on the first matrix that holds data, M1 if it does''', ''' // beta ver03: what the lists hold is known only for this run's loads; a
 // list filled earlier may have been typed over since: "(earlier data)"
 ddDSC := {"", "", "", "", "", "", "", "", ""};
 // start on the first matrix that holds data, M1 if it does''')
b.write()
