#!/usr/bin/env python3
"""fix_vc.py -- the faults that the Virtual Calculator check of the 26 programs brought up (comment on pull request 125,
22 Dec 2026), mended in the versions of this round.  Counted replacements; run once (a second run stops at once)."""
import glob, os, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def do(path, *subs):
    f = glob.glob(os.path.join(R, path)); assert len(f) == 1, (path, f); f = f[0]
    t = open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'; t = t.replace('\r\n', '\n')
    for a, b, *n in subs:
        n = n[0] if n else 1; c = t.count(a)
        if c != n: sys.exit('%s: %d found, %d wanted: %s' % (path, c, n, a[:90]))
        t = t.replace(a, b)
    open(f, 'w', encoding='utf-8', newline='').write(t.replace('\n', nl)); print(os.path.basename(f), len(subs))
# 42 is the number of the 1 key; the 0 key is 47 (shown on the Virtual Calculator)
do('programs/BurrLab_beta_ver05.txt', ('IF exK == 42 THEN', 'IF exK == 47 THEN'), ('IF fmK == 42 THEN', 'IF fmK == 47 THEN'), ('IF smK == 42 THEN', 'IF smK == 47 THEN'),
   # the touch keys of the explorer stayed under the results page
   ('  buSKPg := 1; rsRun := 1;\n  WHILE rsRun == 1 DO\n    bu_DrawRes();\n', '''  buSKPg := 1; rsRun := 1; rsPg := 1;
  WHILE rsRun == 1 DO
    // beta ver05: the pages below set touch keys of their own
    buSK := {{"Table", "Hist", "Q-Q", "Surv", "Hazrd", "More"}, {"A-D", "Data", "Rare", "Explr", "Menu", "More"}};
    buSKPg := rsPg;
    bu_DrawRes();
'''),
   ('  LOCAL rsRun, rsK, rsAct, rsCh;\n  buSK := {{"Table", "Hist", "Q-Q", "Surv", "Hazrd", "More"}, {"A-D", "Data", "Rare", "Explr", "Menu", "More"}};\n', '  LOCAL rsRun, rsK, rsAct, rsCh, rsPg;\n'),
   ('IF buSKPg > 2 THEN buSKPg := 1; END;\n      rsAct := 0;', 'IF buSKPg > 2 THEN buSKPg := 1; END;\n      rsPg := buSKPg; rsAct := 0;'),
   # the words mode, median and mean: after the three lines, on white, so that no line covers a letter
   ('  IF buMd > 0 THEN bu_Marker(buMd, "mode", buORNG, 0); END;\n  bu_Marker(buMe, "median", buMAG, 1);\n  IF buMn > 0 THEN bu_Marker(buMn, "mean", buGRN, 2); END;\n',
    '  // beta ver05: all three lines first (row -1), then the words\n  IF buMd > 0 THEN bu_Marker(buMd, "", buORNG, -1); END;\n  bu_Marker(buMe, "", buMAG, -1);\n  IF buMn > 0 THEN bu_Marker(buMn, "", buGRN, -1); END;\n  IF buMd > 0 THEN bu_Marker(buMd, "mode", buORNG, 0); END;\n  bu_Marker(buMe, "median", buMAG, 1);\n  IF buMn > 0 THEN bu_Marker(buMn, "mean", buGRN, 2); END;\n'),
   ('  IF mkX <= 0 THEN RETURN 0; END;\n  IF mkX > buXmax THEN\n    TEXTOUT_P(mkLbl', '  IF mkX <= 0 THEN RETURN 0; END;\n  IF mkRow < 0 THEN\n    IF mkX <= buXmax THEN mkPx := bu_XCol(mkX); LINE_P(G4, mkPx, buPT + 1, mkPx, buPB - 1, mkC); END;\n    RETURN 1;\n  END;\n  IF mkX > buXmax THEN\n    TEXTOUT_P(mkLbl'),
   ('  mkPx := bu_XCol(mkX);\n  LINE_P(G4, mkPx, buPT + 1, mkPx, buPB - 1, mkC);\n  TEXTOUT_P(mkLbl, G4, MIN(mkPx + 2, buPR - IP(6.5 * DIM(mkLbl))), buPT + 2 + 14 * mkRow, 1, mkC, 60);\n',
    '  mkPx := MIN(bu_XCol(mkX) + 2, buPR - IP(6.5 * DIM(mkLbl)));\n  RECT_P(G4, mkPx, buPT + 2 + 14 * mkRow, mkPx + IP(5.7 * DIM(mkLbl)), buPT + 13 + 14 * mkRow, buWHT);\n  TEXTOUT_P(mkLbl, G4, mkPx, buPT + 2 + 14 * mkRow, 1, mkC, 60);\n'))
