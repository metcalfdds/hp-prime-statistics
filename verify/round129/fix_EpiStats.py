"""fix_EpiStats.py: EpiStats beta ver08 from beta ver07 (round 129): five of Hewlett-Packard's published examples"""
from pk import *
P = Prg('EpiStats', 7)
P.head('''// beta ver08 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   The fourth soft key of the entry grid was blank; in the 2×2 and the diagnostic modules it is "HP ex." now.  The 2×2
//   module has four of HP's tables: a television poll, Yates' correction, two groups from the HP 9100 of 1969, and
//   Fisher's exact test.  The diagnostic module has HP's example of Bayes' formula.  Each opens on a page with the book
//   and its page, the answer that HP printed and the one that EpiStats works out; then its counts stand in the grid.
//   No formula and no other screen changed, but for a line on help pages 1 and 9.
''')
P.r('''// Author: Roger Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, October to
//   December 2026 (beta ver08: Claude Opus 5.6).
''')
P.r('''//   legal purposes.
//
// Firmware''', '''//   legal purposes.
//
// HP'S PUBLISHED EXAMPLES (soft key HP ex. in the entry grid).  The
//   numbers are Hewlett-Packard's own, from the books of its
//   programs; the page of each names its book, HP's answer and
//   EpiStats's.  No HP program is in this file.
//   2×2 module:
//   1 HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 17-04, 17-05
//   2 HP-55 Statistics Programs, 00055-90004, 1974, page 105
//   3 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program III-6,
//     page 18
//   4 HP-65 Stat Pac 2, 1975, program 24, pages 92 to 94; Users'
//     Library Solutions: Test Statistics, for the HP-67/HP-97, 1977,
//     and for the HP-41, 00041-90082, 1982
//   Diagnostic module:
//   5 HP-55 Statistics Programs, pages 10 and 11 (Bayes' formula)
//
// Firmware''')
P.r('LOCAL esLGRY, esMBLU, esMRED;\n', 'LOCAL esLGRY, esMBLU, esMRED, esMIST;\n')
P.r('LOCAL esGHH, esGTH, esGTW;\n', 'LOCAL esGHH, esGTH, esGTW, esGCap;\n')
P.r('    esLGRY := #F0F0F0h; esMBLU := #9EC9F0h; esMRED := #F5A0A0h;\n', '    esLGRY := #F0F0F0h; esMBLU := #9EC9F0h; esMRED := #F5A0A0h;\n    esMIST := #3A351Ah;\n')
P.r('    esGHY := 32; esGHH := 20; esGTH := 30; esGTW := 76;\n', '    esGHY := 32; esGHH := 20; esGTH := 30; esGTW := 76; esGCap := 3814682;\n')

