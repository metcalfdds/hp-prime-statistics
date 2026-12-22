"""fix_BurrLab.py -- round 105: builds programs/BurrLab_beta_ver04.txt from beta ver03 by exact, counted replacements."""
from r105 import B
b = B('programs/BurrLab_beta_ver03.txt', 'programs/BurrLab_beta_ver04.txt')
b.r('''// BurrLab - beta ver03  (21 Dec 2026) -- the labels of two forms, whole.
''', '''// BurrLab - beta ver04  (22 Dec 2026) -- faults found by reading.
// beta ver04 (22 Dec 2026): Round 105: FAULTS FOUND BY READING.  (1) After a fit, How rare is this? used whatever
//   shape Explore or Family had been left at, under the data set's name; it now uses the fitted shape (at the
//   Weibull limit its K = 50 equivalent, as before) and gives Explore its own shape back at the end.  (2) With
//   data loaded and no fit it refused, though nothing unloads the data; it now draws the explorer's shape and
//   says "no fit yet: the explorer's shape".  (3) At the Weibull limit the hazard page said that the hazard
//   falls; it says that it keeps rising.  (4) The Weibull animation says "moving toward Weibull" until K = 64,
//   and "near Weibull" from there.  (5) A step up of K from a value above 50 (the animation ends at 128) went
//   down to 50; it now stays, as S does.  (6) The messages of a fit were printed on top of one another; the line
//   is cleared first.  (7) A fit that the Python engine could not do was also said to be stopped by Esc; only
//   Esc says so now.  (8) Histogram, Survival and Hazard light the hourglass while they are worked out.
//   (9) A probability above 0.5 reads "more likely than not" (0.5 to 0.67 read "1 in 2").  (10) The help line of
//   Observation x, and the keys emptied after the box that refuses a seed.  No fit and no formula changed.
//   verify/round105/test/test_BurrLab.py is the check.
''')
b.r('bu_Frame("BurrLab beta ver03: the long right tail");', 'bu_Frame("BurrLab beta ver04: the long right tail");')
# 1. and 4. How rare is this?
b.r('''  LOCAL rrV, rrCh;
  IF buHave == 1 AND buFitOK == 0 THEN
    MSGBOX("Fit the data first (Fit my data / a preset), or use the explorer's shape with no data.");
    RETURN 0;
  END;
''', '''  LOCAL rrV, rrCh, rrC0, rrK0, rrS0;
  // beta ver04: after a fit the page is about the FITTED model, whatever Explore or Family was left at
  // (as bu_Fit installs it); Explore's own shape is kept here and given back at the end
  rrC0 := buC; rrK0 := buK; rrS0 := buS;
  IF buHave == 1 AND buFitOK == 1 THEN
    IF buFlag == 0 THEN buC := buFC; buK := buFK; buS := buFS; END;
    IF buFlag == 1 THEN buC := buFC; buK := 50; buS := buFS * EXP(-LN(buFK) / buFC) * EXP(LN(50) / buFC); END;
    buRe := 1;
  END;
''')
b.r('''    IF rrX > rrMax THEN rrMax := rrX * 1.1; rrStp := bu_Nice(rrMax / 50); END;
  END;
  RETURN 1;
''', '''    IF rrX > rrMax THEN rrMax := rrX * 1.1; rrStp := bu_Nice(rrMax / 50); END;
  END;
  buC := rrC0; buK := rrK0; buS := rrS0; buRe := 1;
  RETURN 1;
''')
b.r('''    TEXTOUT_P("fit at a limit: the explorer's shape", G1, buPL + 4, buPT + 30, 1, buPUR, 240);
  END;
''', '''    TEXTOUT_P("fit at a limit: the explorer's shape", G1, buPL + 4, buPT + 30, 1, buPUR, 240);
  END;
  IF buHave == 1 AND buFitOK == 0 THEN
    TEXTOUT_P("no fit yet: the explorer's shape", G1, buPL + 4, buPT + 30, 1, buPUR, 240);
  END;
''')
# 2. the hazard at the Weibull limit
b.r('''    hzLbl := "C " + buLEQ + " 1: Burr hazard falls from the start";
  END;
''', '''    hzLbl := "C " + buLEQ + " 1: Burr hazard falls from the start";
  END;
  IF buFlag == 1 AND buFC > 1 THEN hzLbl := "Weibull limit, C > 1: the hazard keeps rising"; END;
''')
# 3. the animation
b.r('''    fmNm := "K = " + bu_Cm(bu_Fx(buK, 0)) + ", S = " + bu_Num(buS) + ": near Weibull(" +''', '''    fmNm := "K = " + bu_Cm(bu_Fx(buK, 0)) + ", S = " + bu_Num(buS) + IFTE(buK < 63.5, ": moving toward", ": near") + " Weibull(" +''')
# 5. the fit's messages
b.r('''  TEXTOUT_P(buProgT + "  (Esc stops)", G0, 30, 104, 1, buGRAY, 290);
''', '''  RECT_P(G0, 30, 102, 319, 117, buWHT, buWHT);  // beta ver04: the last message goes first
  TEXTOUT_P(buProgT + "  (Esc stops)", G0, 30, 104, 1, buGRAY, 290);
''')
# 6. K above 50 stays on a step up
b.r('''  IF buSel == 2 THEN buK := MAX(0.2, MIN(50, ROUND(buK + 0.1 * esDir, 2))); buRe := 1; END;
''', '''  IF buSel == 2 THEN
    // beta ver04: K stops at 50; one already above (the Weibull animation ends at 128) stays, as S does
    IF esDir > 0 THEN buK := MAX(buK, MIN(50, ROUND(buK + 0.1, 2))); ELSE buK := MAX(0.2, ROUND(buK - 0.1, 2)); END;
    buRe := 1;
  END;
''')
b.r('IF fmAct == 4 THEN buK := MIN(50, ROUND(buK + 0.1, 2)); buRe', 'IF fmAct == 4 THEN buK := MAX(buK, MIN(50, ROUND(buK + 0.1, 2))); buRe')
# 7. the hourglass
b.r('''  hzH := buPB - buPT;
  bu_Frame("Hazard: " + buShort);
''', '''  hzH := buPB - buPT;
  bu_Busy(1, buORNG);
  bu_Frame("Hazard: " + buShort);
''')
b.r('''    hpK := bu_Hist(hpLog);
''', '''    bu_Busy(1, buORNG);
    hpK := bu_Hist(hpLog);
''')
b.r('''  bu_Frame("Survival, log-log: " + buShort);
''', '''  bu_Busy(1, buORNG);
  bu_Frame("Survival, log-log: " + buShort);
''')
# 8. to 11.
b.r('{"Above 0, at most 10,000: a sentence, a wait"}', '{"The value to judge: above 0, at most 10,000"}')
b.r('  IF oiN < 1.5 THEN RETURN "more likely than not"; END;', '  IF oiN < 2 THEN RETURN "more likely than not"; END;')
b.r('''    MSGBOX("Fit stopped (Esc). The numbers shown would be incomplete, so none are kept.");
''', '''    // beta ver04: an engine that failed has said so itself
    IF buStop == 1 THEN MSGBOX("Fit stopped (Esc). The numbers shown would be incomplete, so none are kept."); END;
''')
b.r('''        MSGBOX("The seed is 0 or a whole number up to 9,999. Nothing changed.");
''', '''        MSGBOX("The seed is 0 or a whole number up to 9,999. Nothing changed.");
        REPEAT smK := GETKEY; UNTIL smK == -1;
        bu_Drain();
''')
b.write()
