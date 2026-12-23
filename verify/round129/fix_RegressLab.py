"""fix_RegressLab.py: RegressLab beta ver05 from beta ver04 (round 129): eight of Hewlett-Packard's published examples"""
from pk import *
R = Prg('RegressLab', 4); r = R.r

# ---------------- the header
r('''// Author: Roger D. Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, November and
//   December 2026 (beta ver05: Claude Opus 5.6).
''')
r('''//   verify_RegressLab_beta_ver01.py checks every number against
//   an exact answer (rational arithmetic) and against statsmodels.
//
''', '''//   verify_RegressLab_beta_ver01.py checks every number against
//   an exact answer (rational arithmetic) and against statsmodels.
//
// HP'S PUBLISHED EXAMPLES (Menu, Load an example).  The numbers of
//   eight worked examples are Hewlett-Packard's own, from the books
//   of its programs; the page of each names its book, HP's answer
//   and RegressLab's.  No HP program is in this file.
//   1 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program IV-8, page 31
//   2 HP-65 Stat Pac 1, 00065-90212, 1974, page 63; HP-19C/HP-29C
//     Solutions: Statistics, 00029-14002, 1977, page 23
//   3 HP-41 Stat Pac, 00041-90030, 1984, page 49
//   4 HP-41 Stat Pac, page 47; Step-by-Step Examples for Your
//     HP-28C: Probability and Statistics, 00028-90043, 1987, page 57
//   5 HP-65 Stat Pac 2, 1975, page 39; HP-67/HP-97 Stat Pac I,
//     00097-90021, 1976, page 14-04
//   6 HP-65 Stat Pac 1, page 61; HP-67/HP-97 Stat Pac I, page 13-04;
//     HP-41 Stat Pac, page 43
//   7 HP-41 Stat Pac, page 41; the HP-28C book, pages 51 and 52
//   8 HP-41 Users' Library Solutions: Business Stat, Marketing,
//     Sales, 00041-90094, pages 14 and 15
//
''')
R.head('''// beta ver05 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec
//   2026: "I think that it's cool to use the old HP examples--and credit them
//   too please" and "Yes please add many of the HP examples, especially in
//   Vol 4".  Load an example has a fourth item, HP's published examples, with
//   eight of them.  Each opens on a page with the book, its part number and
//   page, the answer that HP printed and the one that RegressLab works out;
//   then it is an example like the others.  Help page 7 lists the books.  No
//   fit, no test and no older example changed.
''')

# ---------------- names, colours
r('LOCAL rgNote, rgNot2, rgR2T;\n', 'LOCAL rgNote, rgNot2, rgR2T, rgMIST, rgMaxR;\n')
r('  rgSHD := #AACDFFh; rgLGRN := #C8EBD2h;\n', '  rgSHD := #AACDFFh; rgLGRN := #C8EBD2h; rgMIST := #D0E0BCh;\n')
r('  rgLvN := {"90%", "95%", "99%"};\n', '  rgLvN := {"90%", "95%", "99%"};\n  rgMaxR := 13689020;\n')

# ---------------- "y on x" where HP's examples have no names
r('''rgDesc()
BEGIN
  IF rgMode == 1 THEN RETURN "y = " + rgYN + ", x = " + rgNm(1); END;
''', '''rgDesc()
BEGIN
  LOCAL dcS, dcJ;
  // beta ver05: HP named most of its variables only x and y
  IF rgYN == "y" THEN
    dcS := "y on " + rgNm(1);
    IF rgMode == 2 THEN
      FOR dcJ FROM 2 TO rgK DO dcS := dcS + ", " + rgNm(dcJ); END;
    END;
    RETURN dcS;
  END;
  IF rgMode == 1 THEN RETURN "y = " + rgYN + ", x = " + rgNm(1); END;
''')