do('programs/CentralLimit_beta_ver07.txt', ('IF dlK == 42 THEN', 'IF dlK == 47 THEN'))
do('programs/EpiStats_beta_ver05.txt', ('IF ppK == 42 THEN', 'IF ppK == 47 THEN'),
   ('G1, MIN(pdX - 8, 290), esPB + 8, 1, esGRAY, 30);', 'G1, MIN(pdX - 8, 290), esPB + 7, 1, esGRAY, 30);'),
   ('+ " % a positive is", G1, 6, 169, 1, #000000h, 308);', '+ " % a positive is", G1, 6, 173, 1, #000000h, 308);'),
   ('es_Cm(es_PctTxt(pdNPV)) + ".", G1, 6, 181, 1,', 'es_Cm(es_PctTxt(pdNPV)) + ".", G1, 6, 184, 1,'),
   ('(PPV or NPV is 0/0 here: undefined)", G1, 6, 181, 1,', '(PPV or NPV is 0/0 here: undefined)", G1, 6, 184, 1,'),
   ('esSLT := 200; esSLB := 208;', 'esSLT := 202; esSLB := 210;'),
   ('    RECT_P(G1, 6, 34, 313, 214, esORNG, esLORN);\n    RECT_P(G1, 7, 35, 312, 213, esORNG, esLORN);\n', '    RECT_P(G1, 6, 28, 313, 214, esORNG, esLORN);       // from y 28: the heading of the page stood out above it\n    RECT_P(G1, 7, 29, 312, 213, esORNG, esLORN);\n'))
do('programs/Norm3_beta_ver04.txt', ('IF kk == 42 THEN', 'IF kk == 47 THEN'), ('POS({7, 8, 12, 2, 4, 45, 50, 42, 30}, kk)', 'POS({7, 8, 12, 2, 4, 45, 50, 47, 30}, kk)'))
cap = '  IF SIZE(rkR) > 0 THEN\n    TEXTOUT_P("midrank above a value where there is room; orange mark = tied", G1, 6, 33, 1, rkGRAY, 300);\n  ELSE\n    TEXTOUT_P("one dot per d; the sign test counts colors", G1, 6, 33, 1, rkGRAY, 300);\n  END;\n'
pick = '  // the picked dot\n  stSel := rkSel;\n'
do('programs/RankLab_beta_ver04.txt', ('IF vwK == 42 THEN', 'IF vwK == 47 THEN'),
   (cap, ''), (pick, '  // beta ver04: the line above the strip last, on white: the tallest stack hid a letter of it\n  RECT_P(G1, 6, 33, 305, 43, #FFFFFFh);\n' + cap + pick),
   ('MAX(0, stX1), MAX(42, stTop), 1,', 'MAX(0, stX1), MAX(44, stTop), 1,'))
do('programs/ScatterLab_beta_ver04.txt', ('IF kyK == 42 THEN', 'IF kyK == 47 THEN'), ('POS({2, 4, 7, 8, 12, 30, 42, 45, 50}, mnK)', 'POS({2, 4, 7, 8, 12, 30, 47, 45, 50}, mnK)'))
do('programs/StatDist_beta_ver03.txt', ('IF plK == 42 THEN', 'IF plK == 47 THEN'),
   # touch keys that lost their last letter
   ('{"Edit", "Numbers", "CDF",', '{"Edit", "Values", "CDF",', 3), ('DRAWMENU({"Formula", "Help"', 'DRAWMENU({"Math", "Help"'),
   ('  Numbers = the numbers page,', '  Values = the numbers page,'), ('the third set of keys: Formula = the CAS', 'the third set of keys: Math = the CAS'))
do('programs/StudRange_beta_ver04.txt', ('IF pmKey==42 THEN', 'IF pmKey==47 THEN'),
   # 2,000 reached Python a hair too small, and int() made it 1,999: the simulation never ran
   ('    md = int(num("SR_MODE"))\n    k = int(num("SR_K"))\n', '    md = int(num("SR_MODE") + 0.5)\n    k = int(num("SR_K") + 0.5)\n'),
   ('simulate(k, int(num("SR_M")), int(num("SR_N")),', 'simulate(k, int(num("SR_M") + 0.5), int(num("SR_N") + 0.5),'),
   ('    smN:=EP_SRSIM(45)+0;\n', '    smN:=ROUND(EP_SRSIM(45),0);\n'),
   ('          pmLE:=gx+12;\n', '          pmLE:=gx-6+6*DIM(pmLbl(pmJ));   // ".025" is longer than ".05"\n'),
   ('"Number of means spanned, 2 to 100 (Tukey: all k)"', '"Means spanned, 2 to 100 (Tukey: all k)"'))
do('programs/BurrLab_beta_ver05.txt', ('    md = int(num("BU_JOB"))\n', '    md = int(num("BU_JOB") + 0.5)\n'))
# G1 is 0 x 0 until something has given it a size: on a fresh calculator the page never appeared
do('programs/DNAMixLR_beta_ver06.txt', ('  IF dmCvOK == 0 THEN\n    // beta ver05: say so first', '  DIMGROB_P(G1, 320, 240, #FFFFFFh);          // beta ver06: G1 has no size on a freshly started calculator\n  IF dmCvOK == 0 THEN\n    // beta ver05: say so first'),
   ('" = allele number in the list; 0 = not in the mixture"', '" = its place in the list, 0 = not there"'),
   ('"Frequency in the reference population, between 0 and 1"', '"Frequency in the population, between 0 and 1"'))
