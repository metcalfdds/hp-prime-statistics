"""fix_OCLab.py: builds OCLab beta ver03 from beta ver02 (round 115)"""
from pk import *
import hlp
S = Prg('OCLab', 2); r = S.r
S.head('''
// beta ver03 (22 Dec 2026): Round 115: THE FOUR-POINT STANDARD.  The Power (or OC) key draws the curves again from the
//   kept heights; it worked them all out again (7.7 s for the t-test).  The points of a curve stand where that curve
//   falls, so a large n beside a small one is no longer drawn too wide, and a small lot's curve ends at the chart's
//   edge.  A typed marker is kept as typed; it was rounded to a pixel's worth.  H0 is named as the null hypothesis on
//   the opening page and on help page 1, and the Tails page says what z crit and t crit are.  "Working" shows from the
//   start of every wait.  Find n: the t-test needs the same n "or more" (n = 5 beside 2, for instance).  A curve or a
//   plan that takes the place of another is named.  Help opens at the page about the screen, from Tails, Find n and
//   Find too (Right).  The forms give their limits and come back after a refusal.  A key without a job draws nothing.
'''.strip('\n'))
r('version has run in the PC harness (ppl_run_v3e) and on the\n//   HP Prime Virtual Calculator; not yet on a G1 or a G2.\n//   verify_OCLab_beta_ver01.py checks every probability against\n//   SciPy and against the values printed in HP\'s own manuals.', 'version has run in a simulation on a PC; an earlier one also ran\n//   on the HP Prime Virtual Calculator.  Not yet on a G1 or a G2.\n//   verify/standard/tests/test_OCLab.py checks it; the first version\n//   was checked against the values printed in HP\'s own manuals.')
r('EXPORT OC_PA;\n', 'EXPORT OC_PA;\nocHelp(hpP);      // it stands after the pages that open it\n')
# ---- a message box, as a routine
r('// Holds a page until', '''// beta ver03: a message box, then the key buffer and the finger emptied.
ocMsg(msS)
BEGIN
  MSGBOX(msS);
  ocAfter();
END;

// Holds a page until''', 1) if S.t.count('// Holds a page until') == 1 else sys.exit('no place for ocMsg')
S.t = re.sub(r'( +)MSGBOX\((.*)\);\n +ocAfter\(\); RETURN 0;', r'\1ocMsg(\2);\n\1RETURN 0;', S.t); assert S.t.count('MSGBOX(') == 1, S.t.count('MSGBOX(')
# ---- the marker as it was typed
r('// One press of the Left or the Right key.', '''// beta ver03: a typed value is kept as typed, up to six decimals; in a
// lot it goes to the nearest whole number of defective items.
ocPutMk(puV)
BEGIN
  ocMk := MAX(ocX0, MIN(ocX1, ROUND(puV, MAX(ocMd, 6))));
  IF ocMode == 2 AND ocLot > 0 THEN ocMk := MIN(FLOOR(ocX1 * ocLot + 0.000001), ROUND(ocMk * ocLot, 0)) / ocLot; END;
END;

// beta ver03: the marker as text, with miK decimals, or with more when
// it was typed with more.
ocMkS(miV, miK)
BEGIN
  WHILE miK < 6 AND ABS(ROUND(miV, miK) - miV) > 0.0000000001 DO miK := miK + 1; END;
  RETURN ocF(miV, miK);
END;

// One press of the Left or the Right key.''')
r('  ocSetMk(tmV);\n', '  ocPutMk(tmV);\n')
r('    IF fnM >= ocX0 AND fnM <= ocX1 THEN ocSetMk(fnM); END;', '    IF fnM >= ocX0 AND fnM <= ocX1 THEN ocPutMk(fnM); END;')
r('    dwS := "μ = " + ocF(ocMk, ocMd);\n  ELSE\n    dwS := "p = " + ocF(ocXu, MAX(ocMd, 3));', '    dwS := "μ = " + ocMkS(ocMk, ocMd);\n  ELSE\n    dwS := "p = " + ocMkS(ocXu, MAX(ocMd, 3));')
r('tlS := "Both tails at μ = " + ocF(ocMk, ocMd);', 'tlS := "Both tails at μ = " + ocMkS(ocMk, ocMd);')
r('tlS := "Accept and reject at p = " + ocF(ocXu, MAX(ocMd, 3));', 'tlS := "Accept and reject at p = " + ocMkS(ocXu, MAX(ocMd, 3));')
r('TEXTOUT_P("A " + ocSideS() + " " + ocKindS()', 'TEXTOUT_P(IFTE(ocSide == 2, "An ", "A ") + ocSideS() + " " + ocKindS()')
# ---- waits
r('''ocChanged()
BEGIN
''', '''ocChanged()
BEGIN
  // beta ver03: said at once, because a big lot takes seconds here
  IF ocMode == 2 AND ocLot > 0 THEN ocBusy("Working: the chart"); END;
''')
r('// Everything that follows a change of the numbers.', '''// beta ver03: the box that says what the wait is for.
ocBusy(buT)
BEGIN
  RECT_P(G0, 40, 98, 194, 120, ocORNG, ocLORN);
  TEXTOUT_P(buT, G0, 48, 104, 1, ocBLK, 140);
END;

// Everything that follows a change of the numbers.''')
r('    IF mnAct == 3 THEN ocPw := 1 - ocPw; ocOK := 0; END;', '    // beta ver03: the heights of both kinds of curve are kept, so the\n    // chart is only drawn again\n    IF mnAct == 3 THEN ocPw := 1 - ocPw; ocStatic(); END;')
# ---- the points of a curve
S.cut('// Works out every curve at 33 points across the window.', '// One frame: the kept picture, then the marker', '''// Works out every curve at 33 points.  A two-sided test's curve is the
// same on both sides of H0's mean, so half of it is worked out and
// mirrored.  beta ver03: the first and the last point stand at the ends
// of the window and the other 31 between buL and buH, where this curve
// falls: outside of them it is within about 0.0001 of 0 or of 1.  For a
// test that is (crit + 4) standard errors on each side of H0's mean (crit
// a few times larger for a t with few df), and
// for a plan the count of defectives (c + 1), give or take 4 times its
// square root and 4 more, over n.
ocBuild()
BEGIN
  LOCAL buK, buI, buX, buO, buN, buL;
  LOCAL buH, buC;
  buN := ocCount();
  FOR buK FROM 1 TO buN DO
    ocBusy("Working: curve " + ocF(buK, 0) + " of " + ocF(buN, 0));
    IF ocMode == 1 THEN
      buC := ocZc;
      // a t's own s can be several times too large, the more so the
      // fewer the df: up to about 1 + 3 / sqrt(df) times
      IF ocKn == 0 THEN buC := ocTc(buK) * (1 + 3 / SQRT(ocNs(buK) - 1)); END;
      buC := MIN(ocW, (buC + 4) * ocSD / SQRT(ocNs(buK)));
      buL := ocM0 - buC; buH := ocM0 + buC;
    ELSE
      buC := ocPc(buK) + 1;
      buL := MAX(ocX0, (buC - 4 * SQRT(buC) - 4) / ocPn(buK));
      buH := MIN(ocX1, (buC + 4 * SQRT(buC) + 4) / ocPn(buK));
      IF buH <= buL THEN buL := ocX0; buH := ocX1; END;
    END;
    buO := (buK - 1) * 33;
    FOR buI FROM 0 TO 32 DO
      buX := buL + (buH - buL) * (buI - 1) / 30;
      IF buI == 0 THEN buX := ocX0; END;
      IF buI == 32 THEN buX := ocX1; END;
      IF ocMode == 1 AND ocSide == 1 AND buI > 16 THEN
        ocCY(buO + buI + 1) := ocCY(buO + 33 - buI);
        ocCR(buO + buI + 1) := ocCR(buO + 33 - buI);
        ocCX(buO + buI + 1) := buX;
      ELSE
        // a lot holds whole items: the last one that the chart shows
        IF ocMode == 2 AND ocLot > 0 THEN buX := MIN(buX, FLOOR(ocX1 * ocLot + 0.000001) / ocLot); END;
        ocEval(buK, buX);
        ocCX(buO + buI + 1) := ocXu;
        ocCY(buO + buI + 1) := ocAc;
        ocCR(buO + buI + 1) := ocRj;
      END;
    END;
  END;
  ocStatic();
  ocOK := 1;
END;

''')
# ---- pages with their own help (Right)
r('''// The footer, the blit and the wait; returns the key (-1 for a tap).
ocPgEnd(peS)
BEGIN
  TEXTOUT_P(peS, G1, 12, 220, 1, ocFOOT, 296);
  BLIT_P(G0, 0, 0, G1);
  RETURN ocWaitAny();
END;
''', '''// The footer, the blit and the wait; returns the key (-1 for a tap).
ocPgEnd(peS)
BEGIN
  TEXTOUT_P(peS, G1, 12, 220, 1, ocFOOT, 296);
  BLIT_P(G0, 0, 0, G1);
  RETURN ocWaitAny();
END;

// beta ver03: the same for a page with a help page of its own, peP:
// Right opens it, and then the page comes back.
ocPgHelp(peS, peP)
BEGIN
  LOCAL phK;
  TEXTOUT_P(peS, G1, 12, 220, 1, ocFOOT, 296);
  phK := 8;
  WHILE phK == 8 DO
    BLIT_P(G0, 0, 0, G1);
    phK := ocWaitAny();
    IF phK == 8 THEN
      DIMGROB_P(G3, 320, 240, ocWHT);
      BLIT_P(G3, 0, 0, G1);
      ocHelp(peP);
      BLIT_P(G1, 0, 0, G3);
    END;
  END;
  RETURN phK;
END;
''')
S.cut('  TEXTOUT_P("Any key or tap = back to the chart", G1, 6, 222', 'END;\n', '''  IF ocMode == 1 THEN
    tlS := IFTE(ocKn == 1, "z", "t");
    tlS := tlS + " crit: H₀ is rejected when " + tlS + IFTE(ocSide == 1, " is farther from 0 than this.", IFTE(ocSide == 2, " is above this.", " is below minus this."));
    TEXTOUT_P(tlS, G1, 6, 208, 1, ocGRAY, 310);
  END;
  RETURN ocPgHelp("Right = help on this page; tap or any other key = back", 5);
''')
S.t = S.t.replace('In every row the areas add up to 1.  Red = reject H₀.", G1, 6, 198,', 'In every row the areas add up to 1.  Red = reject H₀.", G1, 6, 196,')
r('    ocPgEnd("Any key or tap = back to the chart");\n', '    ocPgHelp("Right = help on this page; tap or any other key = back", 5);\n')
r('ocPgEnd("Enter = draw a curve for this n; another key = back")', 'ocPgHelp("Enter = draw this n\'s curve, Right = help, tap = back", 5)')
r('ocPgEnd("Enter = draw this plan; another key = back")', 'ocPgHelp("Enter = draw this plan, Right = help, tap = back", 5)')
r('''  ocLn("The t-test needs the same n or a little more, because", 150, ocGRAY);
  ocLn("s is itself an estimate of σ.", 163, ocGRAY);
''', '''  ocLn("The t-test needs the same n or more, because s is itself", 150, ocGRAY);
  ocLn("an estimate of σ.  The gap is wide for a very small n.", 163, ocGRAY);
''')
r('''      ocNs(5) := fnT;
    END;
    ocChanged();
''', '''      ocNs(5) := fnT;
      ocNote := "The curve for n = " + ocF(fnT, 0) + " took"; ocNot2 := "the place of the fifth one.";
    END;
    ocChanged();
''')
r('      ocPn(3) := fpN; ocPc(3) := fpK;\n', '      ocPn(3) := fpN; ocPc(3) := fpK;\n      ocNote := "The new plan took the place"; ocNot2 := "of the third one.";\n')
r('"Working: the sample size", G0, 48, 104, 1, ocBLK, 140);', '"Working: the sample size", G0, 48, 104, 1, ocBLK, 140);')
# ---- the forms
for p in ('sn', 'tm', 'fn', 'fp'): r('  IF %sOK <> 1 THEN RETURN 0; END;\n' % p, '  IF %sOK == 0 THEN RETURN 0; END;\n' % p)
hlp.loop(S, 'ocSetNum', 'snOK', '  ocM0 := snM;', 'ocMsg'); hlp.loop(S, 'ocFindN', 'fnOK', '  RECT_P(G0, 40', 'ocMsg'); hlp.loop(S, 'ocFindPlan', 'fpOK', '  RECT_P(G0, 40', 'ocMsg')
r('  snOK := INPUT', '  snOK := INPUT') if S.t.count('  snOK := INPUT') == 1 else None
S.cut('  tmV := ocMk;\n', '  ocPutMk(tmV);\n', '''  tmV := ocMk;
  tmHi := "From " + ocF(ocX0, ocMd) + " to " + ocF(ocX1, ocMd);
  WHILE 1 == 1 DO
    tmOK := INPUT({{tmV,[0]}}, "The marker", {IFTE(ocMode == 1, "True mean μ:", "Fraction p:")}, {tmHi});
    ocAfter();
    IF tmOK == 0 THEN RETURN 0; END;
    IF tmV >= ocX0 AND tmV <= ocX1 THEN BREAK; END;
    ocMsg("The chart runs from " + ocF(ocX0, ocMd) + " to " + ocF(ocX1, ocMd) + ", so the marker was not moved.  The − key makes the chart wider.");
  END;
''')
r('  LOCAL tmV, tmOK;\n', '  LOCAL tmV, tmOK, tmHi;\n')
# the lot, the sizes and the plans: the checks stand in loops, so they set a sentence
S.cut('  slOK := INPUT({{slN,[0]}}', '  ocLot := slN;\n', '''  slE := "?";
  WHILE DIM(slE) > 0 DO
    slOK := INPUT({{slN,[0]}}, "The lot", {"Lot size N:"}, {"A whole number from 2 to 1,000,000"});
    ocAfter();
    IF slOK == 0 THEN RETURN 0; END;
    slE := "";
    FOR slK FROM 1 TO SIZE(ocPn) DO
      IF ocPn(slK) > slN THEN slE := "A lot of " + ocT(slN) + " is smaller than the sample of " + ocF(ocPn(slK), 0) + " in one of the plans, so nothing was changed."; END;
    END;
    IF slN < 2 OR slN > 1000000 OR FP(slN) <> 0 THEN slE := "The lot size must be a whole number from 2 to 1,000,000, so nothing was changed."; END;
    IF DIM(slE) > 0 THEN ocMsg(slE); END;
  END;
''')
r('  LOCAL slI, slN, slOK, slK;\n', '  LOCAL slI, slN, slOK, slK, slE;\n')
S.cut('  szOK := INPUT(', '  ocNs := szN;\n', '''  szE1 := "?";
  WHILE DIM(szE1) > 0 DO
    szOK := INPUT({{szA,[0]},{szB,[0]},{szC,[0]},{szD,[0]},{szE,[0]}}, "Sample sizes, one per curve",
      {"n, curve 1:", "n, curve 2:", "n, curve 3:", "n, curve 4:", "n, curve 5:"},
      {szH, szH, szH, szH, szH});
    ocAfter();
    IF szOK == 0 THEN RETURN 0; END;
    szL := {szA, szB, szC, szD, szE};
    szN := {}; szE1 := "";
    FOR szK FROM 1 TO 5 DO
      szV := szL(szK);
      IF szV <> 0 THEN
        IF szV < 2 OR szV > 10000 OR FP(szV) <> 0 THEN szE1 := "Each sample size must be a whole number from 2 to 10,000, or 0 to leave its curve out, so nothing was changed."; END;
        szN := CONCAT(szN, {szV});
      END;
    END;
    IF SIZE(szN) == 0 THEN szE1 := "The chart needs at least one sample size, so nothing was changed."; END;
    IF DIM(szE1) > 0 THEN ocMsg(szE1); END;
  END;
''')
r('  LOCAL szL, szN, szK, szV, szH;\n', '  LOCAL szL, szN, szK, szV, szH, szE1;\n')
S.cut('  plOK := INPUT(', '  ocPn := plN; ocPc := plW;\n', '''  plX := "?";
  WHILE DIM(plX) > 0 DO
    plOK := INPUT({{plA,[0]},{plB,[0]},{plC,[0]},{plD,[0]},{plE,[0]},{plF,[0]}}, "Sampling plans",
      {"n, plan 1:", "c, plan 1:", "n, plan 2:", "c, plan 2:", "n, plan 3:", "c, plan 3:"},
      {plH, plG, plH, plG, plH, plG});
    ocAfter();
    IF plOK == 0 THEN RETURN 0; END;
    plL := {plA, plC, plE};
    plM := {plB, plD, plF};
    plN := {}; plW := {}; plX := "";
    FOR plK FROM 1 TO 3 DO
      plV := plL(plK);
      IF plV <> 0 AND DIM(plX) == 0 THEN
        IF ocLot > 0 AND plV > ocLot THEN plX := "The sample of " + ocT(plV) + " is larger than the lot of " + ocF(ocLot, 0) + ", so nothing was changed."; END;
        IF plM(plK) < 0 OR plM(plK) > plV - 1 OR FP(plM(plK)) <> 0 THEN plX := "In plan " + ocF(plK, 0) + " the acceptance number c must be a whole number from 0 to (n − 1), so nothing was changed."; END;
        IF plV < 1 OR plV > 2000 OR FP(plV) <> 0 THEN plX := "Each sample size n must be a whole number from 1 to 2,000, or 0 to leave its plan out, so nothing was changed."; END;
        plN := CONCAT(plN, {plV});
        plW := CONCAT(plW, {plM(plK)});
      END;
    END;
    IF SIZE(plN) == 0 AND DIM(plX) == 0 THEN plX := "The chart needs at least one plan, so nothing was changed."; END;
    IF DIM(plX) > 0 THEN ocMsg(plX); END;
  END;
''')
r('  LOCAL plH, plG, plW;\n', '  LOCAL plH, plG, plW, plX;\n')
r('"Accept the lot with c or fewer defectives"', '"0 to (n − 1): accept with c or fewer"')
r('"A whole number from 2 to 10,000; 0 = no curve"', '"From 2 to 10,000; 0 = no curve"')
r('"Sample size, from 1 to 2,000; 0 = no plan"', '"From 1 to 2,000; 0 = no plan"')
r('"The known standard deviation: 0.0001 to 1,000"', '"The known SD: 0.0001 to 1,000"'); r('"The sample\'s standard deviation: up to 1,000"', '"From the sample: 0.0001 to 1,000"')
r('"The mean under H₀: from −10,000 to 10,000"', '"If H₀ is true: −10,000 to 10,000"')
r('"The true mean that the test should catch"', '"To catch: −10,000 to 10,000"')
r('"A good lot\'s fraction defective, such as 0.01"', '"Fraction defective: 0.0001 to 0.5"'); r('"A bad lot\'s fraction defective, such as 0.06"', '"Fraction defective: above p₁, to 0.9"')
r('"Probability of rejecting a good lot: 0.001 to 0.2"', '"P(reject a good lot): 0.001 to 0.2"'); r('"Probability of accepting a bad lot: 0.001 to 0.5"', '"P(accept a bad lot): 0.001 to 0.5"')
# ---- help
i = S.t.index('// ------------------------------------------------------------\n// HELP: six drawn pages.'); j = S.t.index('// ---- the menu behind soft key 6'); pg = hlp.split(S.t[i:j], 'ocPgEnd'); assert len(pg) == 6
def sub(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
sub(1, '''  ocLn("A test of a hypothesis can go wrong in two ways.", 30, ocBLK);
  ocLn("It can reject H₀ when H₀ is true, and that probability is α.", 43, ocBLK);
  ocLn("It can fail to reject H₀ when H₀ is false, and that", 56, ocBLK);
  ocLn("probability is β.", 69, ocBLK);
''', '''  ocLn("H₀ is the null hypothesis: the true mean is μ₀, no difference.", 28, ocMAG);
  ocLn("A test can go wrong in two ways.  It can reject H₀ when H₀ is", 41, ocBLK);
  ocLn("true, and that probability is α.  It can fail to reject H₀", 54, ocBLK);
  ocLn("when H₀ is false, and that probability is β.", 67, ocBLK);
''')
sub(3, 't-distribution, which OCLab works out exactly."', 't-distribution, which OCLab works out by adding small areas."')
sub(5, '''  ocLn("A sampling plan has P(X ≤ c), which accepts the lot,", 69, ocBLK);
  ocLn("and P(X > c), which rejects the lot.", 82, ocBLK);
''', '''  ocLn("z crit (or t crit): how many standard errors away from μ₀", 69, ocORNG);
  ocLn("the sample mean must be before the test rejects H₀.", 82, ocORNG);
''')
for a, b in (('102, ocBLUE', '97, ocBLUE'), ('115, ocBLUE', '110, ocBLUE'), ('135, ocMAG', '125, ocMAG'), ('148, ocMAG', '138, ocMAG'), ('161, ocMAG', '151, ocMAG'), ('174, ocMAG', '164, ocMAG')): sub(5, a, b)
pg[5] += '  ocLn("A sampling plan has P(X ≤ c), which accepts the lot, and", 179, ocBLK);\n  ocLn("P(X > c), which rejects it.  X = defective items in the sample.", 192, ocBLK);\n'
S.t = S.t[:i] + '// ------------------------------------------------------------\n// HELP: six pages\n// ------------------------------------------------------------\n\n' + hlp.join(pg, 'oc', 'ocPgEnd') + S.t[j:]
r('  IF muI == 5 THEN ocHelp(); END;', '  IF muI == 5 THEN ocHelp(IFTE(ocMode == 1, 1, 4)); END;')
# ---- the start and the loop
r('"beta ver02", G1, 244', '"beta ver03", G1, 244')
r('  TEXTOUT_P("Any key or tap to begin", G1, 14, 214', '''  TEXTOUT_P("H₀ is the null hypothesis: the mean is μ₀, no difference.", G1, 14, 188, 1, ocBLK, 292);
  TEXTOUT_P("Any key or tap to begin", G1, 14, 214''')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('''    ocDraw();
    ocNote := ""; ocNot2 := "";        // a note lasts one frame
''', '''    // beta ver03: mnNew = 1 when the chart has to be drawn again
    IF mnNew == 1 THEN
      ocDraw();
      ocNote := ""; ocNot2 := "";      // a note goes with the next change
    END;
    mnNew := 0;
''')
r('THEN ocTypeMk(); END;\n        END;', 'THEN ocTypeMk(); mnNew := 1; END;\n        END;')
r('      IF mnK == 7 THEN ocArrow(-1); END; ', '      IF mnK == 7 THEN mnNew := ocArrow(-1); END; ')
r('      IF mnK == 8 THEN ocArrow(1); END; ', '      IF mnK == 8 THEN mnNew := ocArrow(1); END; ')
r('      IF mnK == 50 THEN ocZoom(-1); END; ', '      IF mnK == 50 OR mnK == 45 THEN mnNew := 1; END;\n      IF mnK == 50 THEN ocZoom(-1); END; ')
r('    IF mnAct == 1 THEN ocSetup(); END;', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN ocSetup(); END;')
r('  RETURN mnS + "; the probability of each at the marker is in OC_PA";', '  RETURN mnS + "; OC_PA has the probability of " + IFTE(ocMode == 1, "not rejecting H₀", "accepting the lot") + " at the marker, one for each";')
S.save()
META = dict(changed=[
 ('The Power (or OC) key only draws the curves again.', 'It worked all of them out again, 7.7 s for the t-test on a G1 by the count of steps, though both sets of heights were kept.'),
 ('A steep curve is drawn as steep as it is.', 'Every curve had 33 points spread over the whole chart. With n = 4 and n = 10,000 the line for 10,000 stood near 0.73 at a mean of 100.6, where the true value is 0.02. The points now stand where each curve falls. The dot at the marker and the numbers were right.'),
 ('The curve of a small lot ends inside the chart.', 'In a lot of 10 with a narrow chart the last whole item lay beyond the right edge, and the line ran over the numbers.'),
 ('A typed marker is kept as typed,', 'up to six decimals. p = 0.0125 became 0.013. In a lot it goes to the nearest whole item.'),
 ('H0 is named as the null hypothesis', 'on the opening page and at the top of help 1. No page said what H0 is.'),
 ('The Tails page says what z crit and t crit are:', '"z crit: H0 is rejected when z is farther from 0 than this."'),
 ('Find n says that the t-test needs the same n or more.', 'It said "the same n or a little more"; for a mean of 130 in the opening example it is 5 beside 2.'),
 ('A curve or a plan that takes the place of another is named.', 'With five curves on the chart, Find n replaced the fifth without a word.'),
 ('"Working" shows from the start of every wait.', 'With a lot of 1,000,000 the old screen stood still for up to about 9 s first.'),
 ('Help opens at the page about the screen,', 'and Right opens it from Tails, Find n and Find. The noncentral t is "worked out by adding small areas", not "exactly".'),
 ('The forms give their limits and come back after a refusal.', 'A key without a job draws nothing. The line that Home gets says which probability OC_PA holds.')],
 fixed=[('A large sample\'s curve beside a small one was drawn many times too wide', 'Each curve had 33 points over the whole width of the chart, whatever its own width'),
  ('A small lot\'s curve could run out of the chart, over the numbers', 'The whole number of defective items was rounded up past the chart\'s end'),
  ('A typed marker was changed without a word', 'It was rounded to what one pixel is worth, which is right for a finger only')],
 steps=['The opening page: every line is whole, the one about H0 too.', 'Power, then OC: the chart turns over at once, without "Working".', 'Sizes, 4 and 10,000 and three zeros: the red line falls straight down beside the dotted line at 100.', 'Setup, z-test or t-test, t-test: "Working: curve 1 of 2" shows; then Power: no "Working".', 'Tails: the last gray line about t crit touches neither the line above nor the blue footer. Right opens help 5/6; Esc brings Tails back.', 'Find n, 130, 0.8: n = 2 and n = 5 with the two-sided test at 100, 15, 0.05.', 'With five curves: Find n, 108, 0.8, Enter: "The curve for n = 28 took the place of the fifth one." under the chart.', 'Menu, Sampling plan; Menu, Type the marker\'s value, 0.0125: "p = 0.0125".', 'Plans, 5 and 0, the rest 0; Setup, one lot, 10; then + twice: the blue line stays inside the box.', 'Help pages 1, 3 and 5: every line is whole.'],
 choices=[('A plan is searched with the binomial (type B), even when a lot is set', 'the page of the plan says so and when it is close'), ('α is from 0.001 to 0.2 and n from 2 to 10,000', 'the forms and help page 3 say so')],
 limits='With a lot of 1,000,000 and plans near n = 2,000 the chart takes over a minute on a G1 by the count of steps, with "Working" on the screen, and a move of the marker 1 to 2 s. The HP manuals were not opened again: the credits rest on the program\'s own notes.',
 book=['If the text says that the t-test needs "a little more" than the z-test, it can be 5 beside 2.', 'A picture of two or more curves with very different n needs a new capture, and so do the opening page, Tails and help 1.', 'The line that Home shows has other words.'],
 same='No probability, critical value, sample size or plan changed for the same entries.')
