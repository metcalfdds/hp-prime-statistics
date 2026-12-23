"""fix_CipherLab2.py: builds version 1.07 of CipherLab2_Claude from version 1.06 (round 127); the file keeps its name"""
from pk import Text
p = Text('cipherlab/CipherLab2_Claude.txt'); r = p.r
r('''// Version 1.06, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''', '''// Version 1.07, 22 Dec 2026, Roger D. Metcalf and Claude, round 127:
//   A small lock: when the program itself has to choose m, it takes 65, but 64 when one prime
//     is 13: 65 is 5 x 13, and an m that shares a factor with n never comes round to 1.
// Version 1.06, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''')
r('version 1.06, December 2026.', 'version 1.07, December 2026.')
r('''      c2Sm:=65;
      MSGBOX("m has to be below n, so it is now 65.");
''', '''      // 65 is 5 x 13, so it shares a factor with n when a prime is 13; 64 has
      // the factor 2 alone, and never does
      c2Sm:=IFTE(pV==13 OR qV==13,64,65);
      MSGBOX("m has to be below n, so it is now "+C2Fmt(c2Sm)+".");
''')
p.save()
