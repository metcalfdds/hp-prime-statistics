"""fix_RankLab.py: RankLab beta ver08 from beta ver07 (round 129): eight of Hewlett-Packard's published examples"""
from pk import *
P = Prg('RankLab', 7)
P.head('''// beta ver08 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples".  Load a preset has a new
//   last item, HP's published examples, with eight of them: Mann-Whitney, Kruskal-Wallis, Wilcoxon, Friedman, Kendall's
//   W, Spearman (two) and the runs test, whose roulette wheel was here already.  Each opens on a page with the book, its
//   part number and page, the answer that HP printed and the one that RankLab works out; then the test's own pages.
//   Help has a page about HP's books, 11/11.  No formula, no test and no older preset changed.
''')
P.r('''// Written with AI assistance. The concept, direction, decisions and all
// hardware testing are Roger D. Metcalf's; the code, drafting and
// source-checking were done with Claude Opus 5.5 (Anthropic), October 2026.
''', '''// Written with AI assistance. The concept, direction, decisions and all
// hardware testing are Roger D. Metcalf's; the code, drafting and
// source-checking were done with Anthropic's Claude, October to
// December 2026 (beta ver08: Claude Opus 5.6).
//
// HP'S PUBLISHED EXAMPLES (Load a preset, HP's published examples).
//   The numbers of eight worked examples come from Hewlett-Packard's
//   books of its programs; the page of each names its book, HP's
//   answer and RankLab's.  No HP program is in this file.
//   1 HP-55 Statistics Programs, 00055-90004, 1974, page 125; HP-65
//     Stat Pac 1, 00065-90212, 1974, page 77
//   2 HP-55 Statistics Programs, page 123; HP-65 Stat Pac 2, 1975,
//     page 77; Users' Library Solutions: Test Statistics, for the
//     HP-67/HP-97, 1977, page 19, and for the HP-41, 00041-90082,
//     1982, pages 23 and 24
//   3 HP-41C Users' Library Solutions: Applied Statistics II,
//     00041-90292, page 57 (data: S. Siegel, page 82)
//   4 the same book, page 59 (data: S. Siegel, page 171)
//   5 HP-55 Statistics Programs, page 120
//   6 HP-55 Statistics Programs, page 115; HP-65 Stat Pac 1, page 75;
//     HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 18-04 and
//     18-05; HP-41 Stat Pac, 00041-90030, 1984, pages 63 and 64
//   7 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program III-14, page 43
//   8 HP-65 Stat Pac 2, page 86; Test Statistics for the HP-67/HP-97,
//     page 29, and for the HP-41, page 35
''')
P.r('//     Load a preset                - seven real data sets, 11 presets\n', '//     Load a preset                - seven real data sets, 11 presets,\n//                                    and eight published HP examples\n')
P.r('LOCAL rkUY0;\n', 'LOCAL rkUY0, rkHP, rkTINT, rkCap;\n')
P.r('  rkLBLU := #EBF2FFh;\n', '  rkLBLU := #EBF2FFh; rkTINT := #6ED1B0h;\n')
P.r('  rkUC := 12; rkUPer := 25; rkUY0 := 50;\nEND;\n', '  rkUC := 12; rkUPer := 25; rkUY0 := 50;\n  rkHP := 0; rkCap := 7262640;\nEND;\n')
P.r('//  pitch, how many go in a row, and the top of the first row.\n', '''//  pitch, how many go in a row, and the top of the first row.
//  rkHP (beta ver08): the published HP example just loaded, 1 to 8; its
//  page stands in front of the results once, then rkHP is 0 again.
''')

