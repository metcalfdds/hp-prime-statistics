"""fix_SeriesLab.py: SeriesLab, the small faults (round 127)"""
from pk import *
S = Prg('SeriesLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: "Change" is now the average after less
//   the average before as they stand on the page (98.7 and 108.7 gave +10.1).  With seed 0 the note no longer speaks of a new
//   seed.
''')
r('''  jqCh := ROUND(mkS2 / mkN1 - mkS1 / (48 - mkN1), 1);
''', '''  jqCh := ROUND(jqAv2 - jqAv1, 1);
''')
r('''  jqNote := "New counts with the new seed.";
''', '''  jqNote := IFTE(seS == 0, "New counts, without a seed.", "New counts with the new seed.");
''')
S.save()
