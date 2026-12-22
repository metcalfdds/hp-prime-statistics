from pk import *
S = Prg('RiskLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 111: the four-point standard (verify/standard/README.md).
//   * Help on fairness mixed up two ideas: "the same score means the same risk in both groups, so PPV is equal".
//     The second does not follow.  With exactly the same risk at every decile the PPV at 5 and up would still be
//     0.645 and 0.608 here.  Predictive parity (equal PPV) and calibration within groups are told apart now.
//   * A sentence on the table, the fitted curve, the ROC and the calibration page says what the numbers mean.
//   * A Help key on every page opens the help at that page; ten pages, with the words, the limits and the sources.
//   * Fairness pages: Right raises the cut-off and Left lowers it (it was the other way round), and + and - are
//     left out where there are 12 levels or fewer, since a step of ten always meant everybody or nobody.
//   * The ROC page is drawn from pixel lists and kept in G3: Rossi's took about 7 s at every visit on a G1, now
//     about a second the first time and none after that.
//   * A page that cannot be shown (Fair with one group) goes back to the page it was asked from, not to the menu.
//   * "not" in the 2 x 2 table reads "unflagged".  A b that rounds to 0.000 is explained (the unit of x is small).
''')
r('// beta ver02, 13 Dec 2026.', '', 0) if False else None
r('// RISKLAB - beta ver02  (13 Dec 2026)', '// RISKLAB - beta ver03  (22 Dec 2026)')
r('LOCAL rlSHD, rlBLK, rlPALE;\n', '''LOCAL rlSHD, rlBLK, rlPALE;

// beta ver03: rlRocOK 0 = G3 holds no ROC picture of these data, 1 = the
// whole curve, 2 = the group curves
LOCAL rlRocOK;
rl_Help();
''')
r('  rlLRc := -1; rlLRp := -1; rlIt := 0; rlNear := 0;\n', '  rlLRc := -1; rlLRp := -1; rlIt := 0; rlNear := 0; rlRocOK := 0;\n')
r('  DIMGROB_P(G2, 320, 240, #FFFFFFh);\nEND;', '  DIMGROB_P(G2, 320, 240, #FFFFFFh);\n  DIMGROB_P(G3, 320, 240, #FFFFFFh);\nEND;')
r('rl_Refit()\nBEGIN\n', 'rl_Refit()\nBEGIN\n  rlRocOK := 0;\n')
# ---- the table: a sentence
r('''// The table page.  Line 1 of a term''', '''// beta ver03: the outcome after "the odds of"
rl_EvN()
BEGIN
  IF rlEvW == "re-arrested" THEN RETURN "re-arrest"; END;
  IF rlEvW == "arrested" THEN RETURN "arrest"; END;
  RETURN rlEvW;
END;

// beta ver03: what the table says, in a sentence: the predictor with the
// largest z, and what one more of it does to the odds
rl_LogSay()
BEGIN
  LOCAL lsJ, lsB, lsZ, lsS;
  IF rlFitOK <> 1 OR rlSep == 1 THEN RETURN ""; END;
  lsB := 2; lsZ := -1;
  FOR lsJ FROM 2 TO rlP DO
    IF rlSE(lsJ) > 0 THEN
      IF ABS(rlB(lsJ) / rlSE(lsJ)) > lsZ THEN lsZ := ABS(rlB(lsJ) / rlSE(lsJ)); lsB := lsJ; END;
    END;
  END;
  IF rl_P2(lsZ) >= 0.05 THEN RETURN "No predictor here has a p-value below 0.05: no clear effect."; END;
  IF ABS(rlB(lsB)) < 0.0005 THEN
    RETURN "+1 is a tiny step in " + rl_TNm(lsB - 1) + ", so its b rounds to 0. Use a larger unit.";
  END;
  IF ABS(rlB(lsB)) > 13.8 THEN
    RETURN "+1 is a huge step in " + rl_TNm(lsB - 1) + ", so its OR is out of range. Use a smaller unit.";
  END;
  lsS := IFTE(rlK > 1, "Clearest: ", "");
  IF rl_Bin01(lsB - 1) == 1 THEN
    lsS := lsS + rl_TNm(lsB - 1) + " = 1, not 0, multiplies";
  ELSE
    lsS := lsS + "+1 in " + rl_TNm(lsB - 1) + " multiplies";
  END;
  RETURN lsS + " the odds of " + rl_EvN() + " by " + rl_ExpS(rlB(lsB), 3) + ".";
END;

// The table page.  Line 1 of a term''')
r('''    TEXTOUT_P("tap a row = meaning, Ent = menu, Esc = back", G1, 4, 206, 1, rlFOOT, 314);
  END;
''', '''    TEXTOUT_P("tap a row = meaning, Ent = menu, Esc = back", G1, 4, 206, 1, rlFOOT, 314);
  END;
  TEXTOUT_P(rl_LogSay(), G1, 4, 193, 1, rlBLUE, 314);
''')
r('ldY := 158;', 'ldY := 156;')
r("""      TEXTOUT_P("-2 lnL = " + rl_Cm(rl_F(-2 * rlLL, 2)) + "  (no predictors: " + rl_Cm(rl_F(-2 * rlLL0, 2)) + ")", G1, 4, ldY, 1, #000000h, 314);""", """      // beta ver03: McFadden's R squared on this line, to make room for the sentence below
      TEXTOUT_P("-2 lnL = " + rl_Cm(rl_F(-2 * rlLL, 2)) + " (no x: " + rl_Cm(rl_F(-2 * rlLL0, 2)) + ")" + IFTE(rlSep == 0, ", McFadden R" + rlSQ + " = " + rl_F(1 - rlLL / rlLL0, 3), ""), G1, 4, ldY, 1, #000000h, 314);""")
r("""        TEXTOUT_P("McFadden R" + rlSQ + " = 1 - lnL/lnL" + rlSUB0 + " = " + rl_Cm(rl_F(1 - rlLL / rlLL0, 3)), G1, 4, ldY + 12, 1, rlMAG, 314);\n""", "")
r("(Peduzzi 1996): p, CI rough\", G1, 4, ldY + 24,", "(Peduzzi 1996): p, CI rough\", G1, 4, ldY + 12,")
r("a fitted P is ~0 or ~1\", G1, 4, ldY + 24,", "a fitted P is ~0 or ~1\", G1, 4, ldY + 12,")
r("rl_Cm(rl_I(rlIt)) + \" steps\", G1, 4, ldY + 24,", "rl_Cm(rl_I(rlIt)) + \" steps\", G1, 4, ldY + 12,")
r('DRAWMENU({"Curve", "ROC", "Calib", "Fair", "Back", ""});', 'DRAWMENU({"Curve", "ROC", "Calib", "Fair", "Back", "Help"});')
r('        IF lvSl == 5 THEN lvNx := 0; lvGo := 0; END;\n', '        IF lvSl == 5 THEN lvNx := 0; lvGo := 0; END;\n        IF lvSl == 6 THEN rl_Help(1); END;\n')
r('lvY >= 154 AND lvY < 200', 'lvY >= 154 AND lvY < 204')
# ---- the fitted curve
r('''  cfS := rl_TNm(rlVar) + " = " + rl_XS(rlCurX) + ": fitted P = " + rl_Cm(rl_F(cfP, 3));
  IF rlK > 1 THEN cfS := cfS + " (others at means)"; END;
''', '''  // beta ver03: in a sentence
  cfS := rl_TNm(rlVar) + " = " + rl_XS(rlCurX) + ": model expects " + rl_Pct(cfP) + IFTE(rlEvW == "Y = 1", " to have ", " to be ") + rlEvW;
  IF rlK > 1 THEN cfS := cfS + " (others average)"; END;
''')
r('''    cfS := cfS + rl_Cm(rl_I(rlBnE(cfB))) + " of " + rl_Cm(rl_I(rlBnN(cfB))) + " " + rlEvW + " = " + rl_Cm(rl_F(rlBnE(cfB) / rlBnN(cfB), 3));''', '''    cfS := cfS + rl_Cm(rl_I(rlBnE(cfB))) + " of " + rl_Cm(rl_I(rlBnN(cfB))) + IFTE(rlEvW == "Y = 1", " had ", " were ") + rlEvW + ", " + rl_Pct(rlBnE(cfB) / rlBnN(cfB));''')
r('DRAWMENU({"Prev x", "Next x", "Table", "ROC", "Back", ""});', 'DRAWMENU({"Prev x", "Next x", "Table", "ROC", "Back", "Help"});')
r('        IF cvSl == 5 THEN cvNx := 0; cvGo := 0; END;\n', '        IF cvSl == 5 THEN cvNx := 0; cvGo := 0; END;\n        IF cvSl == 6 THEN rl_Help(1); END;\n')
# ---- the ROC: pixel lists, G3
S.cut('// Draw one ROC curve (2 px) from (0,0)', '// The red cut-off point(s) and the live 2 x 2 table.', '''// beta ver03: the points of one curve (0 everyone, 1 and 2 the groups) in
// pixels, into rlRPx and rlRPy: level t = 1 is (1, 1), t = m+1 is (0, 0)
rl_RocPts(rpS)
BEGIN
  LOCAL rpA, rpB, rpN, rpM, rpI;
  rpA := rlCA; rpB := rlCB;
  IF rpS == 1 THEN rpA := rlCA1; rpB := rlCB1; END;
  IF rpS == 2 THEN rpA := rlCA2; rpB := rlCB2; END;
  rpN := MAX(1, rpA(1)); rpM := MAX(1, rpB(1));
  rlRPx := MAKELIST(IP(rlPL + rpB(rpI) / rpM * (rlPR - rlPL) + 0.5), rpI, 1, rlM + 1);
  rlRPy := MAKELIST(IP(rlPB - rpA(rpI) / rpN * (rlPB - rlPT) + 0.5), rpI, 1, rlM + 1);
END;

// Draw one ROC curve (2 px) from (0,0) (t = m+1) to (1,1) (t = 1):
// straight segments between the points.  A level holding only events
// gives a vertical step, only non-events a horizontal one, both a
// diagonal (the tie counts 1/2, as in the AUC).  With rcS = 1 the area
// under it is shaded first, one pixel column at a time.  beta ver03: from
// the pixel lists; steps that stay on one pixel are left out.
rl_RocCurve(rcW, rcC, rcS)
BEGIN
  LOCAL rcT, rcX0, rcY0, rcX1, rcY1, rcPx;
  LOCAL rcP, rcTp;
  rl_RocPts(rcW);
  IF rcS == 1 THEN
    rcP := rlM + 1;
    rcX0 := rlRPx(rcP); rcY0 := rlRPy(rcP); rcX1 := rcX0; rcY1 := rcY0;
    FOR rcPx FROM rlPL TO rlPR DO
      // on to the first step that ends to the right of this column
      WHILE rcX1 <= rcPx AND rcP > 1 DO
        rcP := rcP - 1; rcX0 := rcX1; rcY0 := rcY1;
        rcX1 := rlRPx(rcP); rcY1 := rlRPy(rcP);
      END;
      rcTp := rcY1;
      IF rcX1 > rcPx AND rcX1 > rcX0 THEN rcTp := IP(rcY0 + (rcY1 - rcY0) * (rcPx - rcX0) / (rcX1 - rcX0) + 0.5); END;
      IF rcTp < rlPB - 1 THEN LINE_P(G1, rcPx, rlPB - 1, rcPx, rcTp, rlSHD); END;
    END;
  END;
  rcX0 := rlRPx(rlM + 1); rcY0 := rlRPy(rlM + 1);
  FOR rcT FROM rlM DOWNTO 1 DO
    rcX1 := rlRPx(rcT); rcY1 := rlRPy(rcT);
    IF rcX1 <> rcX0 OR rcY1 <> rcY0 THEN
      LINE_P(G1, rcX0, rcY0, rcX1, rcY1, rcC);
      LINE_P(G1, rcX0 + 1, rcY0, rcX1 + 1, rcY1, rcC);
      rcX0 := rcX1; rcY0 := rcY1;
    END;
  END;
END;

// The fixed part of the ROC page (kept in G3): grid, the diagonal of
// guessing, the curve (shaded) or, with rlOvl = 1, each group's curve.
rl_RocBase()
BEGIN
  LOCAL rbI;
  rl_Box(26, 30, 166, 166);
  rlXlo := 0; rlXhi := 1; rlYlo := 0; rlYhi := 1; rlXs := 0.5; rlYs := 0.5;
  IF rlRocOK == 1 + rlOvl THEN RETURN; END;      // beta ver03: G3 has it
  IF rlM > 60 THEN rl_Busy("Drawing the ROC curve ..."); END;
  rl_Frame("ROC: " + rlScNm + ", " + rlShort);
  rl_Grid(1, 1);
  IF rlOvl == 1 AND rlNG == 2 THEN
    rl_RocCurve(1, rlBLUE, 0);
    rl_RocCurve(2, rlMAG, 0);
    rl_RocCurve(0, rlGRAY, 0);           // last: the finger search needs its points
  ELSE
    rl_RocCurve(0, rlBLUE, 1);
  END;
  FOR rbI FROM 0 TO rlPR - rlPL STEP 3 DO
    PIXON_P(G1, rlPL + rbI, rlPB - rbI, rlGRAY);
  END;
  TEXTOUT_P("TPR", G1, rlPL + 3, rlPT + 2, 1, rlGRAY, 24);
  TEXTOUT_P("FPR", G1, rlPR - 22, rlPB - 12, 1, rlGRAY, 24);
  rl_Out(rlPL, rlPT, rlPR, rlPB, rlGRAY);
  BLIT_P(G3, 0, 0, G1);
  rlRocOK := 1 + rlOvl;
END;

''')
r('''  LOCAL rfY, rfS, rfN, rfC;
  BLIT_P(G1, 0, 0, G2);''', '''  LOCAL rfY, rfS, rfN, rfC;
  BLIT_P(G1, 0, 0, G3);''')
r('TEXTOUT_P("not", G1, 174, 59, 1, #000000h, 50);', 'TEXTOUT_P("unflagged", G1, 174, 59, 1, #000000h, 50);')
r('''        TEXTOUT_P("small n: CI rough; in-sample AUC optimistic", G1, 4, 192, 1, rlRED, 314);''', '''        TEXTOUT_P("Few people: a rough CI. They also made the model: AUC too high.", G1, 4, 192, 1, rlRED, 314);''')
r('''        TEXTOUT_P("small n or a bound cut at 0/1: the CI is rough", G1, 4, 192, 1, rlRED, 314);''', '''        TEXTOUT_P("Few people, or a limit cut at 0 or 1: the CI is rough.", G1, 4, 192, 1, rlRED, 314);''')
r('''      TEXTOUT_P("in-sample: P fitted to these same people", G1, 4, 192, 1, rlRED, 314);''', '''      TEXTOUT_P("These people also made the model, so its AUC is a little high.", G1, 4, 192, 1, rlRED, 314);''')
r('''      TEXTOUT_P("AUC = shaded area; dotted = random guessing (0.5)", G1, 4, 192, 1, rlGRAY, 314);''', '''      // beta ver03: the AUC in words
      IF rlEvW == "Y = 1" THEN rfS := "Those with Y = 1 outscore the others "; ELSE rfS := "Those " + rlEvW + " outscore the others "; END;
      TEXTOUT_P(rfS + rl_F(100 * rlAUC, 0) + "% of the time.", G1, 4, 192, 1, rlGRAY, 314);''')
r('IF rtY >= 190 AND rtY < 204 THEN rlInfo := "AUC = P(a random Y=1 outscores a Y=0), ties 1/2"; END;', 'IF rtY >= 190 AND rtY < 204 THEN rlInfo := "AUC = shaded area; ties count 1/2; dotted = guessing (0.5)"; END;')
r('DRAWMENU({"Groups", "Table", "Calib", "Fair", "Back", ""});', 'DRAWMENU({"Groups", "Table", "Calib", "Fair", "Back", "Help"});')
r('        IF rvSl == 5 THEN rvNx := 0; rvGo := 0; END;\n', '        IF rvSl == 5 THEN rvNx := 0; rvGo := 0; END;\n        IF rvSl == 6 THEN rl_Help(4); END;\n')
r('''CHAR(10) + "model.  No model here:" + CHAR(10) + rlFitW);
    RETURN 0;''', '''CHAR(10) + "model.  No model here:" + CHAR(10) + rlFitW);
    RETURN -2;''', 2)
r('''CHAR(10) + "Y = 0 in the data.");
    RETURN 0;''', '''CHAR(10) + "Y = 0 in the data.");
    RETURN -2;''')
# ---- the grid: a label that would touch the one before it is left out
r("""  LOCAL gdV, gdP, gdS;
""", """  LOCAL gdV, gdP, gdS, gdX, gdE;
""")
r("""    // the last label stays within 4 px of the box's right edge
    TEXTOUT_P(gdS, G1, MIN(gdP - 3 * DIM(gdS), rlPR + 4 - 7 * DIM(gdS)), rlPB + 3, 1, rlGRAY, 7 * DIM(gdS));
""", """    // the last label stays within 4 px of the box's right edge; beta
    // ver03: a label that would touch the one before it is left out
    gdX := MIN(gdP - 3 * DIM(gdS), rlPR + 4 - 7 * DIM(gdS));
    IF gdX > gdE THEN
      TEXTOUT_P(gdS, G1, gdX, rlPB + 3, 1, rlGRAY, 7 * DIM(gdS));
      gdE := gdX + 6 * DIM(gdS) + 2;
    END;
""")
r("""  gdV := CEILING(rlXlo / rlXs - 0.000001) * rlXs;
""", """  gdE := -99;
  gdV := CEILING(rlXlo / rlXs - 0.000001) * rlXs;
""")
# ---- calibration
r("""  FOR cdG FROM 1 TO MIN(rlGk, 12) DO
    cdY := 26 + 12 * cdG;
""", """  // beta ver03: the score itself names a group only where it fits the column
  cdH := rl_CalN() == 0;
  FOR cdG FROM 1 TO MIN(rlGk, 12) DO
    IF DIM(rl_SV(rlLv(rlGlo(cdG)))) > 4 THEN cdH := 0; END;
  END;
  FOR cdG FROM 1 TO MIN(rlGk, 12) DO
    cdY := 26 + 12 * cdG;
""")
r("IF rl_CalN() == 0 THEN cdT := rl_SV(", "IF cdH == 1 THEN cdT := rl_SV(")
r("""    cdS := rl_Cm(rl_I(rlGk)) + " groups by predicted P (aim " + rl_Cm(rl_I(cdT)) + "; ties kept)";
""", """    cdS := rl_Cm(rl_I(rlGk)) + " groups by predicted P (aim " + rl_Cm(rl_I(cdT)) + "; ties kept)";
    IF rlGk == 1 THEN cdS := "One group only: everyone has the same predicted P."; END;
""")
r('''    cdS := "pred: RiskLab's logistic of Y on the score";
''', '''    cdS := "pred: RiskLab's own logistic fit of Y on the score";
''')
r('''  TEXTOUT_P(cdS, G1, 4, 187, 1, rlGRAY, 314);
''', '''  // beta ver03: what the test says, in a sentence
  IF rlHLp >= 0.05 THEN cdS := "No clear misfit: the dots stay about as near the line as luck allows."; END;
  IF rlHLp >= 0 AND rlHLp < 0.05 THEN cdS := "Misfit: the dots lie farther from the line than luck explains."; END;
  TEXTOUT_P(cdS, G1, 4, 187, 1, IFTE(rlHLp < 0, rlGRAY, rlBLUE), 314);
''')
r('"in-sample: sum of P = sum of Y (forced by fit)"', '"The model was made from these same people."'); r('"in-sample fit to these people, not COMPAS\'s"', '"pred is RiskLab\'s own fit of Y on the score, not the tool\'s."')
r('DRAWMENU({"Groups", "ROC", "Table", "Fair", "Back", ""});', 'DRAWMENU({"Groups", "ROC", "Table", "Fair", "Back", "Help"});')
r('        IF clSl == 5 THEN clNx := 0; clGo := 0; END;\n', '        IF clSl == 5 THEN clNx := 0; clGo := 0; END;\n        IF clSl == 6 THEN rl_Help(6); END;\n')
# ---- fairness
r('''      TEXTOUT_P(rlARL + rlARR + " = cut, +/- = " + rlTIM + "10, Ent = menu, Esc = back", G1, 4, 205, 1, rlFOOT, 314);
    END;
''', '''      IF rlM > 12 THEN
        TEXTOUT_P(rlARR + " raises the cut-off, " + rlARL + " lowers it, +/-: ten steps, Ent = menu", G1, 4, 205, 1, rlFOOT, 314);
      ELSE
        TEXTOUT_P(rlARR + " raises the cut-off, " + rlARL + " lowers it, Ent = menu, Esc = back", G1, 4, 205, 1, rlFOOT, 314);
      END;
    END;
''')
r('DRAWMENU({"Table", "Calib", "Errors", "Why", "Back", "ROC"});', 'DRAWMENU({"Table", "Calib", "Errors", "Why", "Back", "Help"});')
r('        IF fvSl == 6 THEN fvNx := 3; fvGo := 0; END;\n', '        IF fvSl == 6 THEN rl_Help(7); END;\n')
r('''"your data with D3 = group 1/2.");
    RETURN 0;''', '''"your data with D3 = group 1/2.");
    RETURN -2;''')
r('rlInfo := "Help (main menu) explains each definition";', 'rlInfo := "Help explains each definition";')
r('''        IF fvK == 7 THEN rlCutT := MIN(rlM + 1, rlCutT + 1); END;
        IF fvK == 8 THEN rlCutT := MAX(1, rlCutT - 1); END;
        IF fvK == 45 THEN rlCutT := MIN(rlM + 1, rlCutT + 10); END;
        IF fvK == 50 THEN rlCutT := MAX(1, rlCutT - 10); END;
''', '''        // beta ver03: no curve here, so Right and + raise the cut-off
        IF fvK == 7 THEN rlCutT := MAX(1, rlCutT - 1); END;
        IF fvK == 8 THEN rlCutT := MIN(rlM + 1, rlCutT + 1); END;
        IF fvK == 45 AND rlM > 12 THEN rlCutT := MAX(1, rlCutT - 10); END;
        IF fvK == 50 AND rlM > 12 THEN rlCutT := MIN(rlM + 1, rlCutT + 10); END;
''')
r('''    TEXTOUT_P(rlARL + rlARR + " = cut, +/- = " + rlTIM + "10, Ent = menu, Esc = back", G1, 4, 205, 1, rlFOOT, 314);
''', '''    TEXTOUT_P(rlARR + " lowers the cut-off, " + rlARL + " raises it" + IFTE(rlM > 12, ", +/-: ten steps", "") + ", Ent = menu", G1, 4, 205, 1, rlFOOT, 314);
''')
r('''      IF rvK == 45 THEN rlInfo''', '''      IF rvK == 45 AND rlM > 12 THEN rlInfo'''); r('''      IF rvK == 50 THEN rlInfo''', '''      IF rvK == 50 AND rlM > 12 THEN rlInfo''')
# ---- help
for k in range(8, 0, -1):
    r('  hK := rl_HPage("RiskLab help %d/8: ' % k, '  IF hpA <= %d THEN\n  hK := rl_HPage("RiskLab help %d/10: ' % (k + 1, k + 1))
    if k < 8: r('"Page %d/8, any key = next, Esc = leave");\n  IF hK == 4 THEN RETURN; END;\n' % k, '"Page %d/10, any key = next, Esc = leave");\n  IF hK == 4 THEN RETURN; END;\n  END;\n' % (k + 1))
r('''rl_Help()
BEGIN
  LOCAL hK, hB, hM, hR, hG, hY;
  hB := #000000h; hM := rlMAG; hR := rlRED; hG := rlGRAY; hY := rlBLUE;
''', '''// beta ver03: opens at page hpA (each page's Help key), 1 from the menu
rl_Help(hpA)
BEGIN
  LOCAL hK, hB, hM, hR, hG, hY;
  hB := #000000h; hM := rlMAG; hR := rlRED; hG := rlGRAY; hY := rlBLUE;
  IF hpA <= 1 THEN
  hK := rl_HPage("RiskLab help 1/10: The words in the table", {
    "Y = 1: it happened (a re-arrest). P: the probability of it.",
    "Odds: P/(1 - P). P = 0.5 gives odds of 1, P = 0.75 odds of 3.",
    "OR, the odds ratio: what one more in x multiplies the odds by.",
    "OR = 1: no effect. b is its logarithm, so b = 0: no effect.",
    "SE: how far b is likely to be off, because of luck.",
    "z = b/SE. p: how rarely a z this far from 0 would turn up",
    "if x had no effect.",
    "95% CI: the ORs that fit the data. With 1 in it: no clear effect.",
    "-2 lnL: smaller = the model fits better. LR " + rlCHI + ": how much it",
    "drops when they come in; its p-value tests them all at once.",
    "McFadden R" + rlSQ + ": 0 = the x tell nothing, 1 = they tell all.",
    "Newton-Raphson: how the program finds b, step by step.",
    "Curve: for each x, how many the model expects to have Y = 1."},
    {hB, hB, hY, hY, hB, hB, hB, hM, hM, hM, hM, hG, hY},
    "Page 1/10, any key = next, Esc = leave");
  IF hK == 4 THEN RETURN; END;
  END;
''')
S.cut('{"Predictive parity: the same score means the same risk in both",', '    "Page 7/10, any key = next', '''{"Three meanings of 'fair', for two groups:",
    "Predictive parity: of the people flagged, the same proportion",
    "has Y = 1 in both groups: equal PPV (Northpointe: Dieterich",
    "et al. 2016, with equal AUC, 'accuracy equity').",
    "Calibration within groups: the same score means the same risk",
    "in both groups (Calib). It does not make the PPV equal: the",
    "groups can differ in how many people have the high scores.",
    "Error-rate balance: equal FPR and equal FNR in both groups",
    "(ProPublica: Angwin et al. 2016).",
    "When base rates differ and prediction is not perfect, these",
    "cannot all hold: Chouldechova (2017) for PPV, FPR and FNR;",
    "Kleinberg, Mullainathan & Raghavan (2016) for calibration vs",
    "equal average scores among Y = 1 and among Y = 0. Both sides'",
    "numbers can be right: they answer different questions."},
    {hB, hY, hY, hY, hY, hY, hY, hM, hM, hB, hB, hB, hB, hB},
''')
r('    "move the cut-off (+/- = 10 levels).  Tap a",\n    "number to read what it is.",\n', '    "move the cut-off. Fairness: " + rlARR + " raises it.  Tap a",\n    "number to read what it is.",\n')
r('''    "Page 8/8, any key = menu");
END;
''', '''    "Page 9/10, any key = next, Esc = leave");
  IF hK == 4 THEN RETURN; END;
  END;
  rl_HPage("RiskLab help 10/10: Limits and sources", {
    "A teaching aid. Do not score a real person with it.",
    "p, SE and CI are large-sample formulas: rough with few cases.",
    "The same people make the model and test it, so AUC and",
    "calibration look better than they would with new people.",
    "An arrest is not a crime: people are also arrested for how",
    "closely the police watch them.",
    "Hosmer and Lemeshow, Applied Logistic Regression (2000).",
    "DeLong et al., Biometrics 44 (1988), 837-845.",
    "Chouldechova, Big Data 5 (2017), 153-163.",
    "Angwin et al., Machine Bias, ProPublica, 23 May 2016.",
    "RiskLab beta ver03, December 2026. Roger D. Metcalf,",
    "written with AI assistance (Anthropic Claude)."},
    {hR, hB, hB, hB, hB, hB, hY, hY, hY, hY, hG, hG},
    "Page 10/10, any key = leave");
END;
''')
# ---- one predictor is "D2", not "D2 to D2"
r("""TEXTOUT_P("predictors: " + rl_Cm(rl_I(rlK)) + " (D2 to D" + rl_Cm(rl_I(rlK + 1)) + ")",""", """TEXTOUT_P("predictors: " + rl_I(rlK) + IFTE(rlK == 1, " (D2)", " (D2 to D" + rl_I(rlK + 1) + ")"),""")
r("""predictors D2-D" + rl_Cm(rl_I(mrK + 1));""", """" + IFTE(mrK == 1, "predictor D2", "predictors D2-D" + rl_I(mrK + 1));""")
# ---- opening page
S.cut('  rl_Frame("RiskLab: risk tools in criminal justice");', 'rl_Init()\nBEGIN', '''  rl_Frame("RiskLab: risk tools in criminal justice");
  TEXTOUT_P("Courts use scores that say how likely a person is to be", G1, 6, 24, 1, #000000h, 310);
  TEXTOUT_P("arrested again. How good are they, and are they fair?", G1, 6, 36, 1, #000000h, 310);
  TEXTOUT_P("Logistic regression: how the risk grows with the score.", G1, 6, 52, 1, rlBLUE, 310);
  TEXTOUT_P("ROC: how well the score tells the two outcomes apart.", G1, 6, 64, 1, rlBLUE, 310);
  TEXTOUT_P("Calibration: do 30 of 100 fail where the risk says 30%?", G1, 6, 76, 1, rlBLUE, 310);
  TEXTOUT_P("Fairness: the same questions for two groups of people.", G1, 6, 88, 1, rlBLUE, 310);
  TEXTOUT_P("Loaded: 5,278 people scored by the COMPAS tool in Florida.", G1, 6, 104, 1, rlMAG, 310);
  RECT_P(G1, 4, 119, 315, 163, rlORNG, rlLORN);
  TEXTOUT_P("DISCLAIMER: a teaching and demonstration aid. Not validated", G1, 10, 123, 1, rlORNG, 302);
  TEXTOUT_P("for forensic, clinical or legal use; do not rely on its results", G1, 10, 135, 1, rlORNG, 302);
  TEXTOUT_P("for legal purposes. No verdict on any real tool.", G1, 10, 147, 1, rlORNG, 302);
  TEXTOUT_P("What to do: press any key and pick ROC and cut-off. Drag", G1, 6, 168, 1, rlRED, 310);
  TEXTOUT_P("the red dot and watch the table. Help explains every word.", G1, 6, 180, 1, rlRED, 310);
  TEXTOUT_P("RiskLab beta ver03, December 2026", G1, 6, 196, 1, rlGRAY, 310);
  TEXTOUT_P("Any key or tap = menu", G1, 6, 210, 1, rlFOOT, 310);
  BLIT_P(G0, 0, 0, G1);
END;

''')
r('IF mnI == 7 THEN rl_Help(); END;', 'IF mnI == 7 THEN rl_Help(1); END;')
r('''  LOCAL vwV;
  vwV := vwN;
  WHILE vwV > 0 DO
''', '''  LOCAL vwV, vwL, vwP;
  vwV := vwN; vwL := 0; vwP := 0;
  WHILE vwV > 0 DO
    // beta ver03: vwL is this page, vwP the one before it
    IF vwV <> vwL THEN vwP := vwL; vwL := vwV; END;
''')
r('''        DEFAULT vwV := rl_FairView();
      END;
''', '''        DEFAULT vwV := rl_FairView();
      END;
      // -2: that page cannot be shown for these data: back to the last one
      IF vwV == -2 THEN vwV := vwP; END;
''')
S.t = S.t.replace("// for each group.  rlN1", "// for each group.  rlN1")
S.save()
META = dict(changed=[
 ('Help tells two kinds of fairness apart.', 'The same risk at each score (calibration within groups) is not the same as an equal PPV above a cut-off, because the groups differ in how many people have the high scores. The old help said that the one gives the other. In the program\'s own COMPAS example the risk at each decile is alike, and yet the PPV is 0.645 against 0.608.'),
 ('A sentence on the table, the curve, the ROC and the calibration pages,', 'which says what the numbers mean for the people in the data.'),
 ('On the fairness pages Right and + raise the cut-off, Left and − lower it.', 'It was the other way round there, and + and − jumped ten steps, which with ten deciles meant "everybody" or "nobody".'),
 ('The ROC plot is kept.', 'The Rossi plot took about 7 s on a G1 each time; it now takes about 1 s the first time and next to nothing after that.'),
 ('A page that cannot be shown says why and goes back', 'to the page it was asked from, not to the main menu.'),
 ('A Help key on every page', 'opens that page\'s own explanation. There are ten help pages; the words, the limits and the sources are new.'),
 ('"unflagged" in the 2 x 2 table', 'replaces "not", which stood alone.'),
 ('A new opening page', 'says what the program is for and what to do first.')],
 fixed=[('Help said that the same risk at each score makes the PPV equal', 'Two kinds of fairness were taken for one'),
  ('On the fairness pages the Right key lowered the cut-off', 'The key was tied to the place on the curve, and those pages have no curve'),
  ('The Rossi ROC plot took about 7 s, again on every visit', 'Every point was worked out and drawn anew'),
  ('A tap on Fair with data that has no groups ended at the main menu', 'The page did not remember where it was asked from')],
 steps=['The opening page: every line is whole and it says what to do first.', 'COMPAS, Table: the second row reads "unflagged"; the sentence under the table is whole.', 'COMPAS, Fair: Right raises the cut-off by one decile, Left lowers it. + and − do nothing with ten deciles.', 'Rossi, ROC: the first picture comes after a second or so; go to Table and back, and it is there at once.', 'Rossi, Table, tap Fair: a box says why there is no fairness page, and OK goes back to the table.', 'Help on the table, ROC, calibration and fairness pages opens the page about that subject.', 'Help 1 to 10: every line is whole.'],
 choices=[('A fitted model is judged on the same people it was fitted to', 'the help says that new people would give somewhat worse numbers')],
 limits='The fit of the logistic model was compared with my own fit, not with another package.',
 book=['A picture of the 2 x 2 table, of a fairness page, of the ROC page, of the help or of the opening page needs a new capture.', 'If the text says that an equal risk at each score gives an equal PPV, or that Right lowers the cut-off on the fairness pages, it needs the new wording.'],
 same='No count, rate, AUC, coefficient or p-value changed.')