HPX = '''
// ---- beta ver08: Hewlett-Packard's published examples ----
// rk_LdHP: the data of HP's example lhI; returns the test it is for.
rk_LdHP(lhI)
BEGIN
  LOCAL lhA, lhB, lhC, lhJ;
  IF lhI == 1 THEN
    rkGV := {14.9, 11.3, 13.2, 16.6, 17, 14.1, 15.4, 13, 16.9, 15.2, 19.8, 14.7, 18.3, 16.2, 21.2, 18.9, 12.2, 15.3, 19.4};
    rkGG := CONCAT(rk_Fill(1, 9), rk_Fill(2, 10));
    rkGK := 2; rkGNm := {"Sample 1", "Sample 2"}; rkGLab := "HP's values";
    rkGSrc := "HP-55 Statistics Programs (1974), page 125";
    rkMa := 1; rkMb := 2; rkGHas := 1;
    RETURN 3;
  END;
  IF lhI == 2 THEN
    lhA := {2.73, 0.45, 2.52, 1.19, 3.51, 2.75, 1.79, 1.83, 1, 0.87, 1.9, 1.62, 1.74, 1.92};
    lhB := {1.24, 2.68, 0.88, 2.5, 1.61, 1.55, 3.03, 0.38, 0.22};
    lhC := {0.57, 2.54, 0.36, 1.56, 2.39, 1.23, -0.1, 2.98, 2.15, 2.25};
    rkGV := CONCAT(CONCAT(lhA, lhB), lhC);
    rkGG := CONCAT(CONCAT(CONCAT(rk_Fill(1, 6), rk_Fill(2, 8)), rk_Fill(3, 9)), rk_Fill(4, 10));
    rkGK := 4; rkGNm := {"Sample 1", "Sample 2", "Sample 3", "Sample 4"}; rkGLab := "HP's values";
    rkGSrc := "HP-55 Statistics Programs (1974), page 123";
    rkMa := 1; rkMb := 2; rkGHas := 1;
    RETURN 4;
  END;
  IF lhI == 3 THEN
    // HP gave the signed ranks of the 26 differences: ranked again,
    // they keep their ranks, so the test is the same
    rkXA := {4.5, 20, 20, 4.5, 4.5, 23, 16.5, 23, 16.5, 4.5, 23, 25.5, 11.5, 11.5, 11.5, 4.5, 20, 25.5, 11.5, 16.5,
      -11.5, -4.5, -4.5, -16.5, -11.5, -4.5};
    rkXB := {}; rkP1 := 1; rkM0 := 0;
    rkPLab := "the signed ranks that HP keyed in"; rkPNa := "signed rank"; rkPNb := "0";
    rkPSrc := "HP-41C Applied Statistics II, page 57 (S. Siegel)";
    rkPHas := 1;
    RETURN 2;
  END;
  IF lhI == 4 THEN
    rkFM := {1, 3, 2, 2, 3, 1, 1, 3, 2, 1, 2, 3, 3, 1, 2, 2, 3, 1, 3, 2, 1, 1, 3, 2, 3, 1, 2, 3, 1, 2,
      2, 3, 1, 2, 3, 1, 3, 2, 1, 2, 3, 1, 2.5, 2.5, 1, 3, 2, 1, 3, 2, 1, 2, 3, 1};
    rkFB := 18; rkFK := 3;
    rkFTn := {"Column 1", "Column 2", "Column 3"}; rkFBn := {};
    FOR lhJ FROM 1 TO 18 DO rkFBn := CONCAT(rkFBn, {"row " + STRING(lhJ, 2, 0)}); END;
    rkFLab := "the ranks in 18 rows, as HP gave them";
    rkFSrc := "HP-41C Applied Statistics II, page 59 (S. Siegel)";
    rkFHas := 1; rkFNoP := 0; rkLDir := 2;
    RETURN 5;
  END;
  IF lhI == 5 THEN
    rkFM := {6, 1, 9, 2, 10, 3, 5, 4, 8, 7, 7, 4, 3, 6, 8, 2, 9, 1, 10, 5, 3, 2, 5, 1, 9, 6, 8, 4, 10, 7};
    rkFB := 3; rkFK := 10;
    rkFTn := {"A", "B", "C", "D", "E", "F", "G", "H", "I", "J"}; rkFBn := {"1st", "2nd", "3rd"};
    rkFLab := "3 rankings of 10 things, A to J (HP: 1 to 10)";
    rkFSrc := "HP-55 Statistics Programs (1974), page 120";
    rkFHas := 1; rkFNoP := 0; rkLDir := 2;
    RETURN 5;
  END;
  IF lhI == 6 THEN
    rkCX := {82, 67, 91, 98, 74, 52, 86, 95, 79, 78, 84, 80, 69, 81, 73};
    rkCY := {81, 75, 85, 90, 80, 60, 94, 78, 83, 76, 84, 69, 72, 88, 61};
    rkCNx := "math grade"; rkCNy := "stat grade"; rkCLab := "Student";
    rkCSrc := "HP-55 Statistics Programs (1974), page 115";
    rkCHas := 1;
    RETURN 6;
  END;
  IF lhI == 7 THEN
    rkCX := {82, 67, 91, 98, 74, 52, 86, 81, 75, 83, 89, 92, 95, 79, 73, 78, 65, 84, 69, 80};
    rkCY := {18, 11, 25, 17, 10, 9, 13, 14, 15, 23, 21, 8, 20, 2, 6, 5, 0, 12, 7, 4};
    rkCNx := "grade"; rkCNy := "activities"; rkCLab := "Student";
    rkCSrc := "HP 9100A/B Stat-Pac, Vol. I, III-14, page 43";
    rkCHas := 1;
    RETURN 6;
  END;
  rk_LdRoul();
  RETURN 8;
END;

// rk_HPEx: the menu of HP's examples.  Loads one, notes which (rkHP)
// and returns the test to open (0 = cancelled).
rk_HPEx()
BEGIN
  LOCAL hxI;
  hxI := 0;
  CHOOSE(hxI, "HP's published examples", {"Two samples (HP-55)", "Four samples (HP-55)", "26 pairs (HP-41C)", "18 rows of 3 (HP-41C)",
    "3 rankings of 10 (HP-55)", "Math and stat grades (HP-55)", "Grades, activities (HP 9100)", "Roulette (HP-65)"});
  IF hxI == 0 THEN RETURN 0; END;
  rkHP := hxI;
  RETURN rk_LdHP(hxI);
END;
'''
P.r('\n// rk_Preset: the preset menu.  Loads one data set and returns the test\n', HPX + '\n// rk_Preset: the preset menu.  Loads one data set and returns the test\n')
P.r('"Draft 1970: months in order", "Roulette: red and black", "Draft 1970: runs by day"});', '"Draft 1970: months in order", "Roulette: red and black", "Draft 1970: runs by day",\n    "HP\'s published examples"});')
P.r('''    IF rk_LdDraftR() == 1 THEN RETURN 8; END;
  END;
''', '''    IF rk_LdDraftR() == 1 THEN RETURN 8; END;
  END;
  IF prI == 12 THEN RETURN rk_HPEx(); END;
''')

