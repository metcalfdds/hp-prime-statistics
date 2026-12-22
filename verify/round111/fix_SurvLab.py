from pk import *
S = Prg('SurvLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 111: the four-point standard (verify/standard/README.md).
//   * What S(t) is stood nowhere.  The Kaplan-Meier page says it under the plot, with its numbers: "S is the
//     proportion not yet re-arrested: 90% (aid), 85% (no aid)".  The life table and H(t) have a sentence too.
//   * Times below 1 are shown with the decimals they need: a time of 0.004 read "0", and so did every mark of its axis.
//   * The width of the life table: the form names its smallest and largest value, and both are kept to.  "The width
//     must be more than 0" was followed by a second refusal; 1,000,000 was taken.
//   * Help has a page of words and a page of limits and sources, and opens from every page at the page that fits
//     (soft key or Enter menu).
//   * The opening page says "Loading" while it loads (about 4 s on a G1), and what to do first.  A plot of more than
//     30 steps says "Drawing".  On the median page a key without a job no longer works everything out again.
//   * CI in the H(t) view says that the interval belongs to S(t).  A page that cannot be shown goes back to the
//     page it was asked from.  Keys and the finger are let go after every menu, form and message.
''')
r('// SURVLAB - beta ver02  (13 Dec 2026)', '// SURVLAB - beta ver03  (22 Dec 2026)')
r('LOCAL svZ, svTapX, svTapY;\n', '''LOCAL svZ, svTapX, svTapY;

// beta ver03: svNot = "not yet re-arrested" or "with no event yet"
LOCAL svNot;
sv_Help();
''')
r('''// Drain, wait for a key OR''', '''// beta ver03: let go of the finger and of every waiting key
sv_Quiet()
BEGIN
  sv_Drain();
  REPEAT UNTIL GETKEY == -1;
END;

// Drain, wait for a key OR''')
# ---- times
S.cut('sv_TS(tsT)\nBEGIN\n', 'END;\n\n', '''sv_TS(tsT)
BEGIN
  // beta ver03: from 1 up at most two decimals, below 1 as many as needed, up to six
  LOCAL tsD, tsM;
  tsM := IFTE(ABS(tsT) >= 1, 2, 6);
  FOR tsD FROM 0 TO tsM DO
    IF ABS(tsT - ROUND(tsT, tsD)) < 0.0000001 THEN RETURN STRING(ROUND(tsT, tsD), 2, tsD); END;
  END;
  IF ABS(tsT) >= 0.1 THEN tsM := MIN(tsM, 3); ELSE tsM := MIN(6, 2 - FLOOR(LOG(ABS(tsT)))); END;
  IF ABS(tsT) >= 1 THEN tsM := 2; END;
  RETURN STRING(ROUND(tsT, tsM), 2, tsM);
''')
# ---- Kaplan-Meier page: one line more
r('sv_Box(44, 30, 312, 144);\n  sv_EvList();', 'sv_Box(44, 30, 312, 132);                  // beta ver03: 144 until now, a line of words is below\n  sv_EvList();')
r('TEXTOUT_P("at risk", G1, 0, 148, 1, svGRAY, 40);', 'TEXTOUT_P("at risk", G1, 0, 136, 1, svGRAY, 40);'); r('kbY := 148 + 12 * kbI;', 'kbY := 136 + 12 * kbI;')
r('  rfLy := 184;\n', '  rfLy := 172;\n'); r('kvY > svPB + 3 AND kvY < 180', 'kvY > svPB + 3 AND kvY < 170')
r('''  IF svM > 150 THEN
    sv_Busy(''', '''  IF svM > 30 AND svM <= 150 THEN sv_Busy("Drawing " + sv_I(svM) + " steps ..."); END;   // beta ver03
  IF svM > 150 THEN
    sv_Busy(''')
S.cut('  IF SIZE(svRows) == 1 THEN\n    // one curve', '  IF DIM(svInfo) > 0 THEN\n    TEXTOUT_P(svInfo, G1, 4, 208,', '''  // beta ver03: what S(t) or H(t) is, with the numbers just read
  IF svView == 1 THEN rfTx := "S is the proportion " + svNot + ": "; ELSE rfTx := "H(t) adds up the risks so far: "; END;
  rfN := 0;
  FOR rfI FROM 1 TO SIZE(svRows) DO
    rfR := svRows(rfI);
    IF svCurT <= svLast(rfR) + 0.0000001 THEN
      rfS := 1; rfH := 0;
      IF rfJ > 0 THEN rfS := svSv((rfR - 1) * svM + rfJ); rfH := svHz((rfR - 1) * svM + rfJ); END;
      IF rfN == 1 THEN rfTx := rfTx + ", "; END;
      IF svView == 1 THEN rfTx := rfTx + sv_F(100 * rfS, IFTE(SIZE(svRows) == 1, 1, 0)) + "%"; ELSE rfTx := rfTx + sv_F(rfH, 2); END;
      IF SIZE(svRows) == 2 THEN rfTx := rfTx + " (" + svGSh(rfR) + ")"; END;
      rfN := 1;
    END;
  END;
  IF rfN == 0 THEN rfTx := "Nobody was followed longer: the curves end here"; END;
  TEXTOUT_P(rfTx + ".", G1, 4, 196, 1, #000000h, 314);
''')
r('TEXTOUT_P(svARL + svARR + " = event, tap plot = read, Ent = menu, Esc = back", G1, 4, 208, 1, svFOOT, 314);', 'TEXTOUT_P(svARL + svARR + " = event, tap plot = read, Ent = menu, help; Esc = back", G1, 4, 208, 1, svFOOT, 314);')
r('DRAWMENU({kkB, "Median", "Test", "Life", "Back", "More"});', 'DRAWMENU({kkB, "Median", "Test", "Life", "Help", "More"});')
r('''          IF kvSl == 5 THEN
            kvNx := 0; kvGo := 0;
''', '''          IF kvSl == 5 THEN
            IF svSKP == 1 THEN kvNx := 0; kvGo := 0; ELSE sv_Help(2); END;
''')
r('''  IF kaA == 1 THEN svCIT := 3 - svCIT; sv_CIs(); sv_AxY(); svDirty := 1; RETURN -1; END;
''', '''  IF kaA == 1 THEN
    // beta ver03: said in the H(t) view, as for Band and Zoom
    IF svView == 1 THEN svCIT := 3 - svCIT; sv_CIs(); sv_AxY(); svDirty := 1;
    ELSE svInfo := "The CI belongs to the S(t) view"; svInfC := svGRAY; END;
    RETURN -1;
  END;
''')
r('''  IF kaA == 8 THEN RETURN 4; END;
  RETURN 0;
''', '''  IF kaA == 8 THEN RETURN 4; END;
  IF kaA == 9 THEN sv_Help(2); RETURN -1; END;
  RETURN 0;
''')
r('"Log-rank test", "Life table", "Main menu"});\n  REPEAT kmK', '"Log-rank test", "Life table", "Help", "Main menu"});\n  REPEAT kmK')
# ---- the Go to menu
r('sv_GoMenu()\nBEGIN\n  LOCAL gmI, gmK;', 'sv_GoMenu(gmH)\nBEGIN\n  LOCAL gmI, gmK;')
r('"Log-rank test", "Life table", "Main menu"});\n  REPEAT gmK', '"Log-rank test", "Life table", "Help on this page", "Main menu"});\n  REPEAT gmK')
r('  IF gmI == 5 THEN RETURN 0; END;\n', '  IF gmI == 5 THEN sv_Help(gmH); RETURN -1; END;     // beta ver03\n  IF gmI == 6 THEN RETURN 0; END;\n')
r('qvNx := sv_GoMenu();', 'qvNx := sv_GoMenu(3);'); r('tvNx := sv_GoMenu();', 'tvNx := sv_GoMenu(4);'); r('lvNx := sv_GoMenu();', 'lvNx := sv_GoMenu(5);')
# ---- quantiles
r('TEXTOUT_P("B-C CI from the " + qdS + " band; upper end not included", G1, 4, 196,', 'TEXTOUT_P("CI: Brookmeyer-Crowley, " + qdS + " band; upper end not included", G1, 4, 196,')
r('''  qvGo := 1; qvNx := 0; svInfo := "";
''', '''  qvGo := 1; qvNx := 0; svInfo := ""; qvD := 1;
''')
r('  LOCAL qvX, qvY, qvL, qvI;\n', '  LOCAL qvX, qvY, qvL, qvI, qvD;\n')
r('''    sv_QDraw();
    REPEAT
''', '''    // beta ver03: only after a change (up to 4.6 s with 500 rows)
    IF qvD == 1 THEN sv_QDraw(); END;
    qvD := 0;
    REPEAT
''')
r('''      sv_Drain();
      svInfo := "";
      IF qvY >= 218 THEN
''', '''      sv_Drain();
      svInfo := ""; qvD := 1;
      IF qvY >= 218 THEN
''')
r('      IF qvK == 7 OR qvK == 8 THEN\n', '      IF qvK == 7 OR qvK == 8 OR qvK == 30 THEN qvD := 1; END;\n      IF qvK == 7 OR qvK == 8 THEN\n')
r('" = %, CI = log-log/linear, Ent = menu, Esc = back"', '" = %, CI = log-log/linear, Ent = menu, help; Esc = back"')
# ---- the test
r('DRAWMENU({"Prev", "Next", "KM", "Median", "Life", "Back"});', 'DRAWMENU({"Prev", "Next", "KM", "Life", "Help", "Back"});')
r('''        IF tvSl == 4 THEN tvNx := 2; tvGo := 0; END;
        IF tvSl == 5 THEN tvNx := 4; tvGo := 0; END;
''', '''        IF tvSl == 4 THEN tvNx := 4; tvGo := 0; END;
        IF tvSl == 5 THEN sv_Help(4); END;
''')
r('''"choose Use my data.");
    RETURN 0;''', '''"choose Use my data.");
    sv_Quiet();
    RETURN -2;''')
r('"HR assumes proportional hazards (no crossing)"', '"The HR makes sense only when the curves do not cross."')
# ---- the width
S.cut('sv_LAsk()\nBEGIN\n', 'END;\n\n', '''sv_LAsk()
BEGIN
  // beta ver03: the form names the smallest and the largest width
  LOCAL laW, laH, laOK, laMn, laMx, laP;
  laMx := IFTE(svTmax > 0, svTmax, 1);
  laP := MAX(1E-6, 10^(FLOOR(LOG(laMx)) - 4));
  laMn := CEILING(laMx / 100 / laP - 0.000001) * laP;       // three digits, rounded up
  laW := MAX(laMn, MIN(laMx, svLW));
  laH := "From " + sv_Cm(sv_TS(laMn)) + " to " + sv_Cm(sv_TS(laMx)) + sv_Un() + "; at most 100 intervals";
  sv_Quiet();
  laOK := INPUT({{laW,[0]}}, "Life table intervals", {"Width:"}, {laH});
  sv_Quiet();
  IF laOK == 1 THEN
    IF laW < laMn - 1E-9 OR laW > laMx + 1E-9 THEN
      MSGBOX("The width must be from " + sv_Cm(sv_TS(laMn)) + CHAR(10) + "to " + sv_Cm(sv_TS(laMx)) + sv_Un() + ".");
      sv_Quiet();
      RETURN 0;
    END;
    svLW := laW; svLTop := 1; svLSel := 0;
    RETURN 1;
  END;
  RETURN 0;
''')
r('''    IF sv_LAsk() == 0 THEN RETURN 0; END;
    IF sv_LCalc(svLR, svLW) == 0 THEN RETURN 0; END;
''', '''    IF sv_LAsk() == 0 THEN RETURN -2; END;
    IF sv_LCalc(svLR, svLW) == 0 THEN RETURN -2; END;
''')
# ---- the life table in words
r('''    IF DIM(ltS) > 7 THEN ltS := sv_Cm(sv_TS(svLA(ltI))); END;
''', '''    IF DIM(ltS) > 7 THEN ltS := sv_Cm(sv_TS(svLA(ltI))); END;
    IF DIM(ltS) > 7 THEN ltS := sv_Cm(sv_I(svLA(ltI))); END;      // beta ver03: "33,333.32" does not fit
''')
r('''  TEXTOUT_P("rows " + sv_Cm(sv_I(svLTop)) + "-" + sv_Cm(sv_I(ltL)) + " of " + sv_Cm(sv_I(svLK)) + "; n' = n - wdrn/2 (half an interval)", G1, 4, 180, 1, svGRAY, 314);
''', '''  // beta ver03: the table in a sentence; the rows stand beside the rule for n'
  TEXTOUT_P("By " + sv_Cm(sv_TS(svLB(ltL))) + sv_Un() + ", " + sv_F(100 * (1 - svLS(ltL)), 1) + "% " + IFTE(svUnit == "", "", "were ") + svEvW + " (" + svGNm(svLR) + ").", G1, 4, 180, 1, sv_Col(svLR), 314);
''')
r('''TEXTOUT_P("Ends at " + sv_Cm(sv_TS(svLB(svLK))) + ": the " + sv_Cm(sv_I(svLF(svLK))) + " still followed then complete it", G1, 4, 192, 1, svORNG, 314);''', '''TEXTOUT_P("n' = n - wdrn/2. The " + sv_Cm(sv_I(svLF(svLK))) + " still followed at " + sv_Cm(sv_TS(svLB(svLK))) + " count in full.", G1, 4, 192, 1, svORNG, 314);''')
r('''TEXTOUT_P("S end = product of (1 - q) up to that interval", G1, 4, 192, 1, svGRAY, 314);''', '''TEXTOUT_P("Rows " + sv_I(svLTop) + "-" + sv_I(ltL) + " of " + sv_I(svLK) + ". wdrn = left the study; n' = n - wdrn/2.", G1, 4, 192, 1, svGRAY, 314);''')
r('" = scroll, tap row = info, Ent = menu, Esc = back"', '" = scroll, tap row = info, Ent = menu, help; Esc = back"')
r('DRAWMENU({"Group", "Table", "Width", "", "", "Back"});', 'DRAWMENU({"Group", "Table", "Width", "Help", "", "Back"});')
r('''        IF lvSl == 4 AND svLMode == 1 THEN svLTop''', '''        IF lvSl == 4 AND svLMode == 2 THEN sv_Help(5); END;
        IF lvSl == 4 AND svLMode == 1 THEN svLTop''')
# ---- the views in a row
r('''  LOCAL vwV;
  vwV := vwN;
  WHILE vwV > 0 DO
''', '''  LOCAL vwV, vwL, vwP;
  vwV := vwN; vwL := 0; vwP := 0;
  WHILE vwV > 0 DO
    // beta ver03: vwL is this page, vwP the one before it
    IF vwV <> vwL THEN vwP := vwL; vwL := vwV; END;
''')
r('''      DEFAULT vwV := sv_LView();
    END;
''', '''      DEFAULT vwV := sv_LView();
    END;
    // -2: that page cannot be shown for these data: back to the last one
    IF vwV == -2 THEN vwV := vwP; END;
''')
r('svEvA := "are re-arrested"; svSplit := 0;\n  svLW := 4;', 'svEvA := "are re-arrested"; svSplit := 0; svNot := "not yet re-arrested";\n  svLW := 4;')
r('svEvA := "have had the event"; svSplit := 0;\n', 'svEvA := "have had the event"; svSplit := 0; svNot := "with no event yet";\n')
r('svEvA := "are re-arrested";\n  sv_Box', 'svEvA := "are re-arrested"; svNot := "not yet re-arrested";\n  sv_Box')
r('''  IF pmI == 0 THEN RETURN; END;
''', '''  sv_Quiet();
  IF pmI == 0 THEN RETURN; END;
''')
r('''"Use my data (Stat 2Var)", "Help", "Quit"});
''', '''"Use my data (Stat 2Var)", "Help", "Quit"});
    sv_Quiet();
''')
r('IF mnI == 6 THEN sv_MyData(); END;', 'IF mnI == 6 THEN sv_MyData(); sv_Quiet(); END;'); r('IF mnI == 7 THEN sv_Help(); END;', 'IF mnI == 7 THEN sv_Help(1); END;')
# ---- help: a page of words, a page of limits
for k in range(5, 0, -1):
    r('  hK := sv_HPage("SurvLab help %d/5: ' % k, '  IF hpA <= %d THEN\n  hK := sv_HPage("SurvLab help %d/7: ' % (k + 1, k + 1))
    if k < 5: r('"Page %d/5, any key = next, Esc = leave");\n  IF hK == 4 THEN RETURN; END;\n' % k, '"Page %d/7, any key = next, Esc = leave");\n  IF hK == 4 THEN RETURN; END;\n  END;\n' % (k + 1))
r('''sv_Help()
BEGIN
  LOCAL hK, hB, hM, hR, hG, hY;
  hB := #000000h; hM := svMAG; hR := svRED; hG := svGRAY; hY := svBLUE;
''', '''// beta ver03: opens at page hpA, the one that fits the view; 1 from the menu
sv_Help(hpA)
BEGIN
  LOCAL hK, hB, hM, hR, hG, hY;
  hB := #000000h; hM := svMAG; hR := svRED; hG := svGRAY; hY := svBLUE;
  IF hpA <= 1 THEN
  hK := sv_HPage("SurvLab help 1/7: The words", {
    "Event: what we wait for, here the first re-arrest.",
    "Censored: the study ended first, so we know only that the",
    "event had not happened by then. Nobody died here: 'survival'",
    "is just the old name for this kind of statistics.",
    "S(t): the proportion still without the event at time t.",
    "At risk, n: those still followed who have not had the event.",
    "Hazard: the risk of the event right now, for those at risk.",
    "H(t): the hazards added up to time t.",
    "HR, the hazard ratio: 0.69 means that group 1 has, at any",
    "time, 69% of the risk of group 2. An HR of 1: no difference.",
    "95% CI: the values that fit the data. CI of an HR with 1 in",
    "it: no clear difference.",
    "p: how rarely two groups would differ this much by luck, if",
    "their risks were really the same."},
    {hB, hB, hB, hG, hY, hY, hM, hM, hM, hM, hB, hB, hR, hR},
    "Page 1/7, any key = next, Esc = leave");
  IF hK == 4 THEN RETURN; END;
  END;
''')
r('''    "to event.  Soft keys: CI, Band, Zoom, H(t); More:",
    "Pool, Median, Test, Life.  Ent = all as a menu.",
''', '''    "to event.  Soft keys: CI, Band, Zoom, H(t); More:",
    "Pool, Median, Test, Life, Help.  Ent = all as a menu.",
''')
r('''    "Page 5/5, any key = menu");
END;
''', '''    "Page 6/7, any key = next, Esc = leave");
  IF hK == 4 THEN RETURN; END;
  END;
  sv_HPage("SurvLab help 7/7: Limits and sources", {
    "A teaching aid, not checked for research or casework.",
    "At most 500 rows and 2 groups. No other variable is held",
    "constant (that takes Cox regression, which is not here).",
    "Only aid was given at random. Priors and age were not, so a",
    "difference there need not be an effect.",
    "Kaplan and Meier, J Am Stat Assoc 53 (1958), 457-481.",
    "Mantel, Cancer Chemother Rep 50 (1966), 163-170.",
    "Brookmeyer and Crowley, Biometrics 38 (1982), 29-41.",
    "Rossi, Berk and Lenihan, Money, Work, and Crime (1980).",
    "SurvLab beta ver03, December 2026. Roger D. Metcalf,",
    "written with AI assistance (Anthropic Claude)."},
    {hR, hB, hB, hB, hB, hY, hY, hY, hY, hG, hG},
    "Page 7/7, any key = leave");
END;
''')
# ---- opening page
S.cut('sv_Open()\nBEGIN\n', 'sv_Init()\nBEGIN', '''sv_Open(opS)
BEGIN
  sv_Frame("SurvLab: time to re-arrest");
  TEXTOUT_P("How long do people stay out of trouble after prison, and does", G1, 6, 24, 1, #000000h, 312);
  TEXTOUT_P("money help? 432 men left Maryland prisons and were followed", G1, 6, 36, 1, #000000h, 312);
  TEXTOUT_P("for 52 weeks. Half got financial aid, chosen at random.", G1, 6, 48, 1, #000000h, 312);
  TEXTOUT_P("The Kaplan-Meier curve S(t) shows the proportion of men", G1, 6, 66, 1, svBLUE, 312);
  TEXTOUT_P("not yet re-arrested after t weeks. The log-rank test asks", G1, 6, 78, 1, svBLUE, 312);
  TEXTOUT_P("whether two such curves differ by more than luck.", G1, 6, 90, 1, svBLUE, 312);
  RECT_P(G1, 4, 106, 315, 150, svORNG, svLORN);
  TEXTOUT_P("DISCLAIMER: a teaching and demonstration aid. Not validated", G1, 10, 110, 1, svORNG, 302);
  TEXTOUT_P("for forensic, clinical or legal use; do not rely on its results", G1, 10, 122, 1, svORNG, 302);
  TEXTOUT_P("for legal purposes.", G1, 10, 134, 1, svORNG, 302);
  TEXTOUT_P("What to do: press any key and pick Kaplan-Meier plot. Drag a", G1, 6, 156, 1, svRED, 312);
  TEXTOUT_P("finger along the curves and read the numbers below them.", G1, 6, 168, 1, svRED, 312);
  TEXTOUT_P("SurvLab beta ver03, December 2026. Help is in every menu.", G1, 6, 186, 1, svGRAY, 312);
  TEXTOUT_P(opS, G1, 6, 207, 1, svFOOT, 310);
  BLIT_P(G0, 0, 0, G1);
END;

''')
r('  sv_Open();\n  sv_Preset(1);\n', '  sv_Open("Loading the data ...");\n  sv_Preset(1);\n  sv_Open("Any key or tap = menu");\n')
S.save()
META = dict(changed=[
 ('Each page says in a sentence what its numbers mean:', '"S is the proportion not yet re-arrested: 90% (aid), 85% (no aid)." S(t) was on every page and explained nowhere.'),
 ('The life-table form names the smallest and the largest width', 'and both are taken. "The width must be more than 0." was not the whole rule: 0.5 was refused for the Rossi data without a reason.'),
 ('The opening page is there at once', 'and shows that it is working. Until now "Any key or tap = menu" stood on the screen for about 4 s while every key was thrown away.'),
 ('The median page works its numbers out again only after a change.', 'With 500 rows any key took 4.6 s, even one without a job.'),
 ('The CI key says that it belongs to the S(t) view', 'when the cumulative hazard is on the screen. It drew the page again and nothing changed.'),
 ('Times below 1 get the decimals that they need,', 'so 0.012 is not shown as 0.01.'),
 ('Help from every page,', 'with that page\'s own explanation. There are seven help pages; the words, the limits and the sources are new.')],
 fixed=[('The life-table form named a rule that was not the whole rule', 'The lower limit follows from 100 intervals at most, and the message was older than that limit'),
  ('Keys were thrown away for 4 s behind "Any key or tap = menu"', 'The page was drawn before the data was worked out'),
  ('The CI key did nothing in the H(t) view and did not say so', 'Band and Zoom had such a message, CI was forgotten'),
  ('The median page worked everything out again after every key', 'It drew on every pass of its loop')],
 steps=['The opening page appears at once; "Any key or tap = menu" comes when it is ready.', 'Kaplan-Meier, Rossi with and without aid: the sentence at the bottom is whole and its two percentages agree with the two S(t) lines.', 'H(t), then CI: a line says that the CI belongs to the S(t) view.', 'Life table: the form names 0.52 and 52 weeks; type 0.52 (taken) and 0.5 (refused in words).', 'Median page: press a key without a job; nothing happens.', 'Help from each page opens the page about that subject; -2 (Esc) goes back.', 'Help 1 to 7: every line is whole.'],
 choices=[('The plot shows S(t) from 0 to 1, so the two Rossi curves fill its upper part', 'the Zoom key shows the upper part larger')],
 limits='At most 500 rows; the times are worked out from the number of statements, not measured on a calculator.',
 book=['A picture of the opening page, of any result page or of the help needs a new capture.', 'If the text quotes "The width must be more than 0.", it needs the new wording.'],
 same='No survival probability, interval, test, hazard ratio or life-table number changed.')
META['steps'][5] = 'Help from each page opens the page about that subject; Esc goes back.'
