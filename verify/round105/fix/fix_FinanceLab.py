"""fix_FinanceLab.py -- round 105: programs/FinanceLab_beta_ver12.txt from beta ver11, by exact replacements."""
from r105 import B
b = B('programs/FinanceLab_beta_ver11.txt', 'programs/FinanceLab_beta_ver12.txt')
b.r('// FINANCELAB - beta ver11\n', '// FINANCELAB - beta ver12\n')
b.r('TEXTOUT_P("beta ver11", G1, 244, 14, 1, fyGRAY, 64);', 'TEXTOUT_P("beta ver12", G1, 244, 14, 1, fyGRAY, 64);')
b.r('''//   another program's file (IDLab's idNm was one of 22).  Nothing that
//   a page works out changed.
// ============================================================
''', '''//   another program's file (IDLab's idNm was one of 22).  Nothing that
//   a page works out changed.
// beta ver12 (22 Dec 2026): round 105.  Cash flows: a flow takes at
//   most two decimals, as BASIS and SALV do (1000/3 typed 3 times gave
//   NPV 1,000.00 beside TOTAL 999.99, because TOTAL adds cents); with
//   every flow 0 the page says that there is no rate of return (it said
//   "IRR% = -1E1, -1E1, -1E1 and more"); help 2/3 says when a positive
//   NPV means more than I%: when you pay first and receive later.
//   Amortization draws no loan while Classic 12C shows "?" for n, i, PV or PMT
//   (it drew the old value), shows its i and PMT, and says when the
//   last payment would be smaller.  Linear programming says when every
//   mix along an edge without an end ties the best one, Break-even says
//   how many whole units to sell, and Depreciation's table spells out
//   DB, SOYD and SL.  Faster: the forecasting plot draws its curves
//   once and not at every step of a drag (with All, 5 seconds a step on
//   a G1), and the flows' diagram walks its flows once; IRR%, the NPV
//   curve and All say that they are at work.
//   verify/round105/test/test_FinanceLab.py is the check.
// ============================================================
''')
# ---- helpers
b.r('LOCAL fyGeo, fyCvR, fyCvP;\n', '''LOCAL fyGeo, fyCvR, fyCvP;
// ---- beta ver12: 1 when G2 holds the picture under what a drag or a
//      key moves, on the forecasting plot (fyFcBg) and on the flows'
//      diagram (fyCfBg) ----
LOCAL fyFcBg, fyCfBg;
''')
b.r('''// A message box, then the key buffer and the finger emptied.''', '''// beta ver12: a note on the screen while a long job runs; the next
// picture covers it.
fyBusy(byS)
BEGIN
  RECT_P(G0, 50, 96, 270, 124, fyORNG, fyLORG);
  TEXTOUT_P(byS, G0, 60, 103, 2, fyBLK, 206);
END;

// A message box, then the key buffer and the finger emptied.''')
b.r('fyCvR := {0, 1, 0, 1}; fyCvP := {};\n', 'fyCvR := {0, 1, 0, 1}; fyCvP := {};\n  fyFcBg := 0; fyCfBg := 0;\n')
# 1. a flow is money, to the cent
b.r('''  IF ckT < 1 OR ckT > 999 OR FP(ckT) <> 0 THEN''', '''  // beta ver12: TOTAL adds whole cents, and NPV used the flow as typed
  IF ABS(ckA * 100 - ROUND(ckA * 100, 0)) > 0.001 THEN
    fyMsg("A flow is money, to the cent (at most two decimals), so nothing was changed.");
    RETURN 0;
  END;
  IF ckT < 1 OR ckT > 999 OR FP(ckT) <> 0 THEN''')
# 2, 4. IRR%
b.r('''    fyCfWhy := "IRR%: FLOW(0) alone has no rate of return.";
    RETURN 0;
  END;
''', '''    fyCfWhy := "IRR%: FLOW(0) alone has no rate of return.";
    RETURN 0;
  END;
  // beta ver12: every rate balances flows that are all 0
  IF MAX(fyCfA) == 0 AND MIN(fyCfA) == 0 THEN
    fyCfR := {}; fyCfRE := {}; fyCfOK := 1;
    fyCfWhy := "IRR%: every flow is 0, so there is no rate of return.";
    RETURN 0;
  END;
  fyBusy("Working out IRR% ...");
''')
b.r('    IF cwAct == 4 THEN fyCfIrr(); END;', '''    // beta ver12: the rates stay while the flows are the same
    IF cwAct == 4 THEN
      IF fyCfOK == 0 THEN fyCfIrr(); END;
      IF SIZE(fyCfR) > 0 THEN fyLast := "IRR% " + fyRateE(fyCfR(1), fyCfRE(1)); END;
    END;''')
