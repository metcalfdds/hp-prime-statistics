"""fix_RegressLab.py -- round 105: RegressLab beta ver03 from beta ver02, by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/RegressLab_beta_ver02.txt', 'programs/RegressLab_beta_ver03.txt')
b.r('// REGRESSLAB - beta ver02', '// REGRESSLAB - beta ver03')
b.r('TEXTOUT_P("beta ver02", G1, 244', 'TEXTOUT_P("beta ver03", G1, 244')
b.r('''//   1 and 5 say "the proportion of y's variation" and "its proportion of
//   single parents" where they said "share".  No number, no formula and no
//   key changed; only words on the screen did.
''', '''//   1 and 5 say "the proportion of y's variation" and "its proportion of
//   single parents" where they said "share".  No number, no formula and no
//   key changed; only words on the screen did.
// beta ver03 (22 Dec 2026): Round 105: faults that a reading of the whole
//   program found.  Help page 3 told a student to stop at the first degree
//   whose term is not significant; along an S-shaped curve x^2 adds nothing
//   and x^3 a great deal, and the page says to look at the next degree too.
//   Data asked for one x list only until "Several predictors" had been
//   chosen in the Menu; it now offers a curve, several predictors or an
//   example.  The marker takes the ends of the range that its message
//   states, and its form states them.  R^2 below 1 prints "> 0.9999" and
//   never "1.0000".  "Working ..." shows while a fit is made, and the bands
//   are worked out again only after a new fit, not at every View.  Help page
//   6 no longer promises digits that the pages do not print, and help page 5
//   says "plausibly" of the band for the mean.  No fit and no test changed.
''')
# ---- 1, 6, 8: help
b.r('''  rgLn("top term.  When the probability above F is large, the new", 74, rgBLUE);
  rgLn("term earned nothing, and the degree before it is enough.", 87, rgBLUE);
  rgLn("On Galileo's ramp the cubic earns its place, and the", 100, rgBLUE);
  rgLn("quartic does not.", 113, rgBLUE);
''', '''  rgLn("top term.  When the probability above F is large, the data", 74, rgBLUE);
  rgLn("give no sign that the new term is needed.  Look at the next", 87, rgBLUE);
  rgLn("degree too before you stop: along an S-shaped curve x^2", 100, rgBLUE);
  rgLn("adds little and x^3 a great deal.  On Galileo's ramp the", 113, rgBLUE);
  rgLn("cubic earns its place, and the quartic does not.", 126, rgBLUE);
''')
for t, y in (('For several predictors, tap one to put it in or take it', 131), ("out, and watch the others' tests change, because each", 144), ('coefficient depends on what else is in the model.', 157), ("Keep a curve's lower terms when a higher one is in: their", 175), ('t-tests are about the curve at x = 0, which may mean little.', 188)):
    b.r('  rgLn("%s", %d, ' % (t, y), '  rgLn("%s", %d, ' % (t, y + 11))
b.r('"other tail, so a very small probability keeps its digits."', '"other tail, because 1 minus a tail loses a small tail\'s digits."')
b.r('"The band for the mean shows where the true curve runs."', '"The band for the mean: where the true curve plausibly runs."')
# ---- 2: a curve or several predictors, asked where the data are chosen
b.r('''  CHOOSE(dmI, "Where are the data?", {"In my lists (C0-C9, D0-D9)", "An example"});
  rgAfter();
  IF dmI == 1 THEN RETURN rgData(); END;
  IF dmI == 2 THEN RETURN rgExample(); END;
  RETURN 0;
''', '''  CHOOSE(dmI, "Where are the data?", {"My lists: a curve, one x", "My lists: several predictors", "An example"});
  rgAfter();
  // beta ver03: the kind of model is chosen here; it stays as it was when
  // no new data come in
  IF dmI == 1 OR dmI == 2 THEN
    dmO := rgMode; rgMode := dmI;
    IF rgData() == 1 THEN RETURN 1; END;
    IF rgMode <> dmO THEN rgMode := dmO; rgFit(); END;
    RETURN 0;
  END;
  IF dmI == 3 THEN RETURN rgExample(); END;
  RETURN 0;
''')
b.r('''rgDataMenu()
BEGIN
  LOCAL dmI;
''', '''rgDataMenu()
BEGIN
  LOCAL dmI, dmO;
''')
# ---- 3: the ends of the range as they are shown
b.r('{"x:"}, {"A value of x that the chart shows"}', '{"x:"}, {"A value of x from " + rgF(rgX0, rgMd) + " to " + rgF(rgX1, rgMd)}')
b.r('    IF tmV < rgX0 OR tmV > rgX1 THEN\n', '    // beta ver03: against the ends as the form and the message state them\n    IF tmV < ROUND(rgX0, rgMd) OR tmV > ROUND(rgX1, rgMd) THEN\n')
# ---- 4: a word while a fit is made
b.r('''  rgDeg := dkN;
  IF rgFit() == 0 THEN
    IF rgWhy == 1''', '''  rgDeg := dkN;
  rgWork("Working ...");
  IF rgFit() == 0 THEN
    IF rgWhy == 1''')
b.r('''  daL := {}; daIt := {}; daNo := {};
''', '''  daL := {}; daIt := {}; daNo := {};
  rgWork("Working: reading the lists");
''')
b.r('''  rgN := daN; rgK := daK; rgY := daY;
''', '''  rgWork("Working ...");
  rgN := daN; rgK := daK; rgY := daY;
''')
b.r('''  IF exI == 0 THEN RETURN 0; END;
  rgLoadEx(exI);
''', '''  IF exI == 0 THEN RETURN 0; END;
  rgWork("Working ...");
  rgLoadEx(exI);
''')
b.r('''  rgLv := lvI;
  rgFit();
''', '''  rgLv := lvI;
  rgWork("Working ...");
  rgFit();
''')
b.r('''  smO := rgMode; smD := rgDeg;
  rgMode := smM;
''', '''  smO := rgMode; smD := rgDeg;
  rgWork("Working ...");
  rgMode := smM;
''')
b.r('''  rgDeg := mcD;
  rgFit();
  rgOK := 0;
''', '''  rgDeg := mcD;
  rgWork("Working ...");
  rgFit();
  rgOK := 0;
''')
# ---- 5: the bands and the curve's range are kept until the next fit
b.r('LOCAL rgXmax, rgPL, rgPR, rgPT, rgPB, rgTX;\nLOCAL rgTY;\n', '''LOCAL rgXmax, rgPL, rgPR, rgPT, rgPB, rgTX;
LOCAL rgTY;
LOCAL rgBnOK, rgCrOK, rgCLo, rgCHi;
//  beta ver03: rgBnOK 1 = the bands belong to the fit in use; rgCrOK
//  1 = so do rgCLo and rgCHi, the curve's lowest and highest value
//  over the data's range (rgFit clears both)
''')
b.r('  rgFOK := 0; rgMsg := ""; rgWhy := 0;\n', '  rgFOK := 0; rgMsg := ""; rgWhy := 0;\n  rgBnOK := 0; rgCrOK := 0;\n')
b.r('''      FOR wnI FROM 0 TO 32 DO
        wnV := rgAtRow(rgRow(0, rgXmin + (rgXmax - rgXmin) * wnI / 32));
        wnLo := MIN(wnLo, wnV(1)); wnHi := MAX(wnHi, wnV(1));
      END;
''', '''      IF rgCrOK == 0 THEN
        rgCLo := 1E300; rgCHi := -1E300;
        FOR wnI FROM 0 TO 32 DO
          wnV := rgAtRow(rgRow(0, rgXmin + (rgXmax - rgXmin) * wnI / 32));
          rgCLo := MIN(rgCLo, wnV(1)); rgCHi := MAX(rgCHi, wnV(1));
        END;
        rgCrOK := 1;
      END;
      wnLo := MIN(wnLo, rgCLo); wnHi := MAX(wnHi, rgCHi);
''')
b.r('  IF rgMode == 1 THEN rgBands(); END;\n', '  // beta ver03: only the fit view draws them, and only a new fit changes them\n  IF rgMode == 1 AND rgView == 1 AND rgBnOK == 0 THEN rgBands(); rgBnOK := 1; END;\n')
# ---- 7: R^2 below 1 never prints as 1.0000
b.r('''// Keeps a worked-out chance strictly between 0 and 1''', '''// beta ver03: R^2 or adjusted R^2 to four decimals; one that is below 1 but
// rounds to 1 prints "> 0.9999", as a probability does.  1.0000 is a fit
// through every point.
rgR4(r4V)
BEGIN
  IF r4V < 1 AND r4V >= 0.99995 THEN RETURN "> 0.9999"; END;
  RETURN rgF(r4V, 4);
END;

// Keeps a worked-out chance strictly between 0 and 1''')
b.r('rgF(rgR2, 4)', 'rgR4(rgR2)', 4)
b.r('rgF(rgAR2, 4)', 'rgR4(rgAR2)', 3)
b.r('rgF(mcM(mcD, 2), 4)', 'rgR4(mcM(mcD, 2))')
b.r('rgF(mcM(mcD, 3), 4)', 'rgR4(mcM(mcD, 3))')
b.write()
