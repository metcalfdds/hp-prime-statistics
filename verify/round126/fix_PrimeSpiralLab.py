"""fix_PrimeSpiralLab.py: builds version 1.03 of PrimeSpiralLab_Claude from version 1.02 (round 126); the file keeps its name"""
import os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); F = 'math-theory-claude/PrimeSpiralLab_Claude.txt'
t = subprocess.run(['git', '-C', REPO, 'show', 'feeadc9:' + F], capture_output=True, check=True).stdout.decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'; t = t.replace('\r\n', '\n')
def r(a, b, n=1):
    global t
    if t.count(a) != n: sys.exit('%d found, %d wanted: %s' % (t.count(a), n, a[:100]))
    t = t.replace(a, b)
r('''// Version 1.02, 22 Dec 2026, Roger D. Metcalf and Claude:
''', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
//   Prime-Rich Formulas gave a prediction for a formula that factors, such as n^2 + 2n + 1:
//     "about 50.8" beside 0 primes found. Hardy and Littlewood leave these out (b^2 - 4ac is a
//     square). The page now says that it factors, so 4 values at most are prime, and draws no
//     green line.
// Version 1.02, 22 Dec 2026, Roger D. Metcalf and Claude:
''')
r('"PrimeSpiralLab version 1.02, December 2026"', '"PrimeSpiralLab version 1.03, December 2026"')
r('''  LOCAL ib, nB, isP, badN;
  aa:=1; bb:=1; cc:=41; kN:=500;
''', '''  LOCAL ib, nB, isP, badN, facT;
  aa:=1; bb:=1; cc:=41; kN:=500;
''')
r('''      TEXTOUT_P("Working: the Hardy-Littlewood constant...",8,125,1,RGB(0,0,0));
      hlC:=PSHLConst(aa,bb,cc);
''', '''      // b^2 - 4ac a square: the formula is a product of two linear ones,
      // and is prime only where one of them is 1 or -1, so 4 times at most
      facT:=bb*bb-4*aa*cc;
      IF facT>=0 THEN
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
r('''    TEXTOUT_P("The 1923 formula predicts about "+''', '''    IF facT==1 THEN
      TEXTOUT_P("It factors: 4 primes at most, no prediction.   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
    ELSE
      TEXTOUT_P("The 1923 formula predicts about "+''')
r('''" (n too small)","")+".   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
''', '''" (n too small)","")+".   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
    END;
''')
r('''        LINE_P(xa,ya,xb,yb,RGB(0,150,70));
''', '''        IF facT==0 THEN LINE_P(xa,ya,xb,yb,RGB(0,150,70)); END;
''')
r('''TEXTOUT_P("Blue: primes found.  Red: random numbers.  Green: predicted.",4,204''', '''TEXTOUT_P("Blue: primes found.  Red: random numbers."+IFTE(facT==1,"","  Green: predicted."),4,204''')
open(os.path.join(REPO, F), 'w', encoding='utf-8', newline='').write(t.replace('\n', nl)); print(F, len(t.split('\n')), 'lines')
