"""fix4_PrimeSpiralLab.py: builds version 1.04 of PrimeSpiralLab_Claude from version 1.03 (round 126); the file keeps its name.
The page is the one played on the Virtual Calculator on 22 December 2026 before pull request 132 was merged."""
import os
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); F = os.path.join(REPO, 'math-theory-claude', 'PrimeSpiralLab_Claude.txt')
t = open(F, encoding='utf-8').read()
def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
r('// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:\n', '''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude:
//   the page of a formula that factors says how many primes there can be, 4 at most, and
//     opens without working out the constant of the prediction it does not make.
// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
''')
r('PrimeSpiralLab version 1.03, December 2026', 'PrimeSpiralLab version 1.04, December 2026')
r('''      TEXTOUT_P("Working: the Hardy-Littlewood constant...",8,125,1,RGB(0,0,0));
      hlC:=PSHLConst(aa,bb,cc);
      // b^2 - 4ac a square: the formula is a product of two others, and the
      // prediction is not made for it
''', '''      // b^2 - 4ac a square: the formula is a product of two linear ones,
      // and is prime only where one of them is 1 or -1, so 4 times at most
''')
r('''      IF facT>=0 THEN facT:=IFTE(ROUND(SQRT(facT),0)^2==facT,1,0); ELSE facT:=0; END;
      IF facT==1 THEN hlC:=0; END;
''', '''      IF facT>=0 THEN
        IF ROUND(SQRT(facT),0)^2==facT THEN facT:=1; ELSE facT:=0; END;
      ELSE
        facT:=0;
      END;
      IF facT==1 THEN
        hlC:=0;
      ELSE
        TEXTOUT_P("Working: the Hardy-Littlewood constant...",8,125,1,RGB(0,0,0));
        hlC:=PSHLConst(aa,bb,cc);
      END;
''')
r('This formula factors, so the 1923 formula leaves it out.   z = ', 'It factors: 4 primes at most, no prediction.   z = ')
r('IFTE(facT==0,"  Green: predicted.","")', 'IFTE(facT==1,"","  Green: predicted.")')
open(F, 'w', encoding='utf-8', newline='\n').write(t); print('PrimeSpiralLab_Claude 1.04', t.count('\n'), 'lines')
