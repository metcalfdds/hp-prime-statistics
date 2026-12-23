"""fix_AnovaLab.py: AnovaLab beta ver08 from beta ver07 (round 129): eight of Hewlett-Packard's published examples"""
from pk import *
P = Prg('AnovaLab', 7)
P.head('''// beta ver08 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples".  Load a preset has a new
//   last item, HP's published examples, with eight of them: three for one-way ANOVA (four schools; three treatments; a
//   table of 1969), two for randomized blocks, and three for two-way ANOVA, one of which counts the errors made with RPN
//   and with standard calculators.  Each opens on a page with the book, its part number and page, the answer that HP
//   printed and the one that AnovaLab works out; then the usual pages.  Help has a page about HP's books, 11/11.  The
//   line numbers of the file map are right again.  No formula, no test and no older preset changed.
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
//   answer and AnovaLab's.  No HP program is in this file.
//   1 HP-41 Stat Pac, 00041-90030, 1984, page 21; HP-67/HP-97 Stat
//     Pac I, 00097-90021, 1976, pages 06-04 to 06-06; HP-75 Users'
//     Library Solutions: Statistics, 00075-90067, pages 45 to 47
//   2 HP-55 Statistics Programs, 00055-90004, 1974, page 87
//   3 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program VII-1,
//     page 2
//   4 HP-41 Stat Pac, pages 24 and 25; HP-65 Stat Pac 2, 1975, page
//     44; HP-67/HP-97 Stat Pac I, page 07-05
//   5 HP 9100A/B Stat-Pac, Vol. I, program VII-2, page 6
//   6 the same book, program VII-3, page 12
//   7 HP-41C Users' Library Solutions: Applied Statistics II,
//     00041-90292, page 5 (data: Philippe, page 133)
//   8 HP-75 Users' Library Solutions: Test Statistics, 00075-90076,
//     pages 58 to 60 (program by George and Richard Rankin)
''')
P.r('//     Load a preset, Use my data (D1-D9), Set alpha, Help, Quit\n', '//     Load a preset (five data sets, and eight published HP examples),\n//     Use my data (D1-D9), Set alpha, Help, Quit\n')
P.r('LOCAL avJY, avJA, avJC;\n', 'LOCAL avJY, avJA, avJC, avTINT, avCap;\n')
P.r('  avLGRY := #C3C3C3h;\n', '  avLGRY := #C3C3C3h; avTINT := #BDB5A0h;\n')
P.r('  avTCi := 1; avTCj := 1;\n  avVMode', '  avTCi := 1; avTCj := 1; avCap := 12432800;\n  avVMode')

