"""fix_c.py: PrimeSpiralLab 1.03, TwinPrimeLab 1.03 (round 126)"""
import os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
R = REPO + '/'
class Lab:
    def __init__(s, n): s.f = 'math-theory-claude/%s_Claude.txt' % n; s.b = subprocess.run(['git', '-C', R, 'show', '427e68d:' + s.f], capture_output=True, check=True).stdout.decode(); s.nl = '\r\n' if '\r\n' in s.b else '\n'; s.t = s.b.replace('\r\n', '\n')
    def r(s, a, b, n=1):
        if s.t.count(a) != n: sys.exit('%s: %d of %s' % (s.f, s.t.count(a), a[:100]))
        s.t = s.t.replace(a, b)
    def save(s): open(R + s.f, 'w', encoding='utf-8', newline='').write(s.t.replace('\n', s.nl)); print(s.f)
P = Lab('PrimeSpiralLab'); r = P.r
r('// Version 1.02, 22 Dec 2026,', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
//   a formula of your own that factors, such as n^2 + 2n + 1 = (n + 1)(n + 1), got a prediction
//     of about 50 primes beside "0 of the 500 values are prime".  Hardy and Littlewood leave such
//     formulas out (b^2 - 4ac is a square); the screen says so now, and draws no green line.
// Version 1.02, 22 Dec 2026,''')
r('  LOCAL ib, nB, isP, badN;\n', '  LOCAL ib, nB, isP, badN, facT;\n')
r('''      hlC:=PSHLConst(aa,bb,cc);
''', '''      hlC:=PSHLConst(aa,bb,cc);
      // b^2 - 4ac a square: the formula is a product of two others, and the
      // prediction is not made for it
      facT:=bb*bb-4*aa*cc;
      IF facT>=0 THEN facT:=IFTE(ROUND(SQRT(facT),0)^2==facT,1,0); ELSE facT:=0; END;
      IF facT==1 THEN hlC:=0; END;
''')
r('''    TEXTOUT_P("The 1923 formula predicts about "+PSFmtD(hlC*expN,1)+IFTE(hlC*expN>kN," (n too small)","")+".   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
''', '''    IF facT==1 THEN
      TEXTOUT_P("This formula factors, so the 1923 formula leaves it out.   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
    ELSE
      TEXTOUT_P("The 1923 formula predicts about "+PSFmtD(hlC*expN,1)+IFTE(hlC*expN>kN," (n too small)","")+".   z = "+PSFmtD(zz,1),4,56,1,RGB(0,130,60));
    END;
''')
r('''        LINE_P(xa,ya,xb,yb,RGB(0,150,70));
''', '''        IF facT==0 THEN LINE_P(xa,ya,xb,yb,RGB(0,150,70)); END;
''')
r('''      TEXTOUT_P("Blue: primes found.  Red: random numbers.  Green: predicted.",4,204,1,RGB(60,60,60));
''', '''      TEXTOUT_P("Blue: primes found.  Red: random numbers."+IFTE(facT==0,"  Green: predicted.",""),4,204,1,RGB(60,60,60));
''')
r('PrimeSpiralLab version 1.02, December 2026', 'PrimeSpiralLab version 1.03, December 2026')
P.save()
T = Lab('TwinPrimeLab'); r = T.r
r('// Version 1.02, 22 Dec 2026,', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
//   Gaps Between Primes: when three or more gap sizes tie for the most common, all are named (N = 179:
//     2, 4 and 6); it named the first and the last only.
// Version 1.02, 22 Dec 2026,''')
r('''  LOCAL colX, rowY, pctTxt, tieT;
''', '''  LOCAL colX, rowY, pctTxt, tieT, tieN;
''')
r('''      IF TP_Gaps(kk)==bigC THEN tieT:=" and "+TPFmt(2*kk); END;
      IF TP_Gaps(kk)>bigC THEN bigC:=TP_Gaps(kk); modeK:=kk; tieT:=""; END;
    END;
''', '''      IF TP_Gaps(kk)>bigC THEN bigC:=TP_Gaps(kk); modeK:=kk; END;
    END;
    // every gap size that is as common as the first: "2, 4 and 6"
    tieN:=0;
    FOR kk FROM modeK+1 TO nB DO IF TP_Gaps(kk)==bigC THEN tieN:=tieN+1; END; END;
    FOR kk FROM modeK+1 TO nB DO
      IF TP_Gaps(kk)==bigC THEN
        tieN:=tieN-1;
        tieT:=tieT+IFTE(tieN==0," and ",", ")+TPFmt(2*kk);
      END;
    END;
''')
r('"TwinPrimeLab version 1.02, December 2026"', '"TwinPrimeLab version 1.03, December 2026"')
r('" twin pairs.  Most common gap: "+TPFmt(2*modeK)', '" twin pairs.  Most common gap"+IFTE(tieT=="","","s")+": "+TPFmt(2*modeK)')
T.save()