# ---------------- the equation, now a routine of its own (Every number and HP's page use it)
r('''rgShow()
BEGIN
  LOCAL shY, shL, shJ, shS, shW, shT;
''', '''// ---- the fitted equation from the line eqY down, in blue: pieces,
//      one for each term, laid into lines of at most 290 pixels; no
//      line starts below eqE.  Returns the y of its last line. ----
rgEqn(eqY, eqE)
BEGIN
  LOCAL eqL, eqJ, eqS, eqW, eqT, eqP;
  eqP := eqY;
  eqL := {rgYH + " = " + rgG(rgBc(1))};
  FOR eqJ FROM 2 TO rgNT DO
    IF rgBc(eqJ) < 0 THEN eqS := rgMn + " "; ELSE eqS := "+ "; END;
    eqL := CONCAT(eqL, {eqS + rgG(ABS(rgBc(eqJ))) + " " + rgTn(eqJ)});
  END;
  eqW := "";
  FOR eqJ FROM 1 TO SIZE(eqL) DO
    eqT := eqW + " " + eqL(eqJ);
    IF eqJ == 1 THEN eqT := eqL(1); END;
    IF rgNW(eqT) > 290 AND eqP < eqE THEN
      rgLn(eqW, eqP, rgBLUE);
      eqP := eqP + 12;
      eqT := eqL(eqJ);
    END;
    eqW := eqT;
  END;
  rgLn(eqW, eqP, rgBLUE);
  RETURN eqP;
END;

rgShow()
BEGIN
''')
r('''  // the equation in pieces, one for each term, laid into lines of
  // at most 290 pixels
  shL := {rgYH + " = " + rgG(rgBc(1))};
  FOR shJ FROM 2 TO rgNT DO
    IF rgBc(shJ) < 0 THEN shS := rgMn + " "; ELSE shS := "+ "; END;
    shL := CONCAT(shL, {shS + rgG(ABS(rgBc(shJ))) + " " + rgTn(shJ)});
  END;
  shY := 140; shW := "";
  FOR shJ FROM 1 TO SIZE(shL) DO
    shT := shW + " " + shL(shJ);
    IF shJ == 1 THEN shT := shL(1); END;
    IF rgNW(shT) > 290 AND shY < 176 THEN
      rgLn(shW, shY, rgBLUE);
      shY := shY + 12;
      shT := shL(shJ);
    END;
    shW := shT;
  END;
  rgLn(shW, shY, rgBLUE);
''', '''  rgEqn(140, 176);
''')

# ---------------- the data of HP's eight examples
r('''    rgSrc := "Violent crimes per 100,000, by state, 2009:  n = 51";
  END;
''', '''    rgSrc := "Violent crimes per 100,000, by state, 2009:  n = 51";
  END;
  // ---- beta ver05: Hewlett-Packard's published examples, 4 to 11;
  //      each starts at the degree that HP fitted ----
  IF lxI >= 4 THEN rgLab := {}; rgDeg := 1; rgYN := "y"; END;
  IF lxI >= 4 AND lxI <= 8 THEN rgMode := 1; rgK := 1; rgNm := {"x"}; lxIn := {1}; END;
  IF lxI >= 9 THEN rgMode := 2; rgK := 2; lxIn := {1, 1}; END;
  IF lxI == 4 THEN
    rgDeg := 2;
    lxA := {3, 0, 5, 2, 1.5, 4, 1};
    rgY := {29, 2, 67, 16, 11, 46, 7};
    rgSrc := "HP 9100A/B Stat-Pac, Vol. I, IV-8, page 31:  n = 7";
  END;
  IF lxI == 5 THEN
    rgDeg := 2;
    lxA := {0, 1, 1.5, 3, 5};
    rgY := {2.1, 2, -5, -24.5, -80};
    rgSrc := "HP-65 Stat Pac 1 (1974), page 63:  n = 5";
  END;
  IF lxI == 6 THEN
    rgDeg := 2;
    lxA := {1, 2, 3, 4, 5, 6, 7};
    rgY := {5, 12, 34, 50, 75, 84, 128};
    rgSrc := "HP-41 Stat Pac (1984), page 49:  n = 7";
  END;
  IF lxI == 7 THEN
    rgDeg := 3;
    lxA := {0.8, 1, 1.2, 1.4, 1.6};
    rgY := {24, 20, 10, 13, 12};
    rgSrc := "HP-41 Stat Pac (1984), page 47:  n = 5";
  END;
  IF lxI == 8 THEN
    rgDeg := 3;
    lxA := {1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 2.75, 3};
    rgY := {2.72, 3.49, 4.48, 5.75, 7.39, 9.49, 12.18, 15.64, 20.09};
    rgSrc := "HP-65 Stat Pac 2 (1975), page 39:  n = 9";
  END;
  IF lxI == 9 THEN
    lxA := {1.5, 0.45, 1.8, 2.8};
    lxB := {0.7, 2.3, 1.6, 4.5};
    rgY := {2.1, 4, 4.1, 9.4};
    rgNm := {"x1", "x2"};
    rgSrc := "HP-65 Stat Pac 1 (1974), page 61:  n = 4";
  END;
  IF lxI == 10 THEN
    rgK := 3; lxIn := {1, 1, 1};
    lxA := {7, 1, 11, 11, 7};
    lxB := {25, 29, 56, 31, 52};
    lxC := {6, 15, 8, 8, 6};
    rgY := {60, 52, 20, 47, 33};
    rgNm := {"x1", "x2", "x3"};
    rgSrc := "HP-41 Stat Pac (1984), page 41:  n = 5";
  END;
  IF lxI == 11 THEN
    lxA := {70, 90, 85, 40, 100};
    lxB := {70.8, 60, 90, 70, 60};
    rgY := {101000, 82190, 170000, 100000, 90000};
    rgNm := {"depth", "frontage"}; rgYN := "value";
    rgSrc := "HP-41 Business Stat, Marketing, Sales, page 14:  n = 5";
  END;
''')