b.r('''  LOCAL cvH, cvM;
  IF fyCfWide''', '''  LOCAL cvH, cvM;
  fyBusy("Working out the curve ...");
  IF fyCfWide''')
# 5. the flows' diagram
b.r('''// I%, and the bands mark the flows that are typed as one row.
fyCfDgDraw(dgP)
BEGIN
  LOCAL dgN, dgM, dgK, dgX, dgY, dgV;
  LOCAL dgZ, dgS, dgW, dgJ, dgA, dgB;
  DIMGROB_P(G1, 320, 240, fyWHT);''', '''// I%, and the bands mark the flows that are typed as one row.  beta
// ver12: the arrows are drawn row by row (until then each period was
// looked up from the first row on), once, and kept in G2; a tap or a
// key then draws only the period's line and its words.
fyCfDgDraw(dgP)
BEGIN
  LOCAL dgN, dgM, dgK, dgX, dgY, dgV;
  LOCAL dgZ, dgS, dgW, dgJ, dgA, dgB;
  LOCAL dgC, dgF;
  dgN := fyCfNp();
  IF fyCfBg == 1 THEN
    BLIT_P(G1, 0, 0, G2);
  ELSE
  DIMGROB_P(G1, 320, 240, fyWHT);''')
b.r('''  dgN := fyCfNp();
  dgM := ABS(fyCfA(1));''', '''  dgM := ABS(fyCfA(1));''')
b.r('''  FOR dgK FROM 0 TO dgN DO
    dgV := fyCfAt(dgK);
    IF dgV <> 0 THEN
      dgX := ROUND(fyGx(dgK), 0);
      dgY := ROUND(fyGy(dgV), 0);
      LINE_P(G1, dgX, dgZ, dgX, dgY, IFTE(dgV > 0, fyGRN, fyRED));
      IF dgW >= 4 THEN
        LINE_P(G1, dgX + 1, dgZ, dgX + 1, dgY, IFTE(dgV > 0, fyGRN, fyRED));
      END;
      IF dgW >= 6 THEN
        IF dgV > 0 THEN
          FILLPOLY_P(G1, {{dgX - 3, dgY + 4}, {dgX + 4, dgY + 4}, {dgX, dgY - 1}}, fyGRN);
        ELSE
          FILLPOLY_P(G1, {{dgX - 3, dgY - 4}, {dgX + 4, dgY - 4}, {dgX, dgY + 1}}, fyRED);
        END;
      END;
      IF fyCfPvOn == 1 THEN
        fyDot(dgX, fyGy(dgV * EXP(-dgK * LNP1(fyCfI / 100))), IFTE(dgW >= 6, 2, 1), fyMAG);
      END;
    END;
  END;
''', '''  // row dgJ covers the periods dgF to dgF + its times - 1; FLOW(0) is 0
  dgF := 0;
  FOR dgJ FROM 1 TO SIZE(fyCfA) DO
    dgV := fyCfA(dgJ);
    IF dgV <> 0 THEN
      dgY := ROUND(fyGy(dgV), 0);
      dgC := IFTE(dgV > 0, fyGRN, fyRED);
      FOR dgK FROM dgF TO dgF + IFTE(dgJ == 1, 1, fyCfT(dgJ)) - 1 DO
        dgX := ROUND(fyGx(dgK), 0);
        LINE_P(G1, dgX, dgZ, dgX, dgY, dgC);
        IF dgW >= 4 THEN
          LINE_P(G1, dgX + 1, dgZ, dgX + 1, dgY, dgC);
        END;
        IF dgW >= 6 THEN
          IF dgV > 0 THEN
            FILLPOLY_P(G1, {{dgX - 3, dgY + 4}, {dgX + 4, dgY + 4}, {dgX, dgY - 1}}, dgC);
          ELSE
            FILLPOLY_P(G1, {{dgX - 3, dgY - 4}, {dgX + 4, dgY - 4}, {dgX, dgY + 1}}, dgC);
          END;
        END;
        IF fyCfPvOn == 1 THEN
          fyDot(dgX, fyGy(dgV * EXP(-dgK * LNP1(fyCfI / 100))), IFTE(dgW >= 6, 2, 1), fyMAG);
        END;
      END;
    END;
    dgF := dgF + IFTE(dgJ == 1, 1, fyCfT(dgJ));
  END;
  DIMGROB_P(G2, 320, 240, fyWHT);
  BLIT_P(G2, 0, 0, G1);
  fyCfBg := 1;
  END;
''')
b.r('''  fdP := -1;
  fdGo := 1;''', '''  fdP := -1; fyCfBg := 0;
  fdGo := 1;''')