# the "?" of a register is looked at before its old value
F = 'programs/FinanceLab_beta_ver13.txt'
q = '''  // beta ver12: a register that Classic 12C shows as "?" holds an old value
  IF fyLit <= 4 AND fySt == 0 THEN
    fyAmWhy := {fyNm(fyLit) + " is ? on the Classic 12C page: not worked out yet.", "Tap Solve there first, or choose an example (Ent)."};
    RETURN 0;
  END;
'''
do(F, (q, ''))
do(F, ('  IF ROUND(fyR(4), 2) == 0 THEN\n    fyAmWhy := {"The Classic', q + '  IF ROUND(fyR(4), 2) == 0 THEN\n    fyAmWhy := {"The Classic'))
do('programs/AnovaLab_beta_ver04.txt', ('"From 0.001 to 0.2, kept to 4 decimals; 0.05 is usual"', '"0.001 to 0.2, up to 4 decimals; 0.05 is usual"'))
do('programs/BenfordLab_beta_ver04.txt', ('From 0 to 9,999; 0 gives new amounts every time', '0 to 9,999; 0 gives new amounts every time'),
   ('        IF unM1(1) >= 309 THEN unS := 1; END;       // the end of the track: the factor 10\n', '        // the end of the track, or the printed 10: the factor 10\n        IF unM1(1) >= 309 OR (unM1(1) >= 298 AND unM1(2) >= 187) THEN unS := 1; END;\n'))
do('programs/FitCheck_beta_ver06.txt', ('''      MSGBOX(fc_Cm(fc_I(fcBenS)) + " of the values are below 10. This test takes numbers of 10 or more, so they are left out.");''', '''      IF fcBenS == 1 THEN
        MSGBOX("One value is below 10. This test takes numbers of 10 or more, so it is left out.");
      ELSE
        MSGBOX(fc_Cm(fc_I(fcBenS)) + " of the values are below 10. This test takes numbers of 10 or more, so they are left out.");
      END;'''))
do('math-theory-claude/CollatzLab_Claude.txt', ('at most 300 numbers in all', 'at most 300 numbers', 2))
do('math-theory-claude/EuclidLab_Claude.txt', ('Numbers are drawn from 1 to this, 10 to 1,000,000,000', 'Drawn from 1 to this: 10 to 1,000,000,000'))
do('extras/games/Roulette_beta_ver03.txt', ('  mdV := MAX(mdVlo, -rwMS);\n', '  mdV := MAX(CEILING((mdVlo + rwMS) / mdW), 0) * mdW - rwMS;\n'),
   ('  // ---- the ends of the scale; the left one is never below the worst\n  //      net there can be, every spin lost ----\n', '  // ---- the ends of the scale: the smallest and the largest net in the\n  //      picture that a player can have ----\n'), ('''  // the right end is never above the most that can be won
  mdS := rwSg(MIN(mdVhi, rwMS * (mdW - 1)), 0) + " chips";
  TEXTOUT_P(mdS, G1, 310 - rwTW(mdS), 154, 1, rwGRAY, 100);
''', '''  // the right end: the largest net in the picture that a player can
  // have, w chips for each win less one for each spin (it said +80,
  // the edge of the last bar, where the nets are +62 and +98)
  mdV := MIN(FLOOR((mdVhi + rwMS) / mdW), rwMS) * mdW - rwMS;
  mdS := rwSg(mdV, 0) + " chips";
  mdX := 34 + IP(276 * (mdV - mdVlo) / (mdVhi - mdVlo) + 0.5);
  TEXTOUT_P(mdS, G1, MIN(310 - rwTW(mdS), mdX - IP(rwTW(mdS) / 2)), 154, 1, rwGRAY, 100);
'''))
do('extras/games/Blackjack_beta_ver03.txt', ('  bqLn("Here it stands on 17 or more; stands on 13 to 16 against a", 74, bqBLUE);\n', '  bqLn("With no ace counted as 11: stand on 17 or more, and on 13 to", 74, bqBLUE);\n'),
   ('  bqLn("2 to 6 and hits against a 7 or more; stands on 12 against a", 87, bqBLUE);\n', '  bqLn("16 against a 2 to 6, or hit against a 7 or more; stand on 12", 87, bqBLUE);\n'),
   ('  bqLn("4 to 6; doubles 11 against a 2 to 10, and 10 against a 2 to 9.", 100, bqBLUE);\n', '  bqLn("against a 4 to 6; double 11 against 2 to 10, 10 against 2 to 9.", 100, bqBLUE);\n'))
