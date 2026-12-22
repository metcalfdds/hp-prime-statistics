"""fix_AgreeLab.py: builds AgreeLab beta ver04 from beta ver03 (round 114)"""
from pk import *
S = Prg('AgreeLab', 3); r = S.r
S.t = S.t.replace('// AGREELAB - beta ver03  (13 Dec 2026)', '// AGREELAB - beta ver04  (22 Dec 2026)')
r('// beta ver03 (13 Dec 2026): Round 81:', '''// beta ver04 (22 Dec 2026): Round 114: THE FOUR-POINT STANDARD.  A note from another analysis (an ICC, a weight) no
//   longer stays on the tiles' page, where the source of the data stands.  PABAK's box says what 1 and 0 mean; it
//   said "from -1 to 1", which holds for 2 categories only.  The SE of a limit of agreement is credited to Bland and
//   Altman (1999), whose formula it is.  A tile on the diagonal of the weights says "the same category"; one step is
//   "1 category".  A count too wide for its tile is written in thousands (12k).  A p-value is the probability of a
//   kappa "this big or bigger".  The pages of the tiles, of kappa and of the null curve say in a sentence what their
//   numbers mean; help explains the prevalence and the bias index, SE and mean squares.  The opening page says what
//   to do first.  "Working" shows while long lists are read or drawn.  The last soft key of the pages for many raters
//   and for measured values is "Menu".  A form comes back after a refusal.  A key or a tap without a job draws nothing.
// beta ver03 (13 Dec 2026): Round 81:''')
# ---- a count too wide for its tile
r('// The grid.  gdM = 1: counts,', '''// beta ver04: a count as text for a tile ctW pixels wide: in full when it
// fits (a digit is 6 pixels wide, a comma 3), else in thousands, 12k, and
// from 99,500 in tenths of a million, .6M (agTAb = 1 says that one was
// shortened; the line "tile A1,B1 =" always has the whole count).
ag_TCt(ctN, ctW)
BEGIN
  LOCAL ctS;
  ctS := ag_I(ctN);
  IF 6*DIM(ctS) - 3*(ctN >= 1000) <= ctW THEN RETURN ctS; END;
  agTAb := 1;
  IF ctN < 99500 THEN RETURN ag_Fx(ctN/1000, 0) + "k"; END;
  RETURN MID(ag_Fx(ctN/1000000, 1), 2) + "M";
END;

// The grid.  gdM = 1: counts,''')
r('LOCAL agTWhy, agTClp, agYPap;', 'LOCAL agTWhy, agTClp, agYPap, agTAb;')
r('  agTWhy := ""; agTClp := 0; agYPap := 0;\n', '  agTWhy := ""; agTClp := 0; agYPap := 0; agTAb := 0;\n')
r('  ag_TGeom();\n  gdMx := 1;\n', '  ag_TGeom();\n  gdMx := 1; agTAb := 0;\n')
r('        gdS := ag_I(gdN);\n', '        gdS := ag_TCt(gdN, agCZ - 3);\n')
r('      gdS := ag_I(agCl(gdI)*MAX(agTN, 0));\n', '      gdS := ag_TCt(ROUND(agCl(gdI)*MAX(agTN, 0), 0), agCZ - 1);\n')
r('  ag_Foot("+/- = count, drag = move, Ent = menu, Esc = back");\n', '  IF agTAb == 1 THEN\n    ag_Foot("k = thousands, M = millions; tap a tile for its count");\n  ELSE\n    ag_Foot("+/- = count, drag = move, Ent = menu, Esc = back");\n  END;\n')
# ---- a sentence on the page of the tiles, of kappa, and of the null curve
S.cut('    IF agTEd == 1 THEN\n      ag_Tx(ag_TSrcL(), 4, 194, agRED);', '  IF agTAb == 1 THEN', '''    // beta ver04: what the numbers say (the source is on the next page,
    // and the title says "made up" or "edited")
    IF agTOK >= 1 THEN
      ag_Tx("They agreed on " + ag_Pc(agPo) + " of the items; coincidence would give " + ag_Pc(agPe) + ".", 4, 194, #000000h);
    ELSE
      ag_Tx(ag_TSrcL(), 4, 194, agGRAY);
    END;
  END;
''')
r('// Page 1: the tiles, the numbers beside them,', '''// beta ver04: a proportion as a whole percent; "> 99%" and "< 1%"
// where rounding would say all or none.
ag_Pc(pcV)
BEGIN
  IF pcV < 1 AND pcV >= 0.995 THEN RETURN "> 99%"; END;
  IF pcV > 0 AND pcV < 0.005 THEN RETURN "< 1%"; END;
  RETURN ag_Fx(100*pcV, 0) + "%";
END;

// beta ver04: what a kappa says, in one line.
ag_Say(syV)
BEGIN
  IF syV >= 1 THEN RETURN "They agreed on every item: kappa cannot be higher."; END;
  IF syV <= 0 THEN RETURN "They agreed no more often than coincidence alone would give."; END;
  RETURN "Of the agreement possible beyond coincidence they reached " + ag_Pc(syV) + ".";
END;

// Page 1: the tiles, the numbers beside them,''')
r('''      ag_Tx("Landis & Koch 1977 (Biometrics 33:159-174):", 4, 178, agGRAY);
      ag_Tx(CHAR(34) + ag_LK(agKa) + CHAR(34) + ": their convention, not a test", 4, 190, agGRAY);
''', '''      ag_Tx("Landis & Koch 1977: " + CHAR(34) + ag_LK(agKa) + CHAR(34) + ", a convention, not a test", 4, 178, agGRAY);
      ag_Tx(ag_Say(agKa), 4, 192, #000000h);
''')
r('''  ag_Band("Kappa: " + agTTtl);
''', '''  // beta ver04: a title too long with "Kappa: " in front goes without it
  IF DIM(agTTtl) > 31 THEN ag_Band(agTTtl); ELSE ag_Band("Kappa: " + agTTtl); END;
''')
r('ag_Tx("SE: Fleiss, Cohen & Everitt 1969; N < 30: rough", 4, 106, agRED);', 'ag_Tx("SE = standard error (Fleiss & others 1969); N < 30: rough", 4, 106, agRED);')
r('ag_Tx("SE: Fleiss, Cohen & Everitt 1969, large-sample", 4, 106, #000000h);', 'ag_Tx("SE = standard error, large-sample (Fleiss & others 1969)", 4, 106, #000000h);')
r('''    ag_Tx("shaded: P(kappa this big | " + agH0 + "), one-sided", 4, 176, agBLUE);
    ag_Tx("green = 95% CI for kappa, gray = kappa max", 4, 188, agGRN);
''', '''    ag_Tx("shaded: P(kappa this big or bigger | " + agH0 + "), one-sided", 4, 175, agBLUE);
    ag_Tx("green = 95% CI for kappa, gray = kappa max", 4, 185, agGRN);
    IF agP >= 0 AND agP < 0.05 THEN
      ag_Tx("Coincidence alone would rarely give a kappa this big.", 4, 195, #000000h);
    ELSE
      ag_Tx("Coincidence alone could well give a kappa this big.", 4, 195, #000000h);
    END;
''')
S.t = S.t.replace('(illustrative)"', '(made up)"')
# ---- a tap on the tiles: 1 = something was done, 0 = nothing there
i = S.t.index('ag_TTap()\nBEGIN'); j = S.t.index('// A tap on the weights page:', i); b = S.t[i:j]
assert b.count('RETURN 0;') == 6
b = b.replace('RETURN 0;', 'RETURN 1;', 4).replace('    IF DIM(ttS) > 0 THEN ag_Msg(ttS); END;\n    RETURN 0;', '    IF DIM(ttS) > 0 THEN ag_Msg(ttS); RETURN 1; END;\n    RETURN 0;').replace('kappa = green length / (1 - pe).");\n  END;', 'kappa = green length / (1 - pe).");\n    RETURN 1;\n  END;')
S.t = S.t[:i] + b + S.t[j:]
r('po rescaled to run from -1 to 1, ignoring the margins."', 'po rescaled. 1 = perfect; 0 = what guessing evenly among the " + ag_I(agK) + " categories would give."')
r('p = P(z this big | kappa = 0): better than coincidence is a low bar."', 'p = P(z this big or bigger | kappa = 0). To beat coincidence is easy: it takes little agreement."')
S.cut('    agInfo := ag_TNm(twI, twJ) + ": weight "', '  END;\n  RETURN 0;', '''    // beta ver04: the diagonal is an agreement, and one step is "1 category"
    IF twI == twJ THEN
      ag_Msg(ag_TNm(twI, twJ) + ": weight 1. Both raters chose the same category: full credit.");
    ELSE
      twA := ABS(twI - twJ);
      ag_Msg(ag_TNm(twI, twJ) + ": weight " + ag_Fx(twW, 3) + ", " + IFTE(twA == 1, "1 category", ag_I(twA) + " categories") + " apart. It earns " + ag_Fx(100*twW, 0) + "% of the credit of an exact match.");
    END;
    RETURN 1;
''')
# ---- the forms come back
S.cut('  IF INPUT({{ttV,[0]}}, "Count in the selected tile"', '  ag_KDrain(); ag_Drain();\nEND;', '''  WHILE INPUT({{ttV,[0]}}, "Count in the selected tile", {ttL}, {"A whole number, 0 to 99,999"}) == 1 DO
    ag_KDrain(); ag_Drain();
    IF ttV < 0 OR ttV > 99999 OR FP(ttV) <> 0 THEN
      ag_Msg("A count must be a whole number from 0 to 99,999, so nothing was changed.");
    ELSE
      IF ttV <> agT(ttI) THEN ag_TEdit(); END;
      agT(ttI) := ttV;
      ag_TCompute();
      agInfo := "tile " + ag_TNm(agSel, agSelJ) + " set to " + ag_I(ttV);
      RETURN 1;
    END;
  END;
''')
S.cut('  IF INPUT({{ntK,[0]}}, "New two-rater table"', '  agK := ntK;', '''  ntI := 0;
  WHILE ntI == 0 DO
    IF INPUT({{ntK,[0]}}, "New two-rater table", {"k categories:"}, {"2 to 6; then fill the tiles"}) <> 1 THEN
      ag_KDrain(); ag_Drain();
      RETURN 0;
    END;
    ag_KDrain(); ag_Drain();
    IF ntK >= 2 AND ntK <= 6 AND FP(ntK) == 0 THEN ntI := 1; ELSE
      ag_Msg("k must be a whole number from 2 to 6, so no table was made.");
    END;
  END;
''')
# ---- the loops: a key or a tap without a job draws nothing; a note goes with its page
r('  LOCAL tvK, tvA, tvGo, tvSl, tvI;\n', '  LOCAL tvK, tvA, tvGo, tvSl, tvI, tvNew;\n')
r('  agScr := tvS; agSKP := 1; tvGo := 1;\n', '  agScr := tvS; agSKP := 1; tvGo := 1; tvNew := 1;\n')
r('''    ag_TDraw();
    IF agSKP == 1 THEN
      ag_Show({"Tiles", "Kappa", "Null", "Wts", "Help", "More"});
    ELSE
      ag_Show({"ToDiag", "FromDg", "Type", "Menu", "Back", "More"});
    END;
    tvK := ag_Poll();
    tvA := 0;
''', '''    IF tvNew == 1 THEN
      ag_TDraw();
      IF agSKP == 1 THEN
        ag_Show({"Tiles", "Kappa", "Null", "Wts", "Help", "More"});
      ELSE
        ag_Show({"ToDiag", "FromDg", "Type", "Menu", "Back", "More"});
      END;
    END;
    // beta ver04: tvNew = 1 when the page has to be drawn again
    tvK := ag_Poll();
    tvA := 0; tvNew := 0;
''')
r('          agSKP := 3 - agSKP;\n', '          agSKP := 3 - agSKP; tvNew := 1;\n')
r('        IF agScr == 1 THEN ag_TTap(); END;\n        IF agScr == 3 AND agTOK == 1 THEN\n', '        IF agScr == 1 THEN tvNew := ag_TTap(); END;\n        IF agScr == 3 AND agTOK == 1 THEN\n          tvNew := 1;\n')
r('        IF agScr == 4 THEN ag_TTapW(); END;\n', '        IF agScr == 4 THEN tvNew := ag_TTapW(); END;\n')
r('        IF tvK == 45 THEN ag_TAdd(-1); END;\n', '        IF tvK == 45 THEN ag_TAdd(-1); END;\n        IF POS({2, 7, 8, 12, 45, 50}, tvK) > 0 THEN tvNew := 1; END;\n')
r('    IF tvA == 10 THEN tvA := ag_TMenu(); END;\n    IF tvA >= 1 AND tvA <= 4 THEN agScr := tvA; END;\n', '''    IF tvA > 0 THEN tvNew := 1; END;
    IF tvA == 10 THEN tvA := ag_TMenu(); END;
    IF tvA >= 1 AND tvA <= 4 THEN
      IF tvA <> agScr THEN agInfo := ""; END;
      agScr := tvA;
    END;
''')
r('      IF agScr == 3 THEN tvI := 2; END;\n', '      IF agScr == 2 OR agScr == 3 THEN tvI := 2; END;\n')
r('    IF tvA == 12 THEN agWt := 3 - agWt; agScr := 4; END;\n', '    IF tvA == 12 THEN agWt := 3 - agWt; agScr := 4; agInfo := ""; END;\n')
r('    IF mnI == 1 THEN ag_TView(1); END;\n    IF mnI == 2 THEN ag_TView(4); END;\n', '    agInfo := "";        // beta ver04: a note belongs to the page that made it\n    IF mnI == 1 THEN ag_TView(1); END;\n    IF mnI == 2 THEN ag_TView(4); END;\n')
r('// The Fleiss pages.  Soft keys: Kappa, Categ, Subj, Help, Menu, Back.', '// The Fleiss pages.  Soft keys: Kappa, Categ, Subj, Help, Back, Menu.')
r('  LOCAL fvK, fvA, fvGo, fvSl, fvJ;\n', '  LOCAL fvK, fvA, fvGo, fvSl, fvJ, fvNew;\n')
r('  agScr := fvS; fvGo := 1; agInfo := "";\n', '  agScr := fvS; fvGo := 1; fvNew := 1; agInfo := "";\n')
r('    ag_FDraw();\n    ag_Show({"Kappa", "Categ", "Subj", "Help", "Menu", "Back"});\n    fvK := ag_Poll();\n    fvA := 0;\n', '    IF fvNew == 1 THEN\n      ag_FDraw();\n      ag_Show({"Kappa", "Categ", "Subj", "Help", "Back", "Menu"});\n    END;\n    fvK := ag_Poll();\n    fvA := 0; fvNew := 0;\n')
r('        fvA := fvSl;\n', '        fvA := fvSl;\n        IF fvSl >= 5 THEN fvA := 11 - fvSl; END;   // 5 = the menu, 6 = back\n')
i = S.t.index('        IF agScr == 1 AND agFOK == 1 THEN\n'); j = S.t.index('        IF agScr == 2 AND agTapX >= agPL', i); b = S.t[i:j]
b = b.replace('AND agFOK == 1 THEN\n', 'AND agFOK == 1 THEN\n          IF agTapY >= 44 AND agTapY < 140 OR agTapY >= 166 AND agTapY < 190 THEN fvNew := 1; END;\n'); S.t = S.t[:i] + b + S.t[j:]
r('          agFSel := MAX(1, MIN(agFQ, IP(', '          fvNew := 1;\n          agFSel := MAX(1, MIN(agFQ, IP('); r('          agFSub := MAX(1, MIN(agFN, IP(', '          fvNew := 1;\n          agFSub := MAX(1, MIN(agFN, IP(')
r('        fvJ := 1;\n', '        fvJ := 1; fvNew := agScr > 1;\n')
r('    IF fvA == 5 THEN fvA := ag_FMenu(); END;\n', '    IF fvA > 0 THEN fvNew := 1; END;\n    IF fvA == 5 THEN fvA := ag_FMenu(); END;\n')
r('// The continuous pages.  Soft keys: ICC, Data, B-A, Stats, Help, Back.', '// The continuous pages.  Soft keys: ICC, Data, B-A, Stats, Help, Menu.')
r('  LOCAL cvK, cvA, cvGo, cvSl, cvR;\n', '  LOCAL cvK, cvA, cvGo, cvSl, cvR, cvNew;\n')
r('  agScr := cvS; cvGo := 1; agInfo := "";\n', '  agScr := cvS; cvGo := 1; cvNew := 1; agInfo := "";\n')
r('    ag_CDraw();\n    ag_Show({"ICC", "Data", "B-A", "Stats", "Help", "Back"});\n    cvK := ag_Poll();\n    cvA := 0;\n', '    IF cvNew == 1 THEN\n      ag_CDraw();\n      ag_Show({"ICC", "Data", "B-A", "Stats", "Help", "Menu"});\n    END;\n    cvK := ag_Poll();\n    cvA := 0; cvNew := 0;\n')
r('        IF cvSl == 6 THEN cvA := 6; END;\n', '        IF cvSl == 6 THEN cvA := 9; END;\n')
r('IF cvR >= 1 AND cvR <= 6 THEN agISel := cvR;', 'IF cvR >= 1 AND cvR <= 6 THEN cvNew := 1; agISel := cvR;')
r('        IF agScr == 2 OR agScr == 3 THEN ag_CTapPt(); END;\n', '        IF agScr == 2 OR agScr == 3 THEN cvNew := ag_CTapPt(); END;\n')
r('      IF cvK == 45 THEN ag_CPair(-1); END;\n', '      IF cvK == 45 THEN ag_CPair(-1); cvNew := 1; END;\n')
r('        IF cvK == 12 THEN agISel := agISel + 1; ELSE', '        cvNew := 1;\n        IF cvK == 12 THEN agISel := agISel + 1; ELSE')
r('    IF cvA == 9 THEN cvA := ag_CMenu(); END;\n', '    IF cvA > 0 THEN cvNew := 1; END;\n    IF cvA == 9 THEN cvA := ag_CMenu(); END;\n')
r('d = " + ag_Gn(agBD(ctI));\n    END;\n  END;\n  RETURN 0;\n', 'd = " + ag_Gn(agBD(ctI));\n    END;\n  END;\n  RETURN ctBi > 0;       // beta ver04: 1 = a point was found\n')
# ---- "Working" before the long jobs
r('  mmC := {}; mmN := -1;\n', '  ag_Busy("Reading your lists");\n  mmC := {}; mmN := -1;\n'); r('  mcC := {}; mcN := -1;\n', '  ag_Busy("Reading your lists");\n  mcC := {}; mcN := -1;\n')
r('  mtA := ag_ReadD(1); mtB := ag_ReadD(2);\n', '  ag_Busy("Reading your lists");\n  mtA := ag_ReadD(1); mtB := ag_ReadD(2);\n')
r('  ag_Band("Ratings: " + agYTtl);\n', '  IF agYN*agYK > 300 THEN ag_Busy("Drawing the ratings"); END;\n  ag_Band("Data: " + agYTtl);\n')
r('    BLIT_P(G1, 0, 0, G3);\n  ELSE\n', '    BLIT_P(G1, 0, 0, G3);\n  ELSE\n  IF agBN > 150 THEN ag_Busy("Drawing the differences"); END;\n')
# ---- every mean the same: rounding in their average left a slope with an SE of 1.35E14
r('  IF bcSxx > 0 THEN\n    agB1', '  IF bcSxx > 0 AND MAX(agBM) - MIN(agBM) > 1E-10*MAX(ABS(MAX(agBM)), ABS(MIN(agBM))) THEN\n    agB1')
# ---- who, and what
r('ag_Tx("approx. SE of a limit (B & A 1986) = "', 'ag_Tx("approx. SE of a limit (B & A 1999) = "'); r('"(Bland & Altman 1986 SE). In a review\'s simulation (40,000 runs)"', '"(Bland & Altman 1999). In a review\'s simulation (40,000 runs)"')
r('is not penalised."', 'is not penalized."')
r('ag_Gn(agMS(3)) + " (two-way ANOVA)"', 'ag_Gn(agMS(3)) + " (MS = mean square, two-way ANOVA)"')
# ---- help
r('    ag_Tx("Two different SEs (Fleiss, Cohen & Everitt 1969, Psychol Bull", 10, 30, hpB);\n    ag_Tx("72:323-327):", 10, 43, hpB);\n', '    ag_Tx("SE = standard error: how much kappa varies between samples.", 10, 30, hpB);\n    ag_Tx("There are two (Fleiss, Cohen & Everitt 1969):", 10, 43, hpB);\n')
r('p = P(a kappa this big | " + agH0 + ": kappa = 0)."', 'p = P(a kappa this big or bigger | " + agH0 + ": kappa = 0)."')
S.cut('    ag_Tx("kappa max (Cohen 1960): with these row and", 10, 30, hpB);\n', '  END;\n  IF hpN == 4', '''    ag_Tx("kappa max (Cohen 1960): with these row and column totals, at", 10, 30, hpB);
    ag_Tx("most sum of min(row, col) can agree.  Raters who use the", 10, 43, hpB);
    ag_Tx("categories at different rates can never reach kappa = 1.", 10, 56, hpB);
    ag_Tx("The paradox (Feinstein & Cicchetti 1990): high po, low kappa,", 10, 72, agRED);
    ag_Tx("when one category is very common, because pe is then high", 10, 85, agRED);
    ag_Tx("too.  Load the two paradox tables (made-up numbers): both", 10, 98, agRED);
    ag_Tx("have po = 0.85, but kappa is 0.32 and 0.70.", 10, 111, agRED);
    ag_Tx("PABAK = (k po - 1)/(k - 1) (Byrt, Bishop & Carlin 1993) is po", 10, 127, agBLUE);
    ag_Tx("rescaled: 1 = perfect, 0 = guessing evenly among k categories.", 10, 140, agBLUE);
    ag_Tx("Two categories: the prevalence index is how uneven yes and no", 10, 156, agMAG);
    ag_Tx("are; the bias index is how much more often one rater says yes.", 10, 169, agMAG);
    ag_Tx("When both are 0, PABAK and kappa are the same.", 10, 182, agMAG);
    ag_Tx("Report po, the margins and kappa together, not kappa alone.", 10, 198, agGRAY);
''')
r('''    ag_Tx("forensic, clinical or legal use.", 10, 182, agGRAY);
''', '''    ag_Tx("forensic, clinical or legal use.  AgreeLab beta ver04, 2026.", 10, 182, agGRAY);
    ag_Tx("Limits: 2 to 6 categories for two raters; 200 subjects for", 10, 195, agGRAY);
    ag_Tx("Fleiss' kappa; 1,500 measured values.", 10, 207, agGRAY);
''')
# ---- the opening page
S.cut('  ag_Band("AgreeLab - beta ver03");', '  RECT_P(G1, 6, 122', '''  ag_Band("AgreeLab - beta ver04");
  ag_Tx("When two people judge the same things, how well do they agree?", 10, 24, #000000h);
  ag_Tx("Some agreement is coincidence, and kappa takes that part out:", 10, 37, #000000h);
  ag_Tx("1 = they always agree, 0 = no more than coincidence gives.", 10, 50, #000000h);
  ag_Tx("What to do: pick Two raters: categories.  Drag a count from a", 10, 66, agGRN);
  ag_Tx("red tile to a green one, and watch kappa rise.", 10, 79, agGRN);
  ag_Tx("The menu also has ordered categories, many raters, measured", 10, 95, agMAG);
  ag_Tx("values (ICC, Bland-Altman), and your own lists D1 to D9.", 10, 108, agMAG);
''')
r('ag_Foot("Any key or tap = menu");', 'ag_Foot("Any key or tap = start");')
S.save()
META = dict(changed=[
 ('A note from another page no longer stays on the tiles.', 'After a tap on an ICC, "ICC(2,1) = 0.946, 95% CI 0.857 to 0.980" stood under the table of the MS diagnoses, in the place of the data\'s source. A note now goes with the page that made it.'),
 ('The tiles, the numbers and the null curve say in a sentence what they mean:', '"They agreed on 43% of the items; coincidence would give 28%.", "Of the agreement possible beyond coincidence they reached 21%.", and "Coincidence alone would rarely give a kappa this big."'),
 ('PABAK\'s box says what 1 and 0 mean.', 'It said that PABAK runs "from -1 to 1". That holds for 2 categories; for the opening table of 4 it runs from -0.333.'),
 ('A limit of agreement\'s SE is credited to Bland and Altman (1999),', 'whose formula it is. The page and help 7 said 1986; that paper\'s formula gives 16.28 where the page shows 16.40.'),
 ('No trend is worked out when every mean is the same.', 'Rounding in the average of the means left a slope of -0.2028 with an SE of 1.353E14 and "no evidence of a trend" for two raters whose values always add up to 5. The page now says "No trend test: every mean is the same."'),
 ('A tile on the diagonal of the weights says "the same category: full credit",', 'and one step is "1 category apart". It said "0 categories apart. A disagreement this far apart earns 100%".'),
 ('A count too wide for its tile is written short, 12k or .1M,', 'with "k = thousands" under the table. It lost its last digits: 99,999 read 99,9 in a table of 4 categories.'),
 ('A p-value is for a kappa "this big or bigger".', 'Three places said "this big".'),
 ('"Working" shows', 'while long lists are read, and before 300 or more values are drawn (up to about 6 s on a G1 by the count of steps).'),
 ('Help explains SE, mean squares, and the prevalence and bias index,', 'and opens at the page about the chart on the screen.'),
 ('The opening page says in plain words what kappa is and what to do first.', 'It was a list of methods.'),
 ('The last soft key is "Menu"', 'for many raters and for measured values. The forms come back after a refusal. A key or a tap without a job draws nothing. Titles too long for their band are shortened, so none ends in two dots.')],
 fixed=[('A result of one analysis stood on the page of another', 'The line for notes was not emptied when the page of two raters opened'),
  ('PABAK was said to run from -1 to 1 for any number of categories', 'The sentence was written for 2 categories'),
  ('A slope and an SE of 1.353E14 were shown where every mean is the same', 'The test for "all the same" looked at a sum of squares, which rounding keeps a hair above 0'),
  ('Large counts lost digits on their tiles', 'The tiles are 21 to 34 pixels wide, and 99,999 needs 33'),
  ('A formula was credited to the wrong paper', 'The 1986 paper gives an approximation; the formula used is in the paper of 1999')],
 steps=['The opening page: every line is whole.', 'Two raters: "They agreed on 43% of the items; coincidence would give 28%." is whole and touches neither the bar nor the last line.', 'Continuous, tap ICC(2,1), leave both boxes and the page with Esc, then Two raters: no ICC stands on the page.', 'More, Type, 99999: the tile reads .1M, "tile A1,B1 = 99,999" stands at the right, and the last line is "k = thousands, M = millions; tap a tile for its count".', 'Kappa: the last line above the blue one, "Of the agreement possible beyond coincidence they reached ...", is whole.', 'Null: three lines of text under the curve touch neither each other nor the axis.', 'Wts, tap A1,B1 and A1,B2: "the same category: full credit" and "1 category apart".', 'Lists D1 = {0,1,2,3,4,5} and D2 = {5,4,3,2,1,0}, Use my data, Continuous, Stats: "No trend test: every mean is the same."', 'Help pages 2, 3, 7 and 9: every line is whole.'],
 choices=[('The words of Landis and Koch (1977) stand beside kappa', 'the page says "a convention, not a test", and help page 8 explains'), ('The interval for a limit of agreement is approximate', 'the page says so for n below 30, and help page 7 gives how often it covers')],
 limits='Bland and Altman (1999) was not opened again: the credit rests on the program\'s own notes and on the two formulas worked out side by side. The other papers were not opened again either.',
 book=['If the text says that PABAK runs from -1 to 1, that is for 2 categories only.', 'If it credits the interval for a limit of agreement to Bland and Altman (1986), the formula is from 1999.', 'The tiles\' page has a sentence where the source of the data stood; the source is on the page Kappa.', 'The two made-up tables are called "made up", not "illustrative", in their titles.', 'The soft key "Back" is "Menu" for measured values; for many raters the two changed places.', 'A picture of the opening page, the tiles, the numbers, the null curve or the help needs a new capture.'],
 same='No kappa, ICC, interval, limit of agreement or p-value changed for the same entries.')
