"""fix_BayesLab.py: BayesLab beta ver05 from beta ver04 (round 129): four of Hewlett-Packard's published examples"""
from pk import *
P = Prg('BayesLab', 4)
P.head('''// beta ver05 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   Load an example has a new last item, HP's published examples, with four: a poll about television sets, two of three
//   samples, five IQ scores, and 16 values.  Each opens on a page with the book and its page, the answer that HP printed
//   and what BayesLab works out from the same numbers.  HP's programs gave test statistics; BayesLab gives the
//   probability that a proportion is the larger one, or that a mean lies below a value.  Help has page 11, about HP's
//   books.  No formula and no older example changed.
''')
P.r('''// Author: Roger D. Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, November and
//   December 2026 (beta ver05: Claude Opus 5.6).
''')
P.r('''//   for legal purposes.
//
// Firmware''', '''//   for legal purposes.
//
// HP'S PUBLISHED EXAMPLES (Load an example, HP's published
//   examples).  The numbers of four worked examples are Hewlett-
//   Packard's own, from the books of its programs; the page of each
//   names its book, HP's answer and BayesLab's.  No HP program is in
//   this file.
//   1 HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 17-04, 17-05
//   2 HP-55 Statistics Programs, 00055-90004, 1974, page 117; HP-65
//     Stat Pac 2, 1975, page 71
//   3 HP-75 Users' Library Solutions: Test Statistics, 00075-90076,
//     page 2 (its program is by George and Richard Rankin)
//   4 HP-55 Statistics Programs, page 95
//
// Firmware''')
P.r('LOCAL byAdd;\n', 'LOCAL byAdd, byMIST, byLim;\n')
P.r('  byLMAG := #F5C8F5h; byLGRY := #DCDCDCh;\n', '  byLMAG := #F5C8F5h; byLGRY := #DCDCDCh; byMIST := #B84835h;\n')
P.r('  byTX := -1; byTY := -1;\n  // ---- the lists ----\n', '  byTX := -1; byTY := -1; byLim := 12077109;\n  // ---- the lists ----\n')