HPX = '''
// ---- beta ver08: Hewlett-Packard's published examples ----
// av_LdHP: the data of HP's example lhI; returns the kind of analysis:
// 1 one-way, 2 two-way, 3 blocks.
av_LdHP(lhI)
BEGIN
  LOCAL lhJ;
  IF lhI <= 3 THEN
    IF lhI == 1 THEN
      avOY := {88, 99, 96, 68, 85, 78, 62, 98, 83, 61, 88, 80, 61, 74, 92, 78, 54, 77, 71, 65, 90, 46};
      avOG := {1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4};
      avOK := 4;
      avON := {"School 1", "School 2", "School 3", "School 4"};
      avOSh := {"Sch 1", "Sch 2", "Sch 3", "Sch 4"};
      avOTtl := "Achievement test scores, four schools";
      avOSrc := "HP-41 Stat Pac (1984), page 21";
    END;
    IF lhI == 2 THEN
      avOY := {10, 8, 5, 12, 14, 11, 6, 9, 8, 13, 14, 13, 10, 17, 16};
      avOG := {1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3};
      avOK := 3;
      avON := {"Treatment 1", "Treatment 2", "Treatment 3"};
      avOSh := {"Tr 1", "Tr 2", "Tr 3"};
      avOTtl := "HP's three treatments";
      avOSrc := "HP-55 Statistics Programs (1974), page 87";
    END;
    IF lhI == 3 THEN
      avOY := {172, 185, 165, 194, 212, 203, 172, 187, 183, 179, 161, 149, 183, 156, 144};
      avOG := {1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3};
      avOK := 3;
      avON := {"Column 1", "Column 2", "Column 3"};
      avOSh := {"Col 1", "Col 2", "Col 3"};
      avOTtl := "HP's three columns of five values";
      avOSrc := "HP 9100A/B Stat-Pac, Vol. I (1969), VII-1, page 2";
    END;
    avOHas := 1; avODone := 0;
    RETURN 1;
  END;
  IF lhI <= 5 THEN
    IF lhI == 4 THEN
      avBY := {7, 6, 8, 7, 2, 4, 4, 4, 4, 6, 5, 3};
      avBSrc := "HP-41 Stat Pac (1984), pages 24 and 25";
    ELSE
      avBY := {58.2, 49.1, 60.1, 75.8, 56.2, 54.1, 70.9, 58.2, 65.3, 51.6, 39.2, 48.7};
      avBSrc := "HP 9100A/B Stat-Pac, Vol. I (1969), VII-2, page 6";
    END;
    avBNb := 3; avBKt := 4;
    avBTN := {"Column 1", "Column 2", "Column 3", "Column 4"};
    avBBl := "row"; avBTtl := "HP's values, rows by columns";
    avBHas := 1; avBDone := 0; avBSel := 1;
    RETURN 3;
  END;
  IF lhI == 6 THEN
    avTY := {58.2, 52.6, 56.2, 41.2, 65.3, 60.8, 49.1, 42.8, 54.1, 50.5, 51.6, 48.4,
      60.1, 58.3, 70.9, 73.2, 39.2, 40.7, 75.8, 71.5, 58.2, 51.0, 48.7, 41.4};
    avTA := MAKELIST(IP((lhJ - 1)/6) + 1, lhJ, 1, 24);
    avTB := MAKELIST((IP((lhJ - 1)/2) MOD 3) + 1, lhJ, 1, 24);
    avTNA := 4; avTNB := 3;
    avTAN := {"Row 1", "Row 2", "Row 3", "Row 4"};
    avTBN := {"Col 1", "Col 2", "Col 3"};
    avTFA := "Row"; avTFB := "Column"; avTKA := "Row"; avTKB := "Column";
    avTTtl := "HP's 4 rows and 3 columns, 2 values each";
    avTSrc := "HP 9100A/B Stat-Pac, Vol. I (1969), VII-3, page 12";
  END;
  IF lhI == 7 THEN
    // HP's factor A is the column of its table, B the row
    avTY := {42.4, 42.1, 43, 45.3, 45.1, 46.4, 43.3, 43.9, 44.6, 44.6, 44.2, 45.5};
    avTA := {1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2};
    avTB := {1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2};
    avTNA := 2; avTNB := 2;
    avTAN := {"A1", "A2"}; avTBN := {"B1", "B2"};
    avTFA := "Factor A"; avTFB := "Factor B"; avTKA := "columns"; avTKB := "rows";
    avTTtl := "HP's 2 by 2 table, 3 values each";
    avTSrc := "HP-41C Applied Statistics II, page 5 (Philippe)";
  END;
  IF lhI == 8 THEN
    avTY := {3, 3, 2, 2, 2, 1, 3, 1, 2, 9, 6, 7, 8, 6, 6, 9, 5};
    avTA := {1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2};
    avTB := {1, 1, 1, 2, 2, 2, 3, 3, 3, 1, 1, 1, 2, 2, 2, 3, 3};
    avTNA := 2; avTNB := 3;
    avTAN := {"RPN", "Standard"}; avTBN := {"Cond. 1", "Cond. 2", "Cond. 3"};
    avTFA := "Calculator"; avTFB := "Instruction"; avTKA := "Calc"; avTKB := "Instr";
    avTTtl := "Errors per 100 calculations";
    avTSrc := "HP-75 Test Statistics, pages 58 to 60 (artificial)";
  END;
  avTHas := 1; avTDone := 0; avTSx := 1; avTSt := 1; avTEff := 3;
  RETURN 2;
END;

// av_HPPg: the page of HP's example hpI, after its analysis has run:
// the book, HP's answer, AnovaLab's, and what there is to see.
av_HPPg(hpI)
BEGIN
  LOCAL hpT, hpB, hpA, hpC, hpR, hpJ;
  LOCAL hpY, hpW, hpS;
  hpT := ""; hpB := {}; hpA := ""; hpC := {}; hpR := {};
  hpW := "The data and the printed answer are Hewlett-Packard's.";
  hpS := "HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,";
  IF hpI <= 3 THEN
    hpR := {"SS " + av_Cm(av_Fx(avSSB, 2)) + " and " + av_Cm(av_Fx(avSSW, 2)) + ", df " + av_I(avDf1) + " and " + av_I(avDf2) + ",",
      "F = " + av_Fx(avFF, 3) + ", " + av_PE(avPP)};
  END;
  IF hpI == 4 OR hpI == 5 THEN
    hpR := {"F = " + av_Fx(avBF(2), 3) + " for rows (" + av_PE(avBP(2)) + "),",
      "F = " + av_Fx(avBF(1), 3) + " for columns (" + av_PE(avBP(1)) + ")"};
  END;
  IF hpI >= 6 THEN
    hpR := {"F = " + av_Fx(avTF(1), 3) + " (A), " + av_Fx(avTF(2), 3) + " (B), " + av_Fx(avTF(3), 3) + " (A" + avTm + "B),",
      "A" + avTm + "B: " + av_PE(avTP(3)) + "; error SS " + av_Fx(avTSS(4), 3)};
  END;
  IF hpI == 6 THEN hpR(1) := "F = " + av_Fx(avTF(1), 3) + " (rows), " + av_Fx(avTF(2), 3) + " (columns), " + av_Fx(avTF(3), 3) + " (A" + avTm + "B),"; END;
  IF hpI == 1 THEN
    hpT := "four schools";
    hpB := {"HP-41 Stat Pac (1984), part no. 00041-90030, page 21;", "also HP-67/HP-97 Stat Pac I (1976), page 06-06, and", "HP-75 Users' Library Solutions: Statistics, page 47."};
    hpA := "SS 930.44 and 3599.56, df 3 and 18, F = 1.55";
    hpC := {"HP compares 1.55 with 5.09, the critical F for " + avAl + " = 0.01,", "and does not reject " + avH0 + ".  That does not prove the four", "means equal."};
  END;
  IF hpI == 2 THEN
    hpT := "three treatments";
    hpB := {"HP-55 Statistics Programs (1974), part no. 00055-90004,", "page 87."};
    hpA := "SS 66.93 and 106.00, F = 3.79";
    hpC := {"3.79 is a little less than 3.89, the critical F for", avAl + " = 0.05, so " + avH0 + " is not rejected; but p is only a", "little above 0.05."};
  END;
  IF hpI == 3 THEN
    hpT := "three columns";
    hpB := {hpS, "program VII-1, page 2."};
    hpA := "F = 5.01 with 2 and 12 degrees of freedom";
    hpC := {"5.01 is more than 3.89, the critical F for " + avAl + " = 0.05, so", avH0 + " is rejected.  The Pairs page looks for the means that", "differ."};
  END;
  IF hpI == 4 THEN
    hpT := "3 rows and 4 columns";
    hpB := {"HP-41 Stat Pac (1984), part no. 00041-90030, pages 24", "and 25; also HP-65 Stat Pac 2 (1975), page 44, and", "HP-67/HP-97 Stat Pac I (1976), page 07-05."};
    hpA := "F = 11.70 for rows, F = 1.00 for columns";
    hpC := {"AnovaLab calls the rows blocks, and the columns", "treatments.  With one value in each cell, an interaction", "cannot be tested."};
  END;
  IF hpI == 5 THEN
    hpT := "a table of 1969";
    hpB := {hpS, "program VII-2, page 6."};
    hpA := "F = 0.92 for rows, F = 0.43 for columns";
    hpC := {"Both F are below 1: the row means, and the column means,", "differ no more than the error alone would explain."};
  END;
  IF hpI == 6 THEN
    hpT := "2 values in each cell";
    hpB := {hpS, "program VII-3, page 12."};
    hpA := "F = 4.42 (rows), 9.39 (columns), 14.93 (interaction)";
    hpC := {"The first values of the cells are HP's table of program", "VII-2, with rows and columns exchanged.  The second", "values make a test of the interaction possible."};
  END;
  IF hpI == 7 THEN
    hpT := "an interaction";
    hpB := {"HP-41C Users' Library Solutions: Applied Statistics II,", "part no. 00041-90292, page 5."};
    hpA := "A" + avTm + "B: F = 9.838, p = 0.014; error SS 3.133";
    hpC := {"HP's program prints no F for A and none for B here,", "because the interaction is significant.  On the Plot page", "the two lines are not parallel."};
    hpW := "HP took the data from a book by Philippe, page 133.";
  END;
  IF hpI == 8 THEN
    hpT := "RPN or standard?";
    hpB := {"HP-75 Users' Library Solutions: Test Statistics, part no.", "00075-90076, pages 58 to 60; program by G. and R. Rankin."};
    hpA := "F = 58.505 (A), 0.574 (B), 0.030 (A" + avTm + "B)";
    hpC := {"HP says that the data are artificial.  One cell has 2 values,", "the others 3.  HP worked with the cell means, AnovaLab", "with Type III sums of squares: B and A" + avTm + "B differ a little."};
    hpW := "RPN (reverse Polish notation): 2 Enter 3 + in place of 2 + 3 =";
  END;
  av_Band("HP's example: " + hpT);
  hpY := 24;
  FOR hpJ FROM 1 TO SIZE(hpB) DO av_Tx(hpB(hpJ), 8, hpY, #000000h); hpY := hpY + 13; END;
  hpY := hpY + 5;
  av_Tx("HP printed:", 8, hpY, avGRAY);
  av_Tx(hpA, 8, hpY + 13, avMAG);
  hpY := hpY + 31;
  av_Tx("AnovaLab works out:", 8, hpY, avGRAY);
  hpY := hpY + 13;
  FOR hpJ FROM 1 TO SIZE(hpR) DO av_Tx(hpR(hpJ), 8, hpY, avBLUE); hpY := hpY + 13; END;
  hpY := hpY + 5;
  FOR hpJ FROM 1 TO SIZE(hpC) DO av_Tx(hpC(hpJ), 8, hpY, avGRN); hpY := hpY + 13; END;
  av_Tx(hpW, 8, 203, avGRAY);
  av_Tx("any key or tap = the results", 8, 222, avFOOT);
  BLIT_P(G0, 0, 0, G1);
  av_WaitAny();
END;

// av_HPEx: the menu of HP's examples: loads one, works it out, shows
// its page and opens the analysis.
av_HPEx()
BEGIN
  LOCAL hxI, hxV;
  hxI := 0;
  CHOOSE(hxI, "HP's published examples", {
    "Four schools (HP-41)",
    "Three treatments (HP-55)",
    "Three columns (HP 9100)",
    "3 rows, 4 columns (HP-41)",
    "3 rows, 4 columns (HP 9100)",
    "2 values per cell (HP 9100)",
    "An interaction (HP-41C)",
    "RPN or standard? (HP-75)"});
  IF hxI == 0 THEN RETURN 0; END;
  hxV := av_LdHP(hxI);
  IF hxV == 1 THEN
    IF av_OCompute() == 0 THEN RETURN 0; END;
    av_HPPg(hxI); av_OView(1);
  END;
  IF hxV == 2 THEN
    IF av_TCompute() == 0 THEN RETURN 0; END;
    av_HPPg(hxI); av_TView(1);
  END;
  IF hxV == 3 THEN
    IF av_BCompute() == 0 THEN RETURN 0; END;
    av_HPPg(hxI); av_BView(1);
  END;
  RETURN 1;
END;
'''
P.r('\nav_Presets()\nBEGIN\n', HPX + '\nav_Presets()\nBEGIN\n')
P.r('    "Judges " + avTm + " 3 criteria"});', '    "Judges " + avTm + " 3 criteria",\n    "HP\'s published examples"});')
P.r('  IF prI == 5 THEN av_LdJudge(); av_BView(1); END;\n', '  IF prI == 5 THEN av_LdJudge(); av_BView(1); END;\n  IF prI == 6 THEN av_HPEx(); END;\n')
# ---- help: page 11, HP's books
for i in range(1, 11): P.r('AnovaLab help %d/10: ' % i, 'AnovaLab help %d/11: ' % i)
P.r('hsP := MAX(1, MIN(10, hsN));', 'hsP := MAX(1, MIN(11, hsN));'); P.r('WHILE hsP >= 1 AND hsP <= 10 DO', 'WHILE hsP >= 1 AND hsP <= 11 DO')
P.r('''    av_Tx("clinical or legal use.", 10, 198, avRED);
  END;
''', '''    av_Tx("clinical or legal use.", 10, 198, avRED);
  END;
  IF hpN == 11 THEN
    TEXTOUT_P("AnovaLab help 11/11: HP's examples", G1, 10, 7, 2, avBLUE, 300);
    av_Tx("Load a preset, HP's published examples: eight worked", 10, 30, #000000h);
    av_Tx("examples from Hewlett-Packard's books of programs:", 10, 43, #000000h);
    av_Tx("HP 9100A/B Stat-Pac, Vol. I (1969)", 18, 59, avMAG);
    av_Tx("HP-55 Statistics Programs (1974)", 18, 72, avMAG);
    av_Tx("HP-41 Stat Pac (1984)", 18, 85, avMAG);
    av_Tx("HP-41C Users' Library Solutions: Applied Statistics II", 18, 98, avMAG);
    av_Tx("HP-75 Users' Library Solutions: Test Statistics", 18, 111, avMAG);
    av_Tx("The first page of each names the book and its page, and", 10, 127, avBLUE);
    av_Tx("shows HP's answer beside AnovaLab's.  Where the two", 10, 140, avBLUE);
    av_Tx("differ it says why.", 10, 153, avBLUE);
    av_Tx("SS = sum of squares, df = degrees of freedom.", 10, 169, avGRAY);
    av_Tx("The numbers are HP's; none of HP's programs is in here.", 10, 185, #000000h);
  END;
''')
# ---- the opening page
P.r('av_Band("AnovaLab - beta ver07");', 'av_Band("AnovaLab - beta ver08");')
P.r('  av_Tx("Presets: a mock jury, the 1970 draft lottery,", 10, 84, avMAG);\n  av_Tx("insect sprays, and 43 judges\' ratings.", 10, 97, avMAG);\n',
    '  av_Tx("Presets: a mock jury, the 1970 draft, insect sprays,", 10, 84, avMAG);\n  av_Tx("43 judges, and eight examples from HP\'s old books.", 10, 97, avMAG);\n')
