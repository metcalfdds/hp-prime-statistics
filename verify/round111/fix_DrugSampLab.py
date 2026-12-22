"""fix_DrugSampLab.py: builds DrugSampLab beta ver03 from beta ver02 (round 111)"""
import re
from pk import *
S = Prg('DrugSampLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 111: THE FOUR-POINT STANDARD.  Help on this page in every page's menu, and ten
//   help pages (the words, the OC curve and the limits are new).  A sentence on the OC curve and the weight page.
//   Weights that vary too much for the method are named; until now such data gave a total below 0 g.  The refusals
//   of the set-up form state the limits that hold.  A number that only looks like the limit it is held against gets
//   more decimals.  The OC curve is kept in G2, so moving the red line draws one line, and a new n shows a quick
//   curve first.  The binomial page's two curves grow one unit at a time, about ten times as fast.  A key without a
//   job draws nothing, and nothing pressed during a form acts on the page behind it.
''')
# ---- globals and helpers
r('LOCAL szOcLf, szDgX;\n', 'LOCAL szOcLf, szDgX;\nLOCAL szNew, szOcFl, szOcLn, szG2;\n//  beta ver03: szNew = 1 when the page has to be drawn again; szOcFl = 1 once\n//  the full OC curve is worked out; szOcLn ln(theta) per column; szG2 = 1 once\n//  G2 holds a picture.\n')
r('  szOcT := 0.8; szOcM := 40; szOcL := 0; szOcLf := -1; szDgX := 0;\n', '  szOcT := 0.8; szOcM := 40; szOcL := 0; szOcLf := -1; szDgX := 0;\n  szNew := 1; szOcFl := 0; szOcLn := {0}; szG2 := 0;\n')
r('''// Drain, wait for a key OR a tap, drain.''', '''// beta ver03: after a menu, a form or a message box.  Whatever is still
// down or waiting belongs to the box, not to the page behind it.
sz_Quiet()
BEGIN
  sz_Drain();
  REPEAT UNTIL GETKEY == -1;
END;

// Drain, wait for a key OR a tap, drain.''')
r('''// A least n as text: "none"''', '''// beta ver03: a probability beside the limit prR that it is held against.
// Where four decimals would show the limit itself, it gets seven, so the
// number and the sentence under it always agree.
sz_PRef(prP, prR)
BEGIN
  IF ABS(prP - prR) < 0.00005 AND ABS(prP - prR) > 0.0000001 THEN RETURN "= " + sz_F(prP, 7); END;
  RETURN sz_PStr(prP);
END;

// A least n as text: "none"''')
r('''sz_W(wfV)
BEGIN
''', '''sz_W(wfV)
BEGIN
  // beta ver03: a very small weight keeps three figures
  IF wfV > 0 AND wfV < 0.01 THEN RETURN sz_F(wfV, MIN(9, 2 - FLOOR(LOG(wfV)))); END;
''')
r('TEXTOUT_P(xaL, G1, xaX2, szPB + 3, 1, szGRAY, 40);', 'TEXTOUT_P(xaL, G1, xaX2, szPB + 3, 1, szGRAY, 64);')
# ---- a certain event is certain
r('  IF hsL > hsH THEN RETURN 0; END;\n', '  IF hsL > hsH THEN RETURN 0; END;\n  // beta ver03: every possible count is in the range: 1, not 0.99999999999\n  IF hsL == MAX(0, hsSam - (hsPop - hsPos)) AND hsH == MIN(hsSam, hsPos) THEN RETURN 1; END;\n')
r('  bsL := MAX(bsLo, 0); bsH := MIN(bsHi, bsSam);\n  IF bsL > bsH THEN RETURN 0; END;\n', '  bsL := MAX(bsLo, 0); bsH := MIN(bsHi, bsSam);\n  IF bsL > bsH THEN RETURN 0; END;\n  IF bsL == 0 AND bsH == bsSam THEN RETURN 1; END;\n')
r('  IF hsLa < -1100 THEN RETURN 0; END;', '  IF hsLa < -1100 THEN RETURN 1E-300; END;   // beta ver03: tiny, but not impossible')
r('  IF bsLa < -1100 THEN RETURN 0; END;', '  IF bsLa < -1100 THEN RETURN 1E-300; END;')
r('  IF bbLa < -1100 THEN RETURN 0; END;', '  IF bbLa < -1100 THEN RETURN 1E-300; END;')
# ---- the forms
r('  suN := ROUND(suN, 0);\n  IF suN < 1 OR suN > 10000 THEN', '  IF suN < 1 OR suN > 10000 OR FP(suN) <> 0 THEN')
S.cut('  IF suC <= 0 OR suC >= 1 THEN', '  // beta 1f (Round 10)', '')
r('  obN := ROUND(obN, 0); obX := ROUND(obX, 0);\n  IF obN < 1 OR obN > szN THEN', '  IF obN < 1 OR obN > szN OR FP(obN) <> 0 THEN')
r('  IF obX < 0 OR obX > obN THEN', '  IF obX < 0 OR obX > obN OR FP(obX) <> 0 THEN')
# ---- the hypergeometric page
r('": P(X " + szGE + " " + sz_Cm(sz_I(hdX)) + ") " + sz_PStr(szOP), G1, 6, 56', '": P(X " + szGE + " " + sz_Cm(sz_I(hdX)) + ") " + sz_PRef(szOP, 1 - szC), G1, 6, 56')
r('sz_Cm(sz_F(szOLB / szN * 100, 1)) + "%)"', 'sz_Cm(sz_F(szOLB / szN * 100, IFTE(szN > 1000, 2, 1))) + "%)"')
r('hdLb := "+/- = n, Left/Right = x, Ent = menu";', 'hdLb := "+/" + CHAR(8722) + " = n, Left/Right = x, Enter = menu and help";')
r('''    "Type the result: n and x",
    "Main menu"});''', '''    "Type the result: n and x",
    "Help on this page",
    "Main menu"});''')
r('''  IF hmI == 3 THEN hmK := sz_Observed(); END;
  IF hmI == 4 THEN RETURN 0; END;
''', '''  IF hmI == 3 THEN hmK := sz_Observed(); END;
  IF hmI == 4 THEN sz_Help(1); ELSE sz_Quiet(); END;
  IF hmI == 5 THEN RETURN 0; END;
''')
r('        IF hpSl == 5 THEN sz_MinN(); END;', '        IF hpSl == 5 THEN sz_MinN(); sz_Quiet(); END;')
# a page is drawn again only after a change
def page(pre, draw, keys, soft='', plot=None):
    "pre: the letters of the page's names; keys: its live keys; soft: soft keys without a job"
    r('    %s;\n    REPEAT\n      %sK := GETKEY;' % (draw, pre), '    IF szNew == 1 THEN %s; END;\n    szNew := 0;\n    REPEAT\n      %sK := GETKEY;' % (draw, pre))
    r('  %sGo := 1;\n  REPEAT %sK := GETKEY; UNTIL %sK == -1;' % (pre, pre, pre), '  %sGo := 1; szNew := 1;\n  REPEAT %sK := GETKEY; UNTIL %sK == -1;' % (pre, pre, pre))
    b = '    ELSE\n      IF %sK == ' % pre
    r(b, '    ELSE\n      IF %s THEN szNew := 1; END;\n      IF %sK == ' % (' OR '.join('%sK == %d' % (pre, k) for k in keys), pre))
    if soft is not None: r('        %sSl := MIN(6, IP(%sX / 53.4) + 1);\n' % (pre, pre), '        %sSl := MIN(6, IP(%sX / 53.4) + 1);\n        %sszNew := 1;%s\n' % (pre, pre, 'IF %s THEN ' % soft if soft else '', ' END;' if soft else ''))
page('hp', 'sz_HypDraw()', [45, 50, 7, 8, 2, 12, 30])
r('  htI := IP((htX - szPL - 1) / szHyBw) + 1;\n  IF htI < 1 OR htI > szHyNb THEN RETURN; END;\n', '  htI := IP((htX - szPL - 1) / szHyBw) + 1;\n  IF htI < 1 OR htI > szHyNb THEN RETURN; END;\n  szNew := 1;\n')
# the menus: emptied once, after what they started
for q in ('hm', 'bm', 'ym', 'om', 'wm'): r('  REPEAT %sK := GETKEY; UNTIL %sK == -1;\n  sz_Drain();\n  IF %sI ' % (q, q, q), '  IF %sI ' % q)
for q in ('bm', 'ym', 'om'): r('  LOCAL %sI, %sK;' % (q, q), '  LOCAL %sI;' % q)
# ---- the binomial page
S.cut('// The two curves for n = 1 .. szBnM, once per set-up (cached by a key).\nsz_BinFit()', '\nsz_BinDraw()', '''// The two curves for n = 1 .. szBnM, once per set-up (cached by a key).
// beta ver03: one unit at a time instead of a new sum for every n.  With
// P(j) the probability of j negatives among n units, the next unit is a
// negative with probability (F - j)/(N - n) (F = N - K0 units without the
// drug; hypergeometric) or 1 - p0 (binomial), so
//   P(j; n + 1) = P(j; n) (1 - that) + P(j - 1; n) (that, at j - 1).
// Every term is positive.  bfH and bfB hold P(0) .. P(d).
sz_BinFit()
BEGIN
  LOCAL bfKey, bfI, bfM, bfJ, bfH, bfB;
  LOCAL bfF, bfQ, bfSH, bfSB, bfN;
  bfKey := sz_I(szN) + "," + sz_G(szP0, 2) + "," + sz_G(szC, 2) + "," + sz_I(szD);
  IF bfKey == szBnKey THEN RETURN; END;
  bfM := MAX(szHmD, szBmD);
  bfM := MIN(150, MAX(20, CEILING(1.2 * bfM)));
  IF szD > 5 THEN sz_Busy("Working out the curves ..."); END;
  szBnM := bfM;
  szBnH := MAKELIST(-1, bfI, 1, bfM);
  szBnB := MAKELIST(-1, bfI, 1, bfM);
  bfH := MAKELIST(0, bfI, 1, szD + 1); bfH(1) := 1;
  bfB := bfH; bfF := szN - szK0; bfQ := 1 - szP0;
  FOR bfI FROM 1 TO bfM DO
    bfN := szN - bfI + 1;                 // units left before this one
    bfSH := 0; bfSB := 0;
    FOR bfJ FROM szD DOWNTO 0 DO
      IF bfN > 0 THEN
        bfH(bfJ + 1) := bfH(bfJ + 1) * MAX(0, bfN - MAX(0, bfF - bfJ)) / bfN;
        IF bfJ > 0 THEN bfH(bfJ + 1) := bfH(bfJ + 1) + bfH(bfJ) * MAX(0, bfF - bfJ + 1) / bfN; END;
      END;
      bfB(bfJ + 1) := bfB(bfJ + 1) * szP0;
      IF bfJ > 0 THEN bfB(bfJ + 1) := bfB(bfJ + 1) + bfB(bfJ) * bfQ; END;
      bfSH := bfSH + bfH(bfJ + 1); bfSB := bfSB + bfB(bfJ + 1);
    END;
    IF bfN > 0 THEN szBnH(bfI) := MIN(1, bfSH); END;
    szBnB(bfI) := MIN(1, bfSB);
  END;
  szBnKey := bfKey;
END;
''')
r('''  szPL := 30; szPR := 312; szPT := 98; szPB := 170;
  bdTop := MIN(1, sz_Nice(4 * (1 - szC)));
''', '''  bdTop := MIN(1, sz_Nice(4 * (1 - szC)));
  // beta ver03: room for labels such as 0.0002
  szPL := IFTE(bdTop < 0.02, 40, 30); szPR := 312; szPT := 98; szPB := 170;
''')
r('bdLg := "Up/Down = neg, Left/Right = N, Ent = menu";', '''  // beta ver03: the plot ends at n = 150
  IF MIN(szHmD, szBmD) > szBnM THEN TEXTOUT_P("The least n lies far to the right of this plot.", G1, szPL + 30, szPT + 24, 1, szRED, 240); END;
''' + 'bdLg := "Up/Down = neg allowed, Left/Right = N, Enter = menu";')
r('{"Neg -", "Neg +", "N / 10", "N " + szTMS + "10", "", "Menu"}', '{"Neg -", "Neg +", "N / 10", "N " + szTMS + "10", "Help", "Menu"}')
r('"Your n, x: hyper P " + sz_PStr(bdPh) + ", binom P " + sz_PStr(bdPb)', '"Your n, x: hyper P " + sz_PRef(bdPh, 1 - szC) + ", binom P " + sz_PRef(bdPb, 1 - szC)')
r('''    "N " + szTMS + " 10",
    "Main menu"});''', '''    "N " + szTMS + " 10",
    "Help on this page",
    "Main menu"});''')
r('''  IF bmI == 3 THEN sz_ScaleN(10); END;
  IF bmI == 4 THEN RETURN 0; END;
''', '''  IF bmI == 3 THEN sz_ScaleN(10); END;
  IF bmI == 4 THEN sz_Help(4); ELSE sz_Quiet(); END;
  IF bmI == 5 THEN RETURN 0; END;
''')
r('        IF bpSl == 6 THEN bpGo := sz_BinMenu(); END;', '        IF bpSl == 5 THEN sz_Help(4); END;\n        IF bpSl == 6 THEN bpGo := sz_BinMenu(); END;')
page('bp', 'sz_BinDraw()', [12, 2, 7, 8, 30])
r('  btN := MIN(MAX(ROUND((btX', '  szNew := 1;\n  btN := MIN(MAX(ROUND((btX')
# ---- the Bayesian page
r('" drug | data) " + sz_PStr(szBaP), G1', '" drug | data) " + sz_PRef(szBaP, szC), G1')
r('TEXTOUT_P("Shaded: P(" + szTH + " " + szGE + " " + sz_G(szP0, 2) + ") if N were huge " + sz_PStr(szBaL), G1', 'TEXTOUT_P("Shaded, N huge: P(true proportion " + szTH + " " + szGE + " " + sz_G(szP0, 2) + ") " + sz_PStr(szBaL), G1')
r('  TEXTOUT_P("ENFSI Table 4 takes N " + szAR + " " + szINF + " (it assumes N " + szGE + " 50)", G1, 6, 80, 1, szGRAY, 308);\n', '''  // beta ver03: a strong prior can meet c with no unit tested
  IF szYm == 0 OR szYmL == 0 THEN
    TEXTOUT_P("Least n 0: the prior alone reaches c, before any test.", G1, 6, 80, 1, szRED, 308);
  ELSE
    TEXTOUT_P("Prior = what you held likely before testing; posterior = after.", G1, 6, 80, 1, szGRAY, 308);
  END;
''')
r('sz_Show("+/- = n, Left/Right = x, Ent = menu", {"n -", "n +", "x -", "x +", "Prior", "Menu"});', 'sz_Show("+/" + CHAR(8722) + " = n, Left/Right = x, Enter = menu and help", {"n -", "n +", "x -", "x +", "Prior", "Menu"});')
r('''    "Next prior: uniform, Jeffreys",
    "Main menu"});''', '''    "Next prior: uniform, Jeffreys",
    "Help on this page",
    "Main menu"});''')
r('''  IF ymI == 2 THEN sz_PrNext(); END;
  IF ymI == 3 THEN RETURN 0; END;
''', '''  IF ymI == 2 THEN sz_PrNext(); END;
  IF ymI == 3 THEN sz_Help(3); ELSE sz_Quiet(); END;
  IF ymI == 4 THEN RETURN 0; END;
''')
page('by', 'sz_BayDraw()', [45, 50, 7, 8, 30])
r('  byW := szPR - szPL;\n  byI', '  szNew := 1;\n  byW := szPR - szPL;\n  byI')
# ---- the OC page
r('  szOcS := MAKELIST(0, ofI, 1, ofW);\n  ofLast', '  szOcS := MAKELIST(0, ofI, 1, ofW);\n  szOcLn := MAKELIST(0, ofI, 1, ofW);\n  ofLast')
r('    szOcK(ofI) := ofK;\n', '    szOcK(ofI) := ofK;\n    szOcLn(ofI) := LN(sz_OCTh(ofI, ofW));\n')
r('      ocTh := sz_OCTh(ocI, ocW); ocQ := 1 - ocTh;\n      ocLh := ocNn * LN(ocTh);\n', '      ocLh := ocNn * szOcLn(ocI);\n')
r('        ocT := EXP(ocLh); ocB := ocT;\n        FOR ocJ FROM 1 TO MIN(ocD, ocNn) DO', '        ocT := EXP(ocLh); ocB := ocT;\n        IF ocD > 0 THEN ocTh := sz_OCTh(ocI, ocW); ocQ := 1 - ocTh; END;\n        FOR ocJ FROM 1 TO MIN(ocD, ocNn) DO')
r('    IF ocI < ocW AND ocI + ocStp > ocW THEN ocI := ocW; ELSE ocI := ocI + ocStp; END;\n  END;\nEND;', '    IF ocI < ocW AND ocI + ocStp > ocW THEN ocI := ocW; ELSE ocI := ocI + ocStp; END;\n  END;\n  szOcFl := IFTE(ocStp == 1, 1, 0);\nEND;')
S.cut('sz_OCDraw(odDrag)\nBEGIN', '\nsz_DragOn()', '''// beta ver03: everything but the red line and the text under the plot, kept
// in G2.  A move of the red line then draws one line, not both curves.
sz_OCPic()
BEGIN
  LOCAL odI, odW, odV, odB, odPx, odPy;
  LOCAL odLy, odLb, odY1, odSx, odBy, odL;
  odW := szPR - szPL;
  sz_Frame("OC curve: N = " + sz_Cm(sz_I(szN)) + ", n = " + sz_Cm(sz_I(szNt)) + ", " + szLE + " " + sz_Cm(sz_I(szD)) + " neg");
  TEXTOUT_P("n", G1, 8, 21, 2, #000000h, 20);
  RECT_P(G1, 30, 27, 280, 29, szGRAY, szGRAY);
  IF szHmD > 0 AND szHmD <= szOcM THEN
    odSx := 30 + IP((szHmD - 1) / MAX(1, szOcM - 1) * 250 + 0.5);
    LINE_P(G1, odSx, 22, odSx, 34, szGRN);
  END;
  odSx := 30 + IP((szNt - 1) / MAX(1, szOcM - 1) * 250 + 0.5);
  RECT_P(G1, odSx - 3, 21, odSx + 3, 35, szRED, szRED);
  TEXTOUT_P(sz_Cm(sz_I(szOcM)), G1, 286, 23, 1, szGRAY, 34);
  TEXTOUT_P("How often this plan supports the claim, for each true", G1, 6, 38, 1, #000000h, 308);
  TEXTOUT_P("proportion " + szTH + " of drug units (it should be rare left of " + szPZ + "):", G1, 6, 50, 1, #000000h, 308);
  sz_YAxis(1);
  sz_XAxis(szOcL, 1, sz_Nice((1 - szOcL) / 5));
  odV := 0; odB := 0; odLy := -1; odLb := -1; odBy := 0; odL := 0;
  IF szOcFl == 1 THEN odL := 1; END;
  FOR odI FROM 1 TO odW DO
    odPx := szPL + odI;
    IF szOcH(odI) >= 0 THEN
      odV := szOcH(odI);
      odPy := szPB - IP(odV * (szPB - szPT) + 0.5);
    END;
    IF odPy < szPB THEN LINE_P(G1, odPx, szPB - 1, odPx, odPy, IFTE(szOcK(odI) <= szK0, szWRNG, szLGRN)); END;
    IF odLy >= 0 THEN
      LINE_P(G1, odPx - 1, odLy, odPx, odPy, szMAG);
      LINE_P(G1, odPx - 1, odLy - 1, odPx, odPy - 1, szMAG);
    END;
    odLy := odPy;
    IF odL == 1 THEN
      odBy := szPB - IP(szOcB(odI) * (szPB - szPT) + 0.5);
      IF odLb >= 0 THEN LINE_P(G1, odPx - 1, odLb, odPx, odBy, szBLUE); END;
      odLb := odBy;
    END;
  END;
  odY1 := szPB - IP((1 - szC) * (szPB - szPT) + 0.5);
  sz_DotH(szPL, szPR, odY1, szGRAY);
  TEXTOUT_P("1 - c", G1, szPL + 3, odY1 - 11, 1, szGRAY, 36);
  odPx := sz_OCX(szP0);
  sz_DotV(odPx, szPT, szPB, szRED);
  IF odPx > 290 THEN
    TEXTOUT_P(szPZ, G1, odPx - 16, szPT + 13, 1, szRED, 20);
  ELSE
    TEXTOUT_P(szPZ, G1, odPx + 3, szPT + 13, 1, szRED, 20);
  END;
  LINE_P(G1, szPL, szPT, szPL, szPB, #000000h);
  LINE_P(G1, szPL, szPB, szPR, szPB, #000000h);
  odV := sz_HypS(szN, szK0, szNt, szNt - szD, szNt);
  TEXTOUT_P("Worst false claim, " + szKZ + " = " + sz_Cm(sz_I(szK0)) + ": P " + sz_PRef(odV, 1 - szC), G1, szPL + 4, szPT + 1, 1, szMAG, 270);
  IF szG2 == 0 THEN DIMGROB_P(G2, 320, 240, #FFFFFFh); szG2 := 1; END;
  BLIT_P(G2, 0, 0, G1);
END;

// The red line at theta = szOcT, what happens there, and the footer.
sz_OCDraw()
BEGIN
  LOCAL ocX, ocK, ocP, ocF, ocT;
  BLIT_P(G1, 0, 0, G2);
  ocX := sz_OCX(szOcT);
  LINE_P(G1, ocX, szPT, ocX, szPB, szRED);
  ocK := FLOOR(szOcT * szN + 0.000000001);
  IF szOcT >= 1 THEN ocK := szN; END;
  ocP := sz_HypS(szN, ocK, szNt, szNt - szD, szNt);
  ocF := IFTE(ocK <= szK0, 1, 0);
  ocT := szTH + " = " + sz_F(szOcT, 3) + ", K = " + sz_Cm(sz_I(ocK)) + ": the claim is ";
  IF ocF == 1 THEN ocT := ocT + "false"; ELSE ocT := ocT + "true"; END;
  TEXTOUT_P(ocT + "; supported with P " + sz_PStr(ocP), G1, 6, 180, 1, IFTE(ocF == 1, szRED, szGRN), 310);
  IF szOcFl == 0 THEN szInfo := "A quick curve first; the full one follows."; END;
  sz_Show("+/" + CHAR(8722) + " = n, Left/Right = " + szTH + ", Up/Down = neg, Enter = menu", {"n -", "n +", "Neg -", "Neg +", sz_ZmKey(), "Menu"});
  szInfo := "";
END;
''')
r('sz_OCSetN(onV)\nBEGIN\n  sz_SetN(onV);\n  sz_OCTop();\n  sz_OCCurve(1);\nEND;', '''// beta ver03: the quick curve (every 4th column) at once; the page works out
// the full one as soon as no key or finger is waiting.
sz_OCQuick()
BEGIN
  sz_OCTop();
  sz_OCCurve(4);
  sz_OCPic();
END;

sz_OCSetN(onV)
BEGIN
  sz_SetN(onV);
  sz_OCQuick();
END;''')
r('  sz_SetD(odV);\n  sz_OCTop();\n  sz_OCCurve(1);\n', '  sz_SetD(odV);\n  sz_OCQuick();\n')
S.cut('sz_OCZoom()\nBEGIN', '\nsz_OCMinN()', '''// The left end of the zoomed axis: 0 when p0 is too near 0 to zoom.
sz_ZmL()
BEGIN
  RETURN MAX(0, FLOOR((szP0 - 0.2) * 10 + 0.000000001) / 10);
END;

// beta ver03: the zoom key says what it will do, and is empty without a job.
sz_ZmKey()
BEGIN
  IF szOcL > 0 THEN RETURN "All"; END;
  IF sz_ZmL() == 0 THEN RETURN ""; END;
  RETURN "Zoom";
END;

sz_OCZoom()
BEGIN
  IF szOcL == 0 AND sz_ZmL() == 0 THEN
    MSGBOX(szPZ + " = " + sz_G(szP0, 2) + " is too near 0 to zoom in on: the axis already starts at 0.");
    RETURN;
  END;
  szOcL := IFTE(szOcL > 0, 0, sz_ZmL());
  szOcT := MAX(szOcT, szOcL);
  sz_Busy("Computing ...");
  sz_OCFit();
  sz_OCQuick();
END;
''')
S.t = S.t.replace('// The left end of the zoomed axis', '//ZM', 1); i = S.t.index('//ZM'); j = S.t.index('sz_OCZoom()\nBEGIN'); zm = S.t[i:j].replace('//ZM', '// The left end of the zoomed axis'); S.t = S.t[:i] + S.t[j:]
r('// beta ver03: everything but the red line', zm + '// beta ver03: everything but the red line')
r('''    "Zoom: near " + szPZ + " or all",
    "Main menu"});''', '''    "Zoom: near " + szPZ + " or all",
    "Help on this page",
    "Main menu"});''')
r('''  IF omI == 3 THEN sz_OCZoom(); END;
  IF omI == 4 THEN RETURN 0; END;
''', '''  IF omI == 3 THEN sz_OCZoom(); END;
  IF omI == 4 THEN sz_Help(5); ELSE sz_Quiet(); END;
  IF omI == 5 THEN RETURN 0; END;
''')
r('  szPL := 30; szPR := 312; szPT := 44; szPB := 164;\n  IF szOcN', '''  szPL := 30; szPR := 312; szPT := 64; szPB := 164;
  // beta ver03: a zoom that the new p0 has no room for starts again at 0
  IF szOcL > 0 AND szOcL <> sz_ZmL() THEN szOcL := sz_ZmL(); END;
  IF szOcN''')
r('''  sz_OCTop();
  sz_OCCurve(1);
  szOcT := MIN(''', '''  szOcT := MIN(''')
r('MAX(0.01, szOcL)), 0.99);\n  ocGo := 1;', 'MAX(0.01, szOcL)), 0.99);\n  sz_OCQuick();\n  ocGo := 1; szNew := 1;')
r('''    sz_OCDraw(0);
    REPEAT
      ocK := GETKEY;
      ocM := MOUSE;
      ocM1 := ocM(1);
    UNTIL ocK > -1 OR SIZE(ocM1) > 0;''', '''    IF szNew == 1 THEN sz_OCDraw(); END;
    szNew := 0;
    REPEAT
      ocK := GETKEY;
      ocM := MOUSE;
      ocM1 := ocM(1);
      IF szOcFl == 0 AND ocK == -1 AND SIZE(ocM1) == 0 THEN
        sz_OCCurve(1); sz_OCPic(); sz_OCDraw();
      END;
    UNTIL ocK > -1 OR SIZE(ocM1) > 0;''')
r('        ocSl := MIN(6, IP(ocX / 53.4) + 1);\n', '        ocSl := MIN(6, IP(ocX / 53.4) + 1);\n        szNew := 1;\n')
r('        IF ocSl == 5 THEN sz_OCZoom(); END;', '        IF ocSl == 5 AND sz_ZmKey() <> "" THEN sz_OCZoom(); sz_Quiet(); END;')
r('ocNw := 1 + ROUND((MIN(MAX(ocX, 30), 300) - 30) / 270 * (szOcM - 1), 0);', 'ocNw := 1 + ROUND((MIN(MAX(ocX, 30), 280) - 30) / 250 * (szOcM - 1), 0);')
r('              sz_OCCurve(4);\n              sz_OCDraw(1);\n', '              sz_OCCurve(4);\n              sz_OCPic(); sz_OCDraw();\n')
r('          sz_Drain();\n          sz_OCSetN(szNt);\n', '          sz_Drain();\n          sz_SetN(szNt); szNew := 1;\n')
r('              IF szOcT <> ocNw THEN sz_OCDraw(0); ocNw := szOcT; END;', '              IF szOcT <> ocNw THEN sz_OCDraw(); ocNw := szOcT; END;')
r('    ELSE\n      IF ocK == 45 THEN', '    ELSE\n      IF ocK == 45 OR ocK == 50 OR ocK == 7 OR ocK == 8 OR ocK == 2 OR ocK == 12 OR ocK == 30 THEN szNew := 1; END;\n      IF ocK == 45 THEN')
# ---- the weight page
r('  EX_TLB := wcT - wcT1 * wcSE;\n', '  EX_TLB := wcT - wcT1 * wcSE;\n  // beta ver03: the total is at least what was weighed.  A limit below that\n  // (it can even be below 0) says that the weights vary too much for this\n  // method; szWr(9) = 0 fine, 1 the interval starts below it, 2 the bound too\n  wcF := szWn * szWm * (1 - 0.000000001);\n  szWr(9) := IFTE(szWr(7) < wcF, 2, IFTE(szWr(4) < wcF, 1, 0));\n  IF szWr(9) == 2 THEN EX_TLB := szWn * szWm; END;\n')
r('wcT - wcT1 * wcSE, wcF};', 'wcT - wcT1 * wcSE, wcF, 0};')
r('szWr := {0, 0, 0, 0, 0, 0, 0, 0};', 'szWr := {0, 0, 0, 0, 0, 0, 0, 0, 0};')
r('    wlN := ROUND(wlN, 0);\n    IF wlN < 2 OR wlN > szN THEN', '    IF wlN < 2 OR wlN > szN OR FP(wlN) <> 0 THEN')
r('IF wlM <= 0 OR wlS < 0 OR wlM > 10000 OR wlS > 1000 THEN\n      MSGBOX("The mean must be above 0 and at most 10,000 g, and the SD from 0 to 1,000 g.");', 'IF wlM < 0.000001 OR wlS < 0 OR wlM > 10000 OR wlS > 1000 THEN\n      MSGBOX("The mean must be from 0.000001 to 10,000 g, and the SD from 0 to 1,000 g.");')
r('" = " + sz_W(wdR(1)) + " g, SE = " + sz_W(wdR(2)) + " g", G1, 6, 44', '" = " + sz_W(wdR(1)) + " g, standard error SE = " + sz_W(wdR(2)) + " g", G1, 6, 44')
S.cut('  wdC := sz_G(szC * 100, 0) + "% CI: " + sz_W(wdR(4))', '  szPL := 30; szPR := 300;\n', '''  wdC := sz_G(szC * 100, 0) + "% CI: " + sz_W(wdR(4)) + " to " + sz_W(wdR(5)) + " g";
  // beta ver03: never a total below what was weighed
  IF wdR(9) == 1 THEN wdC := sz_G(szC * 100, 0) + "% CI: " + sz_W(szWn * szWm) + " g (all that was weighed) to " + sz_W(wdR(5)) + " g"; END;
  IF wdR(9) == 2 THEN wdC := "These weights vary too much for this method: weigh more units."; END;
  IF wdR(9) == 0 THEN wdC := sz_Fit(wdC + " (" + szPM + " " + sz_W(wdR(3) * wdR(2)) + ")", wdC); END;
  TEXTOUT_P(wdC, G1, 6, 68, 1, szORNG, 308);
  wdC := "At " + sz_G(szC * 100, 0) + "% confidence the total is at least " + sz_W(wdR(7)) + " g.";
  IF wdR(9) == 2 THEN wdC := "All you can say: at least the " + sz_W(szWn * szWm) + " g that you weighed."; END;
  TEXTOUT_P(wdC, G1, 6, 80, 1, szRED, 308);
''')
S.cut('  wdLo := wdR(4); wdHi := wdR(5);\n', '  sz_Show("orange = CI, red = bound', None or '@@')
i = S.t.index('@@'); S.t = S.t.replace('@@', '')
old = subprocess.run(['git', '-C', REPO, 'show', '3800710:programs/DrugSampLab_beta_ver02.txt'], capture_output=True).stdout.decode()
a = old.index('  wdLo := wdR(4); wdHi := wdR(5);\n'); b = old.index('  sz_Show("orange = CI, red = bound'); box = old[a:b].replace('wdLo := wdR(4);', 'wdLo := MAX(wdR(4), IFTE(wdR(9) == 1, szWn * szWm, wdR(4)));').replace('IP((wdR(4) - wdA)', 'IP((MAX(wdR(4), IFTE(wdR(9) == 1, szWn * szWm, wdR(4))) - wdA)')
box = box.replace('wdA := FLOOR(wdA / wdS) * wdS;', 'wdA := MAX(0, FLOOR(wdA / wdS) * wdS);'); assert 'MAX(0, FLOOR(wdA' in box
box = '  IF wdR(9) < 2 THEN\n' + ''.join('  ' + l + '\n' for l in box.rstrip('\n').split('\n')) + '  END;\n'
S.t = S.t[:i] + box + S.t[i:]
r('sz_Show("orange = CI, red = bound, Ent = menu", {"D1", "Type", "Example", "", "", "Menu"});', 'sz_Show("orange = CI, red = at least this, Enter = menu", {"D1", "Type", "Demo", "", "Help", "Menu"});')
r('''    "Illustrative example",
    "Main menu"});''', '''    "Illustrative example",
    "Help on this page",
    "Main menu"});''')
r('''  IF wmI == 5 THEN RETURN 0; END;
''', '''  IF wmI == 5 THEN sz_Help(7); ELSE sz_Quiet(); END;
  IF wmI == 6 THEN RETURN 0; END;
''')
r('''    IF wpI == 0 THEN RETURN; END;
    IF sz_WtLoad(wpI) == 0 THEN RETURN; END;
''', '''    sz_Quiet();
    IF wpI == 0 THEN RETURN; END;
    IF sz_WtLoad(wpI) == 0 THEN RETURN; END;
''')
r('        IF wpSl == 6 THEN wpGo := sz_WtMenu(); END;\n', '        IF wpSl == 5 THEN sz_Help(7); END;\n        IF wpSl == 6 THEN wpGo := sz_WtMenu(); END;\n')
page('wp', 'sz_WtDraw()', [30], 'wpSl <> 4')
r('  IF wtY >= 92 AND wtY <= 132 AND SIZE(szWt) >= 2 THEN\n', '  IF wtY >= 92 AND wtY <= 132 AND SIZE(szWt) >= 2 THEN\n    szNew := 1;\n')
r('  IF wtY >= 140 AND wtY <= 182 THEN\n', '  IF wtY >= 140 AND wtY <= 182 THEN\n    szNew := 1;\n')
r('"t = " + sz_Cm(sz_F(szWr(3), 3)) + " (CI), " + sz_Cm(sz_F(szWr(6), 3)) + " (bound); FPC = " + sz_Cm(sz_F(szWr(8), 4))', '"t = " + sz_Cm(sz_F(szWr(3), 3)) + " (CI), " + sz_Cm(sz_F(szWr(6), 3)) + " (bound); " + szRT + "((N - n)/N) = " + sz_Cm(sz_F(szWr(8), 4))')
# ---- the tables
r('sz_Show("Left/Right = table or plot, Ent = menu", {"Plot", "", "", "", "", "Menu"});', 'sz_Show("Left/Right = table or plot, Enter = menu", {"Plot", "", "", "", "Help", "Menu"});')
r('{"Table", "", "", "", "", "Menu"}', '{"Table", "", "", "", "Help", "Menu"}')
r('''    "Table or plot",
    "Main menu"});''', '''    "Table or plot",
    "Help on this page",
    "Main menu"});''')
r('  sz_Drain();\n  RETURN tmI;', '  sz_Drain();\n  IF tmI == 3 THEN sz_Help(4); tmI := 1; END;\n  RETURN tmI;')
r('IF tbI == 3 THEN tbGo := 0; END;', 'IF tbI == 4 THEN tbGo := 0; END;', 2)
r('  tbGo := 1; tbV := 1;\n', '  tbGo := 1; tbV := 1; szNew := 1;\n')
r('    IF tbV == 1 THEN sz_TabDraw(); ELSE sz_TabPlot(); END;\n', '    IF szNew == 1 THEN\n      IF tbV == 1 THEN sz_TabDraw(); ELSE sz_TabPlot(); END;\n    END;\n    szNew := 0;\n')
r('        IF tbSl == 1 THEN tbV := 3 - tbV; END;\n', '        IF tbSl == 1 OR tbSl >= 5 THEN szNew := 1; END;\n        IF tbSl == 1 THEN tbV := 3 - tbV; END;\n        IF tbSl == 5 THEN sz_Help(4); END;\n')
r('    ELSE\n      IF tbK == 30 THEN\n', '    ELSE\n      IF tbK == 30 OR tbK == 7 OR tbK == 8 THEN szNew := 1; END;\n      IF tbK == 30 THEN\n')
r('"Bayes: prior Beta(" + sz_G(szA, 0) + ", " + sz_G(szB, 0) + "), " + sz_PrName();\n  tdN := sz_Fit', '"Bayes: prior Beta(" + sz_G(szA, 0) + ", " + sz_G(szB, 0) + "), " + sz_PrName();\n  tdN := sz_Fit')
# ---- opening page and help
r('  sz_Frame("DrugSampLab: how many units to test?");\n', '  sz_Frame("DrugSampLab: how many units to test?");\n@@')
i = S.t.index('@@'); j = S.t.index('  FOR opI FROM 1 TO opNs DO', i)
S.t = S.t[:i] + '''  TEXTOUT_P("A laboratory receives N similar units (packets, tablets) and", G1, 6, 20, 1, #000000h, 310);
  TEXTOUT_P("cannot test them all. How many must it test to support the", G1, 6, 32, 1, #000000h, 310);
  TEXTOUT_P("claim that at least a proportion " + szPZ + " of them contain the drug?", G1, 6, 44, 1, #000000h, 310);
''' + S.t[j:]
r('opY := 94 + 10 * IP((opI - 1) / 20);', 'opY := 60 + 10 * IP((opI - 1) / 20);'); r('opY := 94 + 10 * IP((opJ - 1) / 20);', 'opY := 60 + 10 * IP((opJ - 1) / 20);')
S.cut('  TEXTOUT_P("N = " + sz_Cm(sz_I(opNs)) + ": the "', '  BLIT_P(G0, 0, 0, G1);\n  sz_WaitAny();', '''  TEXTOUT_P("N = " + sz_I(opNs) + ": test " + sz_I(opNn) + ", picked at random (red). If all " + sz_I(opNn) + " hold the drug,", G1, 6, 114, 1, szRED, 310);
  TEXTOUT_P("'at least " + sz_G(szP0 * 100, 0) + "% are drug' is supported at " + sz_G(szC * 100, 0) + "% confidence.", G1, 6, 126, 1, szRED, 310);
  TEXTOUT_P("First: Set up (your N), then Hypergeometric (how many to", G1, 6, 142, 1, szBLUE, 310);
  TEXTOUT_P("test). Enter on a page has its menu and its help.", G1, 6, 154, 1, szBLUE, 310);
  TEXTOUT_P("DISCLAIMER: a teaching and demonstration aid. Not validated", G1, 6, 170, 1, szGRAY, 310);
  TEXTOUT_P("for forensic, clinical or legal use; do not rely on its results", G1, 6, 182, 1, szGRAY, 310);
  TEXTOUT_P("for legal purposes. Not a laboratory sampling plan.", G1, 6, 194, 1, szGRAY, 310);
  TEXTOUT_P("Any key or tap = menu", G1, 6, 212, 1, szFOOT, 310);
  TEXTOUT_P("DrugSampLab beta ver03, December 2026", G1, 6, 225, 1, szGRAY, 310);
''')
S.cut('// One help page: a title', 'EXPORT DrugSampLab()', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dl_help.txt'), encoding='utf-8').read())
r('IF mnI == 9 THEN sz_Help(); END;', 'IF mnI == 9 THEN sz_Help(1); END;')
r('EXPORT EX_PB, EX_TOT, EX_TLB;\n', 'EXPORT EX_PB, EX_TOT, EX_TLB;\n\nsz_Help();      // beta ver03: its text stands below, and every page calls it\n')
S.save()
META = dict(changed=[
 ('Weights that vary too much for the method are named.', 'Five units with a mean of 25 g and an SD of 200 g gave "total ≥ −16,085 g" with no word about it. The page now says that the weights vary too much for this method and that all you can say is the 125 g that you weighed. An interval never starts below what was weighed.'),
 ('A sentence on the OC curve and on the weight page:', '"θ = 0.800, K = 80: the claim is false; supported with P = 0.0027" and "At 95% confidence the total is at least 49.96 g."'),
 ('The set-up form states the limits that hold.', 'c = 1.2 was answered with "between 0 and 1", and then 0.3 was refused as well. The limits are 0.5 to 0.9999. The same goes for p₀ and for the prior. A number of units such as 22.5 is refused, not rounded.'),
 ('A probability never looks like the limit it is held against.', 'P = 0.0500252 (27 of 337 units) was shown as 0.0500 above "> 0.05: NOT supported". Such a number now gets seven decimals.'),
 ('A prior that supports the claim before any test is named', 'in red: "Least n 0: the prior alone reaches c, before any test."'),
 ('The OC page answers faster.', 'A new n shows a quick curve after about 1.5 s on a G1 and then the full one; it was 3.0 s with nothing on the screen. Moving the red line draws one line. The binomial page\'s curves take 0.1 s where they took up to 9.7 s.'),
 ('Help on this page', 'stands in every page\'s menu. There are ten help pages; the words, the OC curve and the limits are new, and ENFSI, OC, SE and θ are spelled out.'),
 ('Zoom says what it does', 'or, with a p₀ too near 0, why it cannot. Long numbers on the axes and at the slider are whole. A key without a job draws nothing, and what is still pressed after a form does not act on the page behind it.')],
 fixed=[('The weight page could state a total below 0 g', 'The formula was used without a look at whether it suits the weights'),
  ('Three refusals named a range that was then refused as well', 'An older check stood in front of the one with the real limits'),
  ('P = 0.0500 stood above "> 0.05"', 'Four decimals hide a difference in the fifth'),
  ('"P(X ≥ 0) > 0.9999" for something certain, and "= 0" for something very rare', 'Rounding in the last digits of a sum, and a cut-off that returned 0'),
  ('Axis numbers and the end of the n slider were cut off', 'Room for three digits only')],
 steps=['The opening page: 23 red squares of 100, and every line is whole.', 'Set up with c = 1.2: the refusal names 0.5 to 0.9999.', 'Hypergeometric: least n 23, 36, 46; P(X ≥ 23) = 0.0472; SUPPORTED.', 'Type the result, n = 24 and x = 23, and hold OK for a moment: P = 0.2022, NOT supported, and no menu opens by itself.', 'OC curve: note the time until the first curve and until the full one. Right moves the red line without a wait.', 'Zoom on the OC page, then All.', 'Weight, Demo: total 50.53 g, 95% CI 49.82 to 51.24 g, at least 49.96 g. Type n = 5, mean 25, SD 200: the page says that the weights vary too much.', 'Set N = 10,000, c = 0.9999, p₀ = 0.999: every number on the five pages is whole.', 'Help 1 to 10: every line is whole; page 8 gives 23, 36, 46, then 28 and 22, and 0.8728 g.'],
 choices=[('A bound that ties with its limit counts as met, within a millionth of it', 'the calculator keeps 12 digits, so an exact tie can come out a hair too high; the change notes of beta 1a have the numbers'),
  ('The total is not scaled down when some units test negative', 'the help says so and names the guideline that does it')],
 limits='The ENFSI guideline was not opened again for this round; its printed numbers are as an earlier version recorded them.',
 book=['A picture of any page of the program needs a new capture.', 'The Home variable EX_TLB is the weight of the units weighed when the formula gives less than that.', 'The soft key "Example" on the weight page is now "Demo".'],
 same='No least n, probability, bound, posterior or table entry changed, except the two named above.')
