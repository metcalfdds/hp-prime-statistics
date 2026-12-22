from lib import *
def gold(k0,k1):
    t=T(rd('Goldbach',k0))
    t.r('  LOCAL kk, xa, isPair, dd, eqC, firstP;\n  evenN:=GDBAskN("Try','  LOCAL kk, xa, isPair, dd, eqC, firstP, nMark, stepN;\n  evenN:=GDBAskN("Try')
    t.r('  autoOn:=0; act:=0;\n  WHILE act<>6 DO\n    IF idx<=np THEN\n      pp:=prL(idx);','''  // nMark: marks already on the strip; 0 draws the whole screen again.
  // Run takes at most about 100 steps, so a long search ends too.
  nMark:=0; stepN:=IP((np-1)/100)+1;
  autoOn:=0; act:=0;
  WHILE act<>6 DO
    // a long step of Run also tries the primes in between
    FOR kk FROM SIZE(hitL)+1 TO MIN(idx-1,np) DO
      isPair:=GDBIsP(evenN-prL(kk));
      hitL(kk):=isPair;
      foundN:=foundN+isPair;
      IF isPair==1 AND firstP==0 THEN firstP:=prL(kk); END;
    END;
    IF idx<=np THEN
      pp:=prL(idx);''')
    t.r('    GDBTitle("GoldbachLab_Claude: Try Each Prime");\n','''    IF nMark==0 THEN GDBTitle("GoldbachLab_Claude: Try Each Prime"); END;
    RECT_P(0,18,319,119,RGB(255,255,255),RGB(255,255,255));
''')
    t.r('''    RECT_P(4,120,316,212,RGB(160,160,160),RGB(248,248,248));
    TEXTOUT_P("Primes tried so far.  Tall green: gave a pair.  Short gray: did not.",8,124,1,RGB(90,90,90));
    LINE_P(10,200,310,200,RGB(60,60,60));
    FOR kk FROM 1 TO SIZE(hitL) DO''','''    IF nMark==0 THEN
      RECT_P(4,120,316,212,RGB(160,160,160),RGB(248,248,248));
      TEXTOUT_P("Primes tried so far.  Tall green: gave a pair.  Short gray: did not.",8,124,1,RGB(90,90,90));
      LINE_P(10,200,310,200,RGB(60,60,60));
    END;
    RECT_P(5,201,315,211,RGB(248,248,248),RGB(248,248,248));
    // only the new marks
    FOR kk FROM nMark+1 TO SIZE(hitL) DO''')
    t.r('''        LINE_P(xa,199,xa,190,RGB(150,150,150));
      END;
    END;
''','''        LINE_P(xa,199,xa,190,RGB(150,150,150));
      END;
    END;
    nMark:=SIZE(hitL);
''')
    t.r('      IF act==5 THEN GDBGuide(2); act:=0; END;\n      IF act<>0 AND act<>6 AND act<>2 THEN act:=1; END;','      IF act==5 THEN GDBGuide(2); act:=0; nMark:=0; END;\n      // the back keys (Left, Down, minus) do nothing here\n      IF act==107 OR act==112 OR act==145 THEN act:=0; END;\n      IF act<>0 AND act<>6 AND act<>2 THEN act:=1; END;')
    t.r('''        idx:=1; foundN:=0; hitL:={}; firstP:=0;
      ELSE
        idx:=idx+1;''','''        idx:=1; foundN:=0; hitL:={}; firstP:=0; nMark:=0;
      ELSE
        IF autoOn==1 THEN idx:=MIN(np+1,idx+stepN); ELSE idx:=idx+1; END;''')
    t.r('''    "Run: let the Lab try them one after another. Stop: pause.",
    "Again: start over, once every prime has been tried.",
    "",''','''    "Run: let the Lab try them one after another. Stop: pause.",
    "For a large n, Run shows only some of its tries.",
    "Again: start over, once every prime has been tried.",''')
    wr('Goldbach',k1,t.t)
def perf(k0,k1):
    t=T(rd('PerfectNumber',k0))
    t.r('"2,000 years old. Multiply 2 by itself p times and take",','"2,000 years old. Multiply p twos together and take",')
    wr('PerfectNumber',k1,t.t)
def race(k0,k1):
    t=T(rd('PrimeRace',k0))
    t.r('then pick the first race."','then The Race Mod 4."')
    i=t.t.index('PRTitle("PrimeRaceLab_Claude: The Race Mod 10")'); a,b=t.t[:i],t.t[i:]
    b=b.replace('yZero:=122;','yZero:=120;',1).replace('/topV*72)','/topV*62)',2)
    t.t=a+b
    t.r('    topV:=topV*1.1;\n    slotW:=IP(300/nK);','    topV:=topV*1.3;\n    slotW:=IP(300/nK);')
    wr('PrimeRace',k1,t.t)
def spiral(k0,k1):
    t=T(rd('PrimeSpiral',k0))
    t.r('  // the lit numbers, with an end marker past every number of the spiral\n','  IF redraw<>2 AND zoomI<>4 THEN TEXTOUT_P("Working: drawing...",206,22,1,RGB(60,60,60)); END;\n  // the lit numbers, with an end marker past every number of the spiral\n')
    t.r('''      CHOOSE(newS,"Number in the Middle"''','''      redraw:=3;
      CHOOSE(newS,"Number in the Middle"''')
    t.r('        IF newS>0 THEN startV:=newS; END;\n      ELSE\n        IF newS==2 THEN startV:=41; diagOn:=1; modeR:=0; END;\n        IF newS==3 THEN startV:=1; END;\n      END;\n      redraw:=1;\n','''        IF newS>0 THEN startV:=newS; redraw:=1; END;
      ELSE
        IF newS==2 THEN startV:=41; diagOn:=1; modeR:=0; redraw:=1; END;
        IF newS==3 THEN startV:=1; redraw:=1; END;
      END;
''')
    t.r("  LOCAL pgMax;\n","  LOCAL pgMax, perPg;\n")
    # long values: two columns, so that nothing runs into the next column
    t.r('      pgMax:=MAX(1,IP((kN-1)/33)+1);','      // three columns, or two when the values are long\n      IF MAX(ABS(cc),ABS(aa*(kN-1)^2+bb*(kN-1)+cc))<1000000 THEN perPg:=33; ELSE perPg:=22; END;\n      pgMax:=MAX(1,IP((kN-1)/perPg)+1);')
    t.r('FOR slot FROM 1 TO 33 DO','FOR slot FROM 1 TO perPg DO')
    t.r('nn:=(pgNo-1)*33+slot-1;','nn:=(pgNo-1)*perPg+slot-1;')
    t.r('colX:=6+IP((slot-1)/11)*104;','colX:=6+IP((slot-1)/11)*3432/perPg;')
    wr('PrimeSpiral',k1,t.t)
def twin(k0,k1):
    t=T(rd('TwinPrime',k0))
    t.r('"What you see: 100 numbers in a row, ten to a line.",','"What you see: 100 numbers in order, in ten lines of ten.",')
    wr('TwinPrime',k1,t.t)
if __name__=='__main__':
    for f in (gold,perf,race,spiral,twin): f(3,4)
