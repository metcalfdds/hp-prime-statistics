"""fix_BayesLab.py: builds BayesLab beta ver03 from beta ver02 (round 112)"""
from pk import *
S = Prg('BayesLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 112: THE FOUR-POINT STANDARD.  A sentence under every chart says what the picture
//   means.  A curve that is narrower than the steps between its 65 points is drawn to its full height (the posterior
//   could be drawn at a tenth of it).  The legend says when the data's curve lies under the posterior.  The z-test
//   stands in the same order as the two probabilities above it.  Refusals name the smallest SD that is taken, and the
//   marker's form names the chart's two ends.  One more case is drawn in half the time.  Help on this screen; pages
//   for the two proportions, the words, and the limits and sources.
''')
r('LOCAL byLvN;\n', 'LOCAL byLvN, byLX, byL1, byLK, byPK;\n// beta ver03: byLX, byL1: LN(x) and LN(1 - x) at the 65 points of the window\n// byLK; byPK: what the kept prior curve was worked out for.\n\nbyHelp();        // beta ver03: its text stands below, and three pages call it\n')
r('  byNote := ""; byNot2 := "";\n  byQA := 1;', '  byNote := ""; byNot2 := "";\n  byLX := {}; byL1 := {}; byLK := {2, 2}; byPK := "";\n  byQA := 1;')
# ---- the curves
S.cut('byBetaCv(bcS, bcA, bcB)\nBEGIN', '\n// ', '''byBetaCv(bcS, bcA, bcB)
BEGIN
  LOCAL bcI, bcM, bcD, bcO, bcK, bcL;
  // beta ver03: LN(x) and LN(1 - x) are kept while the window stands; the
  // exponent of all 65 points is then one line of list arithmetic
  IF byLK(1) <> byX0 OR byLK(2) <> byX1 THEN
    bcM := (byX1 - byX0) / 64;
    byLX := MAKELIST(LN(MAX(1E-300, byX0 + bcM * bcI)), bcI, 0, 64, 1);
    byL1 := MAKELIST(LN(MAX(1E-300, 1 - byX0 - bcM * bcI)), bcI, 0, 64, 1);
    byLK := {byX0, byX1};
  END;
  bcM := bcA / (bcA + bcB);
  bcD := FISHER(2 * bcA, 2 * bcB, 1) * (bcA + bcB) ^ 2 / (bcA * bcB);
  bcK := LN(bcD) - (bcA - 1) * LN(bcM) - (bcB - 1) * LN(1 - bcM);
  bcO := (bcS - 1) * 65;
  bcL := (bcA - 1) * byLX + (bcB - 1) * byL1;
  FOR bcI FROM 1 TO 65 DO
    byCY(bcO + bcI) := EXP(MAX(-1000, MIN(1000, bcL(bcI) + bcK)));
  END;
  // the ends of the scale: 0, a finite height, or no end to the height
  IF byX0 <= 0 THEN
    byCY(bcO + 1) := IFTE(bcA > 1, 0, 1E99);
    IF bcA == 1 THEN byCY(bcO + 1) := EXP(bcK); END;
  END;
  IF byX1 >= 1 THEN
    byCY(bcO + 65) := IFTE(bcB > 1, 0, 1E99);
    IF bcB == 1 THEN byCY(bcO + 65) := EXP(bcK); END;
  END;
  IF bcA > 1 AND bcB > 1 THEN
    bcM := (bcA - 1) / (bcA + bcB - 2);
    byPeak(bcO, bcM, EXP(MIN(1000, (bcA - 1) * LN(bcM) + (bcB - 1) * LN(1 - bcM) + bcK)));
  END;
  byUse(bcS) := 1;
END;
''')
i = S.t.index('byBetaCv(bcS, bcA, bcB)\nBEGIN'); j = S.t.rindex('\n\n', 0, i)
S.t = S.t[:j] + '''

// beta ver03: a curve narrower than the steps between the points can fall
// between them; the point nearest its top then gets the height of the top.
byPeak(pkO, pkX, pkH)
BEGIN
  LOCAL pkI;
  IF pkX < byX0 OR pkX > byX1 THEN RETURN 0; END;
  pkI := pkO + 1 + ROUND((pkX - byX0) / (byX1 - byX0) * 64, 0);
  byCY(pkI) := MAX(byCY(pkI), pkH);
  RETURN 1;
END;
''' + S.t[j + 1:]
r('  byUse(nvS) := 1;\n', '  byPeak(nvO, nvM, 1 / (nvD * 2.50662827463));\n  byUse(nvS) := 1;\n')
r('    byBetaCv(1, byA0, byB0);\n', '''    // beta ver03: the prior's curve is kept while its window stands
    byUse(1) := 1;
    buV := byBetaS(byA0, byB0) + STRING(byX0, 2, 11) + " " + STRING(byX1, 2, 11);
    IF buV <> byPK THEN byBetaCv(1, byA0, byB0); byPK := buV; END;
''')
r('  IF byMode == 2 THEN\n    IF byFlat == 0 THEN byNormCv(1,', '  IF byMode == 2 THEN\n    byPK := "";\n    IF byFlat == 0 THEN byNormCv(1,')
# ---- the picture, faster: each curve's pixels are worked out once
r("""    FOR stX FROM stA TO stB DO
      stY := byCvY(byCvAt(3, byXV(stX)));
      IF stY < byPB - 1 THEN""", """    stQ := MAKELIST(byPB - MIN(byCY(130 + stI), byYM) / byYM * (byPB - byPT), stI, 1, 65, 1);
    FOR stX FROM stA TO stB DO
      stV := (stX - byPL) / (byPR - byPL) * 64;
      stI := MIN(63, IP(stV));
      stY := MAX(byPT + 1, IP(stQ(stI + 1) + (stV - stI) * (stQ(stI + 2) - stQ(stI + 1)) + 0.5));
      IF stY < byPB - 1 THEN""")
S.cut('      stQ := (stK - 1) * 65;\n      FOR stI FROM 1 TO 64 DO', '    END;\n  END;\n  // ---- the posterior', """      stV := (stK - 1) * 65;
      stQ := MAKELIST(MAX(byPT + 1, MIN(byPB - 1, IP(byPB - MIN(byCY(stV + stI), byYM) / byYM * (byPB - byPT) + 0.5))), stI, 1, 65, 1);
      stA := byPL;
      FOR stI FROM 1 TO 64 DO
        stB := IP(byPL + (byPR - byPL) * stI / 64 + 0.5);
        LINE_P(G2, stA, stQ(stI), stB, stQ(stI + 1), stC);
        IF stK > 1 THEN LINE_P(G2, stA, stQ(stI) + 1, stB, stQ(stI + 1) + 1, stC); END;
        stA := stB;
      END;
""")
# ---- the legend, the sentence
r('      TEXTOUT_P("data alone", G2, 162, 28, 1, byGRN, 56);\n', '''      // beta ver03: a flat prior leaves the data's curve under the blue one
      IF (byMode == 1 AND byA0 == 1 AND byB0 == 1) OR (byMode == 2 AND byFlat == 1) THEN
        TEXTOUT_P("data = posterior", G2, 162, 28, 1, byGRN, 150);
      ELSE
        TEXTOUT_P("data alone", G2, 162, 28, 1, byGRN, 56);
      END;
''')
r('    RECT_P(G2, 222, 30, 228, 36, byBLUE);\n    IF byMode == 1 AND byN1 == 0', '    IF (byMode == 1 AND byA0 == 1 AND byB0 == 1 AND byN1 > 0) OR (byMode == 2 AND byFlat == 1) THEN\n      RECT_P(G2, 248, 30, 254, 36, byBLUE); TEXTOUT_P("(one curve)", G2, 258, 28, 1, byBLUE, 60);\n    ELSE\n      RECT_P(G2, 222, 30, 228, 36, byBLUE); TEXTOUT_P("posterior", G2, 232, 28, 1, byBLUE, 80);\n    END;\n    IF byMode == 1 AND byN1 == 0')
r('    END;\n    TEXTOUT_P("posterior", G2, 232, 28, 1, byBLUE, 80);\n', '    END;\n')
S.cut('    IF byMode == 1 THEN\n      TEXTOUT_P("Drag the red marker.  The Up"', '  BLIT_P(G0, 0, 0, G1);\n  DRAWMENU({"Prior"', '''    bySay();
  END;
''')
r('byDraw()\nBEGIN\n', '''// beta ver03: what the picture means, in a sentence.
bySay()
BEGIN
  LOCAL syA, syB, syP;
  syA := ""; syB := "";
  IF byMode == 1 THEN
    IF byN1 == 0 THEN
      syA := "No data: blue is the prior."; syB := "Tap + Success or + Failure.";
    ELSE
      syA := "With " + byLvN(byLv) + " probability p lies"; syB := "from " + byIv2(byCLo, byCHi) + " (shaded).";
    END;
  END;
  IF byMode == 2 THEN syA := "With " + byLvN(byLv) + " probability μ lies from"; syB := byMIv(byCLo, byCHi) + " (shaded)."; END;
  IF byMode == 3 THEN
    IF byN1 == 0 AND byN2 == 0 THEN
      syA := "No data yet: press Data and"; syB := "type the two groups.";
    ELSE
      syP := MAX(byLt, byGt);
      syA := "Probability " + byP(syP) + " that"; syB := "p₁ is " + IFTE(byLt >= byGt, "smaller", "larger") + " than p₂.";
      IF byN1 == 0 THEN syB := syB + "  No data in 1."; END;
      IF byN2 == 0 THEN syB := syB + "  No data in 2."; END;
    END;
  END;
  TEXTOUT_P(syA, G1, 6, 193, 1, byBLK, 198);
  TEXTOUT_P(syB, G1, 6, 205, 1, byBLK, 198);
END;

byDraw()
BEGIN
''')
i = S.t.index('byIv(ivA, ivB)\nBEGIN'); j = S.t.rindex('\n\n', 0, i)
S.t = S.t[:j] + '''

// beta ver03: an interval in two decimals, or in as many as it needs, for a
// sentence: "0.39 to 0.89".
byIv2(iwA, iwB)
BEGIN
  LOCAL iwD;
  iwD := 2;
  WHILE iwD < 6 AND (ROUND(iwB, iwD) - ROUND(iwA, iwD) < 0.05 / 10 ^ (iwD - 2) OR ROUND(iwA, iwD) <= 0 OR ROUND(iwB, iwD) >= 1) DO iwD := iwD + 1; END;
  RETURN byQ(iwA, iwD) + " to " + byQ(iwB, iwD);
END;
''' + S.t[j + 1:]
# ---- every number
r('      byLn("z = " + byF(shZ, 3) + ";  P(Z < z) " + byPE(shA) + ",  P(Z > z) " + byPE(shB), 142, byBLK);\n', '''      // beta ver03: in the order of the two probabilities above
      byLn("z = " + byF(shZ, 3) + ":  P(Z > z) " + byPE(shB) + ",  P(Z < z) " + byPE(shA), 142, byBLK);
      byLn("A small P(Z " + IFTE(shZ < 0, "< z) also points to p₁ < p₂.", "> z) also points to p₁ > p₂."), 155, byBLK);
''')
r('  byPgEnd("tap or key = back to the chart");\n  RETURN 0;\n', '  IF byPgEnd("Enter = what these numbers are, tap or any key = back") == 30 THEN byHelp(6 + byMode); END;\n  RETURN 0;\n')
# ---- the forms
r('byT(prA) + " for the calculator\'s 12 digits, so nothing was changed.");', 'byT(prA) + " for the calculator\'s 12 digits: at least " + byT(ABS(prA) / 100000) + ". Nothing was changed.");')
r('byT(dtA) + " for the calculator\'s 12 digits, so nothing was changed.");', 'byT(dtA) + " for the calculator\'s 12 digits: at least " + byT(ABS(dtA) / 100000) + ". Nothing was changed.");')
r('{"A value of the mean that the chart shows"}', '{"From " + byF(byX0, byMd) + " to " + byF(byX1, byMd) + ", the chart\'s two ends"}')
r('{"A value of p that the chart shows"}', '{"From " + byF(byX0, byMd) + " to " + byF(byX1, byMd) + ", the chart\'s two ends"}')
r('"How unsure you are: from 0.0001 to 1,000"', '"0.0001 to 1,000, and at least mean/100,000"')
r('"The known standard deviation: 0.0001 to 1,000"', '"0.0001 to 1,000, and at least mean/100,000"')
# ---- keys: a key without a job draws nothing
r('''  mnGo := 1;
  WHILE mnGo == 1 DO
''', '''  mnGo := 1; mnV := 1;                 // mnV = 1: draw again
  WHILE mnGo == 1 DO
''')
r('    byDraw();\n    byNote := ""; byNot2 := "";        // a note lasts one frame\n', '    IF mnV == 1 THEN byDraw(); END;\n    mnV := 0;\n    byNote := ""; byNot2 := "";        // a note lasts one frame\n')
r('      IF mnK == 7 THEN byArrow(-1); END;                     // Left\n      IF mnK == 8 THEN byArrow(1); END;                      // Right\n', '      IF mnK == 7 THEN mnV := byArrow(-1); END;              // Left\n      IF mnK == 8 THEN mnV := byArrow(1); END;               // Right\n')
r('    IF mnAct == 1 THEN byPrior(); END;\n', '    IF mnAct > 0 THEN mnV := 1; END;\n    IF mnAct == 1 THEN byPrior(); END;\n')
r('IF mnX >= 204 AND mnY >= 38 AND mnY <= 212 THEN byTypeMk(); END;', 'IF mnX >= 204 AND mnY >= 38 AND mnY <= 212 THEN byTypeMk(); mnV := 1; END;')
# ---- the menu, the opening page
r('"Load an example", "Help", "Quit"});', '"Load an example", "Help on this screen", "Help, from page 1", "Quit"});')
r('  IF muI == 7 THEN byHelp(); END;\n  IF muI == 8 THEN RETURN 0; END;', '  IF muI == 7 THEN byHelp(IFTE(byMode == 1, 2, 3 + byMode)); END;\n  IF muI == 8 THEN byHelp(1); END;\n  IF muI == 9 THEN RETURN 0; END;')
r('"beta ver02", G1, 244', '"beta ver03", G1, 244')
r('Enter: the menu, with examples and six pages of help.', 'Enter: the menu, with examples and ten pages of help.')
r('  TEXTOUT_P("Any key or tap to begin"', '  TEXTOUT_P("First: tap + Success seven times and + Failure three times.", G1, 14, 188, 1, byRED, 296);\n  TEXTOUT_P("Any key or tap to begin"')
# ---- help
S.cut('byHelp()\nBEGIN', '\nbyMenu()', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'by_help.txt'), encoding='utf-8').read())
S.save()
META = dict(changed=[
 ('A sentence under every chart says what the picture means:', '"With 95% probability p lies from 0.39 to 0.89 (shaded).", "Probability 0.9750 that p₁ is smaller than p₂."'),
 ('Narrow curves reach their full height.', 'With a prior of 100 (SD 0.5) and 100 scores that average 150, the posterior was drawn at a fourteenth of its height, because it fell between two of the 65 points of the curve. The numbers beside the chart were right.'),
 ('The legend says when two curves are one.', 'With a flat prior the data\'s curve lies exactly under the posterior, and the green curve that the help promised was never seen.'),
 ('The z-test stands in the order of the two probabilities above it,', 'with a line that says what a small P(Z < z) means. It seemed to contradict them.'),
 ('Two proportions without data', 'says "No data yet: press Data and type the two groups." and names a group that has no data.'),
 ('Refusals and forms name the limits that hold.', 'An SD that is too small beside its mean is refused with the smallest one that is taken. The marker\'s form names the two ends of the chart.'),
 ('One more case is drawn in half the time,', 'about 0.6 s on a G1 where it was 1.2 s. A key without a job draws nothing.'),
 ('Ten help pages.', 'New: a mean, two proportions, one page for each "Every number" page, and the limits and sources. The menu has "Help on this screen", and Enter on an "Every number" page explains its numbers.')],
 fixed=[('Narrow curves were drawn far too low', 'A curve is drawn from 65 points, and its top can fall between two of them'),
  ('Help said that each added case makes the curve narrower', 'True over many cases, but one surprising case makes it wider'),
  ('The green curve was missing with a flat prior and nothing said why', 'It lies exactly under the blue one'),
  ('P(Z < z) stood under P(p₁ < p₂), which means the opposite', 'The two lines were written apart from each other'),
  ('An SD inside the stated range was refused without the limit', 'The message named the reason and not the number')],
 steps=['The opening page: every line is whole.', '+ Success seven times, + Failure three times: 0.3903 to 0.8907 at the right, "from 0.39 to 0.89 (shaded)." below, and "data = posterior (one curve)" above the chart. Note how long one tap takes.', 'Menu, Show every number, then Enter: help page 7 opens.', 'Menu, A mean; Prior, Normal, 100 and 0.5; Data 150, 100, 15: the blue curve is the tallest of the three.', 'Prior, Normal, 100 and 0.0001: the refusal ends with "at least 0.001."', 'Menu, Load an example, Rossi; Show every number: P(Z > z) stands under P(p₁ < p₂), 0.9753 and 0.9750.', 'Menu, Help, from page 1: ten pages, every line whole.'],
 choices=[('a and b are whole numbers or end in .5', 'the calculator\'s F commands need that; the form, the refusal and help page 10 say so')],
 limits='Times are worked out from the number of statements, not measured on a calculator.',
 book=['A picture of any chart, of an "Every number" page or of the help needs a new capture.', 'If the text says that each case makes the curve narrower, it needs "over many cases".'],
 same='No posterior, interval, probability or test number changed.')
