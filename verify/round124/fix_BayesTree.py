"""fix_BayesTree.py: builds BayesTree beta ver07 from beta ver06 (round 124)"""
from pk import *
S = Prg('BayesTree', 6); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 124: TWO SMALL POINTS from the Virtual Calculator, where beta ver06 gave every
//   listed result.  No number changed.  With two tests, page 1 of Exact answers can have 16 or 17 lines, and the page
//   showed 15: its last sentence was missing.  The lines now stand a little closer when there are more than 15.  A box
//   of the tree read "< 0.001" and its own page "(0.000 of N)"; both now read "< 0.001".
''')
r('bt_Cm(bt_fmtp(MIN(niN/niNN, 0.9999),3)) + " of N)";', 'bt_fmtq(ROUND(MIN(niN/niNN, 0.9999),3), 0.5) + " of N)";')
r('''// "decimal", dodger blue), up to 15 lines of the small font at 13 px
// (y 24 ... 206), each in its own colour, and a footer.''', '''// "decimal", dodger blue), up to 15 lines of the small font at 13 px
// (y 24 ... 206; beta ver07: up to 18, closer together), each in its
// own colour, and a footer.''')
r('  LOCAL plI, plB;\n  DIMGROB_P(G1,320,240,#FFFFFFh);\n  TEXTOUT_P(plT, G1, 8, 4,', '  LOCAL plI, plB, plH, plY;\n  DIMGROB_P(G1,320,240,#FFFFFFh);\n  TEXTOUT_P(plT, G1, 8, 4,')
r('''  FOR plI FROM 1 TO MIN(15, SIZE(plL)) DO
    TEXTOUT_P(plL(plI), G1, 8, 11 + 13*plI, 1, plC(plI));
''', '''  plH := MIN(13, IP(190 / MAX(1, SIZE(plL) - 1)));       // beta ver07: 17 lines ran past a limit of 15
  FOR plI FROM 1 TO MIN(18, SIZE(plL)) DO
    plY := 24 + plH*(plI - 1);
    TEXTOUT_P(plL(plI), G1, 8, plY, 1, plC(plI));
''')
S.save()