PAGE = '''// beta ver05: the z of the two proportions, squared: HP's chi-square.
byZ2()
BEGIN
  LOCAL zqP;
  zqP := (byK1 + byK2) / (byN1 + byN2);
  RETURN (byK1 / byN1 - byK2 / byN2)^2 / (zqP * (1 - zqP) * (1 / byN1 + 1 / byN2));
END;

// beta ver05: P(mean < marker) for loS = -1, P(mean > marker) for 1.
byMTl(loS)
BEGIN
  RETURN byPE(byCl(NORMALD_CDF(0, 1, loS * (byPM - byMk) / byPS)));
END;

// beta ver05: the page of HP's example hpI: the book, HP's answer,
// what BayesLab has just worked out, and what there is to see.
''' + credit_page('by', 'BayesLab', [
    ('a television poll', ['HP-67/HP-97 Stat Pac I (1976), part no. 00097-90021,', 'pages 17-04 and 17-05: 80 of 250 men and 120 of 250', 'women want a television set.'],
     ['=CHAR(967) + CHAR(178) + " = 13.33, more than 6.63 (99%, 1 df)"'],
     ['="z" + CHAR(178) + " = " + byF(byZ2(), 2) + " for the same two proportions"', '="P(p₁ < p₂) " + byPE(byLt) + ", P(p₁ > p₂) " + byPE(byGt)'],
     ['="HP\'s " + CHAR(967) + CHAR(178) + " says that men and women differ.  BayesLab, with a"', 'flat prior, says how sure it is that the proportion of men (1)', 'is the smaller one.  The z-test is in Show every number.']),
    ('samples 1 and 3', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', 'page 117: 232 of 400, 260 of 500 and 197 of 400.'],
     ['=CHAR(967) + CHAR(178) + " = 6.47 for the three samples together"'],
     ['="samples 1 and 3: P(p₁ > p₂) " + byPE(byGt) + ", P(p₁ < p₂) " + byPE(byLt)', '="z" + CHAR(178) + " for these two = " + byF(byZ2(), 2)'],
     ["HP's test asks whether the three differ at all.  BayesLab takes", 'the largest, 0.58, and the smallest, 0.4925.  To pick the two', 'extremes after seeing the data makes a difference look surer', 'than it is.  TrendTest has all three samples.']),
    ('five IQ scores', ["HP-75 Users' Library Solutions: Test Statistics,", 'part no. 00075-90076, page 2 (George and Richard Rankin).', 'The scores: 109, 115, 125, 113, 103.'],
     ['z = 1.9379, T = 3.5781, mean = 113, st. dev. = 8.124'],
     ['="z = " + byF((byXb - byMk) * SQRT(byNm) / bySg, 4) + " for μ = 100 and σ = 15"', '="P(μ < 100) " + byMTl(-1) + ", P(μ > 100) " + byMTl(1)'],
     ["With a flat prior, P(μ < 100) is the one-tailed p-value of", "HP's z.  BayesLab takes σ = 15 as known, as HP's z does;", "HP's T uses the five scores' own SD, 8.124."]),
    ('16 values', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', 'page 95: 16 values with a mean of 1.85875.'],
     ['t = -.69, and z = -.57 if σ = 1'],
     ['="z = " + byF((byXb - byMk) * SQRT(byNm) / bySg, 3) + " for μ = 2 and σ = 1"', '="P(μ < 2) " + byMTl(-1) + ", P(μ > 2) " + byMTl(1)'],
     ['The question is whether μ is 2.  The red marker stands at 2,', 'well inside the posterior: these 16 values do not decide on', "which side of 2 the mean lies."]),
], black='byBLK', res='the chart') + '''
// beta ver05: HP's published examples: loads one and shows its page.
byHPEx()
BEGIN
  LOCAL hxI;
  hxI := 0;
  CHOOSE(hxI, "HP's published examples", {"Television poll (HP-67/97)", "Samples 1 and 3 (HP-55)", "Five IQ scores (HP-75)", "16 values, a mean (HP-55)"});
  byAfter();
  IF hxI == 0 THEN RETURN 0; END;
  byAw := 1;
  IF hxI <= 2 THEN byMode := 3; byA0 := 1; byB0 := 1; ELSE byMode := 2; byFlat := 1; END;
  IF hxI == 1 THEN byK1 := 80; byN1 := 250; byK2 := 120; byN2 := 250; END;
  IF hxI == 2 THEN byK1 := 232; byN1 := 400; byK2 := 197; byN2 := 400; END;
  IF hxI == 3 THEN byM0 := 100; byS0 := 15; bySg := 15; byXb := 113; byNm := 5; END;
  IF hxI == 4 THEN byM0 := 2; byS0 := 1; bySg := 1; byXb := 1.85875; byNm := 16; END;
  byChanged(0);
  IF hxI == 1 THEN byNote := "HP-67/97 Stat Pac I (1976): 80 of"; byNot2 := "250 men, 120 of 250 women."; END;
  IF hxI == 2 THEN byNote := "HP-55 (1974), page 117: samples"; byNot2 := "1 and 3 of HP's three."; END;
  IF hxI == 3 THEN bySetMk(100); byNote := "HP-75 Test Statistics, page 2:"; byNot2 := "is the mean of all students 100?"; END;
  IF hxI == 4 THEN bySetMk(2); byNote := "HP-55 (1974), page 95: is the"; byNot2 := "mean 2?"; END;
  byHPPg(hxI);
  RETURN 1;
END;

'''
P.r('byExample()\nBEGIN\n', PAGE + 'byExample()\nBEGIN\n')
P.r('"Made-up scores (a mean)"});', '"Made-up scores (a mean)", "HP\'s published examples"});')
P.r('''  IF exI == 0 THEN RETURN 0; END;
  byAw := 1;
''', '''  IF exI == 0 THEN RETURN 0; END;
  IF exI == 6 THEN RETURN byHPEx(); END;
  byAw := 1;
''')
# ---- help: page 11, HP's books
P.r('// HELP: six drawn pages.', '// HELP: eleven drawn pages.')
P.r('''    byLn("written with AI assistance (Anthropic Claude).", 193, byGRAY);
  END;
''', '''    byLn("written with AI assistance (Anthropic Claude).", 193, byGRAY);
  END;
  IF hcP == 11 THEN
    byLn("Load an example, HP's published examples: four worked", 30, byBLK);
    byLn("examples from Hewlett-Packard's books of programs.", 43, byBLK);
    byLn("HP-55 Statistics Programs (1974), pages 95 and 117.", 61, byBLUE);
    byLn("HP-67/HP-97 Stat Pac I (1976), pages 17-04 and 17-05.", 74, byBLUE);
    byLn("HP-75 Users' Library Solutions: Test Statistics, page 2.", 87, byBLUE);
    byLn("The first page of each names the book and shows HP's", 105, byBLK);
    byLn("answer beside BayesLab's.", 118, byBLK);
    byLn("HP's programs gave a test statistic: how far the data lie", 136, byMAG);
    byLn("from what equal proportions, or a given mean, would give.", 149, byMAG);
    byLn("BayesLab starts from a prior and gives the probability of", 162, byMAG);
    byLn("each answer. With a flat prior the two mostly agree.", 175, byMAG);
    byLn("The numbers are HP's; none of HP's programs is in here.", 193, byGRAY);
  END;
''')
P.r('// beta ver03: ten pages; opens at page hpP.\n', '// beta ver05: eleven pages; opens at page hpP.\n')
P.r('"Every number: two groups", "Limits and sources"};', '"Every number: two groups", "Limits and sources", "HP\'s examples"};')
P.r('WHILE hpI <= 10 AND', 'WHILE hpI <= 11 AND'); P.r('"/10: " + hpT(hpI)', '"/11: " + hpT(hpI)'); P.r('IF hpI < 10 THEN hpK', 'IF hpI < 11 THEN hpK')
P.r('byLn("BayesLab beta ver04, December', 'byLn("BayesLab beta ver05, December')
P.r('TEXTOUT_P("beta ver04", G1', 'TEXTOUT_P("beta ver05", G1')
P.r('"Enter: the menu, with examples and ten pages of help."', '"Enter: the menu, with help and examples, four of them HP\'s."')
P.save()
