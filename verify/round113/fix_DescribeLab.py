"""fix_DescribeLab.py: builds DescribeLab beta ver03 from beta ver02 (round 113)"""
from pk import *
S = Prg('DescribeLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 113: THE FOUR-POINT STANDARD.  Each row of the statistics says in words what it is
//   (s is the standard deviation, IQR the interquartile range) and which rule the table's number comes from.  The
//   ogive's gray steps are worked out once for each set of classes, so that the red marker follows the finger.  A
//   box says so when a list or a page takes a while.  The forms show the limits, and come back with what was typed.
//   Help opens at the page of the view, and has a ninth page with the limits and the sources.  A key or a tap
//   without a job draws nothing.
''')
r('//  dscGS from the table: {mean', '''LOCAL dscOX, dscOY;
//  beta ver03: the gray steps of the ogive: the pixel columns where the height
//  changes, and the new heights ({} = not worked out yet)
//  dscGS from the table: {mean''')
r('''// The page goes to the screen, then its soft keys.
''', '''// beta ver03: a box on the screen while something takes a while.
dscBusy(buS)
BEGIN
  RECT_P(G0, 50, 96, 269, 128, dscORNG, dscLORN);
  TEXTOUT_P(buS, G0, 62, 104, 2, dscORNG, 200);
END;

// The page goes to the screen, then its soft keys.
''')
# ---- the ogive
r('''  dscC := MAKELIST(0, bdJ, 1, dscK);
''', '''  dscOX := {}; dscOY := {};                    // the gray steps are out of date
  dscC := MAKELIST(0, bdJ, 1, dscK);
''')
S.cut('    ogPx := -1; ogPy := ogY1;\n', '  // the ogive: from 0% at the first', '''    IF SIZE(dscOX) == 0 THEN dscSteps(ogX0, ogX1, ogY0, ogY1, ogLo, ogHi); END;
    ogPx := ogX0 + 1; ogPy := ogY1;
    FOR ogJ FROM 1 TO SIZE(dscOX) DO
      ogX := dscOX(ogJ); ogY := dscOY(ogJ);
      LINE_P(G1, ogPx, ogPy, ogX, ogPy, dscGRAY);
      LINE_P(G1, ogX, ogPy, ogX, ogY, dscGRAY);
      ogPx := ogX; ogPy := ogY;
    END;
    LINE_P(G1, ogPx, ogPy, ogX1, ogPy, dscGRAY);
  END;
''')
r('''// Page 3: the ogive, the cumulative percent''', '''// beta ver03: the gray steps, once for each set of classes.  From one pixel
// column the next one worth a look is the column of the next larger value.
dscSteps(esX0, esX1, esY0, esY1, esLo, esHi)
BEGIN
  LOCAL esX, esV, esC, esY, esPy;
  dscOX := {}; dscOY := {};
  esX := esX0 + 1; esPy := esY1;
  WHILE esX <= esX1 DO
    esV := esLo + (esX - esX0) / (esX1 - esX0) * (esHi - esLo);
    esC := dscAtMost(esV);
    esY := esY1 - IP(esC / dscN * (esY1 - esY0) + 0.5);
    IF esY <> esPy THEN dscOX := CONCAT(dscOX, {esX}); dscOY := CONCAT(dscOY, {esY}); esPy := esY; END;
    IF esC >= dscN THEN
      esX := esX1 + 1;
    ELSE
      esX := MAX(esX + 1, FLOOR(esX0 + (dscSrt(esC + 1) - esLo) / (esHi - esLo) * (esX1 - esX0)));
    END;
  END;
  RETURN SIZE(dscOX);
END;

// Page 3: the ogive, the cumulative percent''')
# ---- the statistics in words
S.cut('  dscUnder("Table: each value at its class', 'END;\n\n// The page now in view', '''  dscUnder(dscRowW(dscSP), dscRowR(dscSP));
''')
r('''// Page 4: the statistics from the table beside those from the raw
''', '''// beta ver03: what row i of page 4 is, in words.
dscRowW(rwJ)
BEGIN
  LOCAL rwT;
  rwT := {"n: how many values there are.",
    "Mean: the sum of the values, divided by n.",
    "Median: half of the values lie below it.",
    "Mode: where the values are most common.",
    "Q1, the first quartile: a quarter of the values lie below it.",
    "Q3, the third quartile: three quarters lie below it.",
    "IQR, the interquartile range: what the middle half spans.",
    "s, the standard deviation: a typical distance from the mean.",
    "The variance, the square of s.",
    "Range: the greatest value minus the least.",
    "s, corrected for the grouping (help page 7)."};
  RETURN rwT(rwJ);
END;

// And the rule by which the table gives it.
dscRowR(rrJ)
BEGIN
  LOCAL rrT;
  rrT := {"Here: the counts of the classes, added up.",
    "Here: every value is put at its class's mark.",
    "Here: the values of a class are spread evenly over it.",
    "Here: in the fullest class, nearer its larger neighbor.",
    "Here: the values of a class are spread evenly over it.",
    "Here: the values of a class are spread evenly over it.",
    "Here: Q3 minus Q1, from the two rows above.",
    "Here: every value is put at its class's mark.",
    "Here: every value is put at its class's mark.",
    "Here: only where the classes begin and end is known.",
    "Here: the class width squared, over 12, is taken off the variance."};
  RETURN rrT(rrJ);
END;

// Page 4: the statistics from the table beside those from the raw
''')
# ---- taps that pick something
r('      dscPk := tpJ; dscNote := dscClassNote(tpJ);\n    END;\n    RETURN 0;', '      dscPk := tpJ; dscNote := dscClassNote(tpJ);\n      RETURN 1;\n    END;\n    RETURN 0;')
r('IF tpJ >= 1 AND tpJ <= dscK THEN dscPk := tpJ; dscNote := dscClassNote(tpJ); END;', 'IF tpJ >= 1 AND tpJ <= dscK THEN dscPk := tpJ; dscNote := dscClassNote(tpJ); RETURN 1; END;')
r('IF tpJ == dscSP THEN dscWork(tpJ); ELSE dscSP := tpJ; END;', 'IF tpJ == dscSP THEN dscWork(tpJ); ELSE dscSP := tpJ; END;\n    RETURN 1;')
r('''dscWork(wkI)
BEGIN
''', '''dscWork(wkI)
BEGIN
  IF wkI <> 1 AND wkI <> 7 AND wkI < 10 THEN dscBusy("Working it out ..."); END;
''')
r('  dscSetRaw(mlL, "List " + mlS, "value", "values", 4);', '  IF SIZE(mlL) > 200 THEN dscBusy("Counting " + dscI(SIZE(mlL)) + " values ..."); END;\n  dscSetRaw(mlL, "List " + mlS, "value", "values", 4);')
r('dscRossi(roI)\nBEGIN\n', 'dscRossi(roI)\nBEGIN\n  dscBusy("Counting the men ...");\n')
r('''  dscTX := -1; dscTY := -1; dscNote := ""; dscView := 1;
''', '''  dscTX := -1; dscTY := -1; dscNote := ""; dscView := 1;
  dscOX := {}; dscOY := {};
''')
# ---- the classes form
S.cut('  cfA := dscL1; cfW := dscW;\n', '  // each refusal is a sentence that says why', '''  cfA := dscL1; cfW := dscW;
  // beta ver03: the help lines give the limits, and after a refusal the form
  // comes back with what was typed
  cfH := "From " + dscV(dscWMin()) + " to " + dscV(dscWMax());
  cfH1 := "Must hold the least value, " + dscV(dscMin);
  IF dscU > 0 AND dscU <> 1 THEN cfH := cfH + ", in steps of " + dscV(dscU); END;
  IF dscU == 1 THEN cfH := cfH + ", a whole number"; END;
  IF dscTW(cfH) > 250 THEN cfH := "40 classes at most"; END;
  IF dscTW(cfH1) > 250 THEN cfH1 := "Must hold the least value"; END;
  cfGo := 1;
  WHILE cfGo == 1 DO
  IF dscU > 0 THEN
    cfOK := INPUT({{cfA,[0]},{cfW,[0]}}, "The classes", {"First limit:", "Width:"}, {cfH1, cfH});
  ELSE
    cfOK := INPUT({{cfA,[0]},{cfW,[0]}}, "The classes", {"First start:", "Width:"}, {cfH1, cfH});
  END;
  dscAfter();
  IF cfOK <> 1 THEN RETURN 0; END;
''')
r('  LOCAL cfS2;\n', '  LOCAL cfS2, cfH, cfH1, cfGo;\n')
r('''    IF cfS2 <> "" THEN MSGBOX(cfS2); dscAfter(); END;
    RETURN 0;
  END;
''', '''    IF cfS2 <> "" THEN MSGBOX(cfS2); dscAfter(); END;
  ELSE
    cfGo := 0;
  END;
  END;
''')
r('"The width must be above 0, so the classes were not changed."', '"The width must be above 0 (" + dscV(dscWMin()) + " or more here), so the classes were not changed."')
S.cut('  pfOK := INPUT({{pfP', '  dscOP := pfP; dscView := 3;', '''  pfOK := 0;
  WHILE pfOK == 0 DO
    IF INPUT({{pfP,[0]}}, "A percent for the ogive", {"Percent:"}, {"A whole number from 1 to 99"}) <> 1 THEN dscAfter(); RETURN 0; END;
    dscAfter();
    IF pfP < 1 OR pfP > 99 OR FP(pfP) <> 0 THEN
      MSGBOX("The percent is a whole number from 1 to 99, so the marker was not moved.");
      dscAfter();
    ELSE
      pfOK := 1;
    END;
  END;
''')
# ---- help
r('dscI(hkP) + "/8: "', 'dscI(hkP) + "/9: "')
r('dscI(hkP) + "/8, tap or key = next page, Esc = back"', 'dscI(hkP) + "/9, tap or key = next page, Esc = back"')
r('// HELP: eight pages, from the Menu', '// HELP: nine pages, from the Menu')
r('''    dscLn("Tap a row of the statistics twice, or press Enter, to see", 149, dscGRN);
    dscLn("it worked out from the table, number by number.", 162, dscGRN);
''', '''    dscLn("s, the standard deviation, is a typical distance from the", 147, dscBLK);
    dscLn("mean. Q1 and Q3, the quartiles, have a quarter and three", 160, dscBLK);
    dscLn("quarters of the values below them. IQR, the interquartile", 173, dscBLK);
    dscLn("range, is Q3 " + dscMn + " Q1: the middle half of the values spans it.", 186, dscBLK);
    dscLn("Tap a row twice, or press Enter, to see it worked out.", 204, dscGRN);
''')
r('''  RETURN dscPgEnd(dscI(hkP)''', '''  IF hkP == 9 THEN
    dscPage(hkT + "Limits and sources", dscGRAY, dscWHT);
    dscLn("40 classes at most, so that they can be told apart. A list", 30, dscBLK);
    dscLn("holds up to 10,000 values, and a long one takes a while: the", 43, dscBLK);
    dscLn("calculator needs some seconds for every 1,000 values.", 56, dscBLK);
    dscLn("In your own table: 2 to 40 classes, and counts to 100,000.", 69, dscBLK);
    dscLn("The class rule is a starting point, not a law. Sturges", 87, dscMAG);
    dscLn("had bell-shaped data in mind. Try other widths, and trust", 100, dscMAG);
    dscLn("what shows up with most of them.", 113, dscMAG);
    dscLn("Sturges HA (1926), The choice of a class interval, J Am Stat", 131, dscBLUE);
    dscLn("Assoc 21, 65-66. Sheppard WF (1898), on corrections for", 144, dscBLUE);
    dscLn("grouping, Proc London Math Soc 29. Rossi PH, Berk RA,", 157, dscBLUE);
    dscLn("Lenihan KJ (1980), Money, Work, and Crime.", 170, dscBLUE);
    dscLn("Version beta ver03, December 2026. Roger D. Metcalf.", 188, dscGRAY);
  END;
  RETURN dscPgEnd(dscI(hkP)''')
r('"A percent for the ogive", "Help", "Quit"}', '"A percent for the ogive", "Help for this page", "Help from page 1", "Quit"}')
r('  IF muI == 4 THEN dscHelp(1, 8); END;\n  IF muI == 5 THEN RETURN 0; END;', '  // beta ver03: at the page of the view: 3 the table, 4 the histogram, 5 the\n  // ogive, 6 the statistics\n  IF muI == 4 THEN dscHelp(dscView + 2, 9); END;\n  IF muI == 5 THEN dscHelp(1, 9); END;\n  IF muI == 6 THEN RETURN 0; END;')
r('dscLn("ogive, Help and Quit.  Esc leaves DescribeLab.", 196, dscGRN);', 'dscLn("ogive, Help and Quit.  Esc leaves DescribeLab.", 196, dscGRN);')
# ---- the opening page
S.cut('  TEXTOUT_P("Grouped data: tables', '  BLIT_P(G0, 0, 0, G1);', '''  TEXTOUT_P("Grouped data: tables, histograms and ogives", G1, 14, 36, 1, dscBLK, 292);
  TEXTOUT_P("Reports often give only a table: 121 men aged 18 to 20, 114", G1, 14, 56, 1, dscBLK, 292);
  TEXTOUT_P("aged 21 to 23, and so on. This program makes such a table,", G1, 14, 69, 1, dscBLK, 292);
  TEXTOUT_P("draws it, and finds the mean and the rest from it alone.", G1, 14, 82, 1, dscBLK, 292);
  TEXTOUT_P("Beside each answer stands the true one, from the values", G1, 14, 100, 1, dscMAG, 292);
  TEXTOUT_P("themselves, so you can see what the grouping changes.", G1, 14, 113, 1, dscMAG, 292);
  TEXTOUT_P("What to do: press Histo, then + a few times, and watch the", G1, 14, 133, 1, dscGRN, 292);
  TEXTOUT_P("shape change. Then press Stats and tap a row twice to see", G1, 14, 146, 1, dscGRN, 292);
  TEXTOUT_P("how its number is found.", G1, 14, 159, 1, dscGRN, 292);
  TEXTOUT_P("The ages are those of 432 men released from prison.", G1, 14, 179, 1, dscGRAY, 292);
  TEXTOUT_P("Any key or tap = start", G1, 14, 208, 2, dscFOOT, 292);
''')
r('"beta ver02", G1, 244', '"beta ver03", G1, 244')
# ---- the main loop
r('  LOCAL mnY;\n  HSep', '  LOCAL mnY, mnNew;\n  HSep')
r('''  mnGo := 1;
  WHILE mnGo''', '''  mnGo := 1; mnNew := 1;
  WHILE mnGo''')
r('''    dscDraw();
    dscNote := "";                     // a note lasts one frame
''', '''    // beta ver03: a key or a tap without a job draws nothing
    IF mnNew == 1 THEN dscDraw(); END;
    mnNew := 1;
    dscNote := "";                     // a note lasts one frame
''')
r('          dscDragOg(mnX, mnY);         // a finger on the ogive', '          dscDragOg(mnX, mnY); mnNew := 0;   // a finger on the ogive: drawn there')
r('          dscTap(mnX, mnY);\n', '          mnNew := dscTap(mnX, mnY);\n')
r('      IF mnK == 12 THEN dscUpDown(1); END;                   // Down\n', '      IF mnK == 12 THEN dscUpDown(1); END;                   // Down\n      IF POS({4, 30, 50, 45, 7, 8, 2, 12}, mnK) == 0 THEN mnNew := 0; END;\n')
S.save()
META = dict(changed=[
 ('Each row of the statistics says what it is,', 'and by which rule the table gives it: "s, the standard deviation: a typical distance from the mean." "Here: every value is put at its class\'s mark." Until now no screen and no help page said what s and IQR stand for.'),
 ('The red marker follows the finger.', 'The gray steps behind the ogive were counted again for 276 columns at every move, about 2.7 s on a G1. They are counted once for each set of classes.'),
 ('The mode is no longer said to come from an even spread.', 'The note under the statistics put it with the median and the quartiles; it leans to the larger neighbor of the fullest class.'),
 ('A box says so while the program works,', 'for example "Counting 5,000 values ...", where the old page stood still for a quarter of a minute.'),
 ('The form of the classes shows its limits,', '"From 1 to 270, a whole number", and both forms come back with what was typed when a number is refused.'),
 ('Help opens at the page of the view,', 'and has a ninth page with the limits and the sources. The menu has "Help from page 1" too.'),
 ('The opening page says what to do first,', 'with an example from the data that comes with the program.'),
 ('A key or a tap without a job draws nothing.', 'It drew the page again.')],
 fixed=[('Every move of the red marker took seconds', 'The same steps were counted again for each picture'),
  ('A sentence gave the wrong rule for the mode', 'One sentence was written for four statistics'),
  ('s and IQR were explained nowhere', 'They were taken as known'),
  ('A long list stood still without a word', 'It had been tried with the 432 men only')],
 steps=['The opening page: every line is whole. Then the table of ages.', 'Ogive: drag a finger up and down. The red marker follows without a long stop, and the gray steps are there.', 'Stats: press Down through all eleven rows; the two lines under the table change, and none is cut.', 'On the row of the median press Enter: "Working it out ..." shows, then its work.', 'Menu, Classes: the help line says "From 1 to 270, a whole number". Type 15 and 271: refused, and the form comes back with 271.', 'Data, My list, with 1,000 numbers or more in C1: "Counting ... values ..."', 'In Ogive: Menu, Help for this page: page 5 of 9. Then on to page 9: every line is whole.', 'In Histo tap beside the chart: nothing is drawn.'],
 choices=[('The first classes follow Sturges\' rule', 'help pages 2 and 9 say that it is a starting point'), ('A mode with a tie is called "tie" and not worked out on page 4', 'its work page says why'), ('40 classes at most', 'the form, its refusal and help page 9 say so')],
 limits='How long the ogive takes was worked out from the number of steps, not measured. Urroz (2000), Sturges (1926) and Sheppard (1898) were not opened again.',
 book=['The lines under the statistics changed.', 'Help has nine pages, not eight, and the menu has two lines for it.', 'A picture of the statistics, the menu or the help needs a new capture.'],
 same='No count, boundary, statistic or percentile changed.')
