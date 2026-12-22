"""fix_ScatterLab.py -- round 105: ScatterLab beta ver03 from beta ver02, by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/ScatterLab_beta_ver02.txt', 'programs/ScatterLab_beta_ver03.txt')
b.r('// SCATTERLAB - beta ver02\n', '// SCATTERLAB - beta ver03\n')
b.r('// beta ver02 (13 Dec 2026): Round 81:', '''// beta ver03 (22 Dec 2026): Round 105: faults that a reading of the whole program found.  With 4 or 5 points on
//   the plot the note called the far-out point "Low leverage", because h > 4/n cannot be met there; h of 0.5 or
//   more counts as high too now, and help page 4 says so.  An arrow key moved the point along its own axis and
//   also rounded its other number to the plot's grid (8.04 to 8.0) without a word; only the axis that moves
//   changes now.  Points exactly on a line could leave an SSE of about 1E-22 from the calculator's 12 digits,
//   and the inference page then gave a t of 1E10 or more; an SSE that small is 0 now.  The inference page says
//   in a sentence what its test found, and help page 7 names SE, df and the risk of 0.05.  The label of a data
//   set gets ", changed" once a point is added, moved or deleted.  A tap or a drag no longer draws the same
//   frame twice, the 95% bands wait until the finger lifts, and a key that does nothing draws nothing.
// beta ver02 (13 Dec 2026): Round 81:''')
b.r('LOCAL slBand, slIok, slSe, slSeB, slTv, slPv;\n', '''LOCAL slBand, slIok, slSe, slSeB, slTv, slPv;
LOCAL slDrg;                       // beta ver03: 1 while a finger drags: the bands are left out
''')
b.r('  slBand := 0; slTc := 0; slTcD := 0;\n', '  slBand := 0; slTc := 0; slTcD := 0; slDrg := 0;\n')
# ---- 1: leverage with few points
b.r('''        IF ntH > 4 / slN THEN
          ntS2 := "High leverage (h > 4/n): it swings the slope.";
''', '''        // beta ver03: or h of 0.5 and more: with 4 points h can never pass
        // 4/n = 1, and a point that carries half its own fit swings the line
        IF ntH > 4 / slN OR ntH >= 0.5 THEN
          ntS2 := "High leverage (h > 4/n): it swings the slope.";
          IF ntH <= 4 / slN THEN ntS2 := "High leverage (h " + CHAR(8805) + " 0.5): it swings the slope."; END;
''')
b.r('    slHT("above 4/n (twice the average) counts as high.", 72, slMAG);\n', '    slHT("above 4/n (twice the average), or 0.5, is high.", 72, slMAG);\n')
b.r('// own); above 4/n -- twice the average, 2/n -- counts as high.\n', '// own); above 4/n -- twice the average, 2/n -- or 0.5 counts as high.\n')
# ---- 2: an arrow moves one number only
b.r('''  slX(slSel) := slSnap(MAX(slXlo, MIN(slXhi, slX(slSel) + mvDX * slXs)), slXe);
  slY(slSel) := slSnap(MAX(slYlo, MIN(slYhi, slY(slSel) + mvDY * slYs)), slYe);
  slFit();
''', '''  // beta ver03: only the number that moves is put on the grid; the other
  // one stays as it was typed or loaded
  nuO := {slX(slSel), slY(slSel)};
  IF mvDX <> 0 THEN slX(slSel) := slSnap(MAX(slXlo, MIN(slXhi, slX(slSel) + mvDX * slXs)), slXe); END;
  IF mvDY <> 0 THEN slY(slSel) := slSnap(MAX(slYlo, MIN(slYhi, slY(slSel) + mvDY * slYs)), slYe); END;
  IF slX(slSel) <> nuO(1) OR slY(slSel) <> nuO(2) THEN slChg(); END;
  slFit();
''')
b.r('''slNudge(mvDX, mvDY)
BEGIN
''', '''slNudge(mvDX, mvDY)
BEGIN
  LOCAL nuO;
''')
# ---- 5: the label of a data set that was changed
b.r('''// Add the point (apX, apY); returns its number, or 0 when full.
''', '''// beta ver03: a point of a data set was added, moved or deleted: its label
// says so, once.  "Your points" stays as it is.
slChg()
BEGIN
  IF slLbl <> "Your points" AND INSTRING(slLbl, ", changed") == 0 THEN slLbl := slLbl + ", changed"; END;
END;

// Add the point (apX, apY); returns its number, or 0 when full.
''')
b.r('  slX(slN) := apX;\n  slY(slN) := apY;\n', '  slX(slN) := apX;\n  slY(slN) := apY;\n  slChg();\n')
b.r('  slX(slN) := 0; slY(slN) := 0;\n  slN := slN - 1;\n', '  slX(slN) := 0; slY(slN) := 0;\n  slN := slN - 1;\n  slChg();\n')
b.r('            slY(dpI) := dpNY;\n', '            slY(dpI) := dpNY;\n            slChg();\n')
# ---- 6: an SSE that is only rounding
b.r('''        slSSE := slSSE + ftE * ftE;
      END;
''', '''        slSSE := slSSE + ftE * ftE;
      END;
      // beta ver03: points exactly on a line can leave misses in the 12th
      // digit of y; misses no larger than that are none
      ftE := MAX(MAX(ABS(ftY1), ABS(ftY2)), MAX(ABS(slB0), ABS(slB1) * MAX(ABS(ftX1), ABS(ftX2))));
      IF slSSE <= slN * (2E-11 * ftE)^2 THEN slSSE := 0; END;
''')
# ---- 3: what the test found, in a sentence; SE, df and alpha in help 7
b.r('''    IF slPv >= 0.0495 AND slPv < 0.0505 THEN
''', '''    // beta ver03: what the decision means for these points; it stands one
    // line lower when the digits of p need its line
    ipS := "The points do not show a clear straight-line relation.";
    IF slPv < 0.05 THEN ipS := "The slope is clearly not 0: y tends to " + IFTE(slB1 > 0, "rise", "fall") + " as x rises."; END;
    IF slPv >= 0.0495 AND slPv < 0.0505 THEN
      slHT(ipS, 175, #000000h);
''')
b.r('''    slHT("s is the typical miss of a point from the line.", 175, slGRAY);
''', '''    IF slPv < 0.0495 OR slPv >= 0.0505 THEN
      slHT(ipS, 162, #000000h);
      slHT("s is the typical miss of a point from the line.", 175, slGRAY);
    END;
''')
b.r('''    slHT("The points are a sample.  Would another sample", 30, #000000h);
    slHT("give a slope this far from 0?  Menu > Inference", 43, #000000h);
    slHT("for the slope answers with a t-test:", 56, #000000h);
    slHT("  s = " + CHAR(8730) + "(SSE / (n - 2)), the typical miss", 72, slMAG);
    slHT("  SE(b" + slSUB1 + ") = s / " + CHAR(8730) + "(Sxx),   t = b" + slSUB1 + " / SE(b" + slSUB1 + ")", 85, slMAG);
    slHT("  df = (n - 2);  H" + slSUB0 + ": " + CHAR(946) + slSUB1 + " = 0;  p is two-tailed", 98, slMAG);
''', '''    slHT("The points are a sample.  Would another sample give a slope", 30, #000000h);
    slHT("this far from 0?  Menu > Inference answers with a t-test:", 43, #000000h);
    slHT("  s = " + CHAR(8730) + "(SSE / (n - 2)), the typical miss", 56, slMAG);
    slHT("  SE(b" + slSUB1 + ") = s / " + CHAR(8730) + "(Sxx),   t = b" + slSUB1 + " / SE(b" + slSUB1 + ")", 69, slMAG);
    slHT("  df = (n - 2);  H" + slSUB0 + ": " + CHAR(946) + slSUB1 + " = 0;  p is two-tailed", 82, slMAG);
    slHT("SE = standard error: how much b" + slSUB1 + " varies from sample to sample", 95, slGRAY);
    slHT("df = degrees of freedom.  " + CHAR(945) + ": the risk of rejecting a true H" + slSUB0, 108, slGRAY);
''')
b.r('" t crit " + CHAR(215) + " SE(b" + slSUB1 + ").", 114, #000000h);', '" t crit " + CHAR(215) + " SE(b" + slSUB1 + ").", 121, #000000h);')
b.r('two 95% bands around the line:", 130, slORNG);', 'two 95% bands around the line:", 134, slORNG);')
b.r('MEAN of y lies at each x", 143, slORNG);', 'MEAN of y lies at each x", 147, slORNG);')
b.r('ONE new case would fall", 156, slORNG);', 'ONE new case would fall", 160, slORNG);')
for a_, y0 in (('four sets of points", ', 172), ('and four very", ', 185), ('Always look at the plot.", ', 198)): b.r(a_ + '%d, slGRN' % y0, a_ + '%d, slGRN' % (y0 + 1))
# ---- 4: no frame drawn twice, no bands during a drag, nothing for a dead key
b.r('  IF slBand == 1 AND slIok == 1 AND (slMode <> 3 OR slShow == 1) THEN slBands(); END;\n', '  // (beta ver03: not while a finger drags: they take most of a frame\'s time)\n  IF slBand == 1 AND slDrg == 0 AND slIok == 1 AND (slMode <> 3 OR slShow == 1) THEN slBands(); END;\n')
b.r('''    slSel := tcI;
    slDraw();                    // the red frame shows at once
    slDragPt(tcI, tcX, tcY, 8);
    RETURN 1;
''', '''    slSel := tcI;
    slDrg := 1;                  // beta ver03: the bands wait for the finger to lift
    slDraw();                    // the red frame shows at once
    slDragPt(tcI, tcX, tcY, 8);
    slDrg := 0;
    // beta ver03: 2 = the frame on the screen is already the right one
    RETURN IFTE(slBand == 1, 1, 2);
''')
b.r('''  slSel := tcI;
  slFit();
  slDraw();
  slDragPt(tcI, tcX, tcY, 0);
  RETURN 1;
''', '''  slSel := tcI;
  slFit();
  slDrg := 1;
  slDraw();
  slDragPt(tcI, tcX, tcY, 0);
  slDrg := 0;
  RETURN IFTE(slBand == 1, 1, 2);
''')
b.r('  slDraw();                                      // show it as the active handle\n', '  slDrg := 1;                                    // beta ver03: no bands during the drag\n  slDraw();                                      // show it as the active handle\n')
b.r('''            IF dhNY <> slH2Y THEN slH2Y := dhNY; slGuessFit(); slDraw(); END;
          END;
        END;
      END;
    END;
  END;
''', '''            IF dhNY <> slH2Y THEN slH2Y := dhNY; slGuessFit(); slDraw(); END;
          END;
        END;
      END;
    END;
  END;
  slDrg := 0;
''')
b.r('// Returns 0 to quit, 1 to go on.\nslTouch(tcX, tcY)\n', '// Returns 0 to quit, 1 to go on, 2 (beta ver03) to go on without a new frame.\nslTouch(tcX, tcY)\n')
b.r('  LOCAL mnK, mnM, mnM1, mnGo;\n', '  LOCAL mnK, mnM, mnM1, mnGo, mnNt;\n')
b.r('  WHILE mnGo == 1 DO\n    slDraw();\n', '  WHILE mnGo >= 1 DO\n    IF mnGo == 1 THEN slDraw(); END;               // beta ver03: 2 = nothing to draw\n')
b.r('''    slMsg1 := ""; slMsg2 := "";
    IF mnK > -1 THEN
      mnGo := slKey(mnK);
''', '''    mnNt := DIM(slMsg1) + DIM(slMsg2);
    slMsg1 := ""; slMsg2 := "";
    IF mnK > -1 THEN
      // beta ver03: a key that does nothing, with no note to take away
      IF mnNt == 0 AND POS({2, 4, 7, 8, 12, 30, 42, 45, 50}, mnK) == 0 THEN mnGo := 2; ELSE mnGo := slKey(mnK); END;
''')
b.write()
