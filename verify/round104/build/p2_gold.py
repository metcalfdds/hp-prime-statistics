from lib import *
def go2(k0,k1):
    s=rename(rd('Goldbach',k0),'GL','GDB'); t=T(s); P='GDB'
    setver(t,'1.01',['an opening page, a help page for every screen, plain wording; the comet and','  the pair lists much faster; number fields that take only a number; no routine','  shares a name with another program; sources and version shown on the screens.'],'// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude')
    keys_lib(t,P); base(t,P,'GoldbachLab_Claude','')
    t.r('LOCAL gdbKeys:={"","","","","",""};\n','''LOCAL gdbKeys:={"","","","","",""};
// the table of primes: item k stands for the odd number 2k - 1.
// gdbFlag(k) is 1 for a prime and 0 for any other; gdbOdd(k) is 2k - 1 itself.
LOCAL gdbFlag:={}, gdbOdd:={};
''')
    t.r('//   The table is a list of 10,000 flags, one for each odd number.','//   The table is a list of 10,000 flags, one for each odd number.')
    # the table is shared, not copied into every call
    t.func('GDBSieve','''GDBSieve(maxN)
BEGIN
  LOCAL nOdd, flagL, pp, kk;
  nOdd:=IP((maxN+1)/2);
  flagL:=MAKELIST(1,kk,1,nOdd,1);
  flagL(1):=0;
  FOR pp FROM 3 TO IP(SQRT(maxN)) STEP 2 DO
    IF flagL((pp+1)/2)==1 THEN
      // cross out the odd multiples of pp, starting at pp squared
      FOR kk FROM (pp*pp+1)/2 TO nOdd STEP pp DO flagL(kk):=0; END;
    END;
  END;
  gdbFlag:=flagL;
  gdbOdd:=MAKELIST(2*kk-1,kk,1,nOdd,1);
  RETURN nOdd;
END;''')
    s=t.t
    s=s.replace('GDBIsP(mm, flagL)','GDBIsP(mm)').replace('GDBIsP(qq,flagL)','GDBIsP(qq)').replace('GDBPairs(evenN, flagL)','GDBPairs(evenN)').replace('GDBPairs(evenN,flagL)','GDBPairs(evenN)')
    for n in ('One','Search','Comet'): s=s.replace('GDB%s(flagL)'%n,'GDB%s()'%n)
    i=s.index('GDBIsP(mm)'); j=s.index('END;\n\n',i); s=s[:i]+s[i:j].replace('flagL','gdbFlag')+s[j:]
    t.t=s
    t.r('  flagL:=GDBSieve(20000);','  IF SIZE(gdbFlag)==0 THEN GDBSieve(20000); END;'); t.r('  LOCAL pickNo, flagL;','  LOCAL pickNo;')
    t.r('''  GDBTitle("GoldbachLab_Claude");
  TEXTOUT_P("Building a table of primes",8,100,2,RGB(0,0,0));
  TEXTOUT_P("up to 20,000...",8,118,2,RGB(0,0,0));''','''  GDBTitle("GoldbachLab_Claude");
  TEXTOUT_P("Working: finding the primes up to 20,000...",8,110,1,RGB(0,0,0));''')
    t.func('GDBPairs','''GDBPairs(evenN)
BEGIN
  LOCAL hh, topK;
  IF evenN==4 THEN RETURN {2}; END;
  // p = 2k - 1 goes with q = n - p, which is item n/2 + 1 - k of the table.
  // So the flags of the ps, times the flags of the qs taken backwards, times p
  // itself, leave p where both are primes and 0 elsewhere.
  hh:=evenN/2;
  topK:=IP((hh+1)/2);
  RETURN GDBNonZero(SORT(SUB(gdbFlag,2,topK)*REVERSE(SUB(gdbFlag,hh+1-topK,hh-1))*SUB(gdbOdd,2,topK)));
END;''')
    t.r('// GDBPairs: the Goldbach pairs',nonzero(P)+'\n\n// GDBPairs: the Goldbach pairs')
    # wording
    t.r('that only 1 and itself divide,','above 1 that only 1 and'); t.r('"such as 2, 3, 5, 7, 11 and 13."','"itself divide: 2, 3, 5, 7, 11, 13, and so on."')
    t.r('  GDBBar({"","","","","","Start"});','  TEXTOUT_P("GoldbachLab version 1.01, December 2026",10,205,1,RGB(120,120,120));\n  GDBBar({"","","","","","Start"});')
    # list page
    t.r('32 per page','30 per page'); t.r('SIZE(pList)-1)/32','SIZE(pList)-1)/30'); t.r('FOR slot FROM 1 TO 32 DO','TEXTOUT_P("Each line is one way to write "+GDBFmt(evenN)+" as a sum of two primes.",4,20,1,RGB(90,90,90));\n    FOR slot FROM 1 TO 30 DO')
    t.r('(pgNo-1)*32+slot','(pgNo-1)*30+slot'); t.r('IP((slot-1)/16)*158','IP((slot-1)/15)*158'); t.r('22+((slot-1) MOD 16)*12','35+((slot-1) MOD 15)*12')
    t.r('GDBBar({"Back","Next","","","","Done"});','GDBBar({"Back","Next","","","Help","Done"});')
    t.r('    IF (act==1 OR act==107 OR act==145) AND pgNo>1 THEN pgNo:=pgNo-1; END;','    IF act==5 THEN GDBGuide(4); END;\n    IF (act==1 OR act==107 OR act==145) AND pgNo>1 THEN pgNo:=pgNo-1; END;')
    t.r('''    "Comet goes back. New: type a different range, from 4 to",
    "5,000."}''','''    "Comet goes back. New: type a different range, from 4 to",
    "5,000."},
   {"The List of Pairs",
    "What you see: every way to write the number n as a sum of",
    "two primes. The first prime of each line is the smaller",
    "one. When both are the same, as in 5 + 5, it still counts.",
    "",
    "What to do:",
    "Back and Next: turn the page. The left and right arrow",
    "keys do the same.",
    "Done: go back to the picture.",
    "",
    "Try this: count the pairs of 126 and of 128. Why do you",
    "think 126 has more than three times as many?"}''')
    # forms
    i=t.t.index('// GDBAskN:'); t.func('GDBAskN','''GDBAskN(titleTxt, oldN)
BEGIN
  LOCAL tmpN, okIn, goodN;
  tmpN:=oldN;
  REPEAT
    goodN:=1;
    okIn:=INPUT({{tmpN,[0]}},titleTxt,{"n = "},{"An even number from 4 to 20,000"},{100});
    IF okIn==0 THEN RETURN 0; END;
    IF tmpN<>IP(tmpN) OR tmpN<4 OR tmpN>20000 OR (tmpN MOD 2)<>0 THEN
      goodN:=0;
      MSGBOX("Please enter an even number from 4 to 20,000.");
      tmpN:=oldN;
    END;
  UNTIL goodN==1;
  RETURN tmpN;
END;''')
    t.r('returns 0 if cancelled or invalid.','returns 0 if cancelled. The field takes a real\n// number only, and a wrong number is explained and asked for again.')
    # try each prime
    t.r('GDBSearch()\nBEGIN\n','GDBSearch()\nBEGIN\n')
    t.r('''  prL:={2}; np:=1;
  FOR pp FROM 3 TO evenN/2 STEP 2 DO
    IF flagL((pp+1)/2)==1 THEN np:=np+1; prL(np):=pp; END;
  END;''','''  prL:={2};
  kk:=IP((evenN/2+1)/2);
  IF kk>1 THEN prL:=CONCAT(prL,GDBNonZero(SORT(SUB(gdbFlag,2,kk)*SUB(gdbOdd,2,kk)))); END;
  np:=SIZE(prL);''')
    t.r('TEXTOUT_P(GDBFmt(evenN)+" has "+GDBFmt(foundN)+" Goldbach pairs.",8,60,2,RGB(0,0,0));','IF foundN==1 THEN\n        TEXTOUT_P(GDBFmt(evenN)+" has 1 Goldbach pair.",8,60,2,RGB(0,0,0));\n      ELSE\n        TEXTOUT_P(GDBFmt(evenN)+" has "+GDBFmt(foundN)+" Goldbach pairs.",8,60,2,RGB(0,0,0));\n      END;')
    # taps while it runs: read with the same rule; any tap or key stops
    # comet
    i=t.t.index('GDBComet()\nBEGIN'); j=t.t.index('// ---------------------------------------------------------------\n// Screen 4:')
    c=t.t[i:j]
    a=c.index('  lowN:=4; highN:=2000;'); b=c.index('  useRat:=0;\n  act:=0;\n  WHILE act<>6 DO\n')
    head='''GDBComet()
BEGIN
  LOCAL lowN, highN, okIn, cntN, cntL, askOn;
  LOCAL newLo, newHi, goodN, pp, ii, kk, hTop, zeroL;
  LOCAL facL, x0, spanN, sx0, sx1, jxL, jyL;
  LOCAL tt, ti, jVal, ratL, nn, maxC;
  LOCAL maxAt, minC, minAt, sumR, nR, rLo;
  LOCAL rHi, halfN, act, useRat, xa, ya;
  LOCAL xb, yb, dotC, spanX, curvF;
  lowN:=4; highN:=2000;
  cntN:=0;        // no comet drawn yet
  askOn:=1;
  useRat:=0;
  act:=0;
  WHILE act<>6 DO
    IF askOn==1 THEN
      askOn:=0;
      newLo:=lowN; newHi:=highN;
      REPEAT
        goodN:=1;
        okIn:=INPUT({{newLo,[0]},{newHi,[0]}},"The Goldbach Comet",{"From: ","To: "},{"An even number from 4 to 5,000","An even number up to 5,000, no less than From"},{4,2000});
        IF okIn==1 THEN
          IF newLo<>IP(newLo) OR newHi<>IP(newHi) OR (newLo MOD 2)<>0 OR (newHi MOD 2)<>0 OR newLo<4 OR newHi>5000 OR newHi<newLo THEN
            goodN:=0;
            MSGBOX("Use even numbers from 4 to 5,000, with From no larger than To.");
          END;
        END;
      UNTIL goodN==1;
      // cancelled: keep the comet that is there, or leave if there is none
      IF okIn==0 AND cntN==0 THEN RETURN 0; END;
      IF okIn==1 THEN
        lowN:=newLo; highN:=newHi;
'''
    calc=c[a:b]; calc=calc[calc.index('  cntN:=(highN-lowN)/2+1;'):]
    # replace the pair adding
    u=calc.index('  cntL:=MAKELIST(0,kk,1,cntN,1);'); v=calc.index('  GL_Counts:=cntL;')
    calc=calc[:u]+'''  // Work with h = n/2, for h = 1 to hTop.  The primes p = 2k - 1 and
  // q = 2j - 1 make h = k + j - 1, so for one p the flags of every q from p up
  // can be added to the counts in one step, moved along by 2k - 2 places.
  hTop:=highN/2;
  cntL:=MAKELIST(0,kk,1,hTop,1);
  zeroL:=cntL;
  cntL(2):=1;     // 4 = 2 + 2
  FOR ii FROM 2 TO IP((hTop+1)/2) DO
    IF gdbFlag(ii)==1 THEN
      cntL:=cntL+CONCAT(SUB(zeroL,1,2*ii-2),SUB(gdbFlag,ii,hTop+1-ii));
    END;
  END;
  cntL:=SUB(cntL,lowN/2,hTop);
'''+calc[v:]
    # factor list: every odd prime p that divides n multiplies by (p - 1)/(p - 2)
    calc=calc.replace('  ratL:=MAKELIST(-1,kk,1,cntN,1);','''  // the factor (p - 1)/(p - 2) for every odd prime p that divides n = 2h
  facL:=MAKELIST(1,kk,1,hTop,1);
  FOR ii FROM 2 TO IP((hTop+1)/2) DO
    IF gdbFlag(ii)==1 THEN
      pp:=2*ii-1;
      FOR kk FROM pp TO hTop STEP pp DO facL(kk):=facL(kk)*(pp-1)/(pp-2); END;
    END;
  END;
  ratL:=MAKELIST(-1,kk,1,cntN,1);''').replace('GDBFactor(nn)','facL(nn/2)')
    calc=''.join(('      '+l if l.strip() else l)+'\n' for l in calc.rstrip('\n').split('\n'))
    rest=c[b+len('  useRat:=0;\n  act:=0;\n  WHILE act<>6 DO\n'):]
    rest=rest.replace('''    IF act==3 THEN
      GDBComet();
      act:=6;
    END;''','''    IF act==3 THEN askOn:=1; END;''')
    c=head+calc+'      END;\n    END;\n\n'+rest
    t.t=t.t[:i]+c+t.t[j:]
    t.r('''    IF minC>=1 THEN
''','''    IF cntN==1 THEN
      TEXTOUT_P(GDBFmt(lowN)+" is the only number here.  Tap New for a range.",4,20,1,RGB(0,0,0));
    ELSE IF minC>=1 THEN
''')
    t.r('''      TEXTOUT_P(GDBFmt(lowN)+" to "+GDBFmt(highN)+": "+GDBFmt(cntN)+" even numbers",4,20,1,RGB(0,0,0));
    END;
''','''      TEXTOUT_P(GDBFmt(lowN)+" to "+GDBFmt(highN)+": "+GDBFmt(cntN)+" even numbers",4,20,1,RGB(0,0,0));
    END; END;
''')
    t.r('GDBTitle("GoldbachLab_Claude: The Goldbach Comet");\n','GDBTitle("GoldbachLab_Claude: The Goldbach Comet");\n',2)
    about(t,P,['Chen (1973), Scientia Sinica 16','Hardy & Littlewood (1923), Acta Mathematica 44','Helfgott (2013), arXiv:1312.7748','Oliveira e Silva, Herzog & Pardi (2014),','  Mathematics of Computation 83(288)','','The full references are in the GoldbachLab notes.'],5)
    t.r('"References are in the GoldbachLab_Claude notes."','"The next page lists the sources."')
    t.r('"About the Conjecture ("+GDBFmt(pgNo)+" of 5)"','"About the Conjecture ("+GDBFmt(pgNo)+" of "+GDBFmt(SIZE(pagesL))+")"'); t.r('pgNo<5 THEN','pgNo<SIZE(pagesL) THEN')
    wr('Goldbach',k1,t.t)
if __name__=='__main__': go2(1,2)
