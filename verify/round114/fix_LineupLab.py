"""fix_LineupLab.py: builds LineupLab beta ver04 from beta ver03 (round 114)"""
from pk import *
S = Prg('LineupLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 114: THE FOUR-POINT STANDARD.  The page of every number no longer says which lineup
//   helped the witnesses more; it says which did better in this study, and that a small difference can be the luck
//   of the sample.  With a typed percent of guilty suspects the counts in the panel are named as the study's.  Up
//   and Down keep to 1% to 99%, as the form does (Up could lower the percent, from 99 to 95).  With the student's own
//   counts the menu and the panel say so.  The two charts each keep their picture, and a box says when one is drawn.
//   A refused form comes back with what was typed.  Help opens at the page of the chart, and has a ninth page.
''')
# ---- two pictures
r('LOCAL luPg, luSt, luNote, luNot2, luG2, luAr;', 'LOCAL luPg, luSt, luNote, luNot2, luG2, luAr;\nLOCAL luG3;\n//  beta ver04: luG2 is 1 while G2 holds the ROC chart, luG3 while G3 holds\n//  the chart of the sure witnesses')
r('luDots(dtA, dtB, dtC, dtD)\nBEGIN', 'luDots(dtG, dtA, dtB, dtC, dtD)\nBEGIN'); r('    PIXON_P(G2, ROUND(dtA', '    PIXON_P(dtG, ROUND(dtA')
r('luDots(luPX(0)', 'luDots(G2, luPX(0)'); r('luDots(luCX(0)', 'luDots(G3, luCX(0)')
r('luXlab(xlS, xlX)', 'luXlab(xlG, xlS, xlX)'); r('TEXTOUT_P(xlS, G2,', 'TEXTOUT_P(xlS, xlG,'); r('luYlab(ylS, ylY)', 'luYlab(ylG, ylS, ylY)'); r('TEXTOUT_P(ylS, G2,', 'TEXTOUT_P(ylS, ylG,')
i = S.t.index('luBuild1()\nBEGIN'); j = S.t.index('// The panel of one kind of lineup at the red rings'); S.t = S.t[:i] + S.t[i:j].replace('luXlab(', 'luXlab(G2, ').replace('luYlab(', 'luYlab(G2, ') + S.t[j:]
i = S.t.index('luLine2(lnW, lnC)\nBEGIN'); j = S.t.index('// The panel of one kind of lineup in the chosen group'); S.t = S.t[:i] + S.t[i:j].replace('luXlab(', 'luXlab(G3, ').replace('luYlab(', 'luYlab(G3, ').replace('G2', 'G3') + S.t[j:]
r('  IF luG2 <> 1 THEN luBuild1(); luG2 := 1; END;', '  IF luG2 <> 1 THEN luBusy("Drawing the curves ..."); luBuild1(); luG2 := 1; END;')
r('  IF luG2 <> 2 THEN luBuild2(); luG2 := 2; END;\n  BLIT_P(G1, 0, 0, G2);', '  IF luG3 <> 1 THEN luBuild2(); luG3 := 1; END;\n  BLIT_P(G1, 0, 0, G3);')
r('  luGi := SIZE(luGa);\n  luG2 := 0;\nEND;', '  luGi := SIZE(luGa);\n  luG2 := 0; luG3 := 0;\nEND;')
r('luBr := -1; luG2 := 0;', 'luBr := -1; luG3 := 0;'); r('luBr := gyV / 100; luG2 := 0;', 'luBr := gyV / 100; luG3 := 0;'); r('luGroups(); luGi := SIZE(luGa); luG2 := 0;', 'luGroups(); luGi := SIZE(luGa); luG3 := 0;')
r('''// A message box, then the key buffer''', '''// beta ver04: a box on the screen while a chart is drawn.
luBusy(buS)
BEGIN
  RECT_P(G0, 50, 96, 269, 128, luORNG, luLORN);
  TEXTOUT_P(buS, G0, 62, 104, 2, luORNG, 200);
END;

// A message box, then the key buffer''')
# ---- the panel of page 2
r('  LOCAL pbC;\n', '  LOCAL pbC, pbS;\n  // beta ver04: with a typed percent the counts are not those of the percent\n  pbS := ""; IF luBr >= 0 THEN pbS := "study: "; IF luSt == 3 THEN pbS := "yours: "; END; END;\n')
r('TEXTOUT_P(luF(luGc(pbCl', 'TEXTOUT_P(pbS + luF(luGc(pbCl'); r('TEXTOUT_P(luIn(luGc(pbFl', 'TEXTOUT_P(pbS + luIn(luGc(pbFl')
r('IF luBr < 0 THEN d2S := "as in the study"; ELSE', 'IF luBr < 0 THEN d2S := IFTE(luSt == 3, "as in your counts", "as in the study"); ELSE')
r('DRAWMENU({"Data", "ROC", d2S, "Guilty", "Every", "Menu"});', 'DRAWMENU({"Data", "ROC", d2S, "Guilty", "Help", "Menu"});')
r('IF mnAct == 5 THEN luShow(); END;\n      END;', 'IF mnAct == 5 THEN luHelp(6); END;\n      END;')
r('IF mnAct == 5 THEN luHelp(); END;', 'IF mnAct == 5 THEN luHelp(4); END;')
r('IF muI == 6 THEN luHelp(); END;', 'IF muI == 6 THEN luHelp(1); END;')
# ---- the percent of guilty suspects
S.cut('  IF luBr < 0 THEN luBr := 0.5; END;\n', 'END;\n\n', '''  LOCAL sbO;
  IF luBr < 0 THEN luBr := 0.5; END;
  // beta ver04: the limits of the form, 1% and 99%
  sbO := luBr;
  luBr := MAX(0.01, MIN(0.99, ROUND(luBr + 0.05 * sbD, 6)));
  IF luBr == sbO THEN
    luNote := "From 1% to 99%: " + luT(ROUND(100 * luBr, 6)) + "% is the end, so nothing changed."; luNot2 := "";
  END;
  luG3 := 0;
''')
r('{"As in the study, about half", "Type a percent, from 1 to 99%"}', '{gyS, "Type a percent, from 1 to 99%"}')
r('  LOCAL gyI, gyV, gyOK;\n  gyI := 0;\n', '  LOCAL gyI, gyV, gyOK, gyS;\n  gyI := 0;\n  gyS := "As in the study, about half";\n  IF luSt == 3 THEN gyS := "As in your counts"; END;\n')
r('    luNote := "As in the study: each kind of lineup has its own proportion"; luNot2 := "of lineups that held the culprit.";', '''    luNote := "As in the study: each kind of lineup has its own proportion"; luNot2 := "of lineups that held the culprit.";
    IF luSt == 3 THEN luNote := "As in your counts: each kind of lineup has its own proportion"; END;''')
S.cut('    gyOK := INPUT({{gyV', '    luBr := gyV / 100;', '''    gyOK := 0;
    WHILE gyOK == 0 DO
      IF INPUT({{gyV,[0]}}, "Suspects who are guilty", {"Guilty (%):"}, {"A proportion of the suspects, from 1 to 99 (%)"}) <> 1 THEN luAfter(); RETURN 0; END;
      luAfter();
      IF gyV >= 1 AND gyV <= 99 THEN gyOK := 1; ELSE
        luMsg("The proportion of guilty suspects must be from 1 to 99 (%), so nothing was changed.");
      END;
    END;
''')
# ---- the forms of the student's counts: they come back
S.cut('  fkOK := INPUT({{fkI', '  RETURN {fkC, fkF, fkP', '''  fkK := SIZE(luLv);
  fkOK := 0;
  WHILE fkOK == 0 DO
    IF INPUT({{fkI,[0]},{fkJ,[0]},{fkP,[0]},{fkA,[0]},{fkM,[0]}}, fkT,
      {"Culprit D:", "Other D:", "With culprit:", "Without:", "People:"},
      {"Culprit chosen, at each level: D0 to D9", "No culprit: suspect or anyone chosen, D0-D9",
       "How many lineups held the culprit, to 100,000", "How many did not hold the culprit, to 100,000",
       "Lineup size, 1 to 20 (1: D counts one suspect)"}) <> 1 THEN luAfter(); RETURN {}; END;
    luAfter();
    fkOK := 1;
    IF luBadD(fkI) == 1 OR luBadD(fkJ) == 1 THEN
      luMsg("Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  Nothing was changed.");
      fkOK := 0;
    END;
    IF fkOK == 1 AND (fkP < 1 OR fkP > 100000 OR FP(fkP) <> 0 OR fkA < 1 OR fkA > 100000 OR FP(fkA) <> 0) THEN
      luMsg("The numbers of lineups must be whole numbers from 1 to 100,000, so nothing was changed.");
      fkOK := 0;
    END;
    IF fkOK == 1 AND (fkM < 1 OR fkM > 20 OR FP(fkM) <> 0) THEN
      luMsg("The people in a lineup must be a whole number from 1 to 20, so nothing was changed.");
      fkOK := 0;
    END;
    IF fkOK == 1 THEN
      fkC := luReadCnt(luReadD(fkI), fkK, fkP, "D" + luF(fkI, 0), "with");
      IF SIZE(fkC) == 0 THEN fkOK := 0; END;
    END;
    IF fkOK == 1 THEN
      fkF := luReadCnt(luReadD(fkJ), fkK, fkA, "D" + luF(fkJ, 0), "without");
      IF SIZE(fkF) == 0 THEN fkOK := 0; END;
    END;
  END;
''')
r('  LOCAL foK, foI, foOK, foL, foA, foB;', '  LOCAL foK, foI, foL, foA, foB;')
S.cut('  foOK := INPUT({{foI', '  // the forms below check the counts', '''  foL := {};
  WHILE SIZE(foL) == 0 DO
    IF INPUT({{foI,[0]}}, "Your levels of confidence", {"Levels D:"}, {"Confidence levels, low to high: D0 to D9"}) <> 1 THEN luAfter(); RETURN 0; END;
    luAfter();
    IF luBadD(foI) == 1 THEN
      luMsg("Each list must be one of D0 to D9, so type whole numbers from 0 to 9.  Nothing was changed.");
    ELSE
      foL := luReadLv(luReadD(foI), "D" + luF(foI, 0));
    END;
  END;
''')
# ---- every number
r('luLn("Correct, False and Ratio count the level and those above it.", 30, luGRAY);', 'luLn("Correct, False: the two ID rates, at that confidence or more.", 30, luGRAY);')
r('"Innocent: the choices of anyone, divided by " + luF(tbM, 0) + "."', '"Innocent: anyone chosen, over " + luF(tbM, 0) + ".  Ratio: Correct over False."')
r('"Innocent: the choices of the innocent suspect."', '"Innocent: that suspect chosen.  Ratio: Correct over False."')
S.cut('    luLn(luNa + " " + luSig(luUa, 3) + " and "', '  ELSE\n    luLn("The area under the curve', '''    luLn(luNa + " " + luSig(luUa, 3) + " and " + luNb + " " + luSig(luUb, 3) + ".", 174, luBLK);
    luLn("The larger one did better here; a small gap can be luck.", 187, luBLK);
''')
# ---- help
r('luHelp()\nBEGIN\n  LOCAL hpK;\n', 'luHelp(hpS)\nBEGIN\n  // beta ver04: hpS is the page to open at\n  LOCAL hpK;\n')
r('// ---- the help, eight pages ----', '// ---- the help, nine pages ----')
S.t = S.t.replace('/8, tap or key = next page', '/9, tap or key = next page').replace('/8: ', '/9: '); r('  luPgEnd("8/8, tap or key = back to the chart");\n  RETURN 0;\n', '''  hpK := luPgEnd("8/9, tap or key = next page, Esc = back");
  IF hpK == 4 THEN RETURN 0; END;
  END;
  // ---- 9 (beta ver04) ----
  luPage("LineupLab help 9/9: What a study can tell", luGRAY, luWHT);
  luLn("These numbers are of volunteers who watched a video.  A real", 30, luBLK);
  luLn("witness was there, may have been afraid, and may have", 43, luBLK);
  luLn("waited longer for the lineup.", 56, luBLK);
  luLn("They describe many witnesses.  They cannot say whether one", 74, luMAG);
  luLn("witness in one case is right.", 87, luMAG);
  luLn("Two areas that differ a little say little: with other volunteers", 105, luBLUE);
  luLn("the order could turn round.  LineupLab does not test this.", 118, luBLUE);
  luLn("Your own counts: 2 to 11 levels from 0 to 100, counts and", 136, luBLK);
  luLn("lineups to 100,000, and 1 to 20 people in a lineup.", 149, luBLK);
  luLn("Between two points a curve runs straight; a study has no", 167, luGRAY);
  luLn("points there.", 180, luGRAY);
  luLn("LineupLab beta ver04, December 2026. Roger D. Metcalf.", 201, luGRAY);
  luPgEnd("9/9, tap or key = back to the chart");
  RETURN 0;
''')
for k in range(1, 9):
    a = '  // ---- %d ----\n  luPage("LineupLab help %d/9' % (k, k); r(a, ('' if k == 1 else '  END;\n') + '  // ---- %d ----\n  IF hpS <= %d THEN\n  luPage("LineupLab help %d/9' % (k, k, k))
r('  luLn("is larger for the lineup that helped witnesses more.  Area", 100, luBLUE);\n  luLn("(soft key 3) turns the shading off and on.", 113, luBLUE);', '  luLn("is larger for the lineup that did better; a small difference", 100, luBLUE);\n  luLn("can be luck.  Area (soft key 3) turns the shading off and on.", 113, luBLUE);')
# ---- the opening page
r('"beta ver03", G1, 244', '"beta ver04", G1, 244')
S.cut('  TEXTOUT_P("LineupLab draws two published', '  TEXTOUT_P("A teaching aid: not', '''  TEXTOUT_P("Two published studies counted how often witnesses chose", G1, 14, 115, 1, luMAG, 292);
  TEXTOUT_P("the culprit, how often an innocent person, and how sure", G1, 14, 128, 1, luMAG, 292);
  TEXTOUT_P("they were.", G1, 14, 141, 1, luMAG, 292);
  TEXTOUT_P("What to do: press Sure, and see how often the surest were", G1, 14, 159, 1, luGRN, 292);
  TEXTOUT_P("right. Then press Up and Down: what if fewer suspects are", G1, 14, 172, 1, luGRN, 292);
  TEXTOUT_P("guilty? Help explains each chart.", G1, 14, 185, 1, luGRN, 292);
''')
r('TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 194, 1,', 'TEXTOUT_P("A teaching aid: not validated for forensic use.", G1, 14, 201, 1,')
r('TEXTOUT_P("Any key or tap to begin", G1, 14, 212, 2, luFOOT, 292);', 'TEXTOUT_P("Any key or tap = start", G1, 14, 215, 2, luFOOT, 292);')
# ---- the main loop
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('    luVals();\n    luDraw();\n', '    // beta ver04: a key or a tap without a job draws nothing\n    IF mnNew == 1 THEN luVals(); luDraw(); END;\n    mnNew := 1;\n')
r('          IF luPg == 1 THEN luTap1(mnX, mnY); ELSE luTap2(mnX); END;\n        END;\n        IF mnX >= 204 AND mnY >= 24 AND mnY <= 52 AND luPg == 2 THEN luGuilty(); END;', '          IF luPg == 1 THEN luTap1(mnX, mnY); ELSE luTap2(mnX); END;\n        ELSE\n          mnNew := 0;\n          IF mnX >= 204 AND mnY >= 24 AND mnY <= 52 AND luPg == 2 THEN luGuilty(); mnNew := 1; END;\n        END;')
r('      IF mnK == 30 THEN mnAct := 6; END;                     // Enter = Menu\n', '      IF mnK == 30 THEN mnAct := 6; END;                     // Enter = Menu\n      IF POS({4, 30, 7, 8}, mnK) == 0 THEN mnNew := 0; END;\n      IF luPg == 2 AND (mnK == 2 OR mnK == 12) THEN mnNew := 1; END;\n')
S.save()
META = dict(changed=[
 ('The page of every number no longer names a winner.', 'It said "The larger area belongs to the lineup that helped the witnesses more" of 0.0598 against 0.0561, where the order turns round in 40% of the resamples of the same data. Now: "The larger one did better here; a small gap can be luck."'),
 ('With a typed percent of guilty suspects the counts are named as the study\'s,', '"study: 39 culprit". At 1% guilty the panel read "8.7% right, 39 culprit, 4.2 innocent", and nothing said why 39 and 4.2 do not give 8.7%.'),
 ('Up and Down keep to 1% and 99%, as the form does.', 'From 99% the Up key gave 95%, and from 1% the Down key gave 5%. At either end a line says that nothing changed.'),
 ('With your own counts the panel and the menu say "as in your counts".', 'They said "As in the study, about half", whatever the counts were.'),
 ('Each chart keeps its picture.', 'Going from Sure back to the ROC curve drew the same chart again, about 1.8 s on a G1. A box says "Drawing the curves ..." when one is drawn.'),
 ('Sure has a Help key,', 'and Help opens at the page of the chart. The key Every, which was there, is on the ROC page and in the menu.'),
 ('A form comes back with what was typed', 'when a number or a list is refused, and its help lines show the limits.'),
 ('The tables explain Correct, False and Ratio', 'in the two lines above and below them.'),
 ('A ninth help page says what a study can and cannot tell,', 'with the limits of your own counts. The opening page says what to do first. A key or a tap without a job draws nothing.')],
 fixed=[('A lineup was named as the better one where the difference is within the luck of the sample', 'The sentence looked at which area is larger, not at how much'),
  ('The Up key could lower the percent of guilty suspects, and the Down key could raise it', 'The keys had limits of 5% and 95%, the form 1% and 99%'),
  ('Counts stood under a percent that they do not give', 'The percent was changed and the counts were not named'),
  ('"As in the study, about half" with the student\'s own counts', 'The words were written for the two studies')],
 steps=['The opening page: every line is whole.', 'Sure, then ROC, then Sure: "Drawing the curves ..." shows only the first time a chart is needed.', 'Sure, Guilty, type 99, then Up: "From 1% to 99%: 99% is the end, so nothing changed."', 'Under "55% of them" the lines "study: 39 culprit" and "study: 4.2 innocent" are whole.', 'Every, page 1 of the look-alike study: "The larger one did better here; a small gap can be luck." Pages 2 and 3: the line under the table is whole.', 'Your own counts from D1, D2, D3: type 0 people: refused, and the form comes back. Then Sure: "as in your counts".', 'In Sure the Help key opens page 6 of 9, on the ROC page page 4. Then on to page 9: every line is whole.'],
 choices=[('The innocent suspect of the 2016 study is counted as the choices of anyone, divided by the size of the lineup', 'help page 3 and the page of every number say so'), ('The areas end where the shorter curve ends', 'help page 5 says so')],
 limits='How long a chart takes was worked out from the number of steps, not measured. The two articles and the Handbook were not opened again; the counts are those that were checked for beta ver01.',
 book=['The key Every on the page of the sure witness is Help now.', 'Help has nine pages, not eight.', 'If the text says that the simultaneous lineup helped the witnesses more in the look-alike study, it needs the same care as the screen.', 'A picture of the page of the sure witness, of every number or of the help needs a new capture.'],
 same='No rate, ratio, area or proportion changed for the same counts.')