chi = 'CHAR(967) + CHAR(178)'
PAGE = '''// beta ver08: Pearson's chi-square (hcY = 0) or Yates' (hcY = 1) of
// the four counts in the grid, for the page of an HP example; module
// 1 works them out again when the student presses Run.
es_HPChi(hcY)
BEGIN
    LOCAL hcA, hcB, hcC, hcD, hcN;
    hcA := esCel(1); hcB := esCel(2); hcC := esCel(3); hcD := esCel(4);
    hcN := hcA + hcB + hcC + hcD;
    RETURN hcN * MAX(0, ABS(hcA*hcD - hcB*hcC) - hcY * hcN/2)^2 / ((hcA+hcB)*(hcC+hcD)*(hcA+hcC)*(hcB+hcD));
END;

// beta ver08: "3.326, p = 0.0682": the statistic with hvD decimals
// and its p with 1 df.
es_HPCP(hvY, hvD)
BEGIN
    LOCAL hvX;
    hvX := es_HPChi(hvY);
    RETURN STRING(ROUND(hvX, hvD), 2, hvD) + ", " + es_PTxt(2 * NORMALD_CDF(0, 1, -(hvX^0.5)), 4);
END;

// beta ver08: Fisher's test, one side, as HP added it: this table and
// every table with fewer in cell d (the smallest count), down to 0.
es_HPS()
BEGIN
    LOCAL hsI, hsS;
    hsS := 0;
    FOR hsI FROM 0 TO esCel(4) DO
        hsS := hsS + es_FisherPt(esCel(1) - hsI, esCel(2) + hsI, esCel(3) + hsI, esCel(4) - hsI);
    END;
    RETURN hsS;
END;

// beta ver08: the page of HP's example hpI: the book, HP's answer,
// what EpiStats has just worked out, and what there is to see.
''' + credit_page('es_', 'EpiStats', [
    ('a television poll', ['HP-67/HP-97 Stat Pac I (1976), part no. 00097-90021,', 'pages 17-04 and 17-05: 80 of 250 men and 120 of 250', 'women want a television set.'],
     ['=' + chi + ' + " = 13.33, more than 6.63 (99%, 1 df)"'],
     ['="Pearson " + ' + chi + ' + " = " + es_HPCP(0, 3)', '="Yates " + ' + chi + ' + " = " + es_HPCP(1, 3)'],
     ['="HP: the wish for a set is not independent of sex.  " + ' + chi, 'says only that men and women differ.  Page 1 of the results', 'says by how much: the risk ratio, the odds ratio and the', 'risk difference.  The rows are men and women.']),
    ("Yates' correction", ['HP-55 Statistics Programs (1974), part no. 00055-90004,', "page 105, 2 × 2 Contingency Table with Yates Correction:", 'A 9 and 21, B 17 and 13.'],
     ['=' + chi + ' + " = 3.33"'],
     ['="Yates " + ' + chi + ' + " = " + es_HPCP(1, 3)', '="Pearson " + ' + chi + ' + " = " + es_HPCP(0, 3)', '="Fisher\'s exact test: " + es_PTxt(es_FisherExact(esCel(1), esCel(2), esCel(3), esCel(4)), 4)'],
     ["Here Yates' correction moves p from one side of 0.05 to the", 'other.  With 60 people in all, that is a reason to call the', 'result borderline, not to choose the test you like best.']),
    ('two groups, HP 9100', ['HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,', 'program III-6, page 18: group A 75 and 25, group B', '65 and 35.'],
     ['=' + chi + ' + " = 2.381"'],
     ['="Pearson " + ' + chi + ' + " = " + es_HPCP(0, 3)', '="Yates " + ' + chi + ' + " = " + es_HPCP(1, 3)'],
     ["The HP 9100 of 1968 was HP's first desktop calculator.", '="It printed " + ' + chi + ' + " and left p to a table; EpiStats gives p, and"', 'the 95% intervals say how large or small the difference', 'between the groups can be.']),
    ("Fisher's exact test", ['HP-65 Stat Pac 2 (1975), program 24, pages 92 to 94;', "also in HP's books for the HP-67/HP-97 and HP-41:", '7 and 10, 8 and 5.'],
     ['p₀ = 0.16, p₁ = 0.06, p₂ = 0.01, and their sum S = 0.23'],
     ['="this table: P = " + es_FmtNum(es_FisherPt(esCel(1), esCel(2), esCel(3), esCel(4)), 4) + "; one side: S = " + es_FmtNum(es_HPS(), 4)', '="two-sided: " + es_PTxt(es_FisherExact(esCel(1), esCel(2), esCel(3), esCel(4)), 4)'],
     ["HP's S adds the tables on one side only.  EpiStats adds the", 'tables on both sides that are no more probable than this', 'one: page 4 of the results draws each of them as a bar.', 'HP wanted the smallest count first; here any order will do.']),
    ("Bayes' formula", ['HP-55 Statistics Programs (1974), part no. 00055-90004,', 'page 11: P(E₁) = 0.95, P(A/E₁) = 0.005, P(E₂) = 0.05 and', 'P(A/E₂) = 0.995.'],
     ['P(E₁/A) = .09'],
     ['="1 - PPV = 95/1,090 = " + es_FmtNum(esCel(2) / (esCel(1) + esCel(2)), 4) + "; PPV = " + es_FmtNum(esCel(1) / (esCel(1) + esCel(2)), 4)'],
     ['Read E₂ as a disease, E₁ as no disease and A as a positive', 'test.  Of 20,000 people 1,000 have it.  The test is wrong', 'for 5 people in 1,000, sick or well, but 9 positive tests in', '100 are wrong, because so few people have the disease.'],
     "The four probabilities are Hewlett-Packard's."),
], blue='esBLUE', gray='esGRAY', mag='esMAG', grn='esGRN', orng='esORNG', lorn='esLORN', foot='esFOOT', wait='es_WaitAny', res='the table') + '''
// beta ver08: HP's published examples for the module whose grid is
// open.  Puts the four counts into the grid after a page with their
// source.  Returns 1 if a table was put there, 0 on Cancel.
es_HPEx()
BEGIN
    LOCAL hxI, hxT;
    hxI := 0;
    IF esMod == 3 THEN
        hxT := {{995, 95, 5, 18905}};
        CHOOSE(hxI, "HP's published examples", {"Bayes' formula (1974)"});
    ELSE
        hxT := {{80, 170, 120, 130}, {9, 21, 17, 13}, {75, 25, 65, 35}, {7, 10, 8, 5}};
        CHOOSE(hxI, "HP's published examples", {"Television poll (1976)", "Yates' correction (1974)", "Two groups, HP 9100 (1969)", "Fisher's exact test (1975)"});
    END;
    IF hxI < 1 OR hxI > SIZE(hxT) THEN RETURN 0; END;
    esCel := hxT(hxI);
    esSel := 1;
    es_HPPg(IFTE(esMod == 3, 5, hxI));
    RETURN 1;
END;

'''
P.r('// The touch grid (port of ChiTable\'s csEntry).  Tap a cell, or move\n', PAGE + '// The touch grid (port of ChiTable\'s csEntry).  Tap a cell, or move\n')
P.r('//   Clear   every cell back to 0\n//   Cancel  back to the menu ', "//   Clear   every cell back to 0\n//   HP ex.  a table from one of HP's books (modules 1 and 3)\n//   Cancel  back to the menu ")
P.r('    LOCAL gdV, gdOK, gdAct, gdLbl, gdHlp, gdRet;\n', '    LOCAL gdV, gdOK, gdAct, gdLbl, gdHlp, gdRet;\n    LOCAL gdHP;\n')
P.r('    gdGo := 1; gdRet := 0;\n', '    gdGo := 1; gdRet := 0;\n    gdHP := "";                                 // beta ver08: soft key 4\n    IF esMod == 1 OR esMod == 3 THEN gdHP := "HP ex."; END;\n')
P.r('DRAWMENU({"Edit", "Values", "Clear", "", "Cancel", "Run"});', 'DRAWMENU({"Edit", "Values", "Clear", gdHP, "Cancel", "Run"});')
P.r('        // 5 cancel, 6 run; 0 nothing\n', "        // 4 HP's examples, 5 cancel, 6 run; 0 nothing\n")
P.r('                IF gdAct == 4 THEN gdAct := 0; END;     // the blank key\n', '                IF gdAct == 4 AND gdHP == "" THEN gdAct := 0; END;     // the blank key\n')
P.r('''        // ---- Cancel: keep the counts, leave without computing ----
''', '''        // ---- beta ver08: HP's published examples ----
        IF gdAct == 4 THEN es_HPEx(); END;
        // ---- Cancel: keep the counts, leave without computing ----
''')
P.r('CHOOSE(choice, "EpiStats beta ver07', 'CHOOSE(choice, "EpiStats beta ver08')
P.r('{"EpiStats beta ver07",', '{"EpiStats beta ver08",')
P.r('''         "and keys: help pages 9 to 13; exact answers: pages 14 and 15."});''', '''         "and keys: help pages 9 to 13; exact answers: pages 14 and 15.",
         "",
         "HP's published examples: soft key HP ex. in the grid of the 2×2",
         "and the diagnostic module.  Each names its book and page."});''')
P.r('''         "  Clear   every cell back to 0",
         "  Cancel''', '''         "  Clear   every cell back to 0",
         "  HP ex.  a table from HP's books (2×2, diagnostic)",
         "  Cancel''')
P.save()
