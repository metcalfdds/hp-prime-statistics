"""fix_PvsNPLab.py: PvsNPLab, the small faults (round 127)"""
from pk import *
S = Mth('PvsNPLab', '1.01', '1.02'); r = S.r
S.head('''//   Watch the Search: after a match, Enter and the Right key go on with the search (they
//     started it over from group 0).''')
r('''      IF act==130 OR act==108 THEN act:=1; END;
      IF act==5 THEN PNGuide(2); END;
''', '''      IF act==130 OR act==108 THEN act:=IFTE(found==1 AND atEnd==0,2,1); END;
      IF act==5 THEN PNGuide(2); END;
''')
S.save()
