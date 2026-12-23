"""fix_OCLab.py: OCLab beta ver05 from beta ver04 (round 129): four of Hewlett-Packard's published examples, two of them new here"""
from pk import *
P = Prg('OCLab', 4)
P.head('''// beta ver05 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   The two sampling plans from the HP-65 now open on a page with the book and its page, every probability that HP
//   printed and the ones that OCLab works out.  Two examples of a test of a mean are new, with a page of the same kind:
//   five IQ scores (HP-75) and 16 values (HP-55).  HP's programs gave the test; OCLab adds how often such a test finds a
//   true difference of that size.  No formula and no older example changed.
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
P.r('''//   The curves for a test of a mean are OCLab's own addition.
//
''', '''//   The curves for a test of a mean are OCLab's own addition.
//
// HP'S PUBLISHED EXAMPLES (Menu, Load an example).  The page of each
//   names its book, HP's answer and OCLab's:
//   HP-65 Stat Pac 2, 1975, page 110 (type A) and page 113 (type B);
//     HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 20-04, 20-05
//   HP-75 Users' Library Solutions: Test Statistics, 00075-90076,
//     page 2 (five IQ scores; program by George and Richard Rankin)
//   HP-55 Statistics Programs, 00055-90004, 1974, page 95 (16 values)
//
''')
P.r('LOCAL ocCol, ocAU, ocXB, ocNote, ocNot2, ocMn;\n', 'LOCAL ocCol, ocAU, ocXB, ocNote, ocNot2, ocMn;\nLOCAL ocPALE, ocNMax;\n')
P.r('  ocBLK := #000000h; ocLORN := #FFF0DCh; ocLBLU := #EBF2FFh;\n', '  ocBLK := #000000h; ocLORN := #FFF0DCh; ocLBLU := #EBF2FFh; ocPALE := #46E3F8h;\n')
P.r('  ocTX := -1; ocTY := -1;\n  // ---- the lists ----\n', '  ocTX := -1; ocTY := -1; ocNMax := 4645880;\n  // ---- the lists ----\n')

PAGE = '''// beta ver05: the probabilities of accepting at every p of the list
// hvL, with hvD decimals, for HP's two sampling plans.
ocHPV(hvL, hvD)
BEGIN
  LOCAL hvI, hvS;
  hvS := "";
  FOR hvI FROM 1 TO SIZE(hvL) DO
    ocEval(1, hvL(hvI));
    IF hvI > 1 THEN hvS := hvS + ", "; END;
    hvS := hvS + ocF(ocAc, hvD);
  END;
  RETURN hvS;
END;

// beta ver05: the probability of rejecting H0 with sample size number
// hrK when the true mean is hrX.
ocHPR(hrK, hrX)
BEGIN
  ocEval(hrK, hrX);
  RETURN ocP(ocRj);
END;

// beta ver05: the page of HP's example hpI: the book, HP's answer,
// what OCLab has just worked out, and what there is to see.
''' + credit_page('oc', 'OCLab', [
    ('one lot of 200', ['HP-65 Stat Pac 2 (1975), program 28 (type A), page 110;', 'also HP-67/HP-97 Stat Pac I (1976), page 20-04:', 'N = 200, n = 20, c = 0; p = 0, 0.02, 0.04 and so on to 0.14.'],
     ['1.00, 0.65, 0.42, 0.27, 0.17, 0.11, 0.07, 0.04'],
     ['=ocHPV({0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14}, 3)'],
     ['Each is the probability of accepting the lot when the fraction', 'p of its items is defective.  When 14% of them are, this plan', 'still accepts the lot 4 times in 100.']),
    ('a process', ['HP-65 Stat Pac 2 (1975), program 29 (type B), page 113;', 'also HP-67/HP-97 Stat Pac I (1976), page 20-05:', 'n = 200, c = 1, and p = 0, 0.01, 0.02, 0.03 and 0.04.'],
     ['1.00, 0.40, 0.09, 0.02, 0.0027'],
     ['=ocHPV({0, 0.01, 0.02, 0.03, 0.04}, 4)'],
     ['When 1 item in 100 is defective, this plan accepts with', "probability 0.40.  HP's book says that c changes the", 'probability drastically: press Plans, and add n = 200 with', 'c = 3 to see it.']),
    ('five IQ scores', ["HP-75 Users' Library Solutions: Test Statistics,", 'part no. 00075-90076, page 2 (George and Richard Rankin).', '109, 115, 125, 113, 103: is their mean 100, when σ is 15?'],
     ['z = 1.9379, mean = 113'],
     ['="z = " + ocF((113 - ocM0) * SQRT(ocNs(1)) / ocSD, 4) + "; H₀ is rejected beyond " + ocF(ocZc, 3)', '="if μ is 113, P(reject H₀) = " + ocHPR(1, 113) + " with n = 5"'],
     ["HP's z falls just short.  And if the true mean really is 113,", 'five scores find that less than half of the time.  The other', 'curves show what 10 and 20 scores would do.']),
    ('16 values', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', 'page 95: 16 values with a mean of 1.85875.', 'Is the true mean 2, when σ is 1?'],
     ['z = -.57'],
     ['="z = " + ocF((1.85875 - ocM0) * SQRT(ocNs(1)) / ocSD, 3) + "; H₀ is rejected beyond " + ocF(ocZc, 3)', '="if μ is 1.85875, P(reject H₀) = " + ocHPR(1, 1.85875) + " with n = 16"'],
     ['H₀ is not rejected, and that proves little: 16 values rarely', 'find so small a difference.  The curves for n = 100 and', '="n = 400 find it with probability " + ocHPR(2, 1.85875) + " and " + ocHPR(3, 1.85875) + "."']),
], black='ocBLK', res='the chart')
P.r('ocExample()\nBEGIN\n', PAGE + '\nocExample()\nBEGIN\n')
P.r('"HP-65: one lot of 200 (type A)", "HP-65: a process (type B)"});', '"HP-65: one lot of 200 (type A)", "HP-65: a process (type B)", "HP-75: five IQ scores", "HP-55: 16 values"});')
P.r('''    ocNote := "HP-65 Stat Pac 2, program 29:"; ocNot2 := "n = 200, c = 1.";
  END;
''', '''    ocNote := "HP-65 Stat Pac 2, program 29:"; ocNot2 := "n = 200, c = 1.";
  END;
  IF exI == 5 THEN
    // HP-75 Users' Library Solutions: Test Statistics, page 2: five
    // scores, a mean of 113; H0: mu = 100, sigma = 15
    ocMode := 1; ocM0 := 100; ocSD := 15; ocKn := 1; ocAl := 0.05; ocSide := 1;
    ocNs := {5, 10, 20};
    ocChanged();
    ocSetMk(113);
    ocNote := "HP-75 Test Statistics, page 2:"; ocNot2 := "5 scores, mean 113; μ₀ = 100.";
  END;
  IF exI == 6 THEN
    // HP-55 Statistics Programs, page 95: 16 values with a mean of
    // 1.85875; H0: mu = 2, and z if sigma = 1
    ocMode := 1; ocM0 := 2; ocSD := 1; ocKn := 1; ocAl := 0.05; ocSide := 1;
    ocNs := {16, 100, 400};
    ocChanged();
    ocPutMk(1.85875);
    ocNote := "HP-55 (1974), page 95: 16 values,"; ocNot2 := "mean 1.85875; μ₀ = 2.";
  END;
  IF exI >= 3 THEN ocHPPg(exI - 2); END;
''')
P.r('''    ocLn("Their two worked examples are under Menu, Load an", 148, ocBLK);
    ocLn("example, with Student's sleep data of 1908.", 161, ocBLK);
    ocLn("The list OC_PA keeps the probability of not rejecting (or", 181, ocGRAY);
    ocLn("of accepting) at the marker, one number for each curve.", 194, ocGRAY);
''', '''    ocLn("Their two worked examples are under Menu, Load an", 145, ocBLK);
    ocLn("example, with two more from HP's old books.  Each opens", 158, ocBLK);
    ocLn("on a page with the book and the answer HP printed.", 171, ocBLK);
    ocLn("The list OC_PA keeps the probability of not rejecting (or", 188, ocGRAY);
    ocLn("of accepting) at the marker, one number for each curve.", 201, ocGRAY);
''')
P.r('TEXTOUT_P("beta ver04", G1', 'TEXTOUT_P("beta ver05", G1')
P.save()
