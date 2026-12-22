"""fix_RankLab.py: builds RankLab beta ver07 from beta ver06 (round 125)"""
from pk import *
S = Prg('RankLab', 6); r = S.r
S.head('''// beta ver07 (22 Dec 2026): Round 125: A SHORTER LINE AFTER QUIT.  The calculator shows what the program returns in a box
//   of five lines.  The line of the rank correlation took six, so "(two-sided)" was cut.  It no longer says "rank
//   correlation": rs and tau-b say it.  Found by looking for FDAES's cut warning in every program.  No number changed.
//   - Three small points from the Virtual Calculator: the red line of a null distribution no longer runs through its
//     own label; the title over the Friedman grid says "values" when the grid shows them; "purposes." on the opening
//     page stands inside its box.
''')
r('"RankLab: rank correlation, n = "', '"RankLab: n = "')
r('"RankLab - rank tests, beta ver06"', '"RankLab - rank tests, beta ver07"')
r("""    nlX1 := MAX(rkPL + 2, MIN(rkPR - 7 * DIM(nlS) - 2, nlPx + 3));
""", """    nlX1 := nlPx + 3;
    // beta ver07: no room on the right: on the left of its line
    IF nlX1 + rk_PxW(nlS) > rkPR - 2 THEN nlX1 := MAX(rkPL + 2, nlPx - 3 - rk_PxW(nlS)); END;
""")
r('rk_Frame("Friedman: ranks within, blocks "', 'rk_Frame("Friedman: " + IFTE(rkFVal == 1, "the values", "ranks within") + ", blocks "')
r('rk_Frame("Friedman: ranks within each block");', 'rk_Frame(IFTE(rkFVal == 1, "Friedman: the values", "Friedman: ranks within each block"));')
r('RECT_P(G1, 6, 120, 313, 172, rkRED, rkLRED);', 'RECT_P(G1, 6, 119, 313, 176, rkRED, rkLRED);')
r('"purposes.", G1, 12, 163, 1', '"purposes.", G1, 12, 162, 1')
S.save()
