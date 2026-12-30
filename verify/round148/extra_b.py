"""extra_b.py: round 148, a line of instruction on a main screen that had none (what can be dragged, and which key opens the menu)."""
X = {}
X['BiNorm3D'] = [('''    TEXTOUT_P("11" + CHAR(215) + "11 while dragging", G1, 4, 34, 1, bnGRAY, 120);
  END;''', '''    TEXTOUT_P("11" + CHAR(215) + "11 while dragging", G1, 4, 34, 1, bnGRAY, 120);
  ELSE
    TEXTOUT_P("Drag the picture to turn it.", G1, 4, 34, 1, bnFOOT, 122);
  END;''')]
X['TDist3D'] = [('''      TEXTOUT_P("13" + tdTimes + "6 while dragging", G1, 4, 15, 1, tdGRAY, 166);
    END;''', '''      TEXTOUT_P("13" + tdTimes + "6 while dragging", G1, 4, 15, 1, tdGRAY, 166);
    ELSE
      TEXTOUT_P("Drag the picture to turn it.", G1, 4, 15, 1, tdFOOT, 166);
    END;''')]
X['SampDist'] = [('''  // where the help is, in the empty corner of the plot, above the curve
  TEXTOUT_P("Press Enter for more.", G1, 214, 21, 1, RGB(30,144,255));''', '''  // what to do, in the empty corner of the plot, above the curve
  TEXTOUT_P("Press Enter for the menu.", G1, 198, 21, 1, RGB(30,144,255));
  TEXTOUT_P(IFTE(tailK >= 3, "Drag either red line.", "Drag the red line."), G1, 223, 33, 1, RGB(30,144,255));''')]
X['SampDist'] += [('''  IF cuY < 33 AND cuI + 6*SIZE(cuL) > 210 THEN cuY := 33; END;      // beta ver03: clear of "Enter = more, help"''',
                   '''  IF cuY < 45 AND cuI + 6*SIZE(cuL) > 195 THEN cuY := 45; END;      // clear of the two lines at the right of the top''')]
X['HotSpotLab'] = [('''  TEXTOUT_P("Tap Many to see what", G1, 158, 156, 1, jzBLUE, 158);
  TEXTOUT_P("random scatter can do.", G1, 158, 169, 1, jzBLUE, 158);''', '''  TEXTOUT_P("Drag the slider to make", G1, 158, 151, 1, jzBLUE, 158);
  TEXTOUT_P("hot spots.  Tap Many to see", G1, 158, 162, 1, jzBLUE, 158);
  TEXTOUT_P("what random scatter does.", G1, 158, 173, 1, jzBLUE, 158);''')]
# the instruction stands at the right of the title, where the title leaves room for it
X['IDLab'] = [('''  TEXTOUT_P(idTitle() + ": " + STRING(idKu, 2, 0) + " of " + STRING(idNk, 2, 0) + " in use", G1, 6, 2, 2, idBLUE, 308);
''', '''  drS := idTitle() + ": " + STRING(idKu, 2, 0) + " of " + STRING(idNk, 2, 0) + " in use";
  TEXTOUT_P(drS, G1, 6, 2, 2, idBLUE, 308);
  // round 148: what to tap, where the title leaves room (font 2 is about 1.2 times as wide as font 1)
  IF 1.2 * idTW(drS) < 200 THEN TEXTOUT_P("Tap a row to read it.", G1, 220, 4, 1, idFOOT, 98); END;
''')]
X['MetaLab'] = [('''  TEXTOUT_P(drS, G1, 6, 2, 2, mqBLUE, 308);
  // ---- the axis: every study's CI''', '''  TEXTOUT_P(drS, G1, 6, 2, 2, mqBLUE, 308);
  // round 148: what to tap, where the title leaves room (font 2 is about 1.2 times as wide as font 1)
  IF 1.2 * mqTW(drS) < 194 THEN TEXTOUT_P("Tap a study to read it.", G1, 214, 4, 1, mqFOOT, 104); END;
  // ---- the axis: every study's CI''')]
# ErrorRate: two things can be dragged and nothing said so; the first picture says it, in the place of the line on the rule of 3
X['ErrorRate'] = [('LOCAL erlKT, erlKB, erlTX, erlTY, erlSKP;', 'LOCAL erlKT, erlKB, erlTX, erlTY, erlSKP, erlHnt;'),
 ('''  TEXTOUT_P(erlCm(txS), G1, 2, 205, 1, erlGRN, 316);''', '''  IF erlHnt == 1 THEN
    TEXTOUT_P("Drag on the plot to change the rate.  Drag on the scale n to change n.", G1, 2, 205, 1, erlFOOT, 316);
  ELSE
    TEXTOUT_P(erlCm(txS), G1, 2, 205, 1, erlGRN, 316);
  END;'''),
 ('    IF lpD == 1 THEN erlDrawMain(1); END;\n    lpD := 0;', '    IF lpD == 1 THEN erlDrawMain(1); erlHnt := 0; END;      // the first picture alone has the line on what to drag\n    lpD := 0;'),
 ('''  erlSKP := 1;
  // the defaults are the lesson''', '''  erlSKP := 1; erlHnt := 1;
  // the defaults are the lesson''')]