b.r('IF fdK == 1 THEN fyCfPvOn := 1 - fyCfPvOn; END;', 'IF fdK == 1 THEN fyCfPvOn := 1 - fyCfPvOn; fyCfBg := 0; END;')
# 3. the forecasting plot
b.r('''fyFcPlDraw()
BEGIN
  LOCAL pdJ, pdC, pdF, pdS, pdX, pdY;
  LOCAL pdK;
  DIMGROB_P(G1, 320, 240, fyWHT);
''', '''// beta ver12: the grid, the curves and the pairs are drawn once and kept
// in G2 (fyFcBg = 1); a new x moves only the red point and the words.
// fyFcPlSet and the key All ask for a new picture.
fyFcPlDraw()
BEGIN
  LOCAL pdJ, pdC, pdF, pdS, pdX, pdY;
  LOCAL pdK;
  IF fyFcBg == 1 THEN
    BLIT_P(G1, 0, 0, G2);
  ELSE
  IF fyFcAOn == 1 THEN fyBusy("Drawing the curves ..."); END;
  DIMGROB_P(G1, 320, 240, fyWHT);
''')
b.r('''    fyDot(fyGx(fyFcX(pdJ)), fyGy(fyFcY(pdJ)), 3, fyBLK);
  END;
''', '''    fyDot(fyGx(fyFcX(pdJ)), fyGy(fyFcY(pdJ)), 3, fyBLK);
  END;
  DIMGROB_P(G2, 320, 240, fyWHT);
  BLIT_P(G2, 0, 0, G1);
  fyFcBg := 1;
  END;
''')
b.r('''  LOCAL fpS, fpL, fpH, fpX;
''', '''  LOCAL fpS, fpL, fpH, fpX;
  fyFcBg := 0;
''')
b.r('IF ppA == 5 THEN fyFcAOn := 1 - fyFcAOn; END;', 'IF ppA == 5 THEN fyFcAOn := 1 - fyFcAOn; fyFcBg := 0; END;')
# 6, 7. amortization
b.r('''  IF acN < 1 OR acN > 1200 OR FP(acN) <> 0 THEN''', '''  // beta ver12: a register that Classic 12C shows as "?" holds an old value
  IF fyLit <= 4 AND fySt == 0 THEN
    fyAmWhy := {fyNm(fyLit) + " is ? on the Classic 12C page: not worked out yet.", "Tap Solve there first, or choose an example (Ent)."};
    RETURN 0;
  END;
  IF acN < 1 OR acN > 1200 OR FP(acN) <> 0 THEN''')
b.r('''"Payments " + fyF(adF, 0) + " to " + fyF(adL, 0)), G1, 8, 157, 2, fyGRN, 304);
''', '''"Payments " + fyF(adF, 0) + " to " + fyF(adL, 0)), G1, 8, 157, 2, fyGRN, 304);
  // beta ver12: the rate and the payment that this schedule uses
  adS := "PMT " + fyF(fyAmPm, 2);
  adQ := "i " + fyRate(fyR(2)) + "%, " + adS;
  IF fyTWk(adQ, 1) <= 160 THEN adS := adQ; END;
  TEXTOUT_P(adS, G1, 312 - fyTWk(adS, 1), 159, 1, fyGRAY, fyTWk(adS, 1) + 2);
''')
b.r('''  TEXTOUT_P("so the balance after payment " + fyF(adL, 0) + " is " + fyF(fyAmB(fyAmK), 2) + ".", G1, 8, 186, 1, fyBLK, 304);''',
    '''  adS := "so the balance after payment " + fyF(adL, 0) + " is " + fyF(fyAmB(fyAmK), 2) + ".";
  // beta ver12: a balance past 0 means that full payments pay too much
  IF fyAmB(fyAmK) * SIGN(fyAmPv) < 0 THEN
    adS := "Balance after payment " + fyF(adL, 0) + ": " + fyF(fyAmB(fyAmK), 2) + IFTE(adL == fyAmN AND ABS(fyAmB(fyAmK)) < ABS(fyAmPm), "; the last one is smaller", "; the loan ends sooner");
    IF fyTWk(adS, 1) > 304 THEN adS := RIGHT(adS, DIM(adS) - 14); END;
  END;
  TEXTOUT_P(adS, G1, 8, 186, 1, fyBLK, 304);''')
