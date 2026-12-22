"""fix_FitCheck.py -- round 105: programs/FitCheck_beta_ver05.txt from beta ver04, by exact replacements."""
from r105 import B
b = B('programs/FitCheck_beta_ver04.txt', 'programs/FitCheck_beta_ver05.txt')
b.r('// FITCHECK - beta ver04  (13 Dec 2026)\n', '''// FITCHECK - beta ver05  (22 Dec 2026)
// beta ver05 (22 Dec 2026): Round 105: SENTENCES THAT WERE NOT TRUE, AND LONG WAITS WITHOUT A WORD.  The Tests page said "Median =
//   10.5 < mean = 8.90" for a sample whose median is above its mean: the line now shows only when the median is below
//   the mean.  With fewer than 8 values it says that they are too few to judge the shape (with 3 values it always said
//   "Light tails").  The lineup's p of 0.05 holds only for someone who has not seen a plot of the data, and every way to the
//   lineup shows the Q-Q plot first: the page now says to let someone else pick, and the result, Why and the help say what
//   the p rests on.  The exact test's "would almost never come from random selection alone", printed for every p
//   below 0.05, gives the rate instead ("about 3.5% of the time").  With x equal to E it says "x is exactly E", and its axis
//   no longer shows a whole number twice when n is 1 or 2.  Benford's two-digit test leaves out values below 10 because it
//   takes numbers of 10 or more, not because "they have no second digit" (5.23 has one).  Rossi's men: "about
//   half were 20 to 24" (212 of 432), not "most were in their early twenties".  "Check" and "defense", the American
//   spelling.  Benford's count of more than 200 values and the lineup's drawing of more than 50 say "Working" first; the lineup of 432 values
//   draws in 3 to 6 seconds instead of 10 to 12 and keeps its Q-Q plots and its histograms, so the two keys change at once.  No other
//   number, formula or key changed.  verify/round105/test/test_FitCheck.py is the check.
''')
b.r('fc_Frame("FitCheck - beta ver04");', 'fc_Frame("FitCheck - beta ver05");')
# Benford: a note before a long count; the reason for leaving a value out
b.r('''  fcBenZ := 0; fcBenU := 0; fcBenS := 0;
  FOR bfI FROM 1 TO SIZE(bfV) DO''', '''  fcBenZ := 0; fcBenU := 0; fcBenS := 0;
  IF SIZE(bfV) > 200 THEN fc_Busy("Counting the digits of " + fc_Cm(fc_I(SIZE(bfV))) + " values"); END;
  FOR bfI FROM 1 TO SIZE(bfV) DO''')
b.r('''// beta 1a (review 4): in the first-two-digits test a number below 10 has
// no second digit (5 is not "50"), so it is left out and counted (fcBenS).''', '''// beta 1a (review 4): the first-two-digits test takes numbers of 10 or
// more (5 is not "50"), so a number below 10 is left out and counted (fcBenS).''')
b.r('" of the values are below 10: they have no second digit, so they are left out."', '" of the values are below 10. This test takes numbers of 10 or more, so they are left out."')
b.r('"; below 10 left out, as they have no second digit: "', '"; below 10, left out of this test: "')
b.r('numbers below 10 are left out (they have no second digit).', 'numbers below 10 are left out (it takes numbers of 10 or more).')
b.r('MSGBOX("No value in D1 is 10 or more: the first-two-digits test needs two digits.");', 'MSGBOX("No value in D1 is 10 or more: the first-two-digits test takes numbers of 10 or more.");')
# American spelling
b.r('Points a defence could raise (teaching points, not the trial record): only 23 cheques; "', 'Points a defense could raise (teaching points, not the trial record): only 23 checks; "')
b.r('"23 cheque amounts written by the defendant, who was accused of issuing cheques to a vendor', '"23 check amounts written by the defendant, who was accused of issuing checks to a vendor')
b.r("The Test page has Triola's question for the defence.", "The Test page has Triola's question for the defense.")
b.r('Skewed: most were in their early twenties, a few much older.', 'Skewed: about half were 20 to 24, a few much older.')
# the Tests page
b.r('''-- below the line at both ends."; END;
''', '''-- below the line at both ends."; END;
  IF fcNX < 8 THEN ntS := "Fewer than 8 values: too few to judge the shape."; END;   // beta ver05: with 3 values the kurtosis is -1.5 whatever they are
''')
b.r('  IF fcBin == 0 AND fcSkw > 0.5 THEN\n', '  IF fcBin == 0 AND fcSkw > 0.5 AND fcNX >= 8 THEN\n')
b.r('''    fc_TL("Median = " + fc_Num(ntMd, 3) + " < mean = " + fc_Cm(fc_F(fcXb, 2)) + ": the long right tail pulls the mean up.", fcMAG);
''', '''    // beta ver05: compared as they are printed, so the "<" is always true
    IF ROUND(ntMd, 3) < ROUND(fcXb, 2) THEN fc_TL("Median = " + fc_Num(ntMd, 3) + " < mean = " + fc_Cm(fc_F(fcXb, 2)) + ": the long right tail pulls the mean up.", fcMAG); END;
''')
# the lineup: what the pick means
b.r('"One of the 20 plots shows your data.  Which one?"', '"One plot is your data.  Let someone who has not seen it pick."')
b.r('"If the data were normal, a pick would find them only"', '"If you had not seen a plot of your data before, this is"')
b.r('"1 time in 20 (p = 0.05): evidence the data are not normal."', '"evidence (p = 0.05: 1 time in 20) that they are not normal."')
b.r('their plot would look like the 19 others, and a pick would find it only 1 time in 20."', 'their plot would look like the 19 others, and someone who had not seen it would pick it only 1 time in 20."')
b.r('"Finding your data is evidence that they are not normal, with a p-value of 0.05; not finding them is no evidence either way."', '"If that person finds your data, it is evidence that they are not normal (p = 0.05); if not, it is no evidence either way.  If you have seen the Q-Q plot, ask a friend to pick."')
b.r('"If your data were normal, a pick would find their plot only 1 time in 20.  So finding it is evidence that the data are not normal, with a p-value of 0.05; " +\n      "not finding it is no evidence either way."',
    '"If your data were normal, someone who had not seen them would find them only 1 time in 20.  So a find is evidence that they are not normal (p = 0.05); " +\n      "no find is no evidence.  You have seen the Q-Q plot, so let a friend pick."')
