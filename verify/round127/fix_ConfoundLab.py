"""fix_ConfoundLab.py: ConfoundLab, the small faults (round 127)"""
from pk import *
S = Prg('ConfoundLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 127, a small thing of the Virtual Calculator check: with Hold on, the three lines keep their
//   ends while a finger drags a slider (they went a little longer and came back when the finger lifted).
''')
r('zfGLo(mkI) := mkG - 1.9; zfGHi(mkI) := mkG + 1.9;', 'zfGLo(mkI) := mkG + zfULo(mkI); zfGHi(mkI) := mkG + zfUHi(mkI);')
r('''    zfGLo(mkI) := zfCLo; zfGHi(mkI) := zfCHi;
''', '''    zfGLo(mkI) := zfCLo; zfGHi(mkI) := zfCHi;
    zfULo(mkI) := zfCLo - mkA * (mkI - 2); zfUHi(mkI) := zfCHi - mkA * (mkI - 2);
''')
r('''zfMake(mkF)
BEGIN
''', '''// beta ver04: zfULo, zfUHi the smallest and the largest town of each
// size, counted from the middle of its size, for the next drag.
LOCAL zfULo := {-1.9, -1.9, -1.9};
LOCAL zfUHi := {1.9, 1.9, 1.9};

zfMake(mkF)
BEGIN
''')
S.save()
