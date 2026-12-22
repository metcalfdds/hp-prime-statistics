"""fix_MetaLab.py: builds MetaLab beta ver03 from beta ver02 (round 115)"""
from pk import *
from hlp import *
S = Prg('MetaLab', 2); r = S.r
S.head('''
// beta ver03 (22 Dec 2026): Round 115: THE FOUR-POINT STANDARD.  A line that runs off the plot (the prediction interval,
//   or a study's CI) ends in an arrowhead there, not in an end bar.  The forest plot says in a sentence what the
//   combined number means for the two groups.  On the page of a ratio and its CI, z is "ln(estimate)/SE".  Where 0.5
//   was added, the page says that RD is then not exactly the difference of the two percentages.  A percentage that
//   would round to 0.0 or 100.0 reads "< 0.1%" or "> 99.9%".  Help opens at the page about the screen, from the
//   funnel plot, the table and One study too (Enter), and a tap on the lines of results opens the help on them.  The
//   forms give their limits and come back after a refusal; an SD or an SE below 1E-9 is refused.  The prediction
//   interval is where a new study's true effect would fall 95 times in 100.  One study
//   with nearly all the weight no longer stops the program (a division by 0).  A key or a tap without a job draws nothing.
'''.strip('\n'))
r('version has run in the PC harness (ppl_run_v3e) and on the\n//   HP Prime Virtual Calculator; not yet on a G1 or a G2.\n//   verify_MetaLab_beta_ver01.py checks every number against\n//   Python (mpmath, and the meta-analysis of statsmodels).', 'version has run in a simulation on a PC; an earlier one also ran\n//   on the HP Prime Virtual Calculator.  Not yet on a G1 or a G2.\n//   verify/standard/tests/test_MetaLab.py checks it.')
r('EXPORT ML_VALS;\n', 'EXPORT ML_VALS;\nmqHelp(hpP);      // it stands after the pages that open it\n')
# ---- small helpers
r('// A finger that is still down must not count', '''// beta ver03: a percentage with one decimal; one that is not 0 or 100
// never reads as 0.0 or 100.0.
mqPct(pcX)
BEGIN
  IF pcX > 0 AND pcX < 0.05 THEN RETURN "< 0.1%"; END;
  IF pcX < 100 AND pcX >= 99.95 THEN RETURN "> 99.9%"; END;
  RETURN mqF(pcX, 1) + "%";
END;

// beta ver03: a correlation, or its square, with three decimals; one that
// would read as 1.000 has six.
mqR3(r3X)
BEGIN
  IF ABS(r3X) < 0.9995 THEN RETURN mqF(r3X, 3); END;
  IF ABS(r3X) < 0.9999995 THEN RETURN mqF(r3X, 6); END;
  IF r3X > 0 THEN RETURN "> 0.999999"; END;
  RETURN "< " + mqMn + "0.999999";
END;

// A finger that is still down must not count''')
r('''  RETURN mqWaitAny();
END;

// A small filled disc''', '''  RETURN mqWaitAny();
END;

// beta ver03: the same for a page with a help page of its own, peP:
// Enter opens it, and then the page comes back.
mqPgHelp(peS, peP)
BEGIN
  LOCAL phK;
  TEXTOUT_P(peS, G1, 12, 220, 1, mqFOOT, 296);
  phK := 30;
  WHILE phK == 30 DO
    BLIT_P(G0, 0, 0, G1);
    phK := mqWaitAny();
    IF phK == 30 THEN
      DIMGROB_P(G2, 320, 240, mqWHT);
      BLIT_P(G2, 0, 0, G1);
      mqHelp(peP);
      BLIT_P(G1, 0, 0, G2);
    END;
  END;
  RETURN phK;
END;

// A small filled disc''')
r('''// The combined result of one model as text,''', '''// beta ver03: the end of a line at the value enV, enH pixels up and
// down: an end bar, or, when the value is off the plot, an arrowhead
// that points on (to the left for enW = -1, to the right for 1).
mqEnd(enV, enY, enH, enW, enC)
BEGIN
  LOCAL enX;
  enX := mqXp(enV);
  IF enV < mqLo OR enV > mqHi THEN
    LINE_P(G1, enX, enY, enX - 4 * enW, enY - enH, enC);
    LINE_P(G1, enX, enY, enX - 4 * enW, enY + enH, enC);
  ELSE
    LINE_P(G1, enX, enY - enH, enX, enY + enH, enC);
  END;
END;

// beta ver03: what the combined number means, in one line.
mqSay()
BEGIN
  LOCAL syE, syS, syD, syN, syG;
  syE := mqMF; syS := mqSF;
  IF mqMod == 2 THEN syE := mqMR; syS := mqSR; END;
  syN := IFTE(mqMeas <= 2, "1", "0");
  IF ABS(syE) <= 1.95996398454 * syS THEN
    RETURN "The 95% CI holds " + syN + " (no effect): the direction is not settled.";
  END;
  syD := IFTE(syE < 0, " below ", " above ") + syN;
  IF mqMeas == 6 THEN RETURN "The whole 95% CI is" + syD + ", the value for no effect."; END;
  IF mqMeas >= 4 THEN
    syS := IFTE(mqMeas == 4, "g (a difference in SDs)", "Mean difference");
    RETURN syS + syD + IFTE(syE < 0, ": smaller", ": larger") + " values in group 1.";
  END;
  syG := "group 1";
  IF mqSet == 1 THEN syG := "group 1 (vaccine)"; END;
  IF mqSet == 2 THEN syG := "group 1 (CBT)"; END;
  syS := "Risk ratio";
  IF mqMeas == 2 THEN syS := "Odds ratio"; END;
  IF mqMeas == 3 THEN syS := "Risk difference"; END;
  RETURN syS + syD + IFTE(syE < 0, ": fewer", ": more") + " events in " + syG + ".";
END;

// The combined result of one model as text,''')
r('''  LOCAL moE, moS, moW;
''', '''  LOCAL moE, moS, moW, moA, moB;
''')
S.cut('  RETURN moW + " (" + mqF(mqKu, 0) + "): "', 'END;\n', '''  moA := moE - 1.95996398454 * moS; moB := moE + 1.95996398454 * moS;
  moW := moW + " (" + mqF(mqKu, 0) + "): " + mqMeasS() + " = ";
  moS := ", " + mqPv(2 * NORMALD_CDF(0, 1, -ABS(moE / moS)));
  // beta ver03: with "95% CI" in words when the line has room for it
  moM := mqTri(mqRat(), moE, moA, moB);
  moE := moW + LEFT(moM, INSTRING(moM, " (") - 1) + ", 95% CI " + mqDuo(mqRat(), moE, moA, moB) + moS;
  IF mqTW(moE) <= 304 THEN RETURN moE; END;
  RETURN moW + moM + moS;
''')
r('ssWt := ", weight " + mqF(ssW, 1) + "%";', 'ssWt := ", weight " + mqPct(ssW);')
r('mqCell(mqF(tbW, 1) + "%", 311, tbY, tbC);', 'mqCell(mqPct(tbW), 311, tbY, tbC);')
S.t = S.t.replace(' = " + mqF(mqI2, 1) + "%; "', ' = " + mqPct(mqI2) + "; "').replace(' = " + mqF(mqI2, 1) + "%"', ' = " + mqPct(mqI2)'); assert S.t.count('mqPct(mqI2)') == 2
S.t = S.t.replace('mqF(100 * ttP1, 1) + "%)"', 'mqPct(100 * ttP1) + ")"').replace('mqF(100 * ttP2, 1) + "%)"', 'mqPct(100 * ttP2) + ")"'); assert S.t.count('mqPct(100 * ttP') == 2
# ---- the forest plot
r('''      LINE_P(G1, drXl, drY - 1, drXl, drY + 1, drC);
      LINE_P(G1, drXh, drY - 1, drXh, drY + 1, drC);
''', '''      mqEnd(mqY(drI) - 1.95996398454 * drSe, drY, 1, -1, drC);
      mqEnd(mqY(drI) + 1.95996398454 * drSe, drY, 1, 1, drC);
''')
r('''      LINE_P(G1, drXl, 157, drXl, 161, mqMAG);
      LINE_P(G1, drXh, 157, drXh, 161, mqMAG);
''', '''      mqEnd(mqPlo, 159, 2, -1, mqMAG);
      mqEnd(mqPhi, 159, 2, 1, mqMAG);
''')
r('    TEXTOUT_P(mqModS(mqMod), G1, 6, 180, 1, mqMAG, 308);\n', '    TEXTOUT_P(mqModS(mqMod), G1, 6, 178, 1, mqMAG, 308);\n    TEXTOUT_P(mqSay(), G1, 6, 188, 1, mqBLK, 308);\n')
r('    TEXTOUT_P(drS, G1, 6, 192, 1, mqBLK, 308);\n', '    TEXTOUT_P(drS, G1, 6, 198, 1, mqGRAY, 308);\n')
r('so nothing is combined.", G1, 6, 180, 1,', 'so nothing is combined.", G1, 6, 178, 1,')
r('Menu has other studies.", G1, 6, 192, 1,', 'Menu has other studies.", G1, 6, 188, 1,')
r('  TEXTOUT_P(mqSelS(), G1, 6, 204, 1, mqRED, 308);', '  TEXTOUT_P(mqSelS(), G1, 6, 208, 1, mqRED, 308);')
S.cut('// A tap on a study\'s row picks it; a tap on', '// Drop (the soft key,', '''// A tap on a study's row picks it; a tap on the Fixed or the Random row
// chooses that model.  beta ver03: a tap on the lines of results opens
// the help on them.  Returns 1 when something was done.
mqTap(tpX, tpY)
BEGIN
  LOCAL tpI;
  IF tpY >= mqTop AND tpY < mqTop + mqNk * mqP THEN
    tpI := IP((tpY - mqTop) / mqP) + 1;
    mqSel := MAX(1, MIN(mqNk, tpI));
    RETURN 1;
  END;
  IF mqKu >= 2 AND tpY >= 140 AND tpY < 153 THEN mqMod := 1; RETURN 1; END;
  IF mqKu >= 2 AND tpY >= 153 AND tpY < 166 THEN mqMod := 2; RETURN 1; END;
  IF tpY >= 178 THEN
    tpI := 2;
    IF mqKu >= 2 AND tpY < 198 THEN tpI := IFTE(mqData == 1, 3, IFTE(mqData == 2, 4, 2)); END;
    IF mqKu >= 2 AND tpY >= 198 AND tpY < 208 THEN tpI := 7; END;
    mqHelp(tpI);
    RETURN 1;
  END;
  RETURN 0;
END;

''')
# ---- the funnel plot
r('''  TEXTOUT_P(fuS, G1, 6, 177, 1, mqBLK, 308);
''', '''  TEXTOUT_P(fuS, G1, 6, 175, 1, mqBLK, 308);
  // beta ver03: what the test says, when it may be trusted
  IF SIZE(fuE) > 0 AND mqKu >= 10 THEN
    IF fuE(5) >= 0 AND fuE(5) < 0.05 THEN TEXTOUT_P("The test finds the funnel uneven.", G1, 6, 186, 1, mqBLK, 308); END;
    IF fuE(5) >= 0.05 THEN TEXTOUT_P("The test does not find the funnel uneven.", G1, 6, 186, 1, mqBLK, 308); END;
  END;
''')
r('  TEXTOUT_P(fuS, G1, 6, 190, 1, fuC, 308);\n', '  TEXTOUT_P(fuS, G1, 6, 197, 1, fuC, 308);\n')
r('and its SE down.", G1, 6, 203, 1, mqGRAY, 308);\n  TEXTOUT_P("Tap or key = back", G1, 6, 220, 1, mqFOOT, 308);\n  BLIT_P(G0, 0, 0, G1);\n  mqWaitAny();\n', 'and its SE down.", G1, 6, 208, 1, mqGRAY, 308);\n  mqPgHelp("Enter = help on this page; tap or any other key = back", 8);\n')
# ---- the table
r('    tbK := mqPgEnd(mqF(tbG, 0) + "/" + mqF(tbN, 0) + ", tap or key = next page, Esc = back");', '    tbK := mqPgHelp(mqF(tbG, 0) + "/" + mqF(tbN, 0) + ", tap or key = next page, Enter = help, Esc = back", 5);')
r('  mqPgEnd(mqF(tbN, 0) + "/" + mqF(tbN, 0) + ", tap or key = back");', '  mqPgHelp(mqF(tbN, 0) + "/" + mqF(tbN, 0) + ", tap or key = back, Enter = help", 7);')
# ---- one study
i = S.t.index('mqGPage(gpT, gpN1'); j = S.t.index('mqOneM()\nBEGIN'); g = S.t[i:j]; assert g.count('  mqPgEnd("Tap or key = back");') == 1
S.t = S.t[:i] + g.replace('mqPgEnd("Tap or key = back");', 'mqPgHelp("Tap or key = back, Enter = help", 4);') + S.t[j:]
r('''  mqLn(mqF(100 * gpU, 1) + "% of group 2, if both groups are normal with one SD.", 181, mqMAG);
''', '''  gpS := mqF(100 * gpU, 1) + "%";
  IF gpU < 0.0005 THEN gpS := "less than 0.1%"; END;
  IF gpU >= 0.9995 THEN gpS := "more than 99.9%"; END;
  mqLn(gpS + " of group 2, if both are normal with one SD.", 181, mqMAG);
''')
i = S.t.index('mqTabPage(ttA, ttN1'); j = S.t.index('mqOneTab()\nBEGIN'); S.t = S.t[:i] + S.t[i:j].replace('mqPgEnd("Tap or key = back");', 'mqPgHelp("Tap or key = back, Enter = help", 3);') + S.t[j:]
r('''  IF ttAd == 1 THEN mqLn("0.5 was added to each count, because one of them is 0.", 178, mqORNG); END;
  mqLn("An RR or OR below 1, or an RD below 0, means fewer events", 194, mqGRAY);
  mqLn("in group 1 than in group 2.", 207, mqGRAY);
''', '''  IF ttAd == 1 THEN
    mqLn("0.5 was added to each count, because one of them is 0, so RD", 175, mqORNG);
    mqLn("is not exactly the difference of the two percentages.", 186, mqORNG);
  END;
  mqLn("An RR or OR below 1, or an RD below 0, means fewer events", 197, mqGRAY);
  mqLn("in group 1 than in group 2.", 208, mqGRAY);
''')
i = S.t.index('mqRPage(rpR, rpN)'); j = S.t.index('mqOneR()\nBEGIN'); g = S.t[i:j].replace('mqPgEnd("Tap or key = back");', 'mqPgHelp("Tap or key = back, Enter = help", 12);')
g = g.replace('"r = " + mqS(rpR, 3) + ", 95% CI " + mqS(rpL, 3) + " to " + mqS(rpH, 3)', '"r = " + mqR3(rpR) + ", 95% CI " + mqR3(rpL) + " to " + mqR3(rpH)').replace('mqS(rpR ^ 2, 3)', 'mqR3(rpR ^ 2)'); assert g.count('mqR3') == 4; S.t = S.t[:i] + g + S.t[j:]
i = S.t.index('mqCIPage(cpK, cpE'); j = S.t.index('mqOneCI(ocK)'); S.t = S.t[:i] + S.t[i:j].replace('mqPgEnd("Tap or key = back");', 'mqPgHelp("Tap or key = back, Enter = help", 12);') + S.t[j:]
r('  mqLn("z = estimate/SE = " + mqSt(cpZ)', '  mqLn(IFTE(cpK == 1, "z = ln(estimate)/SE = ", "z = estimate/SE = ") + mqSt(cpZ)')
g = '", from n = " + mqF(rpN, 0), 100, mqBLK);'; r(' + ' + g, ', 100, mqBLK);')
r('TEXTOUT_P("r and its 95% CI", G1, 30, 40, 1, mqGRAY, 120);', 'TEXTOUT_P("r and its 95% CI, from n = " + mqF(rpN, 0) + " pairs", G1, 30, 40, 1, mqGRAY, 280);')
r('IF orR <= -1 OR orR >= 1 THEN', 'IF ABS(orR) > 0.999999 THEN')
r('"r must be above " + mqMn + "1 and below 1, so nothing was changed."', '"r must be from " + mqMn + "0.999999 to 0.999999, so nothing was changed."')
r('"Above " + mqMn + "1 and below 1"', '"From " + mqMn + "0.999999 to 0.999999"')
# ---- C, the divisor of tau-squared, from the pairs of weights
S.cut('    plC := plSW - plS2 / plSW;', '    mqT2 := ', '''    // beta ver03: C = W - (the sum of w^2) / W as twice the sum over the
    // pairs of studies of w times w, over W; the subtraction gave 0, and
    // then a division by 0, when one study had nearly all the weight
    plC := 0; plW := 0;
    FOR plI FROM 1 TO mqNk DO
      IF mqOK(plI) == 1 AND mqIn(plI) == 1 THEN
        plC := plC + plW / plSW / mqV(plI);
        plW := plW + 1 / mqV(plI);
      END;
    END;
    plC := 2 * plC;
''')
r(' plS2 := plS2 + plW ^ 2;', ''); r(' plS2 := 0;', ''); r('  LOCAL plI, plW, plSW, plSY, plS2, plC;', '  LOCAL plI, plW, plSW, plSY, plC;')
r('//     Q is not above df, where C = W - (the sum of w^2) / W.', '//     Q is not above df, where C = W - (the sum of w^2) / W, worked out\n//     from the pairs of studies, because a subtraction can lose it all.')
# ---- the forms
S.t = S.t.replace('"The mean of group 1, in any units"', '"Any units; below 1,000,000,000 in size"').replace('"The mean of group 2, in the same units"', '"The same units; below 1,000,000,000"').replace('"The standard deviation, above 0"', '"Above 0 and below 1,000,000,000"')
r('"t of two groups, or the square root of F (1 df)"', '"Or the square root of F; below 1,000,000"')
r('"Two-sided, above 0 and below 1"', '"Two-sided, from 1E-99 to below 1"')
S.t = S.t.replace('"How many in group 1 had the event"', '"Had the event: from 0 up to the size"').replace('"How many in group 2 had the event"', '"Had the event: from 0 up to the size"')
r('{"The estimate as the paper gives it", "The lower end of its 95% CI", "The upper end of its 95% CI"}', '{ocHl, ocHl, ocHl}')
r('  LOCAL ocE, ocL, ocH, ocOK, ocM, ocT;\n', '  LOCAL ocE, ocL, ocH, ocOK, ocM, ocT;\n  LOCAL ocHl;\n  ocHl := "As printed, below 1,000,000,000 in size";\n  IF ocK == 1 THEN ocHl := "Above 0 and below 1,000,000,000"; END;\n')
r('IF omC <= 0 OR omF <= 0 OR omC >= 1E9 OR', 'IF omC < 1E-9 OR omF < 1E-9 OR omC >= 1E9 OR')
r('"Each SD must be above 0, and no mean or SD may be as large as one billion, so nothing was changed."', '"Each SD must be at least 1E-9, and no mean or SD may be as large as one billion, so nothing was changed."')
r('IF opP <= 0 OR opP >= 1 THEN\n    mqMsg("The p-value must be above 0 and below 1,', 'IF opP < 1E-99 OR opP >= 1 THEN\n    mqMsg("The p-value must be from 1E-99 to below 1,')
r('IF miC <= 0 OR miF <= 0 OR miC >= 1E9', 'IF miC < 1E-9 OR miF < 1E-9 OR miC >= 1E9')
r('each SD (D3, D6) must be above 0, and', 'each SD (D3, D6) must be at least 1E-9, and')
r('IF miB <= 0 OR miB >= 1E9 OR ABS(miA)', 'IF miB < 1E-9 OR miB >= 1E9 OR ABS(miA)')
r('each SE in D2 must be above 0, and', 'each SE in D2 must be at least 1E-9, and')
loop(S, 'mqOneM', 'omOK', '  mqFM := {', 'mqMsg'); loop(S, 'mqOneT', 'otOK', '  mqFT := {', 'mqMsg'); loop(S, 'mqOneP', 'opOK', '  mqFP := {', 'mqMsg'); loop(S, 'mqOneTab', 'o2OK', '  mqFTab := {', 'mqMsg'); loop(S, 'mqOneR', 'orOK', '  mqFR := {', 'mqMsg'); loop(S, 'mqOneCI', 'ocOK', '  IF ocK == 1 THEN mqFQ := {', 'mqMsg')
# ---- help
i = S.t.index('// Thirteen help pages; Esc goes'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); pg = split(S.t[i:j], 'mqPgEnd'); assert len(pg) == 13
def sub(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
sub(2, 'choose the model whose weights the squares show."', 'choose the model whose weights the squares show."'); pg[2] += '  mqLn("Tap the lines of results under the plot for help on them.", 191, mqMAG);\n'
sub(3, 'A table with a 0 has 0.5 added to each of its four counts, and"', 'A table with a 0 has 0.5 added to each of its four counts (so"'); sub(3, 'one with no events in either group has no RR or OR."', 'its RD changes a little); with no events at all, no RR or OR."')
sub(6, 'prediction interval, where the true effect of a new study"', 'prediction interval, where the true effect of a new study would"'); sub(6, 'would fall (Higgins, Thompson, and Spiegelhalter, 2009); it"', 'fall 95 times in 100 if the model holds (Higgins et al., 2009)."')
sub(6, '"uses the t-distribution with (k " + mqMn + " 2) df, so it needs 3 studies."', '"An arrowhead: it runs on, off the plot.  It needs 3 studies."')
sub(7, '"chi-square distribution with (k " + mqMn + " 1) df, and the p-value is the"', '"chi-square distribution with (k " + mqMn + " 1) degrees of freedom (df)."'); sub(7, 'probability of a Q at least this large."', 'The p-value: the probability of a Q at least this large."')
sub(8, 'SE down, with the most precise studies at the top.  If the"', 'SE (standard error) down, the most precise studies on top.  If"'); sub(8, 'studies differ only at random, they spread out evenly on both"', 'the studies differ only at random, they spread evenly on both"')
sub(8, 'from 0 is evidence of an uneven funnel.  Sterne et al. (2011)"', 'from 0 (a small p) means uneven.  Sterne et al. (2011)"')
pg[12] += '''  mqLn("SE, the standard error: how far an estimate typically lies", 157, mqBLUE);
  mqLn("from the true value.  Fisher's z: r on a scale where its SE", 170, mqBLUE);
  mqLn("depends on n alone.  z: the estimate divided by its SE.", 183, mqBLUE);
'''
S.t = S.t[:i] + join(pg, 'mq', 'mqPgEnd', '  LOCAL hpT;\n', '  hpT := CHAR(964) + CHAR(178);\n') + '\n' + S.t[j:]
r('  IF muI == 7 THEN mqHelp(); END;', '  IF muI == 7 THEN mqHelp(2); END;')
# ---- the start
r('"beta ver02", G1, 244', '"beta ver03", G1, 244')
r('"the combined result; tap a study, and Drop leaves it out."', '"the combined result.  First tap a study, then Drop leaves it out."')
r('"(One study), and has thirteen help pages."', '"(One study).  Tap the lines of results for help on them."')
r('  LOCAL ttAd, ttNo, ttH, ttS, ttA2, ttC2;\n', '  LOCAL ttAd, ttNo, ttH, ttA2, ttC2;\n')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('    mqVals();\n    mqDraw();\n', '    // beta ver03: mnNew = 1 when the plot has to be drawn again\n    IF mnNew == 1 THEN mqVals(); mqDraw(); END;\n    mnNew := 0;\n')
r('        mqTap(mnX, mnY);\n', '        mnNew := mqTap(mnX, mnY);\n')
r('      IF mnK == 2 THEN                                     // Up', '      IF mnK == 2 OR mnK == 12 OR mnK == 7 OR mnK == 8 THEN mnNew := 1; END;\n      IF mnK == 2 THEN                                     // Up')
r('    IF mnAct == 1 THEN mqDrop(); END;\n', '    IF mnAct > 0 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN mqDrop(); END;\n')
S.save()
META = dict(changed=[
 ('The forest plot says in a sentence what the combined number means:', '"Risk ratio below 1: fewer events in group 1 (vaccine)." or "The 95% CI holds 1 (no effect): the direction is not settled." It had numbers only. "95% CI" now stands before the interval.'),
 ('A line that runs off the plot ends in an arrowhead.', 'With trials 1 to 5 of the CBT set dropped, the prediction interval runs from 0.011 to 32.0; it was cut at 0.032 and 6.8 with an end bar at each cut, as if it ended there.'),
 ('On the page of a ratio and its CI, z is "ln(estimate)/SE".', 'It said "estimate/SE" beside an estimate of 0.810 and an SE of 0.0752, which would be 10.8, not -2.80.'),
 ('Where 0.5 was added, the page says that RD is not exactly the difference of the two percentages.', '0 of 10 and 0 of 100 show 0.0% and 0.0% and an RD of 0.041.'),
 ('One study with nearly all the weight no longer stops the program.', 'An SE of 0.000000001 beside ordinary ones gave a division by 0. The number C of tau-squared is now worked out from the pairs of studies, without a subtraction.'),
 ('A percentage that is not 0 or 100 never reads as 0.0 or 100.0:', '"more than 99.9% of group 2", "< 0.1%". A correlation of 0.9999 no longer reads 1.000.'),
 ('The prediction interval is where a new study\'s true effect would fall 95 times in 100, if the model holds.', 'Help 6 said that it would fall there.'),
 ('The funnel plot says what Egger\'s test found,', 'with 10 studies or more: "The test finds the funnel uneven." or "The test does not find the funnel uneven."'),
 ('Help opens at the page about the screen:', 'Enter on the funnel plot, the table and the seven pages of One study, and a tap on the lines of results. Help explains df, SE, z and Fisher\'s z.'),
 ('The forms give their limits and come back after a refusal.', 'An SD or an SE below 0.000000001 and a p-value below 1E-99 are refused. r is from -0.999999 to 0.999999.'),
 ('A key or a tap without a job draws nothing.', 'The opening page says what to do first.')],
 fixed=[('A prediction interval wider than the plot looked as if it ended at the plot\'s edge', 'Its two ends were held inside the plot, and the end bars were drawn there'),
  ('A formula on the screen did not give the number beside it (z of a ratio)', 'The words were written for a difference; a ratio is worked out in logarithms'),
  ('One study with nearly all the weight stopped the program', 'A subtraction of two numbers that agree to 12 digits gave 0, and then came a division by it')],
 steps=['The opening page: every line is whole.', 'The forest plot: four lines of text under the axis touch neither the axis labels, nor each other, nor the soft keys.', 'Menu, CBT, then five times Drop and Down: both ends of the magenta line of Random are arrowheads, and "The 95% CI holds 1 (no effect): the direction is not settled." is whole.', 'Tap the line that starts with Q: help 7/13 opens; Esc comes back.', 'Funnel: "The test finds the funnel uneven." or "does not" stands under Egger\'s line; Enter opens help 8/13, and Esc brings the funnel back.', 'Table: Enter opens help 5/13 from its first page and 7/13 from its last.', 'Menu, One study, two means, 20 20 2 20 10 2: "more than 99.9% of group 2, if both are normal with one SD." is whole.', 'One study, 2 x 2 table, 0 10 0 100: the two orange lines about RD and the two gray lines under them do not touch.', 'One study, a ratio: "z = ln(estimate)/SE = -2.80".', 'One study, r = 0.9999, n = 10: "r = 0.999900".', 'Help pages 2, 3, 6, 7, 8 and 12: every line is whole.'],
 choices=[('A table with a 0 has 0.5 added to each of its four counts, for RD too, as the R package metafor does', 'the page says so and what it does to RD; help page 3 repeats it'), ('Tau-squared is by the method of DerSimonian and Laird (1986)', 'help page 6 names it and gives the formula')],
 limits='From 2 to 15 studies. The articles were not opened again: the credits rest on the program\'s own notes. The CBT counts have one source only, the R package metadat, as help page 10 says.',
 book=['If the text gives the four lines under the forest plot, there is a new one in words, and the interval now reads "95% CI 0.601 to 0.704".', 'If it copies "z = estimate/SE" for a ratio, that is ln(estimate)/SE.', 'A picture of the forest plot, the funnel plot or a page of One study needs a new capture.'],
 same='No estimate, interval, Q, tau-squared, weight or p-value changed for the same entries.')