# ---------------- the page of an HP example, and the menu of the eight
r('''rgExample()
BEGIN
  LOCAL exI;
  exI := 0;
  CHOOSE(exI, "Load an example", {"Galileo's ramp: a curve", "Stack loss: 3 predictors", "State crime 2009: 4 predictors"});
  rgAfter();
  IF exI == 0 THEN RETURN 0; END;
''', '''// ---- beta ver05: the page of HP's example hpI (1 to 8): the book,
//      HP's answer, RegressLab's answer worked out now, and what
//      there is to see ----
rgHPPg(hpI)
BEGIN
  LOCAL hpT, hpB, hpA, hpN, hpX, hpS;
  LOCAL hpY, hpJ, hpV;
  hpT := ""; hpB := {}; hpA := {}; hpN := {}; hpX := {}; hpS := "";
  IF hpI == 1 THEN
    hpT := "an exact parabola";
    hpB := {"HP 9100A/B Stat-Pac, Vol. I, part no. 09100-70800,", "program IV-8, page 31 (for the HP 9100B only)."};
    hpA := {"y = 2 + 3x + 2x^2"};
    hpN := {"All seven points lie exactly on this parabola, so nothing", "is left over to test with.  Press the " + rgMn + " key for a straight", "line: it misses the curve, and still its " + rgR2T + " is 0.9518."};
  END;
  IF hpI == 2 THEN
    hpT := "a falling parabola";
    hpB := {"HP-65 Stat Pac 1 (1974), part no. 00065-90212, page 63;", "also HP-19C/HP-29C Solutions: Statistics (1977), page 23."};
    hpA := {"y = 2.28 + 1.85x " + rgMn + " 3.66x^2;  at x = 4, y = " + rgMn + "48.83"};
    hpX := {4, 16}; hpS := "At x = 4, " + rgYH + " = ";
    hpN := {"The x^2 term earns its place with only five points: on the", "Model page its test gives p = 0.0068."};
  END;
  IF hpI == 3 THEN
    hpT := "a rising parabola";
    hpB := {"HP-41 Stat Pac (1984), part no. 00041-90030, page 49."};
    hpA := {"y = " + rgMn + "4.00 + 6.64x + 1.64x^2,  " + rgR2T + " = 0.98"};
    hpN := {"A straight line already has an " + rgR2T + " of 0.9629, and the x^2", "term adds little: p = 0.0977 on the Model page, so these", "seven points do not clearly show that a curve is needed."};
  END;
  IF hpI == 4 THEN
    hpT := "a cubic for five points";
    hpB := {"HP-41 Stat Pac (1984), part no. 00041-90030, page 47; also", "Step-by-Step Examples for Your HP-28C (1987), page 57."};
    hpA := {"y = 47.94 " + rgMn + " 9.76x " + rgMn + " 41.07x^2 + 20.83x^3,  " + rgR2T + " = 0.87"};
    hpN := {"This " + rgR2T + " looks high, but four coefficients for five points", "leave only 1 degree of freedom: no term is significant,", "and all of them together are not significant either."};
  END;
  IF hpI == 5 THEN
    hpT := "a cubic for e^x";
    hpB := {"HP-65 Stat Pac 2 (1975), page 39; also HP-67/HP-97", "Stat Pac I (1976), part no. 00097-90021, page 14-04."};
    hpA := {"y = " + rgMn + "1.79 + 7.03x " + rgMn + " 3.85x^2 + 1.31x^3"};
    hpX := {0, 0, 0}; hpS := "At x = 0, " + rgYH + " = ";
    hpN := {"The points are e^x with two decimals.  From x = 1 to 3 the", "cubic stays within 0.06 of e^x, but at x = 0 it is far off,", "because e^0 is 1.  Do not trust a curve outside its data."};
  END;
  IF hpI == 6 THEN
    hpT := "two predictors";
    hpB := {"HP-65 Stat Pac 1 (1974), part no. 00065-90212, page 61;", "also HP-67/HP-97 Stat Pac I (1976), page 13-04."};
    hpA := {"y = " + rgMn + "0.10 + 0.79 x1 + 1.63 x2,  " + rgR2T + " = 0.998411259;", "at x1 = 2 and x2 = 3, y = 6.37"};
    hpX := {2, 3}; hpS := "At x1 = 2 and x2 = 3, " + rgYH + " = ";
    hpN := {"HP called them x, y and z.  Four points for three", "coefficients leave only 1 degree of freedom."};
  END;
  IF hpI == 7 THEN
    hpT := "three predictors";
    hpB := {"HP-41 Stat Pac (1984), part no. 00041-90030, page 41; also", "Step-by-Step Examples for Your HP-28C (1987), page 51."};
    hpA := {"y = 103.4473 " + rgMn + " 1.2841 x1 " + rgMn + " 1.0369 x2 " + rgMn + " 1.3395 x3,", rgR2T + " = 0.9989"};
    hpN := {"Five points for four coefficients leave only 1 degree of", "freedom, so even this " + rgR2T + " gives a p-value only a little", "below 0.05."};
  END;
  IF hpI == 8 THEN
    hpT := "what is a lot worth?";
    hpB := {"HP-41 Users' Library Solutions: Business Stat, Marketing,", "Sales, part no. 00041-90094, pages 14 and 15."};
    hpA := {"value = " + rgMn + "118,499.03 + 314.71 depth + 2,892.02 frontage;", "a lot 50 feet deep, 70 feet wide: $99,678.08"};
    hpX := {50, 70}; hpS := "A lot 50 feet deep, 70 feet wide: $";
    hpN := {"Frontage earns its place (p = 0.0082).  These five lots do", "not show that depth does (p = 0.1510): Model, tap depth."};
  END;
  rgPage("HP's example: " + hpT, rgBLUE, rgWHT);
  hpY := 28;
  FOR hpJ FROM 1 TO SIZE(hpB) DO rgLn(hpB(hpJ), hpY, rgBLK); hpY := hpY + 12; END;
  hpY := hpY + 5;
  rgLn("HP printed:", hpY, rgGRAY); hpY := hpY + 12;
  FOR hpJ FROM 1 TO SIZE(hpA) DO rgLn(hpA(hpJ), hpY, rgMAG); hpY := hpY + 12; END;
  hpY := hpY + 5;
  rgLn("RegressLab works out:", hpY, rgGRAY); hpY := hpY + 12;
  hpY := rgEqn(hpY, hpY + 12) + 12;
  IF rgPerf == 1 THEN
    rgLn(rgR2T + " " + rgR4(rgR2) + ": the curve passes through every point.", hpY, rgBLUE);
  ELSE
    rgLn(rgR2T + " " + rgR4(rgR2) + ";  the F-test of all the terms: p " + rgPE(rgFup), hpY, rgBLUE);
  END;
  hpY := hpY + 12;
  IF SIZE(hpX) > 0 THEN
    hpV := rgBc(1);
    FOR hpJ FROM 1 TO SIZE(hpX) DO hpV := hpV + rgBc(hpJ + 1) * hpX(hpJ); END;
    rgLn(hpS + rgF(hpV, 2), hpY, rgBLUE);
    hpY := hpY + 12;
  END;
  hpY := hpY + 6;
  FOR hpJ FROM 1 TO SIZE(hpN) DO rgLn(hpN(hpJ), hpY, rgGRN); hpY := hpY + 12; END;
  rgLn("The data and the printed answer are Hewlett-Packard's.", 202, rgGRAY);
  rgPgEnd("tap or key = the chart");
  RETURN 0;
END;

rgHPEx()
BEGIN
  LOCAL hxI;
  hxI := 0;
  CHOOSE(hxI, "HP's published examples", {"Exact parabola (HP 9100B)", "Falling parabola (HP-65)", "Rising parabola (HP-41)", "Cubic for 5 points (HP-41)", "Cubic for e^x (HP-65)", "Two predictors (HP-65)", "Three predictors (HP-41)", "Land appraiser's lots (HP-41)"});
  rgAfter();
  IF hxI == 0 THEN RETURN 0; END;
  rgWork("Working ...");
  rgLoadEx(3 + hxI);
  rgHPPg(hxI);
  rgNote := "HP's example, with HP's fit.  Model";
  rgNot2 := "shows which terms earn their place.";
  RETURN 1;
END;

rgExample()
BEGIN
  LOCAL exI;
  exI := 0;
  CHOOSE(exI, "Load an example", {"Galileo's ramp: a curve", "Stack loss: 3 predictors", "State crime 2009: 4 predictors", "HP's published examples"});
  rgAfter();
  IF exI == 0 THEN RETURN 0; END;
  IF exI == 4 THEN RETURN rgHPEx(); END;
''')