# ---- the file map: the line numbers counted again
L = P.t.split('\n'); at = {m[1]: i for i, l in enumerate(L, 1) for m in [re.match(r'// (\d+b?)\. [A-Z]', l)] if m}
first = next(i for i, l in enumerate(L, 1) if l.startswith('// ---- palette (set in av_Init)'))
keys = ['1', '2', '3', '3b'] + [str(i) for i in range(4, 15)]
if [k for k in keys if k not in at] or [at[k] for k in keys] != sorted(at[k] for k in keys): sys.exit('file map: ' + str(at))
start = [first] + [at[k] - 1 for k in keys]
for i, k in enumerate(['file-level'] + keys):
    end = start[i + 1] - 1 if i + 1 < len(start) else 'end'
    pat = r'(?m)^//    ?\d+-(?:\d+|end) {2,3}(%s .*)$' % (re.escape(k) if k == 'file-level' else re.escape(k + '.'))
    P.t, n = re.subn(pat, lambda m: '//   %4d-%-4s  %s' % (start[i], end, m[1]), P.t)
    if n != 1: sys.exit('file map: %s %d' % (k, n))
P.r('8. help (10 pages), set alpha', '8. help (11 pages), set alpha'); P.r('14. presets menu, opening page, main menu (AnovaLab)', "14. HP's examples, presets menu, opening page, main menu (AnovaLab)")
P.save()
