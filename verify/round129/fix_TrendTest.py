"""fix_TrendTest.py: TrendTest beta ver06 from beta ver05 (round 129): three of Hewlett-Packard's published examples"""
from pk import *
P = Prg('TrendTest', 5)
P.head('''// beta ver06 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   Examples has a new last item, HP's published examples, with three tables: three samples, school children, and a
//   2 by 3 table.  Each opens on a page with the book and its page, the answer that HP printed and the one that TrendTest
//   works out.  HP's programs asked whether the proportions differ (Pearson's chi-square); the trend test stands beside
//   it here, and each page says whether the levels have an order at all.  Help has a sixth page, about HP's books.  In
//   the plot of proportions the word "overall" goes below its dotted line where the trend line would run through it.
//   No formula and no older example changed.
''')
P.r('''// Author: Roger Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, October to
//   December 2026 (beta ver06: Claude Opus 5.6).
''')
P.r('''//   legal purposes.
//
// Firmware''', '''//   legal purposes.
//
// HP'S PUBLISHED EXAMPLES (Examples, HP's published examples).  The
//   numbers of three worked examples are Hewlett-Packard's own, from
//   the books of its programs; the page of each names its book, HP's
//   answer and TrendTest's.  No HP program is in this file.
//   1 HP-55 Statistics Programs, 00055-90004, 1974, page 117; HP-65
//     Stat Pac 2, 1975, page 71; Users' Library Solutions: Test
//     Statistics, for the HP-67/HP-97, 1977, and for the HP-41,
//     00041-90082, 1982, page 11
//   2 HP-75 Users' Library Solutions: Test Statistics, 00075-90076,
//     page 73 (George and Richard Rankin)
//   3 HP-55 Statistics Programs, page 103; HP-65 Stat Pac 1,
//     00065-90212, 1974, page 71; HP-67/HP-97 Stat Pac I,
//     00097-90021, 1976, page 17-05
//
// Firmware''')
P.r('LOCAL trLV, trSml;\n', 'LOCAL trLV, trSml, trHAZE, trMaxR;\n')
P.r('  trLBLU := #EBF2FFh; trLMAG := #FAEBFAh;\n', '  trLBLU := #EBF2FFh; trLMAG := #FAEBFAh; trHAZE := #B5E381h;\n')
P.r('  trPL := 46; trPR := 306; trPTop := 28; trPB := 152;\n', '  trPL := 46; trPR := 306; trPTop := 28; trPB := 152; trMaxR := 11920257;\n')