# the lineup: speed
b.r('LOCAL fcLuPk, fcLuShw, fcLuCa;', 'LOCAL fcLuPk, fcLuShw, fcLuCa, fcLuCb;')
b.r("fcLuCa 1 when G2 holds the 20 plots as drawn.", "fcLuCa 1 when G2 holds the 20 Q-Q plots as\n//  drawn, and fcLuCb (beta ver05) 1 when G3 holds the 20 histograms.")
b.r('fcLuPk := 0; fcLuShw := 0; fcLuCa := 0;\n', 'fcLuPk := 0; fcLuShw := 0; fcLuCa := 0; fcLuCb := 0;\n')
b.r('fcLuOK := 0; fcLuCa := 0; fcLuPk := 0; fcLuShw := 0;', 'fcLuOK := 0; fcLuCa := 0; fcLuCb := 0; fcLuPk := 0; fcLuShw := 0;')
b.r('''// The i-th smallest value of plot j, in standard units: the data's own
// for the data's plot, a made-up sample's for the other 19.
fc_LuVal(lvJ, lvI)
BEGIN
  IF lvJ == fcLuPos THEN RETURN (fcX(lvI) - fcXb) / fcSd; END;
  IF lvJ < fcLuPos THEN RETURN fcLuV((lvJ - 1) * fcNX + lvI); END;
  RETURN fcLuV((lvJ - 2) * fcNX + lvI);
END;''', '''// The sorted values of plot j, in standard units, as a list: the data's own
// for the data's plot, a made-up sample's for the other 19.  (beta ver05:
// until then fc_LuVal gave one value a call, 8,640 calls for Rossi's ages.)
fc_LuVs(lvJ)
BEGIN
  LOCAL lvO, lvI;
  IF lvJ == fcLuPos THEN RETURN MAKELIST((fcX(lvI) - fcXb) / fcSd, lvI, 1, fcNX, 1); END;
  lvO := (lvJ - IFTE(lvJ < fcLuPos, 1, 2)) * fcNX;
  RETURN MAKELIST(fcLuV(lvO + lvI), lvI, 1, fcNX, 1);
END;''')
b.r('// The 20 plots, drawn on G1 and kept in G2, so that a pick,', '// The 20 plots, drawn on G1 and kept in G2 (histograms: G3), so that a pick,')
b.r('''  LOCAL ldO;
  fc_Frame("Lineup: " + fcNTtl);''', '''  LOCAL ldO, ldV, ldPL;
  IF fcNX > 50 THEN fc_Busy("Working: drawing the 20 plots"); END;
  fc_Frame("Lineup: " + fcNTtl);''')
b.r('''      ldO := (ldJ - 1) * ldNB;
      FOR ldI FROM 1 TO fcNX DO
        ldK := MIN(ldNB, MAX(1, FLOOR((fc_LuVal(ldJ, ldI) + ldH) / ldW) + 1));''', '''      ldO := (ldJ - 1) * ldNB; ldV := fc_LuVs(ldJ);
      FOR ldI FROM 1 TO fcNX DO
        ldK := MIN(ldNB, MAX(1, FLOOR((ldV(ldI) + ldH) / ldW) + 1));''')
b.r('''  FOR ldJ FROM 1 TO 20 DO
    ldX := 2 + 64 * ((ldJ - 1) MOD 5);''', '''  // each value's column inside its plot, the same in all 20
  IF fcLuTy == 1 THEN ldPL := MAKELIST(3 + IP((fcZq(ldI) + ldA) / (2 * ldA) * 53 + 0.5), ldI, 1, fcNX, 1); END;
  FOR ldJ FROM 1 TO 20 DO
    ldX := 2 + 64 * ((ldJ - 1) MOD 5);''')