# ---------------- help: a seventh page
r('// HELP: six drawn pages.', '// HELP: seven drawn pages.')
for i in range(1, 7): r('RegressLab help %d/6:' % i, 'RegressLab help %d/7:' % i)
for i in range(1, 6): r('rgPgEnd("%d/6, tap or key = next page, Esc = back")' % i, 'rgPgEnd("%d/7, tap or key = next page, Esc = back")' % i)
r('''  rgPgEnd("6/6, tap or key = back to the chart");
''', '''  hpK := rgPgEnd("6/7, tap or key = next page, Esc = back");
  IF hpK == 4 THEN RETURN 0; END;
  // ---- 7 ----
  rgPage("RegressLab help 7/7: HP's published examples", rgBLUE, rgLBLU);
  rgLn("Long before the Prime, Hewlett-Packard printed worked", 30, rgBLK);
  rgLn("examples in the books of its programs.  Eight of them are", 43, rgBLK);
  rgLn("under Menu, Load an example, and each one opens on a page", 56, rgBLK);
  rgLn("with its book, HP's answer and RegressLab's.", 69, rgBLK);
  rgLn("HP 9100A/B Stat-Pac, Vol. I:  program IV-8, page 31", 87, rgBLUE);
  rgLn("HP-65 Stat Pac 1 (1974):  pages 61 and 63", 100, rgBLUE);
  rgLn("HP-65 Stat Pac 2 (1975):  page 39", 113, rgBLUE);
  rgLn("HP-41 Stat Pac (1984):  pages 41, 47 and 49", 126, rgBLUE);
  rgLn("HP-41 Business Stat, Marketing, Sales:  pages 14 and 15", 139, rgBLUE);
  rgLn("The data and the printed answers are Hewlett-Packard's, and", 157, rgGRN);
  rgLn("no HP program is in RegressLab.  The tests, the bands and", 170, rgGRN);
  rgLn("the remarks were added here.", 183, rgGRN);
  rgPgEnd("7/7, tap or key = back to the chart");
''')

# ---------------- the opening page
r('''  TEXTOUT_P("beta ver04", G1, 244, 14, 1, rgGRAY, 64);
''', '''  TEXTOUT_P("beta ver05", G1, 244, 14, 1, rgGRAY, 64);
''')
r('''  TEXTOUT_P("Data takes your own lists; Menu has three examples", G1, 14, 135, 1, rgMAG, 292);
  TEXTOUT_P("and six pages of help.", G1, 14, 148, 1, rgMAG, 292);
''', '''  TEXTOUT_P("Data takes your own lists.  Menu has eleven examples, eight", G1, 14, 135, 1, rgMAG, 292);
  TEXTOUT_P("of them from HP's old books, and seven pages of help.", G1, 14, 148, 1, rgMAG, 292);
''')
R.save()