PAGE = '''// beta ver06: the page of HP's example hpI: the book, HP's answer,
// what TrendTest has just worked out, and what there is to see.
''' + credit_page('tr', 'TrendTest', [
    ('three samples', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', "page 117; also in HP's books for the HP-65, HP-67/HP-97", 'and HP-41.'],
     ['=trChi + " = 6.47, " + CHAR(952) + " = .53"'],
     ['="Pearson, 2 df: " + trChi + " = " + trCm(trFx(trX2P, 3)) + ", " + trPStr(trPP) + "; " + CHAR(952) + " = " + trFx(trAT / trNT, 4)', '="trend, 1 df: " + trChi + " = " + trCm(trFx(trX2T, 3)) + ", " + trPStr(trPT)'],
     ["HP asked whether the three proportions differ: Pearson's test.", '=CHAR(952) + " is the proportion in all three samples together."', 'The trend test uses the sample numbers as scores: it means', 'something only if the samples have an order, as doses do.']),
    ('school children', ["HP-75 Users' Library Solutions: Test Statistics,", 'part no. 00075-90076, page 73 (George and Richard Rankin).'],
     ['="chi-square = 16.50082, df = 3, theta = .19799"'],
     ['="Pearson, 3 df: " + trChi + " = " + trCm(trFx(trX2P, 5)) + ", " + trPStr(trPP)', '="trend, 1 df: " + trChi + " = " + trCm(trFx(trX2T, 3)) + ", " + trPStr(trPT) + "; failed: " + trFx(1 - trAT / trNT, 5)'],
     ['A test of mechanical ability after long or short training,', 'before or after lunch.  These four conditions have no order,', "so Pearson's test is the right one, and a trend means nothing", "here.  HP's theta is the proportion of all who failed."]),
    ('a 2 by 3 table', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', "page 103; also in HP's books for the HP-65, HP-67/HP-97", 'and HP-41.'],
     ['=trChi + " = .02, C = .03"'],
     ['="Pearson, 2 df: " + trChi + " = " + trCm(trFx(trX2P, 4)) + ", " + trPStr(trPP) + "; C = " + trFx((trX2P / (trX2P + trNT))^0.5, 4)'],
     ['="C = " + CHAR(8730) + "(" + trChi + "/(" + trChi + " + N)) is the contingency coefficient, with N = 29."', "Row A of HP's table stands here as the cases.  Four of the six", 'expected counts are below 5, so the p-values are rough.']),
])
P.r('''// The example data sets.  Returns 1 if one was loaded, 0 on Cancel.
''', PAGE + '''
// The example data sets.  Returns 1 if one was loaded, 0 on Cancel.
''')
P.r('''//     counts; "3+" is scored 3 -- try the midranks with Scores.
''', '''//     counts; "3+" is scored 3 -- try the midranks with Scores.
//   4 (beta ver06) three of Hewlett-Packard's published examples
''')
P.r('''  LOCAL exI;
  exI := 0;
  // beta 3b''', '''  LOCAL exI, exH;
  exI := 0;
  // beta 3b''')
