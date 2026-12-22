"""fix_SampleLab.py: builds SampleLab beta ver03 from beta ver02 (round 114)"""
from pk import *
S = Prg('SampleLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 114: THE FOUR-POINT STANDARD.  Lab 4 puts a red dash on every bar at the count that
//   the model gives it, for every model; the curve of a continuous model is pale blue and only shows the shape (it was
//   red and called "the count that the model gives each bar", which it is not when a bar is wide).  When 100
//   samples are taken of up to 400 units, and in the town, the units are shuffled instead of drawn with repeats
//   skipped: 100 samples of 100 of 100 took 5 minutes.
//   Seed 0 after a seed starts the random numbers from the clock (they went on from the seed, the same on every
//   calculator).  Order keeps the counts of the samples taken so far.  "New" and "Again" are "Draw", as in the other
//   labs; the last key is "Menu".  A box says "Drawing ..." while many values are made.  Lab 4 says what x-bar, s, mu
//   and sigma are.  Help opens at the page of the chart on the screen, and has a ninth page with the limits.  Forms
//   come back with what was typed.  A key or a tap without a job draws nothing.
''')
r('LOCAL smpHit, smpRuns, smpPk;\n', 'LOCAL smpHit, smpRuns, smpPk, smpTly, smpQ4;\n')
r('//  smpRuns samples; smpPk the unit tapped (0 = none)\n', '//  smpRuns samples; smpPk the unit tapped (0 = none); smpTly 1 = the\n//  counts are on the page, 0 = one sample; smpQ4 lab 4\'s mean and SD\n')
# ---- a large part of the population: shuffled
r('// Lab 1\'s sample: n of N, kept for the page and in SMP_S.\nsmpSRS(ssN, ssK)\nBEGIN\n  LOCAL ssR;\n  ssR := smpPick(ssN, ssK);\n', '''// beta ver03: the same, for the samples taken 100 at a time and for
// the town.  Up to N = 400 the units are shuffled and the first n are
// taken (the first n steps of smpShuf): every set of n is just as
// likely, no draw is wasted, and there is no list to search (100
// samples of 100 of 100 took 5 minutes).  The count of draws is then
// 0: nothing was drawn twice.
smpPickQ(sqN, sqK)
BEGIN
  LOCAL sqL, sqI, sqJ, sqT;
  IF sqN > 400 THEN RETURN smpPick(sqN, sqK); END;
  sqL := MAKELIST(sqI, sqI, 1, sqN);
  FOR sqI FROM 1 TO sqK DO
    sqJ := RANDINT(sqI, sqN);
    sqT := sqL(sqI); sqL(sqI) := sqL(sqJ); sqL(sqJ) := sqT;
  END;
  sqL := SUB(sqL, 1, sqK);
  RETURN {sqL, SORT(sqL), 0};
END;

// Lab 1's sample: n of N, kept for the page and in SMP_S; ssQ 1 = the
// quick way.
smpSRS(ssN, ssK, ssQ)
BEGIN
  LOCAL ssR;
  IF ssQ == 1 THEN ssR := smpPickQ(ssN, ssK); ELSE ssR := smpPick(ssN, ssK); END;
''')
r('  smpSRS(smpN, smpNs);\n  smpHit := {}; smpRuns := 0; smpPk := 0;\n', '  IF smpNs >= 40 AND smpNs > smpN / 2 THEN smpWork("Drawing ..."); END;\n  smpSRS(smpN, smpNs, 0);\n  smpHit := {}; smpRuns := 0; smpPk := 0; smpTly := 0;\n')
r('    smpSRS(smpN, smpNs);\n    FOR tlI', '    smpSRS(smpN, smpNs, 1);\n    FOR tlI')
r('"Every set of n homes is just as likely: RANDINT picks", "home numbers, and a number drawn twice is skipped."', '"Every set of n homes is just as likely: the 400 homes", "are shuffled, and the first n of them are taken."')
for a in ('      tpL := smpPick(100, tpN / 4);', '    tpL := smpPick(20, tpN / 20);', '    tpL := smpPick(100, tpN);', '    tpL := smpPick(400, tpN);'): r(a, a.replace('smpPick(', 'smpPickQ('))
# ---- lab 1: the counts and one sample
i = S.t.index('smpPage1()\n'); j = S.t.index('// The form for N and n.')
S.t = S.t[:i] + S.t[i:j].replace('IF smpRuns == 0 THEN', 'IF smpTly == 0 THEN') + S.t[j:]
r('''    smpUnder(smpPl(smpDr, "draw") + " of RANDINT(1, " + smpPlain(smpN) + "): " + smpPl(smpDr - smpNs, "repeat") + " skipped.",
''', '''    p1S := smpPl(smpDr, "draw") + " of RANDINT(1, " + smpPlain(smpN) + "): " + smpPl(smpDr - smpNs, "repeat") + " skipped.";
    IF smpRuns > 0 THEN
      p1S := "The last of the " + smpI(smpRuns) + " samples counted so far.  " + smpTm + "100 goes on.";
    END;
    smpUnder(p1S,
''')
r('  smpRuns := smpRuns + 100;\n  smpPk := 0;\n', '  smpRuns := smpRuns + 100;\n  smpPk := 0; smpTly := 1;\n')
r('    smpNote := "1,000 samples is the most; Draw starts again.";\n    RETURN 0;', '    smpNote := "1,000 samples is the most; Draw starts again.";\n    smpTly := 1;\n    RETURN 0;')
i = S.t.index('smpTap1(t1X, t1Y)\n'); j = S.t.index('// A DOT PLOT'); assert S.t[i:j].count('IF smpRuns > 0 THEN') == 2
S.t = S.t[:i] + S.t[i:j].replace('IF smpRuns > 0 THEN', 'IF smpTly == 1 THEN') + S.t[j:]
r('    IF acK == 3 THEN smpOrd := 3 - smpOrd; smpRuns := 0; smpHit := {}; END;', '''    IF acK == 3 THEN
      // beta ver03: from the counts to the last sample; the counts stay
      IF smpTly == 1 THEN smpTly := 0; smpPk := 0; ELSE smpOrd := 3 - smpOrd; END;
    END;''')
# ---- the soft keys
S.t = S.t.replace('smpShow({"Again", ', 'smpShow({"Draw", ').replace('smpShow({"New", ', 'smpShow({"Draw", ').replace('"Help", "Back"});', '"Help", "Menu"});')
# ---- the forms come back
def loop(a, z, form, ok, tail='', pre=''):
    S.cut(a, z, form)
S.cut('  szOK := INPUT({{szN', '  smpN := szN; smpNs := szK;', '''  szOK := 0;
  WHILE szOK == 0 DO
    IF INPUT({{szN,[0]},{szK,[0]}}, "Population and sample", {"N:", "n:"},
      {"A whole number from 2 to 1,000,000", "A whole number from 1 to 100, and at most N"}) <> 1 THEN smpAfter(); RETURN 0; END;
    smpAfter();
    szOK := 1;
    IF szK > szN THEN szOK := 0; MSGBOX("A sample cannot be larger than its population: n is at most N, so nothing was changed."); smpAfter(); END;
    IF szOK == 1 AND (szK < 1 OR szK > 100 OR FP(szK) <> 0) THEN szOK := 0; MSGBOX("The sample n is a whole number from 1 to 100, so nothing was changed."); smpAfter(); END;
    IF szOK == 1 AND (szN < 2 OR szN > 1000000 OR FP(szN) <> 0) THEN szOK := 0; MSGBOX("The population N is a whole number from 2 to 1,000,000, so nothing was changed."); smpAfter(); END;
  END;
''')
S.cut('  zaOK := INPUT({{zaN', '  smpOwN := zaN; smpOwK := zaK;', '''  zaOK := 0;
  WHILE zaOK == 0 DO
    IF INPUT({{zaN,[0]},{zaK,[0]}}, "Subjects and groups", {"Subjects:", "Groups:"},
      {"A whole number from 2 to 200", "The treatments: a whole number from 2 to 4"}) <> 1 THEN smpAfter(); RETURN 0; END;
    smpAfter();
    zaOK := 1;
    IF zaN < 2 OR zaN > 200 OR FP(zaN) <> 0 THEN zaOK := 0; MSGBOX("The number of subjects is a whole number from 2 to 200, so nothing was changed."); smpAfter(); END;
    IF zaOK == 1 AND (zaK < 2 OR zaK > 4 OR FP(zaK) <> 0) THEN zaOK := 0; MSGBOX("The number of groups is a whole number from 2 to 4, so nothing was changed."); smpAfter(); END;
    IF zaOK == 1 AND zaK > zaN THEN zaOK := 0; MSGBOX("Every group needs at least one subject, so there are at most as many groups as subjects: nothing was changed."); smpAfter(); END;
  END;
''')
S.cut('  n4OK := INPUT({{n4V', '  smpDn := n4V;', '''  n4OK := 0;
  WHILE n4OK == 0 DO
    IF INPUT({{n4V,[0]}}, "How many values", {"n:"}, {"A whole number from 1 to 2,000"}) <> 1 THEN smpAfter(); RETURN 0; END;
    smpAfter();
    IF n4V >= 1 AND n4V <= 2000 AND FP(n4V) == 0 THEN n4OK := 1; ELSE
      MSGBOX("n is a whole number from 1 to 2,000, so nothing was changed."); smpAfter();
    END;
  END;
''')
S.cut('  sfOK := INPUT({{sfV', '  smpSeed := sfV; smpSdOK := 1;', '''  sfOK := 0;
  WHILE sfOK == 0 DO
    IF INPUT({{sfV,[0]}}, "Seed for the random numbers", {"Seed:"}, {"0 = new numbers each time, or 1 to 9,999"}) <> 1 THEN smpAfter(); RETURN 0; END;
    smpAfter();
    IF sfV >= 0 AND sfV <= 9999 AND FP(sfV) == 0 THEN sfOK := 1; ELSE
      MSGBOX("A seed is 0, or a whole number from 1 to 9,999, so the seed was not changed."); smpAfter();
    END;
  END;
''')
r('  ELSE\n    MSGBOX("Seed 0: every sample is new, and no two calculators draw the same.");', '''  ELSE
    // beta ver03: the clock starts the numbers, or they would go on
    // from the last seed, the same on every calculator that used it
    IFERR RANDSEED(1 + TICKS MOD 1000000); THEN smpSdOK := 1; END;
    MSGBOX("Seed 0: the clock starts the random numbers, so every sample is new.");''')
S.cut('  LOCAL paA, paB, paOK, paS;\n', '  IF paM == 1 THEN\n    paOK := INPUT', '''  LOCAL paA, paB, paOK, paS, paGo;
  paA := smpPA(paM); paB := smpPB(paM); paOK := 0; paGo := 0;
  WHILE paGo == 0 DO
''')
r('  IF paS <> "" THEN\n    MSGBOX(paS + ", so the model was not changed.");\n    smpAfter(); RETURN 0;\n  END;\n', '  IF paS == "" THEN paGo := 1; ELSE\n    MSGBOX(paS + ", so the model was not changed."); smpAfter();\n  END;\n  END;\n')
# ---- lab 4
r('  gnA := smpPA(smpDM); gnB := smpPB(smpDM);\n  gnX', '  IF smpDn >= 200 THEN smpWork("Drawing " + smpI(smpDn) + " values ..."); END;\n  gnA := smpPA(smpDM); gnB := smpPB(smpDM);\n  gnX')
r('  SMP_X := gnX;\n  smpDPk := 0;\n', '  SMP_X := gnX;\n  smpDPk := 0;\n  smpQ4 := smpMeanSd(smpX);\n')
r('  p4Q := smpMeanSd(smpX);\n', '  p4Q := smpQ4;\n')
r('// The model\'s chance below x (a continuous', 'XX') if False else None
r('  // ---- the model: a curve, or a red dash on each bar ----\n', '  // ---- the model: a red dash on each bar at the count that it gives\n  //      the bar, and for a continuous model its curve, in pale blue, for the\n  //      shape (beta ver03: the curve was red, and stood for the count) ----\n')
r('      IF p4Px >= 0 THEN LINE_P(G1, p4Px, p4Py, p4X, p4Y, smpRED); END;\n      p4Px := p4X; p4Py := p4Y;\n    END;\n  ELSE\n', '      IF p4Px >= 0 THEN LINE_P(G1, p4Px, p4Py, p4X, p4Y, smpSHD); END;\n      p4Px := p4X; p4Py := p4Y;\n    END;\n  END;\n  IF 1 THEN\n')
r('''  smpUnder("Bars: this sample.  Red: what the model gives on average.",
           "New: other numbers, so " + smpXB + " and s move around " + smpMu + " and " + smpSg + ".");
''', '''  smpUnder("Bars: this sample.  Red dashes: what the model gives on average.",
           smpXB + " and s: this sample's mean and SD.  " + smpMu + " and " + smpSg + ": the model's.");
''')
i = S.t.index('  IF 1 THEN\n    FOR p4I'); j = S.t.index('  smpAxis(smpDLo, smpDHi, 34', i); b = S.t[i:j].split('\n')[1:-2]; S.t = S.t[:i] + '\n'.join(l[2:] for l in b) + '\n' + S.t[j:]
0 and r('XX', '        LINE_P(G1, p4X + 1, p4Y + 1, MAX(p4X + 1, p4D - 1), p4Y + 1, smpRED);\n      END;\n    END;\n')
# a value one below the window went into the first bar (IP cuts toward 0)
r('      hsK := IP((smpCV(hsI) - smpDLo) / smpDW + 0.000000001) + 1;', '      hsK := FLOOR((smpCV(hsI) - smpDLo) / smpDW + 0.000000001) + 1;')
# ---- help
r('// HELP: eight pages;', '// HELP: nine pages;')
r('smpHelpPage(hkP)\n', 'smpHelpPage(hkP, hkL)\n')
r('smpI(hkP) + "/8: ";', 'smpI(hkP) + "/9: ";')
r('  RETURN smpPgEnd(smpI(hkP) + "/8, tap or key = next page, Esc = back");\n', '''  IF hkP == 9 THEN
    smpPage(hkT + "What it does not do", smpRED, smpWHT);
    smpLn("The town of lab 3 is made up.  Its 400 numbers are the same", 30, smpBLK);
    smpLn("each time, so its results show how the six ways work, not", 43, smpBLK);
    smpLn("how afraid any real town is.", 56, smpBLK);
    smpLn("The random numbers come from the calculator's RANDOM and", 74, smpBLUE);
    smpLn("RANDINT, which are made by a rule and only look random.", 87, smpBLUE);
    smpLn("For a real study, use the way your study plan names.", 100, smpBLUE);
    smpLn("A random sample can still miss.  It is fair because no unit", 118, smpMAG);
    smpLn("is favored, not because every sample looks like the whole.", 131, smpMAG);
    smpLn("Limits: N 2 to 1,000,000; n 1 to 100; 2 to 200 subjects in", 149, smpGRAY);
    smpLn("2 to 4 groups; 1 to 2,000 values; 1,000 samples counted.", 162, smpGRAY);
    smpLn("A teaching aid, not validated for forensic, clinical or", 180, smpRED);
    smpLn("legal use.  SampleLab beta ver03, December 2026.", 193, smpRED);
    smpLn("Roger D. Metcalf.", 206, smpRED);
  END;
  // beta ver03: the last page asked for goes back, not on
  IF hkL == 1 THEN RETURN smpPgEnd(smpI(hkP) + "/9, tap or key = back"); END;
  RETURN smpPgEnd(smpI(hkP) + "/9, tap or key = next page, Esc = back");
''')
r('    hpK := smpHelpPage(hpP);\n', '    hpK := smpHelpPage(hpP, hpP == hpB);\n')
r('smpHelp(3, 4);', 'IF smpAR == 1 THEN smpHelp(4, 4); ELSE smpHelp(3, 3); END;'); r('smpHelp(5, 6);', 'IF smpHPk == -1 THEN smpHelp(6, 6); ELSE smpHelp(5, 5); END;'); r('smpHelp(1, 8);', 'smpHelp(1, 9);')
S.cut('    smpLn("In every lab, Enter or the first', '  IF hkP == 2 THEN', '''    smpLn("In every lab, Enter or the key Draw draws again, Help", 131, smpGRN);
    smpLn("explains the page on the screen, and Esc or Menu goes back", 144, smpGRN);
    smpLn("to the menu.  The menu's Seed makes the random numbers", 157, smpGRN);
    smpLn("repeat, so that a class can see the same samples.", 170, smpGRN);
  END;
''')
r('    smpLn("drawn, or sorted.  Tap a square, or a row, to read it.", 113, smpBLUE);', '    smpLn("drawn, or sorted.  Tap a square, or a row, to read it.", 113, smpBLUE);')
r('smpLn("samples add up.  SMP_S in Home keeps the last sample.", 170, smpMAG);', 'smpLn("samples add up.  SMP_S in Home keeps the last sample, and", 170, smpMAG);\n    smpLn("Order shows it, with the counts kept.", 183, smpMAG);')
r('"Again = a new assignment.  Size', '"Draw = a new assignment.  Size')
r('smpLn("which is the bias, and SD is how far they scatter.", 69, smpBLK);', 'smpLn("the bias.  SD, their standard deviation, is their scatter.", 69, smpBLK);')
r('smpLn("Off by is how far the means center from the town\'s mean,", 56, smpBLK);', 'smpLn("Off by is how far the means center from the town\'s mean:", 56, smpBLK);')
S.cut('    smpLn("The bars are the data.  The red curve', '    smpLn("Store = into one', '''    smpLn("The bars are the data.  A red dash is the count that the", 87, smpBLUE);
    smpLn("model gives the bar on average; compare the bars with the", 100, smpBLUE);
    smpLn("dashes.  A pale blue curve only shows the model's shape.", 113, smpBLUE);
    smpLn(smpXB + " and s are the data's mean and standard deviation (SD);", 131, smpGRN);
    smpLn(smpMu + " and " + smpSg + " are the model's, and " + smpLam + " is a Poisson model's mean.", 144, smpGRN);
    smpLn("Draw makes other numbers, so " + smpXB + " and s move around " + smpMu + " and " + smpSg + ".", 157, smpGRN);
    smpLn("Model = the model and its numbers.  n = how many values.", 175, smpMAG);
''')
r('smpLn("Store = into one of D1 to D9, which the Statistics 1Var", 144, smpMAG);', 'smpLn("Store = into D1 to D9, for the Statistics 1Var app and the", 188, smpMAG);')
r('    smpLn("app and the other Statisticles read.  SMP_X in Home", 157, smpMAG);\n    smpLn("keeps the last data.  Tap a bar to read it.", 170, smpMAG);\n', '    smpLn("other Statisticles.  SMP_X keeps the data.  Tap a bar.", 201, smpMAG);\n')
r('    smpLn("same samples (RANDSEED, in the HP Prime User Guide).", 69, smpBLK);', '    smpLn("same samples (RANDSEED).  Seed 0 starts from the clock.", 69, smpBLK);')
r('    smpLn("SampleLab was written new for the HP Prime.", 170, smpGRAY);', '''    smpLn("SampleLab was written new for the HP Prime.", 170, smpGRAY);
    smpLn("For 100 samples of up to 400 units each sample is the start", 188, smpMAG);
    smpLn("of a shuffled list, which is just as fair, and faster.", 201, smpMAG);''')
# ---- the opening page
r('"beta ver02", G1, 244', '"beta ver03", G1, 244')
S.cut('  TEXTOUT_P("Draw a simple random sample, assign subjects to', '  TEXTOUT_P("Any key or tap to begin"', '''  TEXTOUT_P("What to do: start with A simple random sample.  Press Draw", G1, 14, 89, 1, smpGRN, 292);
  TEXTOUT_P("a few times, then " + smpTm + "100, and see that no unit is favored.", G1, 14, 102, 1, smpGRN, 292);
  TEXTOUT_P("Then assign subjects to treatments as the Rossi experiment", G1, 14, 122, 1, smpMAG, 292);
  TEXTOUT_P("did, sample a town in six ways, and make data from a model.", G1, 14, 135, 1, smpMAG, 292);
  TEXTOUT_P("Help explains the page on the screen; Esc goes back.", G1, 14, 155, 1, smpBLK, 292);
  TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 175, 1, smpRED, 292);
''')
r('"Any key or tap to begin"', '"Any key or tap = start"')
# ---- keys and taps without a job
r('  IF taL == 1 THEN smpTap1(taX, taY); END;\n  IF taL == 2 THEN smpTap2(taX, taY); END;\n  IF taL == 3 THEN smpTap3(taX, taY); END;\n  IF taL == 4 THEN smpTap4(taX, taY); END;\n', '  // beta ver03: 1 = the tap changed something, so the page is drawn\n  IF taL == 1 THEN RETURN smpTap1(taX, taY); END;\n  IF taL == 2 THEN RETURN smpTap2(taX, taY); END;\n  IF taL == 3 THEN RETURN smpTap3(taX, taY); END;\n  RETURN smpTap4(taX, taY);\n')
r('  LOCAL rnY;\n  smpEnter(rnL);\n  rnGo := 1;\n', '  LOCAL rnY, rnNew;\n  smpEnter(rnL);\n  rnGo := 1; rnNew := 1;\n')
r('    smpDrawLab(rnL);\n    smpNote := "";', '    IF rnNew == 1 THEN smpDrawLab(rnL); END;\n    rnNew := 0;\n    smpNote := "";')
r('        smpTapLab(rnL, rnX, rnY);\n', '        rnNew := smpTapLab(rnL, rnX, rnY);\n')
r('    IF rnAct >= 1 AND rnAct <= 5 THEN smpAct(rnL, rnAct); END;\n', '    IF rnAct >= 1 AND rnAct <= 5 THEN smpAct(rnL, rnAct); rnNew := 1; END;\n    // the key without a name in lab 2 has no job\n    IF rnL == 2 AND rnAct == 4 AND smpAR == 0 THEN rnNew := 0; END;\n')
r('smpDrain();\n    IF rnNew', 'smpDrain();\n    IF rnNew')
S.save()
META = dict(changed=[
 ('Lab 4 puts a red dash on every bar, at the count that the model gives it.', 'The red curve was called "the count that the model gives each bar on average". It is not when bars are wide: at the start the curve\'s top stood at 26.6 over two bars whose own count is 20.4, so every sample looked too low. The curve is pale blue now and only shows the shape.'),
 ('Seed 0 starts the random numbers from the clock.', 'A class that used seed 42 and then set seed 0 went on from the same place, with the same samples on every calculator, while the box said "no two calculators draw the same".'),
 ('100 samples are taken by a shuffle', 'when N is 400 or less, and in the town. 100 samples of 100 of 100, or 100 convenience samples of 100 homes, took about 5 minutes; now about 15 s by the count of steps. Every set is still as likely, and help page 8 says how it is done.'),
 ('Order keeps the counts.', 'A press after x100 threw the counts of up to 1,000 samples away without a word. It now shows the last sample, and x100 goes on from there.'),
 ('"New" and "Again" are "Draw", and "Back" is "Menu".', 'One word for one act in the four labs, and the last key says where it goes.'),
 ('Lab 4 says that x-bar and s are the sample\'s mean and SD, and that mu and sigma are the model\'s.', 'Help page 7 also spells out SD and lambda.'),
 ('A box says "Drawing ..."', 'when many values are made (up to about 19 s for 2,000 Poisson values).'),
 ('Help opens at the page of the chart on the screen,', 'and one key goes back. A ninth page says what the program does not do, with its limits.'),
 ('Every form comes back with what was typed,', 'after a sentence with the limits.'),
 ('The opening page says what to do first.', 'A key or a tap without a job draws nothing; in lab 4 with 2,000 values it cost up to 2 s.')],
 fixed=[('The red curve of lab 4 did not show the count it was said to show', 'The curve is n times the bar\'s width times the density at one point; the count of a wide bar needs the area under the curve'),
  ('Seed 0 after a seed gave the same samples on every calculator', 'Nothing was done for seed 0, so the numbers went on from the seed'),
  ('Order threw the counts away', 'The key was written for the page of one sample'),
  ('The first bar of a binomial or Poisson histogram could count one value too many for the model, less than 0.2 of a count', 'IP cuts toward 0, so a value just below the first bar went into it')],
 steps=['The opening page: every line is whole.', 'A simple random sample: x100, then Order: "The last of the 100 samples counted so far.", then x100: "chosen in 200 samples:".', 'Size, 100 and 100, then x100: it ends in about 15 to 30 s (time it on a G1 if you can).', 'Synthetic data at the start: a red dash lies on each bar, and a pale blue curve behind. Tap a middle bar: "the model gives 20.4", the height of its dash.', 'n, 2000, with Model, Poisson, 1000: "Drawing 2,000 values ..." shows.', 'Seed 42, open lab 1 and note the sample; leave, seed 0, open lab 1 twice: both samples are new.', 'Random assignment, Rossi, Help: help 4. Six ways, x100, Help: help 6. Help pages 7, 8 and 9: every line is whole.'],
 choices=[('A single sample is still drawn with RANDINT and its repeats skipped, as the book does it', 'help page 2 and the line under the picture say so'), ('The town is made up', 'help pages 5 and 9 say so')],
 limits='The town\'s 400 numbers were checked for their sum, not against the script that made them. The Rossi rows were not checked again against the R package carData. The times were worked out from the number of steps, not measured.',
 book=['The keys "New", "Again" and "Back" are "Draw", "Draw" and "Menu".', 'With a seed, x100 and the town give other samples than beta ver02 did, so a printed example that names a seed and a result needs a new run.', 'Help has nine pages, not eight.', 'If the text calls the curve of lab 4 red, it is pale blue now, with red dashes on the bars.', 'A picture of lab 4, of the opening page or of the help needs a new capture.'],
 same='No mean, SD, probability or count of possible samples is worked out in another way.')
