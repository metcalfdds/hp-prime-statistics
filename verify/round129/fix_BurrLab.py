"""fix_BurrLab.py: BurrLab beta ver09 from beta ver08 (round 129): Hewlett-Packard's published example of six failure times"""
from pk import *
P = Prg('BurrLab', 8)
P.head('''// beta ver09 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLE.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   The Fit menu has a new item, HP's six failure times: the data that HP printed for its Weibull programs from 1969
//   (HP 9100) to 1975 (HP-65).  After the fit a page names the books and shows HP's shape and scale, the same two
//   numbers worked out again in HP's way (a straight line through the median ranks), and BurrLab's Weibull by maximum
//   likelihood.  Help page 1 names it.  No formula and no other page changed.
''')
P.r('''// source-checking were done with Claude Opus 5.5 (Anthropic), October 2026.
''', '''// source-checking were done with Anthropic's Claude, October to
// December 2026 (beta ver09: Claude Opus 5.6).
//
// HP'S PUBLISHED EXAMPLE (Fit menu, HP's six failure times).  The six
//   numbers and HP's answers are from Hewlett-Packard's books of its
//   programs: HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program
//   IX-1, page 2; HP-55 Statistics Programs, 00055-90004, 1974, page
//   63; HP-65 Stat Pac 2, 1975, page 31.  No HP program is in this
//   file: bu_HPWb is written from the formula for the median ranks.
''')
P.r('// BurrLab - beta ver05  (22 Dec 2026) -- faults found by reading.\n', '// BURRLAB - beta ver08\n')
P.r('LOCAL buShort;\n', 'LOCAL buShort, buNMax, buHPW;\n')
P.r('LOCAL buPyBad;\n', 'LOCAL buPyBad, buSKY;\n')
P.r('  buYEL := #FFE000h; buPUR := #7030A0h; buTEAL := #008B8Bh;\n', '  buYEL := #FFE000h; buPUR := #7030A0h; buTEAL := #008B8Bh; buSKY := #ACB4DCh;\n')
P.r('buPB := 153;\n  buNC := buPR - buPL;\n', 'buPB := 153;\n  buNC := buPR - buPL; buNMax := 11318492;\n')
P.r('''bu_LoadMine()
BEGIN
''', '''// beta ver09: HP's own example for the Weibull distribution
bu_LoadHP()
BEGIN
  bu_SetData({34, 60, 75, 95, 119, 158}, "HP: hours to failure, 6 values", "HP's 6 failure times",
             "Hewlett-Packard: HP 9100A/B Stat-Pac, Vol. I (1969), program IX-1, page 2.",
             "Also in HP-55 Statistics Programs (1974), page 63, and HP-65 Stat Pac 2 (1975), page 31.",
             "hours");
  buNote := "HP's example for the Weibull distribution. Six values are very few: every fit to them is rough.";
END;

// beta ver09: the Weibull shape and scale in HP's way: the i-th of n
// sorted values has the median rank p = (i - 0.3)/(n + 0.4), and a
// least-squares line goes through the points (LN x, LN(-LN(1 - p))).
// The slope is the shape, and the line is 0 at LN of the scale.
bu_HPWb()
BEGIN
  LOCAL hwI, hwY, hwA, hwB, hwC, hwD;
  hwA := 0; hwB := 0; hwC := 0; hwD := 0;
  FOR hwI FROM 1 TO buN DO
    hwY := LN(-LN(1 - (hwI - 0.3) / (buN + 0.4)));
    hwA := hwA + buLX(hwI) / buN; hwB := hwB + hwY / buN;
    hwC := hwC + buLX(hwI) * hwY; hwD := hwD + buLX(hwI)^2;
  END;
  hwC := (hwC - buN * hwA * hwB) / (hwD - buN * hwA^2);
  RETURN {hwC, EXP(hwA - hwB / hwC)};
END;

// beta ver09: the page of HP's example: the book, HP's answer, the
// same answer worked out here, and what there is to see.
''' + credit_page('bu_', 'BurrLab', [
    ('six failure times', ['HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,', 'program IX-1, page 2: 34, 60, 75, 95, 119 and 158 hours', 'to failure.  Also for the HP-55 and the HP-65.'],
     ['Weibull with shape 1.953 and scale 104.091 hours'],
     ['="in HP\'s way: shape " + bu_Fx(buHPW(1), 3) + ", scale " + bu_Fx(buHPW(2), 3)', '="by maximum likelihood: shape " + bu_Fx(buRv1(3), 3) + ", scale " + bu_Fx(buRv2(3), 2)'],
     ["HP's program puts a straight line through the points on", 'Weibull paper.  Maximum likelihood takes the shape and the', 'scale that make these six values most probable.  Both are', 'usual, and with six values they differ this much.']),
], res='the results', blue='buBLUE', gray='buGRAY', mag='buMAG', grn='buGRN', orng='buORNG', lorn='buLORN', foot='buFOOT', black='buBLK', wait='bu_WaitAny') + '''
bu_LoadMine()
BEGIN
''')
P.r('"My data: D1 (Statistics 1Var)", "Results of the last fit"', '"My data: D1 (Statistics 1Var)", "HP\'s six failure times", "Results of the last fit"')
P.r('  IF fmC == 0 OR fmC == 8 THEN RETURN 0; END;\n  IF fmC == 6 THEN', '  IF fmC == 0 OR fmC == 9 THEN RETURN 0; END;\n  IF fmC == 7 THEN')
P.r('  IF fmC == 7 THEN\n    // the engine', '  IF fmC == 8 THEN\n    // the engine')
P.r('  IF fmC == 5 THEN fmOK := bu_LoadMine(); END;\n', '  IF fmC == 5 THEN fmOK := bu_LoadMine(); END;\n  IF fmC == 6 THEN bu_LoadHP(); END;\n')
P.r('  IF bu_Fit() == 1 THEN\n    bu_Results();', '  IF bu_Fit() == 1 THEN\n    IF fmC == 6 THEN buHPW := bu_HPWb(); bu_HPPg(1); END;     // beta ver09\n    bu_Results();')
P.r('"BurrLab beta ver08: the long right tail"', '"BurrLab beta ver09: the long right tail"')
A = "A seed of 1 to 9,999 repeats a run.\", hpY + 2, buGRAY);\n"
P.r(A, A + '''      hpY := bu_Para("HP's six failure times (Fit menu): an example by Hewlett-Packard, 1969.", hpY + 2, buGRN);
''')
P.save()