PAGE = '''// rk_HPPg (beta ver08): the page of HP's example hpI: the book, HP's
// answer, what RankLab has just worked out, and what there is to see.
rk_HPPg(hpI)
BEGIN
  LOCAL hpT, hpB, hpA, hpN, hpR, hpJ;
  LOCAL hpY, hpW, hpS;
  hpT := ""; hpB := {}; hpA := ""; hpN := {}; hpR := {}; hpS := "";
  hpW := "The data and the printed answer are Hewlett-Packard's.";
  IF hpI == 1 THEN
    hpT := "two samples";
    hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,", "page 125; also HP-65 Stat Pac 1 (1974), page 77."};
    hpA := "U = 66.00, z = 1.71";
    hpR := {"U" + CHAR(8322) + " = " + rk_Num(rkSt2) + ", z = " + rk_Sg(rkZ, 3) + ", exact " + rk_PT(rkPe)};
    hpN := {"HP's z has no continuity correction: 21/12.25 is 1.71, and", "20.5/12.25 is 1.67.  RankLab counts the exact p as well."};
  END;
  IF hpI == 2 THEN
    hpT := "four samples";
    hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,", "page 123; also in HP's books for the HP-65, HP-67/HP-97", "and HP-41."};
    hpA := "H = 2.29";
    hpR := {"H = " + rk_Fx(rkSt, 3) + ", " + rkCHI + " with " + STRING(rkDf, 1, 0) + " df: " + rk_PT(rkPn)};
    hpN := {"HP's H comes from its printed ranks, and nine of them are", "wrong: 1.79 and 1.83 are the 18th and 19th in size, not the", "11th and 12th, and that moved seven others by two places."};
  END;
  IF hpI == 3 THEN
    hpT := "26 pairs";
    hpB := {"HP-41C Users' Library Solutions: Applied Statistics II,", "part no. 00041-90292, page 57."};
    hpA := "T = -53.00, z = 3.11, two-tailed p = 0.0023";
    hpR := {"T- = " + rk_Num(rkSt2) + ", z = " + rk_Sg(rkZ, 3) + ", normal " + rk_PT(rkPn) + ",", "exact " + rk_PT(rkPe)};
    hpN := {"HP did not correct the SD for the ties, and took its p from a", "short formula for the normal curve.  RankLab's exact p counts", "every pattern of signs."};
    hpW := "HP took the data from S. Siegel's book, page 82.";
  END;
  IF hpI == 4 THEN
    hpT := "18 rows of 3";
    hpB := {"HP-41C Users' Library Solutions: Applied Statistics II,", "part no. 00041-90292, page 59."};
    hpA := rkCHI + " = 8.58, p = 0.014";
    hpR := {"Q = " + rk_Fx(rkSt, 3) + ", " + rkCHI + " with " + STRING(rkDf, 1, 0) + " df: " + rk_PT(rkPn)};
    hpN := {"One row has a tie (2.5, 2.5, 1).  HP did not correct for it;", "RankLab divides 8.583 by C = " + rk_Fx(rkCf, 4) + "."};
    hpW := "HP took the data from S. Siegel's book, page 171.";
  END;
  IF hpI == 5 THEN
    hpT := "three rankings of ten";
    hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,", "page 120: Kendall's Coefficient of Concordance."};
    hpA := "W = .69, " + rkCHI + " = 18.64";
    hpR := {"W = " + rk_Fx(rkW, 3) + ", Q = " + rk_Fx(rkSt, 3) + ", " + rkCHI + " with " + STRING(rkDf, 1, 0) + " df: " + rk_PT(rkPn)};
    hpN := {"W would be 1 if the three rankings were the same, and 0 if", "all ten rank sums were equal.  Friedman's Q is " + rkCHI + " here."};
  END;
  IF hpI == 6 THEN
    hpT := "math and stat grades";
    hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,", "page 115; also in HP's books for the HP-65, HP-67/HP-97", "and HP-41."};
    hpA := "rs = .76, z = 2.85";
    hpR := {"rs = " + rk_Fx(rkRs, 4) + ", t(" + STRING(rkDf, 1, 0) + ") = " + rk_Fx(rkTt, 3) + ", " + rk_PT(rkPSp)};
    hpN := {"HP's z is rs times " + CHAR(8730) + "(n - 1), here " + rk_Fx(rkRs * (rkN - 1)^0.5, 2) + ": good for large n.", "RankLab uses t, which is closer for 15 students."};
  END;
  IF hpI == 7 THEN
    hpT := "grades and activities";
    hpB := {"HP 9100A/B Stat-Pac, Vol. I, part no. 09100-70800,", "program III-14, page 43: 20 seniors of Panther High", "School, El Paso, Texas."};
    hpA := "rs = .6150, Z = 2.6809; H" + CHAR(8320) + " rejected";
    hpR := {"rs = " + rk_Fx(rkRs, 4) + ", t(" + STRING(rkDf, 1, 0) + ") = " + rk_Fx(rkTt, 3) + ", " + rk_PT(rkPSp)};
    hpN := {"Students with higher grades took part in more activities.", "A correlation does not say that one causes the other."};
  END;
  IF hpI == 8 THEN
    hpT := "the roulette wheel";
    hpB := {"HP-65 Stat Pac 2 (1975), page 86; also in Test Statistics", "for the HP-67/HP-97, page 29, and for the HP-41, page 35."};
    hpA := "mean 13.32, SD 2.41, z = -1.79";
    hpR := {STRING(rkSt, 1, 0) + " runs, mean " + rk_Fx(rkMu, 2) + ", SD " + rk_Fx(rkSd, 2) + ", z = " + rk_Fx(rkZ, 2) + ", exact " + rk_PT(rkPe)};
    hpN := {"HP's statistician suspects the casino.  Nine runs in 25", "spins are few, but p is not below 0.05."};
  END;
  rk_Frame("HP's example: " + hpT);
  hpY := 24;
  FOR hpJ FROM 1 TO SIZE(hpB) DO TEXTOUT_P(hpB(hpJ), G1, 8, hpY, 1, #000000h, 304); hpY := hpY + 13; END;
  hpY := hpY + 5;
  TEXTOUT_P("HP printed:", G1, 8, hpY, 1, rkGRAY, 304);
  TEXTOUT_P(hpA, G1, 8, hpY + 13, 1, rkMAG, 304);
  hpY := hpY + 31;
  TEXTOUT_P("RankLab works out:", G1, 8, hpY, 1, rkGRAY, 304);
  hpY := hpY + 13;
  FOR hpJ FROM 1 TO SIZE(hpR) DO TEXTOUT_P(hpR(hpJ), G1, 8, hpY, 1, rkBLUE, 304); hpY := hpY + 13; END;
  hpY := hpY + 5;
  FOR hpJ FROM 1 TO SIZE(hpN) DO TEXTOUT_P(hpN(hpJ), G1, 8, hpY, 1, rkGRN, 304); hpY := hpY + 13; END;
  TEXTOUT_P(hpW, G1, 8, 200, 1, rkGRAY, 304);
  TEXTOUT_P("any key or tap = the results", G1, 8, 222, 1, rkFOOT, 304);
  BLIT_P(G0, 0, 0, G1);
  rk_WaitAny();
END;

// rk_Open: open test t: make sure it has data, ask for the two groups
'''
P.r('// rk_Open: open test t: make sure it has data, ask for the two groups\n', PAGE)
P.r('''    rkPg := 1; rkSK := 1;
    rk_View();
''', '''    rkPg := 1; rkSK := 1;
    IF rkHP > 0 THEN rk_HPPg(rkHP); rkHP := 0; END;
    rk_View();
''')
P.r('''      mnT := rk_Preset();
      IF mnT > 0 THEN rk_Open(mnT); END;
''', '''      mnT := rk_Preset();
      IF mnT > 0 THEN rk_Open(mnT); END;
      rkHP := 0;
''')
# ---- help: page 11, HP's books
P.r('"/10: key = next, "', '"/11: key = next, "'); P.r('hlP <= 10 DO', 'hlP <= 11 DO'); P.r('// rk_Help: ten pages (beta 1j; seven before)', '// rk_Help: eleven pages (beta ver08; ten before)')
for i in range(1, 11): P.r('hlT := "RankLab help %d/10: ' % i, 'hlT := "RankLab help %d/11: ' % i)
P.r('"ozone and airway resistance, a roulette wheel.",', '"ozone, a roulette wheel, eight examples from HP.",')
P.r('''        "Page's L is written from its formulas (Page 1963)."};
    END;
''', '''        "Page's L is written from its formulas (Page 1963)."};
    END;
    IF hlP == 11 THEN
      hlT := "RankLab help 11/11: HP's examples";
      hlL := {
        "Load a preset, HP's published examples: eight worked",
        "examples from Hewlett-Packard's books of programs:",
        "*HP 9100A/B Stat-Pac, Vol. I (1969)",
        "*HP-55 Statistics Programs (1974)",
        "*HP-65 Stat Pac 2 (1975)",
        "*HP-41C Users' Library Solutions: Applied Statistics II",
        "The first page of each names the book and its page, and",
        "shows HP's answer beside RankLab's.  Where the two differ",
        "it says why.",
        "Two of them come from Sidney Siegel's Nonparametric",
        "Statistics (1956), as HP's book says.",
        "The numbers are HP's; none of HP's programs is in here."};
    END;
''')
# ---- the opening page
P.r('RankLab - rank tests, beta ver07', 'RankLab - rank tests, beta ver08')
for a, y0, y1, c in (('Sign, Wilcoxon signed-rank, Mann-Whitney,', 32, 28, 'rkBLUE'), ("Kruskal-Wallis, Dunn, Friedman, Kendall's W,", 45, 40, 'rkBLUE'), ("Page's L, Spearman, Kendall, the runs test.", 58, 52, 'rkBLUE'),
                     ('Exact p-values where they can be counted,', 76, 66, '#000000h'), ('the normal approximation beside them, and', 89, 78, '#000000h')):
    P.r('TEXTOUT_P("%s", G1, 10, %d, 1, %s, 300);' % (a, y0, c), 'TEXTOUT_P("%s", G1, 10, %d, 1, %s, 300);' % (a, y1, c))
P.r('  TEXTOUT_P("a picture for every result: tap anything.", G1, 10, 102, 1, #000000h, 300);\n', '  TEXTOUT_P("a picture for every result: tap anything.", G1, 10, 90, 1, #000000h, 300);\n  TEXTOUT_P("Load a preset has eight examples from HP\'s old books.", G1, 10, 102, 1, #000000h, 300);\n')
P.save()
