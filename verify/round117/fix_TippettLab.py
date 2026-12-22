"""fix_TippettLab.py: builds TippettLab beta ver05 from beta ver04 (round 117)"""
from pk import *
import hlp
S = Prg('TippettLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 117: THE FOUR-POINT STANDARD.  The form of the red line refused the lower end that it printed
//   (0.03162 on a chart from log10 LR = -1.5), and now takes both ends as printed.  A box says what the program is
//   doing while it works: Calibrate takes up to about half a minute, Show every number up to about 14 s, a new set or
//   shift about 7 s.  The opening page comes at once, and the first practice set is made while it is read.
//   Calibrate does not look again for a shift and a stretch that Show every number has found, and leaves LRs alone that
//   are calibrated already.  The Tippett plot and the Cost page are each kept in a graphic of their own, so
//   going from one to the other draws nothing again.  Style on the bars says what it changes there.  Help opens at
//   the page about the screen in sight.  The forms come back after a refusal, and a key or a tap without a job
//   draws nothing.
''')
# ---- the red line's form
r('  LOCAL flV, flOK, flH;\n', '  LOCAL flV, flOK, flH, flEr, flGo;\n')
S.cut('  flOK := INPUT({{flV,[0]}}, "The red line"', '  tpL := MAX(tpX0, MIN(tpX1, LOG(flV)));', '''  flGo := 0;
  WHILE flGo == 0 DO
    flOK := INPUT({{flV,[0]}}, "The red line", {"LR:"}, {flH});
    tpAfter();
    IF flOK <> 1 THEN RETURN 0; END;
    flEr := "";
    IF flV <= 0 THEN
      flEr := "An LR is above 0, so nothing was changed.";
    ELSE
      // beta ver05: the ends are printed with four digits, so an end
      // typed as printed may lie a hair outside the chart
      IF LOG(flV) < tpX0 - 0.001 OR LOG(flV) > tpX1 + 0.001 THEN
        flEr := "The LR must be from " + tpEnd(tpX0) + " to " + tpEnd(tpX1) + ", the ends of the chart, so nothing was changed.";
      END;
    END;
    IF DIM(flEr) > 0 THEN tpMsg(flEr); ELSE flGo := 1; END;
  END;
''')
# ---- the shift and the stretch
r('  LOCAL faA, faB, faOK;\n', '  LOCAL faA, faB, faOK, faGo;\n')
S.cut('  faOK := INPUT({{faA,[0]},{faB,[0]}}', '  tpA := faA; tpB := faB;', '''  faGo := 0;
  WHILE faGo == 0 DO
    faOK := INPUT({{faA,[0]},{faB,[0]}}, "Shift a and stretch b",
      {"Shift a:", "Stretch b:"},
      {"a + b " + CHAR(215) + " " + tpLg10 + " LR: a from " + tpMn + "5 to 5", "a + b " + CHAR(215) + " " + tpLg10 + " LR: b from " + tpMn + "5 to 5"});
    tpAfter();
    IF faOK <> 1 THEN RETURN 0; END;
    IF faA < -5 OR faA > 5 OR faB < -5 OR faB > 5 THEN
      tpMsg("The shift a and the stretch b must each be from " + tpMn + "5 to 5, so nothing was changed.");
    ELSE
      faGo := 1;
    END;
  END;
  tpBusy("Working out the new LRs ...", "This takes a few seconds.");
''')
# ---- the two lists
r('  LOCAL f2P, f2Q;\n', '  LOCAL f2P, f2Q, f2Er, f2Go;\n')
S.cut('  f2OK := INPUT({{f2I,[0]},{f2J,[0]}}', '  f2P := tpReadLR(', '''  f2Go := 0;
  WHILE f2Go == 0 DO
    f2OK := INPUT({{f2I,[0]},{f2J,[0]}}, "Your two lists",
      {"Same source D:", "Different D:"},
      {"Same-source LRs: list 0 to 9 (D0 to D9)", "Different-source LRs: list 0 to 9"});
    tpAfter();
    IF f2OK <> 1 THEN RETURN 0; END;
    f2Er := "";
    IF f2I < 0 OR f2I > 9 OR FP(f2I) <> 0 OR f2J < 0 OR f2J > 9 OR FP(f2J) <> 0 THEN
      f2Er := "Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  Nothing was changed.";
    ELSE
      f2A := tpReadD(f2I); f2B := tpReadD(f2J);
      IF SIZE(f2A) < 1 OR SIZE(f2B) < 1 THEN
        f2Er := "Each list needs at least 1 value, and D" + tpF(f2I, 0) + " has " + tpF(SIZE(f2A), 0) + " and D" + tpF(f2J, 0) + " has " + tpF(SIZE(f2B), 0) + ".  Nothing was changed.";
      ELSE
        IF SIZE(f2A) > 500 OR SIZE(f2B) > 500 THEN
          f2Er := "TippettLab takes at most 500 values in each list, so that it answers quickly.  Nothing was changed.";
        END;
      END;
    END;
    IF DIM(f2Er) > 0 THEN tpMsg(f2Er); ELSE f2Go := 1; END;
  END;
  tpBusy("Reading your lists ...", "This takes a few seconds.");
''')
# ---- what is said while it works
r('// The cost texts, three decimals:', '''// A box in the middle of the screen while a longer job runs (beta ver05).
tpBusy(buA, buB)
BEGIN
  RECT_P(G0, 30, 92, 289, 138, tpORNG, tpLORN);
  TEXTOUT_P(buA, G0, 40, 99, 2, tpBLK, 244);
  TEXTOUT_P(buB, G0, 40, 119, 1, tpGRAY, 244);
END;

// The cost texts, three decimals:''')
S.cut('tpCalib()\nBEGIN\n', '  IF tpFok <> 1 THEN\n', '''tpCalib()
BEGIN
  // beta ver05: not looked for again when it is known
  IF tpFok == 0 THEN
    tpBusy("Looking for the best shift ...", "This can take half a minute.");
    tpFit();
  END;
''')
r('  tpA := tpFa; tpB := tpFb;\n  tpNew();\n', '''  IF ABS(tpFa - tpA) < 0.000001 AND ABS(tpFb - tpB) < 0.000001 THEN
    tpNote := "These LRs are calibrated already: no shift"; tpNot2 := "or stretch makes Cllr smaller.";
    RETURN 1;
  END;
  tpBusy("Working out the new LRs ...", "This takes a few seconds.");
  tpA := tpFa; tpB := tpFb;
  tpNew();
  // the best shift and stretch of these LRs is the one they have now
  tpFok := 1;
''')
r('    tpA := 0; tpB := 1; tpNew();\n    tpNote', '    tpBusy("Working out the first LRs ...", "This takes a few seconds.");\n    tpA := 0; tpB := 1; tpNew();\n    tpNote')
r('  IF dtI >= 1 AND dtI <= 7 THEN tpExample(dtI); END;', '  IF dtI >= 1 AND dtI <= 7 THEN\n    tpBusy("Making practice set " + tpF(dtI, 0) + " ...", "This takes a few seconds.");\n    tpExample(dtI);\n  END;')
r('  IF tpFok == 0 THEN tpFit(); END;\n  tpPage(', '  IF tpFok == 0 THEN\n    tpBusy("Working out every number ...", "This can take a quarter of a minute.");\n    tpFit();\n  END;\n  tpPage(')
# ---- a graphic for each of the two pages
r('LOCAL tpHw, tpHm, tpG2, tpTX, tpTY, tpMn;\n', 'LOCAL tpHw, tpHm, tpG2, tpTX, tpTY, tpMn;\n// ---- beta ver05: 1 when G4 holds the Tippett plot (tpG2) and G3 the\n//      Cost page (tpG3) of these LRs ----\nLOCAL tpG3;\n')
r('  tpFok := 0;\n  tpG2 := 0;\n', '  tpFok := 0;\n  tpG2 := 0; tpG3 := 0;\n')
r('  IF tpG2 <> 1 THEN tpBuild1(); tpG2 := 1; END;\n  BLIT_P(G1, 0, 0, G2);\n', '  // beta ver05: drawn in G2, and kept in G4\n  IF tpG2 == 0 THEN\n    tpBuild1();\n    DIMGROB_P(G4, 320, 240, tpWHT); BLIT_P(G4, 0, 0, G2); tpG2 := 1;\n  END;\n  BLIT_P(G1, 0, 0, G4);\n')
r('  IF tpG2 <> 2 THEN tpBuild2(); tpG2 := 2; END;\n  BLIT_P(G1, 0, 0, G2);\n', '  // beta ver05: drawn in G2, and kept in G3\n  IF tpG3 == 0 THEN\n    tpBuild2();\n    DIMGROB_P(G3, 320, 240, tpWHT); BLIT_P(G3, 0, 0, G2); tpG3 := 1;\n  END;\n  BLIT_P(G1, 0, 0, G3);\n')
r('            tpNote := "Morrison\'s style: same-source LRs at or"; tpNot2 := "below, different-source at or above.";\n          END;\n', '''            tpNote := "Morrison's style: same-source LRs at or"; tpNot2 := "below, different-source at or above.";
          END;
          IF tpBar == 1 THEN
            // beta ver05: no curve is on the screen, so the note names the numbers
            IF tpSty == 1 THEN
              tpNote := "The numbers at the right now count the"; tpNot2 := "LRs larger than the red line.";
            ELSE
              tpNote := "At the right now: same-source LRs at or"; tpNot2 := "below the line, different at or above.";
            END;
          END;
''')
# ---- help
i = S.t.index('// ---- the help, eight pages ----'); j = S.t.index('// ---- the menu behind soft key 6 and the Enter key ----'); pg = hlp.split(S.t[i:j], 'tpPgEnd'); assert len(pg) == 8
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(8, 'A teaching aid, not validated for forensic or legal use.', 'Not validated for forensic, clinical or legal use.')
S.t = S.t[:i] + hlp.join(pg, 'tp', 'tpPgEnd', '  LOCAL hpL;\n', '  hpL := tpLg10 + " LR";\n') + S.t[j:]
r('  IF muI == 6 THEN tpHelp(); END;', '''  // beta ver05: at the page about the screen in sight: the cost, the
  // bars, a shift or a stretch, or the first page
  IF muI == 6 THEN tpHelp(IFTE(tpPg == 2, 5, IFTE(tpA <> 0 OR tpB <> 1, 7, IFTE(tpBar == 1 OR tpSty == 2, 3, 1)))); END;''')
# ---- the start
r('  tpQuant();\n  tpExample(1);\n  TP_VALS := {};\nEND;', '  TP_VALS := {};\nEND;')
r('"beta ver04", G1', '"beta ver05", G1')
r('  TEXTOUT_P("Any key or tap to begin", G1, 14, 212, 2, tpFOOT, 292);\n  BLIT_P(G0, 0, 0, G1);\n  tpWaitAny();\n', '''  // beta ver05: the first practice set is made while the page is read
  BLIT_P(G0, 0, 0, G1);
  TEXTOUT_P("Making the first practice set ...", G0, 14, 212, 2, tpORNG, 292);
  tpQuant();
  tpExample(1);
  TEXTOUT_P("Any key or tap = start", G1, 14, 212, 2, tpFOOT, 292);
  BLIT_P(G0, 0, 0, G1);
  tpWaitAny();
''')
r('  TEXTOUT_P("Drag the red line across the Tippett plot and read how", G1, 14, 128,', '  TEXTOUT_P("What to do: drag the red line across the plot, and read how", G1, 14, 128,')
# ---- the main loop
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  tpWelcome();\n  mnGo := 1;\n', '  tpWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    tpVals();\n    tpDraw();\n    tpNote := ""; tpNot2 := "";        // a note lasts one frame\n', '    // beta ver05: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN tpVals(); tpDraw(); tpNote := ""; tpNot2 := ""; END;\n    mnNew := 0;\n')
r('          tpDrag(mnX);                 // a finger on the chart moves the red line\n', '          tpDrag(mnX); mnNew := 1;     // a finger on the chart moves the red line\n')
r('AND mnY <= 50 THEN tpFormL(); END;', 'AND mnY <= 50 THEN tpFormL(); mnNew := 1; END;')
r('        IF tpPg == 2 THEN tpPg := 1; ELSE mnGo := 0; END;', '        IF tpPg == 2 THEN tpPg := 1; mnNew := 1; ELSE mnGo := 0; END;')
for a, b in ((7, '- 0.1'), (8, '+ 0.1'), (12, '- 1'), (2, '+ 1')): r('      IF mnK == %d THEN tpSetL(tpL %s); END;' % (a, b), '      IF mnK == %d THEN mnNew := tpSetL(tpL %s); END;' % (a, b))
r('    IF mnAct > 0 THEN\n      IF mnAct == 1', '    IF mnAct > 0 AND NOT (tpPg == 2 AND mnAct == 3) THEN\n      mnNew := 1;\n      IF mnAct == 1')
S.save()
META = dict(changed=[
 ('The form of the red line takes the ends that it prints.', 'On a chart from log₁₀ LR = −1.5 it says "An LR from 0.03162 to 31.62", and 0.03162 was refused with a sentence that said the same.'),
 ('A box says what the program is doing.', 'Nothing on the screen moved during Calibrate (14 to 31 s by the count of steps), Show every number (9 to 14 s), or a new set, shift or list (6 to 7 s).'),
 ('The opening page comes at once,', 'and the first practice set is made while it is read. The screen was empty for about 5 s.'),
 ('Calibrate does no work twice.', 'After Show every number the best shift and stretch are known. LRs that are calibrated already are left alone, and a note says so.'),
 ('Going between the plot and the Cost page draws nothing again.', 'Each is kept in a graphic of its own; it took 1 to 2 s each time.'),
 ('Style on the bars says what it changes there:', 'the numbers at the right. The note spoke of "both curves" with no curve on the screen.'),
 ('Help opens at the page about the screen in sight,', 'page 5 for the Cost page, 3 for the bars or Morrison\'s style, 7 when a shift or a stretch is on; the left key goes back.'),
 ('The three forms come back with what was typed after a refusal,', 'and a key or a tap without a job draws nothing.')],
 fixed=[('The form refused the lower end of the chart that it printed itself', 'The end was compared with ten digits and printed with four'),
  ('Nothing told the student that the program was working, for up to half a minute', 'No routine drew a message'),
  ('A note spoke of curves while the bars were on the screen', 'The note was chosen by the style only')],
 steps=['The opening page shows at once with "Making the first practice set ...", then "Any key or tap = start".', 'Menu, Shift, stretch or calibrate, Calibrate: the box "Looking for the best shift ..." shows whole. Time it.', 'Calibrate again: at once "These LRs are calibrated already: no shift or stretch makes Cllr smaller."', 'Data, Weak but well calibrated; Adjust, type 0 and 0.5; tap LR = and type 0.03162: taken, and the line stands at the left end.', 'Cost, then Tippett, then Cost: the second and third time at once.', 'Bars, Style: the orange note names the numbers at the right.', 'Menu, Help on the Cost page: page 5. Every page of help is whole.', 'Adjust, type 9 and 1: refused, and the form comes back with 9.'],
 choices=[('At most 500 LRs in each list', 'the refusal says why'), ('The practice sets are made from the quantiles of bell curves', 'help page 8 says so')],
 limits='The Handbook\'s pages were not opened again. The times were worked out from the number of steps, not measured.',
 book=['A picture of the opening page needs a new capture. No number changed.'],
 same='No cost, no Cllr and no proportion is worked out in another way.')