# Norm3: "Enter: menu" becomes a sentence at the right of the title; a long title leaves it its old place
X['Norm3'] = [('''    IF n3Off > (xmax - xmin)/10 AND 4 + 6*DIM(n3Tt) <= 232 THEN
      TEXTOUT_P("0 = fit window", G1, 236, 1, 1, cOrg);
    END;''', '''    IF 4 + 6*DIM(n3Tt) <= 196 THEN
      IF n3Off > (xmax - xmin)/10 THEN
        TEXTOUT_P("Press 0 to fit the plot.", G1, 218, 1, 1, cOrg);
      ELSE
        TEXTOUT_P("Press Enter for the menu.", G1, 202, 1, 1, cGy);   // Help is in that menu
      END;
    END;'''), ('''    TEXTOUT_P("Enter: menu", G1, 263, 23, 1, cGy);   // beta ver03: Help is in that menu
''', '')]
U = 'smpUnder('
X['SampleLab'] = [
 ('''// The two lines under a page, then the note (green) if there is one.
smpUnder(unA, unB)
BEGIN''', '''// The two lines under a page, then the note (green) if there is one,
// and if there is none what to tap (unC, blue; round 148).
smpUnder(unA, unB, unC)
BEGIN'''),
 ('''  IF DIM(smpNote) > 0 THEN TEXTOUT_P(smpNote, G1, 6, 206, 1, smpGRN, 308); END;
END;''', '''  IF DIM(smpNote) > 0 THEN
    TEXTOUT_P(smpNote, G1, 6, 206, 1, smpGRN, 308);
  ELSE
    TEXTOUT_P(unC, G1, 6, 206, 1, smpBLUE, 308);
  END;
END;'''),
 ('''"Each unit's probability of being in it: " + smpI(smpNs) + "/" + smpI(smpN) + " = " + smpGs(smpNs / smpN) + ".");''',
  '''"Each unit's probability of being in it: " + smpI(smpNs) + "/" + smpI(smpN) + " = " + smpGs(smpNs / smpN) + ".",
             IFTE(smpGBand == 1, "Tap Draw for a new sample.  Tap a row to read it.", "Tap Draw for a new sample.  Tap a square to read it."));'''),
 ('''             "at random, and less and less, for their size, as samples add up.");''', '''             "at random, and less and less, for their size, as samples add up.",
             "Tap " + smpTm + "100 for 100 more samples.  Tap " + IFTE(smpGBand == 1, "a row", "a square") + " to read it.");'''),
 ('''             "so its two groups were as alike as random assignment makes them.");''', '''             "so its two groups were as alike as random assignment makes them.",
             "Tap " + smpTm + "100 for 100 more re-runs.  Tap View to see the men.");'''),
 ('''             "were alike before the aid began, in age and in prior convictions.");''', '''             "were alike before the aid began, in age and in prior convictions.",
             "Tap Draw to assign the men again.  Tap a square to read it.");'''),
 ('''           "differ only at random, in age, in health and in all else.");''', '''           "differ only at random, in age, in health and in all else.",
           "Tap Draw to assign them again.  Tap a square to read it.");'''),
 ('''             "town's mean.  Off by: where they center (bias).  SD: their spread.");''', '''             "town's mean.  Off by: where they center (bias).  SD: their spread.",
             "Tap " + smpTm + "100 for 100 more samples.  Tap a row to read it.");'''),
 ('''  smpUnder(smpHD(2 * smpHM - 1), smpHD(2 * smpHM));''', '''  smpUnder(smpHD(2 * smpHM - 1), smpHD(2 * smpHM), "Tap Draw for a new sample.  Tap a home to read it.");'''),
 ('''           smpXB + " and s: this sample's mean and SD.  " + smpMu + " and " + smpSg + ": the model's.");''',
  '''           smpXB + " and s: this sample's mean and SD.  " + smpMu + " and " + smpSg + ": the model's.",
           "Tap Draw for a new sample.  Tap a bar to read it.");'''),
]
del U
# Roulette: the place of the last numbers is empty before the first spin, and nothing said how to begin
X['Roulette'] = [('''  IF SIZE(rwHist) > 0 THEN TEXTOUT_P("The last numbers, the newest at the left.", G1, 6, 205, 1, rwGRAY, 308); END;''',
                  '''  IF SIZE(rwHist) > 0 THEN
    TEXTOUT_P("The last numbers, the newest at the left.", G1, 6, 205, 1, rwGRAY, 308);
  ELSE
    TEXTOUT_P("Tap Bet to choose a bet, and then tap Spin.", G1, 6, 205, 1, rwGRAY, 308);
  END;''')]
