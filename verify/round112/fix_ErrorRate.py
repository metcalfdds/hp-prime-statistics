"""fix_ErrorRate.py: builds ErrorRate beta ver04 from beta ver03 (round 112)"""
import re
from pk import *
S = Prg('ErrorRate', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 112: THE FOUR-POINT STANDARD.  The simulation takes fewer examiners when n x rate is
//   large, and without Python it stops after 10 seconds; at n = 10,000 it could run for half an hour.  The rate form
//   asks for a percent, so 1 is 1 %.  A rate that you typed stays when n grows.  A small expected number of matches is
//   no longer 0.000.  The Exact page says how far the two formulas differ.  Sentences on the Bayes and Trawl pages,
//   a Help key on Bayes, Sim and Trawl, a Menu key, and a help page with the words, the limits and the sources.
''')
r('ER_PYW, ER_PYO, ER_PYZ;\n', 'ER_PYW, ER_PYO, ER_PYZ;\n\nerlHelp();       // beta ver04: its text stands below, and four pages call it\n')
# ---- helpers
i = S.t.index('erlWaitAny()\nBEGIN'); j = S.t.rindex('\n\n', 0, i)
S.t = S.t[:j] + '''

// beta ver04: after a menu, a form or a message box: what is still down or
// waiting belongs to the box, not to the page behind it.
erlQuiet()
BEGIN
  erlDrain();
  REPEAT UNTIL GETKEY == -1;
END;

// beta ver04: a small positive number with the decimals that it needs.
erlSig(sgV)
BEGIN
  IF sgV <= 0 THEN RETURN "0"; END;
  IF sgV >= 0.1 THEN RETURN erlCm(erlFix(sgV, 3)); END;
  RETURN STRING(sgV, 2, MIN(11, 1 - FLOOR(LOG(sgV))));
END;

// beta ver04: a word while something takes a second or more.
erlBusy(buS, buT)
BEGIN
  RECT_P(G1, 40, 90, 280, 140, erlORNG, erlLORN);
  TEXTOUT_P(buS, G1, 52, 98, 2, erlORNG, 224);
  TEXTOUT_P(buT, G1, 52, 120, 1, erlGRAY, 224);
  BLIT_P(G0, 0, 0, G1);
END;
''' + S.t[j + 1:]
r('  erlPass := erlTail(erlN, erlP0, erlK);\n  erlExport();\n', '  erlPass := erlTail(erlN, erlP0, erlK);\n  // beta ver04: the Bayes and Sim numbers of the record before are gone\n  ER_BMEAN := 0; ER_BUPPER := 0; ER_SIM := 0;\n  erlExport();\n')
# ---- a rate that was typed stays
r('''  IF erlP0 > erlPmax THEN
    erlSetP0(erlRStp * ROUND(erlPmax / 4 / erlRStp, 0));
  END;
''', '''  // beta ver04: the rate stays what it is.  Outside the window it is marked
  // at the right edge (until now it was replaced without a word).
''')
r('// rate); ftKeep = 0 moves the rate into the window instead.', '// rate); ftKeep = 0 leaves a larger rate outside, marked at the edge.')
r('''  dpX := erlPX(erlP0);
  dpY := erlYpx(erlPass);
  LINE_P(G1, dpX, dpY, dpX, erlPB, erlMAG);
''', '''  dpX := erlPX(MIN(erlP0, erlPmax));
  dpY := erlYpx(erlPass);
  IF erlP0 > erlPmax * 1.000001 THEN
    TEXTOUT_P("your rate " + erlCm(erlRateS(erlP0)) + " " + erlArr, G1, erlPR - 100, dpY - 26, 1, erlMAG, 100);
  END;
  LINE_P(G1, dpX, dpY, dpX, erlPB, erlMAG);
''')
r('  erlSetP0(MAX(0, MIN(erlPmax, (ROUND(erlP0 / stS, 0) + stD) * stS)));\n', '  erlSetP0(MAX(0, MIN(1, (ROUND(erlP0 / stS, 0) + stD) * stS)));\n  IF erlP0 > erlPmax * 1.000001 THEN erlFit(1); END;      // ver04: Right past the edge widens the plot\n')
# ---- the main page
r('    RETURN STRING(pcP, 2, pcD) + " %";', '    RETURN STRING(ROUND(pcP, pcD), 2, pcD) + " %";')
r('  RETURN STRING(pcP, 2, pcD) + " %";\nEND;', '  RETURN STRING(ROUND(pcP, pcD), 2, pcD) + " %";      // ver04: a half goes up (3.125 is 3.13)\nEND;')
r('  IF tlK == 0 THEN RETURN (1 - tlP)^tlN; END;\n  RETURN BINOMIAL_CDF(tlN, tlP, tlK);', '  // beta ver04: too small for the calculator is not the same as impossible\n  IF tlK == 0 THEN RETURN MAX(1E-300, (1 - tlP)^tlN); END;\n  RETURN MAX(1E-300, BINOMIAL_CDF(tlN, tlP, tlK));')
r('erlCm(erlAlFmt()), G1, erlPL + 3, dpYa - 11, 1, erlORNG, 60);', 'erlCm(erlAlFmt()), G1, IFTE(dpU - erlPL < 60, erlPR - 60, erlPL + 3), dpYa - 11, 1, erlORNG, 60);')
r('  sdM := MAX(1, CEILING(22 / sdBw));          // label every sdM-th bar\n', '  // beta ver04: room for the longest label\n  sdM := MAX(1, CEILING((6 * DIM(erlComma((erlSmNb - 1) * erlSmW)) + 10) / sdBw));\n')
r('    txS := "at most " + erlCm(erlIStr(erlK)) + " errors in "', '    txS := "at most " + erlCm(erlIStr(erlK)) + IFTE(erlK == 1, " error in ", " errors in ")')
r('      erlAdd("at most " + erlCm(erlIStr(erlK)) + " errors only "', '      erlAdd("at most " + erlCm(erlIStr(erlK)) + IFTE(erlK == 1, " error only ", " errors only ")')
r('    sdS := "at most " + erlCm(erlIStr(erlSmK)) + " errors: "', '    sdS := "at most " + erlCm(erlIStr(erlSmK)) + IFTE(erlSmK == 1, " error: ", " errors: ")')
r('{"Trawl", "Log y", "Help", "Eng", "Quit", "More"}', '{"Trawl", "Log y", "Help", "Menu", "Quit", "More"}'); r('{"Trawl", "Lin y", "Help", "Eng", "Quit", "More"}', '{"Trawl", "Lin y", "Help", "Menu", "Quit", "More"}')
r('    IF lpA == 14 THEN erlEngPage(); END;\n', '    IF lpA == 14 THEN lpGo := erlMenu(); END;\n')
r('    IF lpA == 13 THEN erlHelp(); END;\n', '    IF lpA == 13 THEN erlHelp(1); END;\n')
r('  lpGo := 1;\n  REPEAT lpK', '  lpGo := 1; lpD := 1;                 // lpD = 1: draw again\n  REPEAT lpK')
r('  LOCAL lpK, lpM, lpM1, lpGo, lpX, lpY;\n  LOCAL lpA;', '  LOCAL lpK, lpM, lpM1, lpGo, lpX, lpY;\n  LOCAL lpA, lpD;')
r('    erlDrawMain(1);\n    REPEAT\n      lpK := GETKEY;', '    IF lpD == 1 THEN erlDrawMain(1); END;\n    lpD := 0;\n    REPEAT\n      lpK := GETKEY;')
r('        lpA := MIN(6, IP(lpX / 53.4) + 1);\n', '        lpA := MIN(6, IP(lpX / 53.4) + 1);\n        lpD := 1;\n')
r('          erlDragN(lpY);                      // the n slider\n', '          erlDragN(lpY); lpD := 1;            // the n slider\n')
r('            erlDragRate(lpX);                 // the true rate\n', '            erlDragRate(lpX); lpD := 1;       // the true rate\n')
r('      IF lpK == 4 THEN lpGo := 0; END;                 // Esc   = quit\n', '      IF lpK == 30 OR lpK == 7 OR lpK == 8 OR lpK == 2 OR lpK == 12 OR lpK == 50 OR lpK == 45 THEN lpD := 1; END;\n      IF lpK == 4 THEN lpGo := 0; END;                 // Esc   = quit\n')
# ---- the Bayes page
r('  erlBayesCalc();\n  bpGo := 1;\n', '  erlBusy("Working out the curve ...", "a second or two");\n  erlBayesCalc();\n  bpGo := 1; bpD := 1;\n')
r('  LOCAL bpA, bpS, bpV, bpG2;\n', '  LOCAL bpA, bpS, bpV, bpG2, bpD;\n')
r('    erlBayesDraw();\n    REPEAT\n      bpK := GETKEY;', '    IF bpD == 1 THEN erlBayesDraw(); END;\n    bpD := 0;\n    REPEAT\n      bpK := GETKEY;')
r('        bpA := MIN(6, IP(bpX / 53.4) + 1);\n', '        bpA := MIN(6, IP(bpX / 53.4) + 1);\n        IF bpA < 5 THEN bpD := 1; END;\n')
r('            IF bpV <> erlP0 THEN erlSetP0(bpV); erlBayesDraw(); END;', '            IF bpV <> erlP0 THEN erlSetP0(bpV); erlBayesDraw(); bpD := 0; END;')
r('      IF bpK == 7 THEN erlSetP0(MAX(0,', '      IF bpK == 7 OR bpK == 8 THEN bpD := 1; END;\n      IF bpK == 7 THEN erlSetP0(MAX(0,')
r('erlBNm := "uniform"; erlBayesCalc(); END;\n    IF bpA == 2', 'erlBNm := "uniform"; erlBusy("Working out the curve ...", "a second or two"); erlBayesCalc(); END;\n    IF bpA == 2')
r('erlBNm := "Jeffreys"; erlBayesCalc(); END;\n    IF bpA == 3', 'erlBNm := "Jeffreys"; erlBusy("Working out the curve ...", "a second or two"); erlBayesCalc(); END;\n    IF bpA == 4 THEN erlHelp(5); END;\n    IF bpA == 3')
r('      IF erlAskPrior() == 1 THEN erlBayesCalc(); END;\n      REPEAT bpK := GETKEY; UNTIL bpK == -1;\n      erlDrain();\n', '      IF erlAskPrior() == 1 THEN erlBusy("Working out the curve ...", "a second or two"); erlBayesCalc(); END;\n')
r('DRAWMENU({"Unif", "Jeff", "a, b", "", "Back", ""});', 'DRAWMENU({"Unif", "Jeff", "a, b", "Help", "Back", ""});')
r('  TEXTOUT_P(erlCm(erlLvS()) + " % credible bound " + erlCm(erlPctS(erlBUp)) + " (CP " + erlCm(erlPctS(erlPU)) + ")", G1', '  TEXTOUT_P(erlCm(erlLvS()) + " % credible bound " + erlCm(erlPctS(erlBUp)) + " (CP, Clopper-Pearson: " + erlCm(erlPctS(erlPU)) + ")", G1')
r('  TEXTOUT_P("P(true rate > " + erlCm(erlRateS(erlP0)) + ")" + erlEq(erlCm(erlPctS(bwV))) + "  (drag)", G1', '  TEXTOUT_P("Probability that the true rate is above " + erlCm(erlRateS(erlP0)) + ": " + erlCm(erlPctS(bwV)), G1')
r('(prior passes)"});\n', '(prior passes)"});\n    erlQuiet();\n')
r('    IF apMsg == "" THEN apGo := 0; ELSE MSGBOX(apMsg); END;', '    IF apMsg == "" THEN apGo := 0; ELSE MSGBOX(apMsg); erlQuiet(); END;')
# ---- the simulation
r('''    n = int(float(ppl("ER_PYN")))''', '''    n = int(float(ppl("ER_PYN")) + 0.5)'''); r('''    m = int(float(ppl("ER_PYM")))''', '''    m = int(float(ppl("ER_PYM")) + 0.5)'''); r('''    k = int(float(ppl("ER_PYK")))''', '''    k = int(float(ppl("ER_PYK")) + 0.5)'''); r('''    w = int(float(ppl("ER_PYW")))''', '''    w = int(float(ppl("ER_PYW")) + 0.5)''')
r('''    L = 0.0
    if 0.0 < p < 1.0:
        L = math.log(1.0 - p)
''', '''    L = 0.0
    # beta ver04: above one half the clean tests are drawn instead of the
    # errors, so no examiner takes more than n / 2 jumps
    q = min(p, 1.0 - p)
    if q > 0.0:
        L = math.log(1.0 - q)
''')
r('''        if p >= 1.0:
            e = n
        elif L < -1e-15:
''', '''        if L < -1e-15:
''')
r('''                pos += int(g) + 1
                e += 1
''', '''                pos += int(g) + 1
                e += 1
        if p > 0.5:
            e = n - e
''')
S.cut('// The PPL fallback: the same jumps', '\n// Run the simulation at the current n', '''// The PPL fallback: the same jumps from error to error, for at most spM
// examiners and at most 10 seconds (beta ver04), so it cannot freeze.
// RANDOM is in [0, 1), so 1 - RANDOM is in (0, 1] and its LN is never
// undefined.  Above one half the clean tests are drawn, not the errors.
erlSimPPL(spM)
BEGIN
  LOCAL spI, spE, spPos, spG, spL, spB;
  LOCAL spGo, spT;
  erlSmB := MAKELIST(0, K, 1, 41, 1);
  erlSm0 := 0; erlSmOK := 0; erlSmTot := 0;
  spL := 0; spI := 0; spT := TICKS;
  IF erlP0 > 0 AND erlP0 < 1 THEN spL := LN(1 - MIN(erlP0, 1 - erlP0)); END;
  WHILE spI < spM AND (spI < 20 OR TICKS - spT < 10000) DO
    spI := spI + 1;
    spE := 0;
    IF spL < 0 THEN
      spPos := 0;
      spGo := 1;
      WHILE spGo == 1 DO
        spG := LN(1 - RANDOM) / spL;          // tests before the next one
        IF spG >= erlN - spPos THEN
          spGo := 0;                         // the next one is past test n
        ELSE
          spPos := spPos + IP(spG) + 1;
          spE := spE + 1;
        END;
      END;
    END;
    IF erlP0 > 0.5 THEN spE := erlN - spE; END;
    spB := MIN(40, IP(spE / erlSmW)) + 1;
    erlSmB(spB) := erlSmB(spB) + 1;
    IF spE == 0 THEN erlSm0 := erlSm0 + 1; END;
    IF spE <= erlK THEN erlSmOK := erlSmOK + 1; END;
    erlSmTot := erlSmTot + spE;
  END;
  erlSmM := spI;
END;

// beta ver04: how many examiners.  The work grows with the errors that each
// one makes, so the number falls once n x rate passes 20: from 10,000 to 100.
erlSmHow()
BEGIN
  LOCAL shE;
  shE := erlN * MIN(erlP0, 1 - erlP0) + 1;
  IF shE <= 21 THEN RETURN 10000; END;
  RETURN MAX(100, 100 * ROUND(2100 / shE, 0));
END;
''')
r('  WHILE spI < spM AND (spI < 20 OR TICKS - spT < 10000) DO', '  WHILE spI < spM AND (spI < 2 OR TICKS - spT < 10000) DO')
r('ER_PYM := 10000;\n', 'ER_PYM := erlSmHow();\n')
r('IF rsS <> 10000 OR ER_PYO(42) > ER_PYO(43) OR ER_PYO(43) > 10000 THEN', 'IF rsS <> ER_PYM OR ER_PYO(42) > ER_PYO(43) OR ER_PYO(43) > ER_PYM THEN')
r('    erlSmM := 10000;\n', '    erlSmM := ER_PYM;\n')
S.cut('erlSimBusy()\nBEGIN', '\nerlSimPage()', '''erlSimBusy()
BEGIN
  erlBusy("Simulating " + erlComma(erlSmHow()) + " examiners ...", "(without Python: up to 1,000, for 10 seconds)");
END;
''')
r('  TEXTOUT_P("each takes " + erlCm(erlIStr(erlSmN)) + " tests; bars = their error counts", G1, 2, 13, 1, erlBLK, 316);\n', '  TEXTOUT_P("each takes " + erlCm(erlIStr(erlSmN)) + " tests; bars = their error counts, dots = expected", G1, 2, 13, 1, erlBLK, 316);\n')
r('''  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Again", "Rate-", "Rate+", "", "Back", ""});''', '''  IF erlSmM < 1000 THEN TEXTOUT_P("(fewer examiners, since each makes many errors)", G1, 60, erlPT + 1, 1, erlGRAY, 256); END;
  BLIT_P(G0, 0, 0, G1);
  DRAWMENU({"Again", "Rate-", "Rate+", "Help", "Back", ""});''')
r('''    erlSimDraw();
    smK := erlWaitAny();
''', '''    IF smD == 1 THEN erlSimDraw(); END;
    smD := 0;
    smK := erlWaitAny();
''')
r('  LOCAL smK, smGo, smRun, smS;\n', '  LOCAL smK, smGo, smRun, smS, smD;\n  smD := 1;\n')
r('      erlRunSim();\n      smRun := 0;\n', '      erlRunSim();\n      smRun := 0; smD := 1;\n')
r('        IF smS == 5 THEN smK := 4; END;\n', '        IF smS == 4 THEN erlHelp(6); smD := 1; END;\n        IF smS == 5 THEN smK := 4; END;\n')
# ---- the trawl
r('''  TEXTOUT_P("N = " + erlCm(erlComma(erlTN)) + erlCm(IFTE(erlTN == 1, " profile searched", " profiles searched")), G1, 2, 181, 1, erlRED, 316);
  TEXTOUT_P("P(at least one random match)" + erlEq(erlCm(erlPctS(twP))), G1, 2, 193, 1, erlBLUE, 316);
  TEXTOUT_P("expected random matches N " + erlTms + " RMP = " + erlCm(erlFix(erlTN * 10^(-erlTm), 3)), G1, 2, 205, 1, erlMAG, 316);
''', '''  // beta ver04: sentences, and no expected number that reads 0.000
  TEXTOUT_P("Searching " + erlComma(erlTN) + IFTE(erlTN == 1, " profile", " profiles") + " that are not the source gives at", G1, 2, 181, 1, erlRED, 316);
  TEXTOUT_P("least one random match with probability " + erlCm(erlPctS(twP)) + ".", G1, 2, 193, 1, erlBLUE, 316);
  TEXTOUT_P("Expected number of random matches: N " + erlTms + " RMP = " + erlSig(erlTN * 10^(-erlTm)), G1, 2, 205, 1, erlMAG, 316);
''')
r('DRAWMENU({"RMP", "N", "Exact", "", "Back", ""});', 'DRAWMENU({"RMP", "N", "Exact", "Help", "Back", ""});')
r('''  erlAdd("At N = " + erlComma(erlTN) + ": P" + erlEq(erlCm(erlPctS(erlTrP(erlTN)))) + " exactly,", erlRED);
  erlAdd("1-e^(-" + erlMuS + ")" + erlEq(erlCm(erlPctS(1 - EXP(-teM)))) + ", " + erlMuS + " = " + erlCm(erlFix(teM, 3)) + ".", erlRED);
''', '''  // beta ver04: "63.2 % exactly" beside "63.2 %" compared nothing
  teS := erlTN * (teR * teR / 2 + teR^3 / 3);
  IF teS > 0.0001 THEN teS := 1 - EXP(-teS); END;
  erlAdd("At N = " + erlComma(erlTN) + ", " + erlMuS + " = " + erlSig(teM) + ": P" + erlEq(erlCm(erlPctS(erlTrP(erlTN)))) + ".", erlRED);
  erlAdd("1-e^(-" + erlMuS + ") is lower, by a probability of " + erlSmall(teS * EXP(-teM)) + ".", erlRED);
''')
i = S.t.index('erlTrExact()\nBEGIN'); j = S.t.rindex('\n\n', 0, i)
S.t = S.t[:j] + '''

// beta ver04: a very small probability in words that fit.
erlSmall(slV)
BEGIN
  IF slV < 0.0000000001 THEN RETURN "under 0.0000000001"; END;
  RETURN erlSig(slV);
END;
''' + S.t[j + 1:]
r('    "1 in 10 million", "1 in 100 million", "1 in 1 billion"});\n', '    "1 in 10 million", "1 in 100 million", "1 in 1 billion"});\n  erlQuiet();\n')
r('{"Profiles searched, 1 to 100,000,000"});\n', '{"Profiles searched, 1 to 100,000,000"});\n  erlQuiet();\n')
r('      MSGBOX("N must be a whole number from 1 to 100,000,000.");\n', '      MSGBOX("N must be a whole number from 1 to 100,000,000.  Nothing was changed.");\n      erlQuiet();\n')
r('  tgGo := 1;\n', '  tgGo := 1; tgD := 1;\n'); r('  LOCAL tgA, tgG2, tgV;\n', '  LOCAL tgA, tgG2, tgV, tgD;\n')
r('    erlTrDraw();\n    REPEAT\n      tgK := GETKEY;', '    IF tgD == 1 THEN erlTrDraw(); END;\n    tgD := 0;\n    REPEAT\n      tgK := GETKEY;')
r('        tgA := MIN(6, IP(tgX / 53.4) + 1);\n', '        tgA := MIN(6, IP(tgX / 53.4) + 1);\n        IF tgA < 5 THEN tgD := 1; END;\n')
r('      IF tgK == 7 THEN erlTrStep(-1); END;\n', '      IF tgK == 7 OR tgK == 8 THEN tgD := 1; END;\n      IF tgK == 7 THEN erlTrStep(-1); END;\n')
r('    IF tgA == 3 THEN erlTrExact(); END;\n', '    IF tgA == 3 THEN erlTrExact(); END;\n    IF tgA == 4 THEN erlHelp(7); END;\n')
r('    IF tgA >= 1 THEN\n      REPEAT tgK := GETKEY; UNTIL tgK == -1;\n      erlDrain();\n    END;\n', '')
# ---- the engines page
r('''  erlAdd("The CAS call form is the one CASProbe", erlGRAY);
  erlAdd("beta 1b found on the emulator (erlCas).", erlGRAY);
  erlAdd("A Python error prints in the Terminal", erlGRAY);
  erlAdd("(Shift-View); PPL carries on regardless.", erlGRAY);
''', '''  IF egOK == 1 AND egC == "5/6" THEN
    erlAdd("Everything works.", erlGRN);
  ELSE
    erlAdd("Something did not answer. The numbers on the", erlORNG);
    erlAdd("pages stay right: exact text becomes decimals,", erlORNG);
    erlAdd("and the simulation takes fewer examiners.", erlORNG);
  END;
''')
r('no answer; stage ER_PYZ = " + erlCm(erlIStr(ER_PYZ)), erlORNG);', 'MicroPython gives no answer", erlORNG);')
# ---- the forms
r('"One-sided, 0.001 to 0.5 (PCAST: 0.05)"});\n', '"One-sided: 0.001 to 0.5, by 0.001 (5 = 5 %)"});\n    erlQuiet();\n')
r('    IF akA < 0.001 OR akA > 0.5 THEN\n      akMsg := erlAlS + " must be from 0.001 to 0.5 (0.05 for a 95 % bound).";', '    IF akA < 0.001 OR akA > 0.5 OR ABS(1000 * akA - ROUND(1000 * akA, 0)) > 0.000001 THEN\n      akMsg := erlAlS + " must be from 0.001 to 0.5, in steps of 0.001 (0.05 for a 95 % bound).";')
r('    IF akMsg == "" THEN akGo := 0; ELSE MSGBOX(akMsg); END;', '    IF akMsg == "" THEN akGo := 0; ELSE MSGBOX(akMsg); erlQuiet(); END;')
r('  arP := erlP0;\n  arOK := INPUT({{arP,[0]}}, "True error rate", {"rate:"}, {"0 to 1, or a percent (5 = 5 %)"});\n', '  arP := ROUND(100 * erlP0, 6);\n  arOK := INPUT({{arP,[0]}}, "True error rate, in percent", {"rate, %:"}, {"In percent, 0 to 100 (5 = 5 %)"});\n  erlQuiet();\n')
r('    IF arP > 1 THEN arP := arP / 100; END;\n    IF arP < 0 OR arP > 1 THEN\n      MSGBOX("The rate must be from 0 to 1 (0 % to 100 %).");\n    ELSE\n      erlSetP0(arP);', '    // beta ver04: percent only; until now 1 meant 100 %\n    IF arP < 0 OR arP > 100 THEN\n      MSGBOX("The rate must be from 0 to 100 percent.  Nothing was changed.");\n      erlQuiet();\n    ELSE\n      erlSetP0(arP / 100);')
r('    "Simulate 10,000 programs",', '    "Simulate 10,000 examiners",')
r('    "Engines: CAS and Python",\n    "Quit"});\n', '    "Engines: CAS and Python",\n    "Quit"});\n  erlQuiet();\n')
r('  IF mnI == 8 THEN erlHelp(); END;', '  IF mnI == 8 THEN erlHelp(1); END;')
# ---- the opening page
r('  TEXTOUT_P("the right edge = n.  More = soft keys page 2.", G1, 14, 173, 1, erlGRAY, 296);\n  TEXTOUT_P("PPL draws, Python simulates, the CAS is exact.", G1, 14, 186, 1, erlGRAY, 296);\n', '  TEXTOUT_P("the right edge = n.  More = the other soft keys.", G1, 14, 173, 1, erlGRAY, 296);\n  TEXTOUT_P("First: press + a few times. n grows, and the red bound falls.", G1, 14, 189, 1, erlBLUE, 298);\n')
r('"Any key or tap to start", G1, 14, 210, 2, erlFOOT, 296);', '"Any key or tap to start", G1, 14, 206, 2, erlFOOT, 296);\n  TEXTOUT_P("ErrorRate beta ver04, December 2026", G1, 14, 223, 1, erlGRAY, 296);')
# ---- help
for a, b in (('"Expected random matches: N " + erlTms + " RMP.  When that is 1, P is 63.2",\n    "%, not 100 %.",', '"Expected random matches: N " + erlTms + " RMP.  When that is 1, P is",\n    "63.2 %, not 100 %.",'),
             ('{"Sim gives 10,000 examiners the SAME true rate (the one under",', '{"Sim gives up to 10,000 examiners the SAME rate (the one under",'),
             ('"MicroPython runs 10,000.  If it fails, PPL runs 1,000 and the",\n    "badge says so.",', '"MicroPython runs 10,000, or fewer when n " + erlTms + " rate is above 20. If",\n    "it fails, PPL runs up to 1,000 for 10 seconds at most.",'),
             ('"Page 2: Trawl = database search; Log y;",\n    "Help; Eng = engines; Quit.  More shows the other set of",', '"Page 2: Trawl = database search; Log y;",\n    "Help; Menu; Quit.  More shows the other set of",'),
             ('"Bayes: Unif, Jeff, a, b; drag = rate.",', '"Bayes: Unif, Jeff, a, b; drag = rate. Help = this page\'s own help.",'),
             ('"if it fails, PPL simulates 1,000 and the badge says \'PPL fallback\'.",', '"if it fails, PPL simulates up to 1,000 (\'PPL fallback\').",'),
             ('"Eng (page 2) checks that the CAS and Python are working, and",\n    "says which one ran last.",', '"Menu, Engines checks that the CAS and Python are working, and",\n    "says which one ran last.",')): r(a, b)
r('    "any key or tap = back", "");\n  erlWaitAny();\nEND;\n', '    hpF, "");\n  hpK := erlWaitAny();\n  IF hpK == 4 THEN RETURN; END;\n\n@@END;\n')
i = S.t.index('  erlPage("ErrorRate help 1/10'); j = S.t.index('@@END;'); H = S.t[i:j].replace('/10: ', '/11: ')
P_ = re.split(r'(?m)^(?=  erlPage\("ErrorRate help )', H)[1:]; assert len(P_) == 10
H = ''.join('  IF hpP <= %d THEN\n%s  END;\n\n' % (n + 1, p.rstrip('\n') + '\n') for n, p in enumerate(P_))
H += '''  erlPage("ErrorRate help 11/11: Words, limits and sources", {
    "Proficiency test: a test with known answers for an examiner.",
    "Upper bound: the highest true rate that the record still fits.",
    "CP: Clopper-Pearson, the bound used here.",
    erlAlS + ": the risk that the bound is too low; usually 0.05.",
    "Density: the height of the posterior curve; its area is 1.",
    "Trawl: searching a whole database for a match.",
    "Limits: n 1 to 10,000; " + erlAlS + " 0.001 to 0.5; N up to 100,000,000.",
    "Teaching aid; not for casework or legal use.",
    "Sources: PCAST, Forensic Science in Criminal Courts (2016).",
    "C. J. Clopper, E. S. Pearson, Biometrika 26 (1934), 404-413.",
    "Rule of three: J. A. Hanley and A. Lippman-Hand, JAMA 249",
    "(1983), 1743-1745.",
    "ErrorRate beta ver04, December 2026. Roger D. Metcalf, written",
    "with AI assistance (Anthropic Claude)."},
    {hpN, hpR, hpN, hpN, hpM, hpY, hpO, hpR, hpB, hpB, hpB, hpB, hpG, hpG},
    "any key or tap = back", "");
  erlWaitAny();
'''
S.t = S.t[:i] + H + S.t[j + 2:]
r('erlHelp()\nBEGIN\n', '// beta ver04: opens at page hpP.\nerlHelp(hpP)\nBEGIN\n')
r('erlCm(erlFix(erlRuleM, 2)) + "/n"', 'erlCm(erlFix(erlRuleM, IFTE(erlRuleM >= 1000, 0, IFTE(erlRuleM >= 100, 1, 2)))) + "/n"')   # 5,117.89/n was wider than its place
S.save()
META = dict(changed=[
 ('The simulation can no longer freeze the calculator.', 'At n = 10,000 and a rate of 20% it would have run for about half an hour without Python, with nothing on the screen but "Simulating". The number of examiners now falls from 10,000 to 100 as n x rate grows, and without Python it stops after 10 seconds and says how many examiners it took.'),
 ('The rate form asks for a percent.', 'A student who typed 1 for 1% got a true rate of 100%.'),
 ('The rate that you typed stays.', 'A rate of 15% became 2.5% without a word when + took n past 75. It is now marked at the right edge of the plot when it is outside.'),
 ('The Trawl page never says "0.000 expected matches",', 'and its two lines are sentences: "Searching 1,000,000 profiles that are not the source gives at least one random match with probability 63.2 %."'),
 ('The Exact page says how far the two formulas differ.', '"P = 63.2 % exactly" beside "1-e^(-μ) = 63.2 %" compared nothing. Now: "1-e^(-μ) is lower, by a probability of 0.00000018."'),
 ('A probability too small for the calculator reads "< 0.0001 %",', 'not "0 %", which means impossible.'),
 ('Help keys on Bayes, Sim and Trawl', 'open the page about that subject. The second set of soft keys has a Menu key, and the engines page, now without notes for the programmer, is in the menu.'),
 ('A help page with the words, the limits and the sources,', 'a message while the Bayes curve is worked out, the version on the opening page, and "examiners" where the menu said "programs".')],
 fixed=[('The simulation could run for half an hour', 'The number of examiners did not depend on how many errors each one makes'),
  ('1 typed for 1% was taken as 100%', 'The form took both a proportion and a percent'),
  ('A typed rate was replaced when n grew', 'The plot\'s window was kept and the rate was moved into it'),
  ('"Expected random matches = 0.000", "0 %" for a small probability', 'A fixed number of decimals, and numbers below the calculator\'s smallest'),
  ('Python could cut a whole number to the next lower one', 'int() of a number that came through a hair too low')],
 steps=['The opening page: every line is whole.', 'Rate: 1 gives "An examiner whose true rate is 1.0 % has". Rate: 15, then + four times: "your rate 15.00 % →" at the right edge.', 'Sim at n = 30 and 5%: 10,000 examiners with Python. Note the time.', 'n, k: 10,000 and 0; Rate: 20; Sim: it ends within about half a minute and says how many examiners it took.', 'Bayes: the box appears at once; Help opens page 5 of 11.', 'More, Trawl, Exact: "1-e^(-μ) is lower, by a probability of 0.00000018."', 'More, Menu, Engines: "Everything works."', 'Why 3: the badge says "exact (CAS)"; + and − change n.', 'Help 1 to 11: every line is whole.'],
 choices=[('The bound is one-sided', 'PCAST asks for the one-sided 95% bound; help pages 1 and 8 say so'), ('α goes in steps of 0.001', 'the form and the refusal say so')],
 limits='The CAS lines were not run, and the Python block was run on a PC, not in the calculator\'s MicroPython.',
 book=['The rate form takes a percent only: "0.05" typed for 5% is now 0.05%. If the text tells the student to type 0.05, it needs 5.', 'The soft key "Eng" is now "Menu"; the engines page is in the menu.', 'A picture of the Bayes, Sim, Trawl or Exact page, or of the help, needs a new capture.'],
 same='No bound, probability, posterior or rule-of-three number changed.')