# 8. help 2/3
b.r('''  fyLn("from now is worth 1,000 / 1.10 = 909.09 now at 10%.  A", 56, fyBLK);
  fyLn("positive NPV means that the flows earn more than I%.", 69, fyBLK);
  fyLn("NFV, the net future value, is the NPV moved forward to", 87, fyBLUE);
  fyLn("the end of the last period.  NUS, the net uniform series,", 100, fyBLUE);
  fyLn("is the one payment, the same in every period, that has", 113, fyBLUE);
  fyLn("the same NPV.  TOTAL adds the flows with no interest.", 126, fyBLUE);
  fyLn("In the 19BII manual's example (page 119), an investment", 144, fyMAG);
  fyLn("of 80,000 returns 134,000 over five years; at 10.5% a", 157, fyMAG);
  fyLn("year its NPV is 4,774.63, so it earns more than 10.5%.", 170, fyMAG);
''', '''  fyLn("from now is worth 1,000 / 1.10 = 909.09 now at 10%.  When", 56, fyBLK);
  fyLn("you pay first and receive later, a positive NPV means that", 69, fyBLK);
  fyLn("the flows earn more than I%.", 82, fyBLK);
  fyLn("NFV, the net future value, is the NPV moved forward to", 100, fyBLUE);
  fyLn("the end of the last period.  NUS, the net uniform series,", 113, fyBLUE);
  fyLn("is the one payment, the same in every period, that has", 126, fyBLUE);
  fyLn("the same NPV.  TOTAL adds the flows with no interest.", 139, fyBLUE);
  fyLn("In the 19BII manual's example (page 119), an investment", 157, fyMAG);
  fyLn("of 80,000 returns 134,000 over five years; at 10.5% a", 170, fyMAG);
  fyLn("year its NPV is 4,774.63, so it earns more than 10.5%.", 183, fyMAG);
''')
# 9. linear programming: an edge without an end that ties the best corner
b.r('LOCAL fyOpLB, fyOpLs, fyOpLr, fyOpRl, fyOpAm;\n', '''LOCAL fyOpLB, fyOpLs, fyOpLr, fyOpRl, fyOpAm;
// ---- beta ver12: 1 when P stays the same along a direction in which
//      the region goes on forever ----
LOCAL fyOpRy;
''')
b.r('  fyOpUb := 0; fyOpUp := 0; fyOpDn := 0; fyOpAm := 0;\n', '  fyOpUb := 0; fyOpUp := 0; fyOpDn := 0; fyOpAm := 0; fyOpRy := 0;\n')
b.r('      IF ouIn == 1 AND ouG > ouT THEN fyOpUp := 1; END;\n', '      IF ouIn == 1 AND ouG == 0 THEN fyOpRy := 1; END;\n      IF ouIn == 1 AND ouG > ouT THEN fyOpUp := 1; END;\n')
b.r('''      odX := odX + odW + 8;
    END;
''', '''      odX := odX + odW + 8;
    END;
    // beta ver12: P has a best value, and P stays the same along a direction
    // that never leaves the region, so the best corner starts an edge of ties
    IF fyOpOK == 1 AND fyOpRy == 1 AND odY <= 174 THEN
      TEXTOUT_P("From there an edge goes on forever: each mix on it has this P.", G1, 8, odY + 13, 1, fyGRN, 306);
    END;
''')
b.r('" touches the region " + IFTE(fyOpT > 0,', '" touches the region " + IFTE(fyOpT > 0 OR fyOpRy == 1,')
# 10. break-even: whole units
b.r('''    TEXTOUT_P("Solved: " + fyBeNm(fyBeLit) + " = " + fyV4(fyBeV(fyBeLit), fyBeE(fyBeLit)), G1, 8, 157, 2, IFTE(fyBeOK == 1, fyGRN, fyRED), 304);''',
    '''    bdS := "Solved: " + fyBeNm(fyBeLit) + " = " + fyV4(fyBeV(fyBeLit), fyBeE(fyBeLit));
    // beta ver12: nobody sells a part of a unit (said when the page shows one)
    IF fyBeLit == 1 AND fyBeOK == 1 AND bdD > 0 AND INSTRING(bdS, ".") > 0 AND ABS(fyBeV(1) - ROUND(fyBeV(1), 0)) > MAX(0.00005, fyBeE(1)) THEN
      bdS := bdS + ", so sell " + fyF(CEILING(fyBeV(1)), 0) + " (round up)";
    END;
    bdW := IFTE(fyTWk(bdS, 2) > 304, 1, 2);
    TEXTOUT_P(bdS, G1, 8, 157, bdW, IFTE(fyBeOK == 1, fyGRN, fyRED), 304);''')
# 11. depreciation: the three names
b.r('  ddM := {"DB, " + fyNum(fyDpF) + "%", "SOYD", "SL"};', '  ddM := {"DB, declining balance, " + fyNum(fyDpF) + "%", "SOYD, sum of years\' digits", "SL, straight line"};')
b.r('TEXTOUT_P(ddM(ddK), G1, 8, ddY, 1, ddC(ddK), 100);', 'TEXTOUT_P(ddM(ddK), G1, 8, ddY, 1, ddC(ddK), 136);')
b.write()
