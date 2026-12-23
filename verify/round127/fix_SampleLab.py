"""fix_SampleLab.py: SampleLab, the small faults (round 127)"""
from pk import *
S = Prg('SampleLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small fault of the Virtual Calculator check: "Off by" is now the difference of the
//   two means as they stand on the page (4.54 and 4.36 gave +0.19).
''')
r('''    p3T := smpF(p3M - smpHY, 2);
    IF ROUND(p3M - smpHY, 2) > 0 THEN p3T := "+" + p3T; END;
''', '''    p3T := smpF(ROUND(p3M, 2) - ROUND(smpHY, 2), 2);
    IF ROUND(ROUND(p3M, 2) - ROUND(smpHY, 2), 2) > 0 THEN p3T := "+" + p3T; END;
''')
S.save()
