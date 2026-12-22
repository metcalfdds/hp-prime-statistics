"""fix_TrendTest.py: builds TrendTest beta ver03 from beta ver02 (round 113)"""
from pk import *
S = Prg('TrendTest', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 113: THE FOUR-POINT STANDARD.  An opening page says what the program is for and what
//   to do first.  One sentence on the results and under the plot says what the two tests mean together.  The letter p
//   is the p-value only; a level's proportion is called a proportion.  A wrong number in a form brings that form back
//   with everything that was typed.  Scores that lie close together are taken from their own mean, so 999.999 and
//   1,000 no longer divide by 0.  A note says when expected counts are below 5.  The letters of the two formulas are
//   explained beside them.  The 0 key restores (47; until now the 1 key did).  Help opens at the page of the view
//   last seen, and has two more pages: the odds ratios and the words, and the limits and sources.
''')
r('LOCAL trCxA, trCxB, trCxSa, trCxSb;\n', '''LOCAL trCxA, trCxB, trCxSa, trCxSb;
LOCAL trLV, trSml;
//  beta ver03: trLV the page last seen (as in trView); trSml how many
//  expected counts are below 5
''')
r('trShow()\nBEGIN\n', '''trQuiet()
BEGIN
  // beta ver03: let go of keys and finger after a form or a message
  trDrain();
  REPEAT UNTIL GETKEY == -1;
END;

trShow()
BEGIN
''')
# ---- the sums, from the mean of the scores
S.cut('  trNT := 0; trAT := 0; cpSxa := 0; cpSxn := 0; cpSxxn := 0;', '  trPT := 2 * NORMALD_CDF', '''  // beta ver03: every score is taken from the first one, and the squares
  // from the mean, so that scores close together keep their digits
  trNT := 0; trAT := 0; cpSxa := 0; cpSxn := 0; cpSxx := 0;
  FOR cpI FROM 1 TO trK DO
    trNT := trNT + trTot(cpI);
    trAT := trAT + trA(cpI);
    cpSxa := cpSxa + (trX(cpI) - trX(1)) * trA(cpI);
    cpSxn := cpSxn + (trX(cpI) - trX(1)) * trTot(cpI);
  END;
  FOR cpI FROM 1 TO trK DO
    cpSxx := cpSxx + trTot(cpI) * (trX(cpI) - trX(1) - cpSxn / trNT)^2;
  END;

  // the trend: S and its variance V (Mantel 1963), chi-square = S^2 / V
  trS := cpSxa - trAT * cpSxn / trNT;
  trV := trAT * (trNT - trAT) / (trNT * (trNT - 1)) * cpSxx;
  trX2T := trS^2 / trV;
''')
r('LOCAL cpI, cpSxa, cpSxn, cpSxxn, cpEa, cpEb;', 'LOCAL cpI, cpSxa, cpSxn, cpEa, cpEb;')
r('  trX2P := 0;\n', '  trX2P := 0; trSml := 0;\n')
r('    trX2P := trX2P + (trA(cpI)', '    IF cpEa < 5 THEN trSml := trSml + 1; END;\n    IF cpEb < 5 THEN trSml := trSml + 1; END;\n    trX2P := trX2P + (trA(cpI)')
S.cut('  trXbar := cpSxn / trNT;\n', '  trB := trS / cpSxx;', '  trXbar := trX(1) + cpSxn / trNT;\n')
# ---- the entry
S.cut('  enX := trAsk(enK, "Scores, in order', '  trK := enK; trTot := enN;', '''  // beta ver03: each form is checked at once and comes back with the
  // numbers as they were typed
  trQuiet();
  enBad := 1;
  WHILE enBad > 0 DO
    enX := trAsk(enK, "Scores, in order of exposure", "Score",
      "0, 1, 2 ... or the dose, -1,000 to 1,000", enDX);
    trQuiet();
    IF SIZE(enX) == 0 THEN RETURN 0; END;
    enBad := 0; enDX := enX;
    FOR enI FROM 1 TO enK DO
      IF enI > 1 THEN
        IF enX(enI) <= enX(enI - 1) THEN enBad := 1; END;
      END;
    END;
    FOR enI FROM 1 TO enK DO
      IF ABS(enX(enI)) > 1000 THEN enBad := 2; END;  // beta 3l (Round 10)
    END;
    IF enBad == 1 THEN MSGBOX("Scores must increase from level 1 to level " + trCm(STRING(enK, 2, 0)) + ": the levels are ordered, and the order is the point of the test."); trQuiet(); END;
    IF enBad == 2 THEN MSGBOX("A score must be from -1,000 to 1,000."); trQuiet(); END;
  END;

  enBad := 1;
  WHILE enBad > 0 DO
    enA := trAsk(enK, "Cases (with the outcome)", "Cases",
      "Cases at this level, 0 to its total", enDA);
    trQuiet();
    IF SIZE(enA) == 0 THEN RETURN 0; END;
    enDA := enA;
    enN := trAsk(enK, "Totals (everyone at the level)", "Total n",
      "How many people are at this level, at most 99,999", enDN);
    trQuiet();
    IF SIZE(enN) == 0 THEN RETURN 0; END;
    enDN := enN;
    enBad := 0; enL := 0;
    FOR enI FROM enK DOWNTO 1 DO
      IF enA(enI) < 0 OR enA(enI) > enN(enI) THEN enBad := 2; enL := enI; END;
    END;
    FOR enI FROM enK DOWNTO 1 DO
      IF enN(enI) <= 0 THEN enBad := 1; enL := enI; END;
      IF enN(enI) > 99999 THEN enBad := 5; enL := enI; END;      // beta 3i: the table's reach
    END;
    FOR enI FROM enK DOWNTO 1 DO
      IF FP(enA(enI)) <> 0 OR FP(enN(enI)) <> 0 THEN enBad := 4; enL := enI; END;
    END;
    IF enBad == 0 THEN
      IF trSum(enA) == 0 OR trSum(enA) == trSum(enN) THEN enBad := 6; END;
    END;
    enM := "";
    IF enBad == 1 THEN enM := "Every total n must be above 0. Level " + STRING(enL, 2, 0) + " has " + trXStr(enN(enL)) + "."; END;
    IF enBad == 2 THEN enM := "Cases must be from 0 to the total of the level. Level " + STRING(enL, 2, 0) + " has " + trCm(trXStr(enA(enL))) + " cases and a total of " + trCm(trXStr(enN(enL))) + "."; END;
    IF enBad == 4 THEN enM := "Cases and totals count people: whole numbers only. Look at level " + STRING(enL, 2, 0) + "."; END;
    IF enBad == 5 THEN enM := "A level's total can be at most 99,999: the results table shows its numbers whole up to there."; END;
    IF enBad == 6 THEN enM := "Every level has the same outcome (all cases, or none), so there is no trend to test."; END;
    IF enBad > 0 THEN MSGBOX(enM); trQuiet(); END;
  END;

''')
r('  LOCAL enDX, enDA, enDN;\n', '  LOCAL enDX, enDA, enDN, enL, enM;\n')
# ---- examples
r('trLbl := "Example: snoring and heart disease";', 'trLbl := "Snoring and heart disease (Norton and Dunn, 1985)";')
r('  IF exI == 0 THEN RETURN 0; END;\n  CASE', '  trQuiet();\n  IF exI == 0 THEN RETURN 0; END;\n  CASE')
r('  IF ABS(xsV) >= 0.01 THEN RETURN STRING(xsV, 2, 2); END;\n', '  IF ABS(xsV) >= 0.01 AND FP(ROUND(100 * xsV, 6)) == 0 THEN RETURN STRING(xsV, 2, 2); END;   // beta ver03: 0.125 was shown as 0.13\n')
# ---- page 1
i = S.t.index('trPage1()\nBEGIN'); i = S.t.rindex('\n\n', 0, i)
S.t = S.t[:i] + '''

// beta ver03: the two p-values in one sentence, at the 5% level.
trSay()
BEGIN
  LOCAL syW;
  syW := "rises"; IF trB < 0 THEN syW := "falls"; END;
  IF trPT < 0.05 THEN
    IF trDFD >= 1 AND trPD < 0.05 THEN RETURN "The proportion " + syW + " with the score, but not along a straight line."; END;
    IF trDFD >= 1 THEN RETURN "The proportion " + syW + " steadily with the score."; END;
    RETURN "The proportion " + syW + " from level 1 to level 2.";
  END;
  IF trDFD >= 1 AND trPD < 0.05 THEN RETURN "The levels differ, but there is no clear steady rise or fall."; END;
  IF trDFD >= 1 THEN RETURN "No clear rise or fall with the score (p is 0.05 or more)."; END;
  RETURN "No clear difference between the levels (p is 0.05 or more).";
END;''' + S.t[i:]
r('  TEXTOUT_P("χ² test for linear trend", G1, 10, 6, 2, trBLUE);\n', '  TEXTOUT_P("χ² test for linear trend", G1, 10, 6, 2, trBLUE);\n  TEXTOUT_P("scores: " + trScName(), G1, 206, 9, 1, trGRAY, 106);\n')
r('  TEXTOUT_P("p", G1, 212, 46, 1, trGRAY);\n', '  TEXTOUT_P("prop.", G1, 212, 46, 1, trGRAY);\n')
r('  TEXTOUT_P("fit = cases the WLS line predicts (they sum to A)", G1, 10, 134, 1, trMAG, 300);\n', '''  IF trSml > 0 THEN
    TEXTOUT_P(IFTE(trSml == 1, "1 expected count is", STRING(trSml, 2, 0) + " expected counts are") + " below 5, so the p-values are rough.", G1, 10, 134, 1, trRED, 300);
  ELSE
    TEXTOUT_P("fit: the cases that the line below gives; prop. = cases/n", G1, 10, 134, 1, trMAG, 300);
  END;
''')
S.cut('  rsDec := trDecOf(trB);\n', '  TEXTOUT_P("1/4, ', '''  // beta ver03: a slope below 0.001 is written for 1,000 units of score
  rsDec := trDecOf(trB); rsU := 1;
  IF ABS(trB) < 0.001 AND trB <> 0 THEN rsU := 1000; END;
  IF rsU == 1000 THEN rsDec := trDecOf(1000 * trB); END;
  rsS := IFTE(trB < 0, " - ", " + ") + trCm(trFx(rsU * ABS(trB), rsDec)) + IFTE(rsU == 1, " * score", " * score/1,000");
  TEXTOUT_P("WLS line:  proportion = " + trCm(trFx(trA0, MAX(4, IFTE(rsU == 1, rsDec, 4)))) + rsS, G1, 10, 182, 1, trGRAY, 300);
  TEXTOUT_P(trSay(), G1, 10, 193, 1, #000000h, 303);
''')
r('  LOCAL rsI, rsY, rsS, rsDec, rsF;\n  LOCAL rsFt;', '  LOCAL rsI, rsY, rsS, rsDec, rsF;\n  LOCAL rsFt, rsU;')
# ---- page 2
r('trCm(trFx(trX2P, 2)) + " = trend " + trCm(trFx(trX2T, 2)) + " + departure " + trCm(trFx(trX2D, 2))', 'trCm(trFx(trX2P, 3)) + " = trend " + trCm(trFx(trX2T, 3)) + " + departure " + trCm(trFx(trX2D, 3))')
# ---- page 3
S.cut('  IF trHald == 1 THEN\n    TEXTOUT_P("Zero cell: +0.5 in every cell (Haldane).", G1, 10, 114', '  TEXTOUT_P("3/4, ', '''  TEXTOUT_P("At level " + STRING(trK, 2, 0) + " the odds are " + trCm(trOrStr(trOR(trK))) + " times those at level 1.", G1, 10, 113, 1, #000000h, 303);
  IF trHald == 1 THEN
    TEXTOUT_P("A cell is 0, so 0.5 is added to every cell (Haldane; help 4).", G1, 10, 125, 1, trRED, 303);
  END;
  TEXTOUT_P(trChi + " trend = S² / V  (1 df),  where", G1, 10, 139, 1, #000000h);
  TEXTOUT_P("S = sum(x a) - A sum(x n) / N", G1, 10, 150, 1, #000000h);
  TEXTOUT_P("V = A (N-A) / (N² (N-1)) * [ N sum(x² n) - (sum x n)² ]", G1, 10, 161, 1, #000000h, 303);
  TEXTOUT_P("x = score, a = cases and n = people at a level;", G1, 10, 175, 1, trGRAY, 303);
  TEXTOUT_P("A = all the cases, N = all the people.", G1, 10, 186, 1, trGRAY, 303);
''')
# ---- the plots
S.cut('  TEXTOUT_P("Pearson " + trChi + " = " + trCm(trFx(trX2P, 2)), G1, 6, 194,', '  TEXTOUT_P("drag a dot', '  TEXTOUT_P(trSay(), G1, 6, 194, 1, #000000h, 312);\n')
r('  TEXTOUT_P("ref", G1, doX - 8, doY + 3, 1, doCol);', '  TEXTOUT_P("ref", G1, doX - 8, IFTE(doY - 17 > trPTop, doY - 17, doY + 6), 1, doCol);   // beta ver03: it stood on the axis')
r('''    TEXTOUT_P("Woolf 95% CI", G1, 6, 182, 1, trGRAY, 310);''', '''    IF trSel == 1 THEN
      TEXTOUT_P("Every other level is compared with this one.", G1, 6, 182, 1, trGRAY, 310);
    ELSE
      TEXTOUT_P("The odds of the outcome here, divided by those at level 1.", G1, 6, 182, 1, trGRAY, 310);
    END;''')
# ---- the view
r('  LOCAL vwSl, vwStp, vwLo, vwHi, vwA;\n', '  LOCAL vwSl, vwStp, vwLo, vwHi, vwA, vwDrw;\n')
r('  vwV := vwStart; vwOld := 0; vwGo := 1;\n', '  vwV := vwStart; vwOld := 0; vwGo := 1; vwDrw := 1;\n')
r('    vwOld := vwV;\n    trDrawView(vwV);\n', '    vwOld := vwV; trLV := vwV;\n    // beta ver03: a key without a job draws nothing\n    IF vwDrw == 1 THEN trDrawView(vwV); END;\n    vwDrw := 1;\n')
r('      IF vwK == 42 THEN vwSl := 5; END;          // 0   = Restore\n', '''      IF vwK == 47 THEN vwSl := 5; END;          // 0   = Restore (beta ver03: 42 is the 1 key)
      vwDrw := vwK == 4 OR vwK == 50 OR vwK == 47 OR vwK == 7 OR vwK == 8 OR vwK == 30 OR vwK == 45 OR (vwV == 4 AND (vwK == 2 OR vwK == 12));
''')
# ---- help
r('trHelp()\nBEGIN\n', 'trHelp(hpS)\nBEGIN\n  // beta ver03: hpS is the page to open at\n  IF hpS <= 1 THEN\n')
S.t = S.t.replace('TrendTest help 1/3', 'TrendTest help 1/5').replace('TrendTest help 2/3', 'TrendTest help 2/5').replace('TrendTest help 3/3', 'TrendTest help 3/5')
a = S.t.index('trHelp(hpS)'); b = S.t.index('\nEND;\n', a); h = S.t[a:b]; q = '  IF trWaitAny() == 4 THEN RETURN; END;\n'; assert h.count(q) == 2
p = h.split(q); h = p[0] + q + '  END;\n  IF hpS <= 2 THEN\n' + p[1] + q + '  END;\n  IF hpS <= 3 THEN\n' + p[2]
h = h.replace('"Restore = undo the drags;"', '"Restore = the counts and the scores as you entered them;"').replace('TEXTOUT_P("any key = menu", G1, 12, 220, 1, trFOOT);\n  BLIT_P(G0, 0, 0, G1);\n  trWaitAny();', 'TEXTOUT_P("any key = page 4, Esc = menu", G1, 12, 220, 1, trFOOT);\n  BLIT_P(G0, 0, 0, G1);\n  IF trWaitAny() == 4 THEN RETURN; END;')
def page(n, title, col, fill, L, foot):
    o = '  END;\n  // ---- %d (beta ver03) ----\n  IF hpS <= %d THEN\n  DIMGROB_P(G1, 320, 240, #FFFFFFh);\n  RECT_P(G1, 4, 4, 315, 235, %s, %s);\n  TEXTOUT_P("TrendTest help %d/5: %s", G1, 12, 8, 2, %s);\n' % (n, n, col, fill, n, title, col); y = 28; last = L[0][0]
    for c, s in L:
        if c != last: y += 4
        o += '  TEXTOUT_P("%s", G1, 12, %d, 1, %s, 300);\n' % (s, y, {'K': '#000000h', 'M': 'trMAG', 'G': 'trGRAY', 'N': 'trGRN', 'B': 'trBLUE', 'R': 'trRED'}[c]); y += 13; last = c
    if y - 13 > 207: sys.exit('help %d: %d' % (n, y - 13))
    return o + '  TEXTOUT_P("%s", G1, 12, 220, 1, trFOOT);\n  BLIT_P(G0, 0, 0, G1);\n' % foot
h += page(4, 'Odds ratios, and the words', 'trMAG', 'trLMAG', [
 ('K', 'Odds: cases divided by the others, a/(n-a). Odds ratio, OR: odds'), ('K', 'at a level divided by the odds at level 1. OR = 1: no difference.'),
 ('M', 'Woolf 95% CI: from OR divided by e^(1.96 SE) to OR times it,'), ('M', 'where SE² = 1/a + 1/(n-a), added up for the two levels.'), ('M', 'With a count of 0 this fails, so 0.5 is added to every count, as'), ('M', 'Haldane proposed.'),
 ('B', 'Proportion, prop.: cases/n. p, the p-value: the probability of'), ('B', 'data as far from no trend as these, or further, without a trend.'),
 ('N', 'WLS, weighted least squares: a level with more people weighs'), ('N', 'more. SE, standard error: how far results vary by sample.'),
 ('G', 'Midranks: line everyone up by level; a level gets the average place'), ('G', 'of its people. They need no doses, but follow the group sizes.')], 'any key = page 5, Esc = menu') + '  IF trWaitAny() == 4 THEN RETURN; END;\n'
h += page(5, 'Limits and sources', 'trGRAY', 'trLBLU', [
 ('K', '2 to 6 levels, at most 99,999 people in each. The p-values are'), ('K', 'approximate, and rough when expected counts are below 5.'),
 ('R', 'A trend is not a cause: something else may rise with the level.'), ('R', 'A teaching aid. Do not rest a decision on it.'),
 ('B', 'Sources: P. Armitage, Biometrics 11 (1955), 375-386. N. Mantel,'), ('B', 'J. Amer. Stat. Assoc. 58 (1963), 690-700. Snoring: P. G. Norton'), ('B', 'and E. V. Dunn, British Medical Journal 291 (1985), 630-632.'),
 ('K', 'Home after a run: TR_X2T and TR_P, the trend and its p; TR_X2 and'), ('K', 'TR_DF, Pearson; TR_OR, the odds ratios; TR_B, the slope.'),
 ('G', 'TrendTest beta ver03, December 2026. Roger D. Metcalf,'), ('G', 'written with AI assistance (Anthropic Claude).')], 'any key = menu') + '  trWaitAny();\n  END;'
S.t = S.t[:a] + h + S.t[b:]
# ---- opening page and menu
i = S.t.index('EXPORT TrendTest()\nBEGIN')
S.t = S.t[:i] + '''// beta ver03: the opening page.
trWelcome()
BEGIN
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  RECT_P(G1, 4, 4, 315, 235, trORNG, trLORN);
  TEXTOUT_P("TrendTest", G1, 14, 10, 3, trBLUE, 292);
  TEXTOUT_P("Does the outcome become more common, or less, as the", G1, 14, 42, 1, #000000h, 292);
  TEXTOUT_P("exposure goes up? Think of dose, hours of sleep, or prior", G1, 14, 55, 1, #000000h, 292);
  TEXTOUT_P("convictions: levels with an order.", G1, 14, 68, 1, #000000h, 292);
  TEXTOUT_P("At each level you count the people and the cases, those with", G1, 14, 88, 1, #000000h, 292);
  TEXTOUT_P("the outcome. The χ² test for trend asks whether the proportion", G1, 14, 101, 1, #000000h, 292);
  TEXTOUT_P("rises or falls steadily.", G1, 14, 114, 1, #000000h, 292);
  TEXTOUT_P("What to do: choose Examples in the menu, then Snoring and", G1, 14, 134, 1, trGRN, 292);
  TEXTOUT_P("heart disease. Read the last line, then press Prop and drag", G1, 14, 147, 1, trGRN, 292);
  TEXTOUT_P("a dot. Your own counts go in with Enter data.", G1, 14, 160, 1, trGRN, 292);
  TEXTOUT_P("Help has five pages.", G1, 14, 180, 1, trGRAY, 292);
  TEXTOUT_P("Any key or tap = start", G1, 14, 200, 2, trFOOT, 292);
  TEXTOUT_P("TrendTest beta ver03", G1, 14, 220, 1, trGRAY, 292);
  BLIT_P(G0, 0, 0, G1);
  trWaitAny();
END;

''' + S.t[i:]
r('  trInit();\n  mnRun := 1;\n', '  trInit();\n  trWelcome();\n  mnRun := 1;\n')
r('  trCasOK := 0; trCasMx := 4000;', '  trLV := 1; trSml := 0;\n  trCasOK := 0; trCasMx := 4000;')
r('      "Quit"});\n    CASE\n      IF mnI == 0', '      "Quit"});\n    trQuiet();\n    CASE\n      IF mnI == 0')
r('first.");\n      END;\n', 'first.");\n        trQuiet();\n      END;\n')
r('IF mnI == 2 AND trHas == 1 THEN trView(1); END;', 'IF mnI == 2 AND trHas == 1 THEN trView(IFTE(trLV == 4 OR trLV == 5, 1, trLV)); END;')
r('      IF mnI == 6 THEN trHelp(); END;', '      IF mnI == 6 THEN trHelp(IFTE(trHas == 0, 1, IFTE(trLV == 3, 4, IFTE(trLV == 4 OR trLV == 5, 2, 1)))); END;')
S.save()
META = dict(changed=[
 ('An opening page', 'that says what the test is for and what to do first. The program opened with a menu of seven lines and no word of explanation.'),
 ('One sentence from the two tests together,', 'on the results and under the plot: "The proportion rises steadily with the score." "The levels differ, but there is no clear steady rise or fall."'),
 ('p is the p-value, and nothing else.', 'On the first page it was also the head of the column of proportions and the left side of the line. These say "prop." and "proportion".'),
 ('A wrong number brings its own form back,', 'with everything that was typed, and names the level: "Level 2 has 20 cases and a total of 10." Until now up to 18 numbers were gone.'),
 ('Scores that lie close together work.', '999.999 and 1,000 were accepted, and then the program divided by 0.'),
 ('"2 expected counts are below 5, so the p-values are rough."', 'Nothing said so before.'),
 ('The two formulas explain their letters,', 'and a sentence reads the odds ratio: "At level 4 the odds are 7.561 times those at level 1."'),
 ('The slope with large scores is written for 1,000 units of score,', 'where midranks gave "0.000001 * score". A score of 0.125 is shown as 0.125, not 0.13. The sum on page 2 has three decimals, so that it adds up.'),
 ('The 0 key restores.', 'The program looked for key 42, which is the 1 key; the 0 key is 47.'),
 ('Help opens at the page of the view last seen,', 'and has two more pages: the odds ratios and the words, and the limits and the sources. Results comes back to the page last seen. "ref" no longer stands on the axis of the odds ratio plot. A key without a job draws nothing.')],
 fixed=[('Scores close together divided by 0', 'The variance was a difference of two large sums, which came out as 0 in 12 digits'),
  ('One wrong number threw all the typed numbers away', 'All three forms were checked at the end, and the program went back to the menu'),
  ('The letter p had two meanings on one page', 'The proportion and the p-value are both written p in textbooks'),
  ('The 0 key did nothing and the 1 key restored', 'The wrong key number'),
  ('The slope with midranks was cut to one digit', 'At most six decimals')],
 steps=['The opening page: every line is whole; then the menu.', 'Examples, Snoring: "scores: as entered" at the top right, and "The proportion rises steadily with the score." as the last line.', 'Right, Right: "At level 4 the odds are 7.561 times those at level 1." The formula for V fits in one line.', 'OR: "ref" stands above the circle at level 1.', 'Scores twice: midranks. Menu, Results: "* score/1,000". The 0 key: "scores: as entered".', 'Data, 3 levels: 1, 2, 4; 1, 20, 3; 10, 10, 10: "Level 2 has 20 cases and a total of 10." The form of the cases comes back with 1, 20, 3.', 'Enter data, 2 levels: 999.999 and 1,000; 3 and 0; 10 and 10: a page of results, with "2 expected counts are below 5".', 'Prop: the plot draws itself; drag a dot; the sentence under it follows.', 'Right three times from page 1: the page of the CAS, with exact fractions.', 'Help 1 to 5: every line is whole.'],
 choices=[('The program prints Mantel\'s (N−1) form, where R and SAS print Armitage\'s N form', 'help page 3 says so, with both numbers for the snoring data'), ('0.5 is added to every count when one is 0', 'page 3 and help page 4 say so')],
 limits='The lines that the CAS writes on page 4 were not run: the simulation has no CAS and showed the page of decimals. They did not change.',
 book=['The first results page changed: "prop." heads the column, the line reads "proportion = ...", and the scores are named at the top right.', 'The program opens with a page, not with its menu: a key comes first.', 'Help has five pages, not three.', 'A picture of a results page, a plot or the help needs a new capture.'],
 same='No χ², p-value, limit, odds ratio or slope changed for the tables that worked before.')
