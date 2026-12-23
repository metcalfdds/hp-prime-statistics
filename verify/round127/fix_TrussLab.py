"""fix_TrussLab.py: TrussLab, the small faults (round 127)"""
from pk import *
S = Prg('TrussLab', 2, 'extras/showcase'); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 127, small faults of the Virtual Calculator check: beside the plot stand the largest pull
//   and the largest push of the picked bar, each at its own height (both numbers were the larger of the two); and the forces
//   of the two supports add up to the load in every place (28.13 and 21.88 made 50.01).
''')
r('jwRt("+" + jwKN(plS), 37, 156, jwBLUE);', 'jwRt("+" + jwKN(plHi * jwP), 37, MIN(164, 180 - 24 * plHi * jwP / plS), jwBLUE);')
r('jwRt(jwMn + jwKN(plS), 37, 198, jwRED);', 'jwRt(jwMn + jwKN(plLo * jwP), 37, MAX(188, 174 + 24 * plLo * jwP / plS), jwRED);')
r('jwRt(jwKN2(jwRB) + " kN up", 316, 127, jwGRN);', 'jwRt(jwF(jwP - ROUND(jwRA + 0.0000001, 2), 2) + " kN up", 316, 127, jwGRN);   // beta ver03: the rest of the load')
S.save()
