"""fix_BurrLab.py: BurrLab, the small faults (round 127)"""
from pk import *
S = Prg('BurrLab', 7); r = S.r
S.head('''// beta ver08 (22 Dec 2026): Round 127, a small thing of the Virtual Calculator check: the red line of "How rare is this?" no
//   longer runs through its own label: near the right edge the label stands on the line's other side.
''')
r('G1, MIN(drPx + 3, buPR - IFTE(drX < 1000000, 70, 90)), buPT + 16, 1, buRED, 95);', 'G1, IFTE(drPx + 3 + 6 * DIM("x = " + bu_Num(drX)) > buPR, MAX(buPL + 2, drPx - 2 - 6 * DIM("x = " + bu_Num(drX))), drPx + 3), buPT + 16, 1, buRED, 95);')
S.save(label=False)