b.r('''      FOR ldI FROM 1 TO fcNX DO
        ldPx := ldX + 3 + IP((fcZq(ldI) + ldA) / (2 * ldA) * 53 + 0.5);
        ldPy := ldY + 33 - IP((fc_LuVal(ldJ, ldI) + ldB) / (2 * ldB) * 30 + 0.5);
        IF fcNX <= 50 THEN fc_Dot(ldPx, ldPy, 1, fcBLUE); ELSE PIXON_P(G1, ldPx, ldPy, fcBLUE); END;
      END;''', '''      ldV := fc_LuVs(ldJ);
      IF fcNX <= 50 THEN
        FOR ldI FROM 1 TO fcNX DO
          fc_Dot(ldX + ldPL(ldI), ldY + 33 - IP((ldV(ldI) + ldB) / (2 * ldB) * 30 + 0.5), 1, fcBLUE);
        END;
      ELSE
        FOR ldI FROM 1 TO fcNX DO
          PIXON_P(G1, ldX + ldPL(ldI), ldY + 33 - IP((ldV(ldI) + ldB) / (2 * ldB) * 30 + 0.5), fcBLUE);
        END;
      END;''')
b.r('  LOCAL ldT, ldPx, ldPy, ldW, ldH, ldNB;\n', '  LOCAL ldT, ldW, ldH, ldNB;\n')
b.r('''  DIMGROB_P(G2, 320, 240, #FFFFFFh);
  BLIT_P(G2, 0, 0, G1);
  fcLuCa := 1;''', '''  // beta ver05: each kind of plot in a picture of its own
  IF fcLuTy == 1 THEN
    DIMGROB_P(G2, 320, 240, #FFFFFFh);
    BLIT_P(G2, 0, 0, G1);
    fcLuCa := 1;
  ELSE
    DIMGROB_P(G3, 320, 240, #FFFFFFh);
    BLIT_P(G3, 0, 0, G1);
    fcLuCb := 1;
  END;''')
b.r('''  fcLuCa := 0;
  luGo := 1;''', '''  fcLuCa := 0; fcLuCb := 0;
  luGo := 1;''')
b.r('''    IF fcLuCa == 0 THEN fc_LuDraw(); ELSE BLIT_P(G1, 0, 0, G2); END;''', '''    IF IFTE(fcLuTy == 1, fcLuCa, fcLuCb) == 0 THEN
      fc_LuDraw();
    ELSE
      IF fcLuTy == 1 THEN BLIT_P(G1, 0, 0, G2); ELSE BLIT_P(G1, 0, 0, G3); END;
    END;''')
b.r('        IF luS == 1 AND fcLuTy <> 1 THEN fcLuTy := 1; fcLuCa := 0; END;\n        IF luS == 2 AND fcLuTy <> 2 THEN fcLuTy := 2; fcLuCa := 0; END;', '        IF luS == 1 THEN fcLuTy := 1; END;\n        IF luS == 2 THEN fcLuTy := 2; END;')
# the exact test
b.r('  dtS := fc_Nice(dtNk / 6);', '  dtS := MAX(1, fc_Nice(dtNk / 6));')
b.r('''    dtS := " below E";
    IF fcTz > 0 THEN dtS := " above E"; END;
    TEXTOUT_P("x is " + fc_Cm(fc_F(ABS(fcTz), 2)) + " SD" + dtS + ";  tap a bar for P(X = k)", G1, 6, 193, 1, fcRED, 308);''', '''    dtS := " below E";
    IF fcTz > 0 THEN dtS := " above E"; END;
    dtS := IFTE(ABS(fcTz) < 0.005, "less than 0.01", fc_Cm(fc_F(ABS(fcTz), 2))) + " SD" + dtS;
    IF fcTx == fcTE THEN dtS := "exactly E"; END;
    TEXTOUT_P("x is " + dtS + ";  tap a bar for P(X = k)", G1, 6, 193, 1, fcRED, 308);''')
b.r('''  IF fcTp2 < 0.05 THEN
    fc_TL("At " + fcAl + " = 0.05: reject " + fcH0 + ".  A count this far from E would almost never come from random selection alone.", fcRED);''', '''  IF fcTp2 < 0.05 THEN
    // beta ver05: the rate itself, the two-sided p in percent
    blC := "less than 0.01%";
    IF fcTp2 >= 0.0001 THEN blC := "about " + fc_F(100 * fcTp2, IFTE(fcTp2 >= 0.01, 1, 2)) + "%"; END;
    fc_TL("At " + fcAl + " = 0.05: reject " + fcH0 + ".  If " + fcH0 + " were true, a count as unlikely as this would come up " + blC + " of the time.", fcRED);''')
b.write()
