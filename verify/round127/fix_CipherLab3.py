"""fix_CipherLab3.py: builds version 1.04 of CipherLab3_Claude from version 1.03 (round 127); the file keeps its name"""
from pk import Text
p = Text('cipherlab/CipherLab3_Claude.txt'); r = p.r
r('''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''', '''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 127:
//   A small key, Rho: under a walk with a tail of 0 the words no longer promise a tail.
// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''')
r('version 1.03, December 2026.', 'version 1.04, December 2026.')
r('''  TEXTOUT_P("a tail, then a loop. On the loop the fast walker gains a place",4,168,1,RGB(0,0,0));
''', '''  IF aL(1)==0 THEN
    TEXTOUT_P("a loop, here without a tail. On it the fast walker gains a place",4,168,1,RGB(0,0,0));
  ELSE
    TEXTOUT_P("a tail, then a loop. On the loop the fast walker gains a place",4,168,1,RGB(0,0,0));
  END;
''')
p.save()
