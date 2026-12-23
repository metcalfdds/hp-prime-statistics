"""fix_GraphLab.py: GraphLab, the small faults (round 127)"""
from pk import *
S = Prg('GraphLab', 2); r = S.r
S.head('''// beta ver03 (22 Dec 2026): Round 127, a small thing of the Virtual Calculator check: right after Worst or Honest the note took
//   the place of the sentence that says what the axis does to the bars.  The note says both now.
''')
r('vzNote := "The axis starts at 0 again.";', 'vzNote := "The axis starts at 0 again, so the bars tell the truth.";')
r('vzNote := "The axis starts as high as this page allows.";', 'vzNote := IFTE(vzV2 == 1000, "The axis starts high, but equal numbers give equal bars.", "The axis starts as high as this page allows: the bars exaggerate.");')
S.save()