P.r('''    "Prior convictions (made up)"});
  trQuiet();
  IF exI == 0 THEN RETURN 0; END;
''', '''    "Prior convictions (made up)",
    "HP's published examples"});
  trQuiet();
  IF exI == 0 THEN RETURN 0; END;
  exH := 0;
  IF exI == 4 THEN
    CHOOSE(exH, "HP's published examples", {"Three samples (HP-55)", "School children (HP-75)", "A 2 by 3 table (HP-55)"});
    trQuiet();
    IF exH == 0 THEN RETURN 0; END;
  END;
''')
P.r('''      trIllu := 1;
    END;
    DEFAULT
''', '''      trIllu := 1;
    END;
    IF exH == 1 THEN
      trK := 3;
      trOX := {1, 2, 3};
      trOA := {232, 260, 197};
      trTot := {400, 500, 400};
      trLbl := "HP's three samples: HP-55 Statistics Programs (1974)";
      trLbl2 := "samples 1, 2, 3";
      trIllu := 0;
    END;
    IF exH == 2 THEN
      trK := 4;
      trOX := {1, 2, 3, 4};
      trOA := {42, 18, 170, 90};
      trTot := {50, 30, 220, 99};
      trLbl := "HP-75 Test Statistics, page 73: children who passed";
      trLbl2 := "long training before, after lunch; short before, after";
      trIllu := 0;
    END;
    IF exH == 3 THEN
      trK := 3;
      trOX := {1, 2, 3};
      trOA := {2, 5, 4};
      trTot := {5, 13, 11};
      trLbl := "HP's 2 by 3 table: HP-55 Statistics Programs (1974)";
      trLbl2 := "columns 1, 2, 3; cases = row A";
      trIllu := 0;
    END;
    DEFAULT
''')
P.r('''      trLbl2 := "prior convictions 0, 1, 2, 3+ (3+ scored 3)";
      trIllu := 1;
  END;
  trA := trCopy(trOA);
  trScM := 0; trEdit := 0; trSel := 1;
  trSetX();
  trCompute();
''', '''      trLbl2 := "prior convictions 0, 1, 2, 3+ (3+ scored 3)";
      trIllu := 1;
  END;
  trA := trCopy(trOA);
  trScM := 0; trEdit := 0; trSel := 1;
  trSetX();
  trCompute();
  IF exH > 0 THEN trHPPg(exH); END;
''')
# ---- help: page 6, HP's books
P.r('// HELP: three pages\n', '// HELP: six pages\n')
for i in range(1, 6): P.r('"TrendTest help %d/5: ' % i, '"TrendTest help %d/6: ' % i)
P.r('''  TEXTOUT_P("any key = menu", G1, 12, 220, 1, trFOOT);
  BLIT_P(G0, 0, 0, G1);
  trWaitAny();
  END;
END;
''', '''  TEXTOUT_P("any key = page 6, Esc = menu", G1, 12, 220, 1, trFOOT);
  BLIT_P(G0, 0, 0, G1);
  IF trWaitAny() == 4 THEN RETURN; END;
  END;
  // ---- 6 (beta ver06) ----
  IF hpS <= 6 THEN
  DIMGROB_P(G1, 320, 240, #FFFFFFh);
  RECT_P(G1, 4, 4, 315, 235, trORNG, trLORN);
  TEXTOUT_P("TrendTest help 6/6: HP's examples", G1, 12, 8, 2, trBLUE);
  TEXTOUT_P("Examples, HP's published examples: three tables from", G1, 12, 28, 1, #000000h, 300);
  TEXTOUT_P("Hewlett-Packard's books of programs for its calculators.", G1, 12, 41, 1, #000000h, 300);
  TEXTOUT_P("HP-55 Statistics Programs (1974), pages 103 and 117.", G1, 12, 58, 1, trBLUE, 300);
  TEXTOUT_P("HP-75 Users' Library Solutions: Test Statistics, page 73,", G1, 12, 71, 1, trBLUE, 300);
  TEXTOUT_P("a program by George and Richard Rankin.", G1, 12, 84, 1, trBLUE, 300);
  TEXTOUT_P("The first page of each names the book and shows HP's answer", G1, 12, 101, 1, #000000h, 300);
  TEXTOUT_P("beside TrendTest's. The two agree.", G1, 12, 114, 1, #000000h, 300);
  TEXTOUT_P("HP's programs asked one question: do the proportions differ?", G1, 12, 131, 1, trMAG, 300);
  TEXTOUT_P("That is Pearson's " + trChi + ". The trend test asks more, and needs", G1, 12, 144, 1, trMAG, 300);
  TEXTOUT_P("levels with an order. Before you read a trend, ask whether", G1, 12, 157, 1, trMAG, 300);
  TEXTOUT_P("the levels have one.", G1, 12, 170, 1, trMAG, 300);
  TEXTOUT_P("The numbers are HP's; none of HP's programs is in here.", G1, 12, 187, 1, trGRAY, 300);
  TEXTOUT_P("any key = menu", G1, 12, 220, 1, trFOOT);
  BLIT_P(G0, 0, 0, G1);
  trWaitAny();
  END;
END;
''')
P.r('"TrendTest beta ver05, December 2026.', '"TrendTest beta ver06, December 2026.')
P.r('TEXTOUT_P("Help has five pages.", G1', 'TEXTOUT_P("Examples has three from HP\'s old books. Help has six pages.", G1')
P.r('TEXTOUT_P("TrendTest beta ver05", G1', 'TEXTOUT_P("TrendTest beta ver06", G1')
# the word "overall" of the plot: in the example of the school children the trend line ran through it
P.r('  TEXTOUT_P("overall", G1, trPR - 44, dpY - 11, 1, trGRAY);\n', '''  // beta ver06: the word stands above the dotted line, but below it
  // where the trend line would run through the word
  dpT := trPyOf(dpA + dpB * (trXhi - 26 / (trPR - trPL) * (trXhi - trXlo)));
  dpT := IFTE(dpT < dpY + 2 AND dpT > dpY - 20 AND dpY < trPB - 14, dpY + 1, dpY - 11);
  TEXTOUT_P("overall", G1, trPR - 44, dpT, 1, trGRAY);
''')
P.save()
