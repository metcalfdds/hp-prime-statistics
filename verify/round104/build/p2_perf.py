from lib import *
K='RGB(0,0,0)'; B='RGB(26,61,110)'; R='RGB(190,0,0)'
def go2(k0,k1):
    t=T(rd('PerfectNumber',k0)); P='PNL'
    setver(t,'1.02',['an opening page, a help page for every screen, plain wording; faster; the form','  comes back after a number out of range; no routine shares a name with PvsNPLab;','  sources and version shown on the screens.'],'// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say "probability"')
    keys_lib(t,P); base(t,P,'PerfectNumberLab_Claude','')
    t.r('LOCAL pnlKeys:={"","","","","",""};\n','LOCAL pnlKeys:={"","","","","",""};\n// the primes up to 1,000, or up to 10,000 once a number above 1,000,000 needs them\nLOCAL pnlPr:={};\n')
    # one factor routine serves the sum, the text and the divisors
    i=t.t.index('// PNLSigma: sigma(n)'); j=t.t.index('// PNLSieve: s(k)')
    t.t=t.t[:i]+primelist(P).replace('(4725,','(4725,')+'''

// PNLFactor: the prime factors of n (2 or more) as a list {p, a, q, b, ...}
// for n = p^a q^b ...  It divides by primes only, up to the square root.
PNLFactor(nVal)
BEGIN
  LOCAL rest, pp, ex, outL, kk, nP;
  outL:={};
  rest:=nVal;
  IF SIZE(pnlPr)==0 THEN pnlPr:=PNLPrimes(1000); END;
  IF nVal>1000000 AND SIZE(pnlPr)<1000 THEN pnlPr:=PNLPrimes(10000); END;
  nP:=SIZE(pnlPr);
  kk:=1; pp:=2;
  WHILE pp*pp<=rest DO
    IF (rest MOD pp)==0 THEN
      ex:=0;
      REPEAT rest:=rest/pp; ex:=ex+1; UNTIL (rest MOD pp)>0;
      outL:=CONCAT(outL,{pp,ex});
    END;
    // past the end of the list of primes, go on by odd numbers
    kk:=kk+1;
    IF kk<=nP THEN pp:=pnlPr(kk); ELSE pp:=pp+2; END;
  END;
  IF rest>1 THEN outL:=CONCAT(outL,{rest,1}); END;
  RETURN outL;
END;

// PNLSigma: sigma(n), the sum of all divisors of n, from its prime factors.
// If n = p^a q^b ..., then
// sigma(n) = (1 + p + ... + p^a)(1 + q + ... + q^b) ...
PNLSigma(nVal)
BEGIN
  LOCAL facL, tot, sm, kk, jj;
  IF nVal<2 THEN RETURN nVal; END;
  facL:=PNLFactor(nVal);
  tot:=1;
  FOR kk FROM 1 TO SIZE(facL) STEP 2 DO
    sm:=1;
    FOR jj FROM 1 TO facL(kk+1) DO sm:=sm*facL(kk)+1; END;
    tot:=tot*sm;
  END;
  RETURN tot;
END;

// PNLFactorTxt: the prime factorization as text (28 -> "2^2 x 7").
PNLFactorTxt(nVal)
BEGIN
  LOCAL facL, outStr, kk;
  IF nVal<2 THEN RETURN PNLFmt(nVal); END;
  facL:=PNLFactor(nVal);
  outStr:="";
  FOR kk FROM 1 TO SIZE(facL) STEP 2 DO
    IF kk>1 THEN outStr:=outStr+" x "; END;
    outStr:=outStr+PNLFmt(facL(kk));
    IF facL(kk+1)>1 THEN outStr:=outStr+"^"+PNLFmt(facL(kk+1)); END;
  END;
  RETURN outStr;
END;

// PNLDivs: every divisor of n, in order: start with 1, and for each prime
// factor multiply everything so far by each of its powers.
PNLDivs(nVal)
BEGIN
  LOCAL facL, divL, oldL, kk, jj, pw;
  divL:={1};
  IF nVal<2 THEN RETURN divL; END;
  facL:=PNLFactor(nVal);
  FOR kk FROM 1 TO SIZE(facL) STEP 2 DO
    oldL:=divL; pw:=1;
    FOR jj FROM 1 TO facL(kk+1) DO
      pw:=pw*facL(kk);
      divL:=CONCAT(divL,oldL*pw);
    END;
  END;
  RETURN SORT(divL);
END;

'''+t.t[j:]
    # sieve by pairs of divisors
    i=t.t.index('// PNLSieve: s(k)'); j=t.t.index('// PNLEnsure:')
    t.t=t.t[:i]+'''// PNLSieve: s(k) for every k from 1 to nMax at once, like a sieve.  Divisors
// come in pairs: d and m/d.  So for each d up to the square root of N, every
// multiple m from d x d up gets both of them.  Fills PN_S and PN_Max.
PNLSieve(nMax)
BEGIN
  LOCAL sL, dd, mm, kk, topD;
  PNLTitle("PerfectNumberLab_Claude");
  TEXTOUT_P("Working: adding up divisors for 1 to "+PNLFmt(nMax)+"...",8,110,1,RGB(0,0,0));
  sL:=MAKELIST(1,kk,1,nMax,1);   // 1 divides everything
  sL(1):=0;                      // but 1 has no divisor smaller than itself
  topD:=IP(SQRT(nMax));
  FOR dd FROM 2 TO topD DO
    IF (dd MOD 5)==0 THEN TEXTOUT_P("Divisor "+PNLFmt(dd)+" of "+PNLFmt(topD)+"   ",8,125,1,RGB(90,90,90),310,RGB(255,255,255)); END;
    sL(dd*dd):=sL(dd*dd)+dd;
    FOR mm FROM dd*dd+dd TO nMax STEP dd DO sL(mm):=sL(mm)+dd+mm/dd; END;
  END;
  PN_S:=sL;
  PN_Max:=nMax;
END;

'''+t.t[j:]
    # opening page and help
    t.before('''// ---------------------------------------------------------------
// Screen 1: One Number.''',hello(P,'PerfectNumberLab: Perfect Numbers','',[
     ('Take a number and add up everything that divides it,',30,K),
     ('leaving out the number itself.  For 6: 1 + 2 + 3 = 6.',44,K),
     ('A number that gives itself back, like 6, is called perfect.',66,B),
     ('If the sum is bigger it is abundant.  If it is smaller it is',80,B),
     ('deficient.',94,B),
     ('Perfect numbers are very rare, and no one knows whether',116,K),
     ('an odd one exists.  This Lab lets you look for them.',130,K),
     ('What to do: tap Start, then pick One Number.',156,R),
     ('On every screen, Help explains what you are looking at.',170,R),
     ('Menu brings you back to the list of screens.',184,R)]).replace('  PNLBar({"","","","","","Start"});','  TEXTOUT_P("PerfectNumberLab version 1.02, December 2026",10,205,1,RGB(120,120,120));\n  PNLBar({"","","","","","Start"});')+'\n\n'+helps(P,[
     ('One Number',[
      'What you see: the number n as a product of primes, how',
      'many numbers divide it, and what they add up to.',
      'The gray bar is n. The colored bar is the sum of the',
      'divisors smaller than n. Green: they are equal, so n is',
      'perfect. Red: the sum is bigger (abundant). Blue: it is',
      'smaller (deficient).',
      '',
      'What to do:',
      'New: type a different number, up to 100,000,000.',
      'n-1 and n+1: go to the number before or after.',
      'Perfect: jump to the next perfect number.',
      'Up and Down arrows: turn the page of a long list.']),
     ('Classify 1 to N',[
      'Bars: how many numbers from 1 to N are deficient,',
      'perfect, and abundant.',
      'Hist: add up ALL the divisors of n, n too, and divide by',
      'n. A perfect number gives exactly 2. The bars count the',
      'answers: blue is below 2 (deficient), red is 2 or more.',
      'Trend: the proportion of abundant numbers as you count',
      'up. It settles near the gray line, 0.2476.',
      '',
      'New: type a different N, from 10 to 10,000. The full',
      '10,000 takes about twice as long as 5,000.',
      'Words used: mean = average, median = the middle one,',
      'SD (standard deviation) = how spread out they are.']),
     ('Euclid and Mersenne',[
      'What you see: a recipe for perfect numbers, more than',
      '2,000 years old. Multiply 2 by itself p times and take',
      'away 1. If the result is a prime, it makes a perfect',
      'number: multiply it by 2^(p-1).',
      '',
      'Green rows work. Red rows do not, because 2^p - 1 is not',
      'a prime, and the row shows what divides it.',
      '',
      'What to do: Table shows the recipe for p up to 31.',
      'Patterns shows three things that the first four perfect',
      'numbers have in common. Binary is the way computers',
      'write numbers, with only 1 and 0.']),
     ('Amicable Pairs',[
      'What you see: pairs of numbers that make each other. Add',
      'up the divisors of 220 that are smaller than 220 and you',
      'get 284. Do the same with 284 and you get 220.',
      '',
      's(a) is short for the sum of the divisors of a that are',
      'smaller than a.',
      '',
      'What to do:',
      'New: type a different N, from 10 to 10,000. The list',
      'shows every pair whose smaller number is N or less.',
      '',
      'Try this: how many pairs are there up to 10,000?']),
     ('Aliquot Chains',[
      'What you see: a chain of numbers. Add up the divisors',
      'smaller than n, then do the same with the answer, and',
      'again, and again. (Aliquot is an old word for divisor.)',
      'A chain can reach 1 and stop, stick at a perfect number,',
      'go around in a loop, or keep growing.',
      '',
      'Plot: up is the size. Each gray line is ten times the one',
      'below it (a log scale). The red square is the last number.',
      'List: the numbers. Back and Next turn the page.',
      '',
      'New: type a different start, from 2 to 1,000,000.',
      'Try 12,496 (a loop of 5), 276, and 25.'])]))
    # one number
    t.r('"s(n) = "+PNLFmt(sV)+", exactly n."','"The divisors smaller than n add up to "+PNLFmt(sV)+", exactly n."')
    t.r('"s(n) = "+PNLFmt(sV)+", which is "+PNLFmt(sV-nVal)+" more than n."','"The divisors smaller than n add up to "+PNLFmt(sV-nVal)+" more than n."')
    t.r('"s(n) = "+PNLFmt(sV)+", which is "+PNLFmt(nVal-sV)+" less than n."','"The divisors smaller than n add up to "+PNLFmt(nVal-sV)+" less than n."')
    t.r('"1 has no proper divisors, so s(1) = 0."','"Nothing smaller than 1 divides it, so the sum is 0."')
    t.r('PNLFmt(nd)+" divisors, sum sigma(n) = "+PNLFmt(sigV)+" ("+PNLFmtD(ratV,3)+" n)"','ndT+" add up to "+PNLFmt(sigV)+" ("+PNLFmtD(ratV,3)+" times n)."')
    t.r('    TEXTOUT_P(ndT+','    IF nd==1 THEN ndT:="All its divisors"; ELSE ndT:="Its "+PNLFmt(nd)+" divisors, n too,"; END;\n    TEXTOUT_P(ndT+')
    t.r('  LOCAL perfL, nxt;\n','  LOCAL perfL, nxt, ndT, doneV;\n')
    t.r('TEXTOUT_P("s(n)",4,91,1,kindC);','TEXTOUT_P("sum",4,91,1,kindC);')
    t.r('"The proper divisors and their sum, s(n):"','"The divisors smaller than n, added up:"')
    t.r('"No proper divisors."','"No divisors smaller than 1."')
    t.r('"The "+PNLFmt(nd-1)+" proper divisors (page "+PNLFmt(pgNo)+" of "+PNLFmt(pgMax)+"):"','"The "+PNLFmt(nd-1)+" divisors smaller than n"+pgT')
    t.r('        TEXTOUT_P("The "+PNLFmt(nd-1)+" div','        IF pgMax>1 THEN pgT:=", page "+PNLFmt(pgNo)+" of "+PNLFmt(pgMax)+" (Up, Down):"; ELSE pgT:=":"; END;\n        TEXTOUT_P("The "+PNLFmt(nd-1)+" div')
    t.r('nxt, ndT, doneV;','nxt, ndT, pgT, doneV;')
    t.r('''    IF nd>1 AND nd<=12 THEN''','''    IF nd==2 THEN sumT:="Only 1.  A prime has no other."; END;
    IF nd>2 AND nd<=12 THEN''')
    # do the divisor work once per number
    t.r('''    PNLTitle("One Number: n = "+PNLFmt(nVal));
    TEXTOUT_P("Working: finding the divisors...",8,110,1,RGB(0,0,0));
    divL:=PNLDivs(nVal);
    nd:=SIZE(divL);
    sigV:=PNLSigma(nVal);
''','''    IF doneV<>nVal THEN
      PNLTitle("One Number: n = "+PNLFmt(nVal));
      TEXTOUT_P("Working: finding the divisors...",8,110,1,RGB(0,0,0));
      divL:=PNLDivs(nVal);
      nd:=SIZE(divL);
      sigV:=PNLSigma(nVal);
      facT:=PNLFactorTxt(nVal);
      doneV:=nVal;
    END;
''')
    t.r('nxt, ndT, pgT, doneV;','nxt, ndT, pgT, doneV, facT;')
    t.r('TEXTOUT_P(PNLFmt(nVal)+" = "+PNLFactorTxt(nVal),','TEXTOUT_P(PNLFmt(nVal)+" = "+facT,')
    t.within('PNLOneScreen()\nBEGIN','WHILE act<>6','  pgNo:=1;\n','  pgNo:=1;\n  doneV:=0;\n')
    t.r('PNLBar({"New","n-1","n+1","More","Perfect","Exit"});','PNLBar({"New","n-1","n+1","Perfect","Help","Menu"});')
    t.r('''    IF act==102 THEN nVal:=MIN(100000000,nVal+10); pgNo:=1; END;
    IF act==112 THEN nVal:=MAX(1,nVal-10); pgNo:=1; END;
    IF act==4 THEN
      pgNo:=pgNo+1;
      IF pgNo>pgMax THEN pgNo:=1; END;
    END;
    IF act==5 THEN''','''    IF act==112 THEN pgNo:=pgNo+1; IF pgNo>pgMax THEN pgNo:=1; END; END;
    IF act==102 THEN pgNo:=pgNo-1; IF pgNo<1 THEN pgNo:=pgMax; END; END;
    IF act==5 THEN PNLGuide(1); END;
    IF act==4 THEN''')
    t.r('"The next perfect number, 8,589,869,056, is past this screen\'s limit of 100,000,000."','"The next perfect number, 8,589,869,056, is past this screen\'s limit of 100,000,000."')
    # classify
    i=t.t.index('      // count the kinds, and gather the statistics of sigma(n)/n'); j=t.t.index('      PN_Counts:={nDef,nPerf,nAb};')
    t.t=t.t[:i]+'''      // count the kinds, and gather the statistics of sigma(n)/n
      PNLTitle("PerfectNumberLab_Claude");
      TEXTOUT_P("Working: sorting "+PNLFmt(nMax)+" numbers...",8,110,1,RGB(0,0,0));
      sL:=PN_S;
      nOdd:=0; firstOdd:=0;
      perfL:={};
      ratL:=MAKELIST(kk,kk,1,nMax,1);
      ratL:=(sL+ratL)/ratL;
      trL:=MAKELIST(0,kk,1,nPts,1);
      sumR:=0; sumSq:=0; cumAb:=0; kk:=0;
      // one pass, stopping at 77 points along the way for the running
      // proportion of abundant numbers
      FOR ptr FROM 1 TO nPts DO
        xb:=MAX(1,ROUND(nMax*ptr/nPts,0));
        WHILE kk<xb DO
          kk:=kk+1;
          IF ratL(kk)>2 THEN
            cumAb:=cumAb+1;
            IF (kk MOD 2)==1 THEN
              nOdd:=nOdd+1;
              IF firstOdd==0 THEN firstOdd:=kk; END;
            END;
          END;
          sumR:=sumR+ratL(kk);
          sumSq:=sumSq+ratL(kk)^2;
        END;
        trL(ptr):=cumAb/xb;
      END;
      // Sorting puts the values in order, so counting those below a limit takes
      // a few looks (PNLBelow).  n is perfect when the value is exactly 2.
      srtL:=SORT(ratL);
      nDef:=PNLBelow(srtL,2);
      nAb:=cumAb;
      nPerf:=nMax-nDef-nAb;
      kk:=POS(ratL,2);
      WHILE kk>0 DO
        perfL(SIZE(perfL)+1):=kk;
        ratL(kk):=0;          // seen: look for the next one
        kk:=POS(ratL,2);
      END;
      // bins: 1.0 to 1.1, 1.1 to 1.2, ..., 2.9 to 3.0, and 3.0 or more
      hstL:=MAKELIST(0,kk,1,21,1);
      ptr:=0;
      FOR kk FROM 1 TO 20 DO
        bn:=PNLBelow(srtL,1+kk/10-0.0000000001);
        hstL(kk):=bn-ptr;
        ptr:=bn;
      END;
      hstL(21):=nMax-ptr;
      meanR:=sumR/nMax;
      sdR:=SQRT((sumSq-nMax*meanR*meanR)/(nMax-1));
      IF (nMax MOD 2)==1 THEN
        medR:=srtL((nMax+1)/2);
      ELSE
        medR:=(srtL(nMax/2)+srtL(nMax/2+1))/2;
      END;
'''+t.t[j:]
    t.r('nMax, lastN, viewNo, act, newN, sL, kk, sv;','nMax, lastN, viewNo, act, newN, sL, kk;')
    t.r('''// ---------------------------------------------------------------
// Screen 2: Classify 1 to N.''','''// PNLBelow: how many values of a sorted list lie below limV, by halving.
PNLBelow(sortL, limV)
BEGIN
  LOCAL i1, i2, ixM;
  i1:=0; i2:=SIZE(sortL)+1;
  WHILE i2-i1>1 DO
    ixM:=IP((i1+i2)/2);
    IF sortL(ixM)<limV THEN i1:=ixM; ELSE i2:=ixM; END;
  END;
  RETURN i1;
END;

// ---------------------------------------------------------------
// Screen 2: Classify 1 to N.''')
    t.r('IF nMax<10 THEN nMax:=10000; END;','IF nMax<10 THEN nMax:=5000; END;',2)
    t.r('10,10000,oldN,10000);','10,10000,oldN,5000);')
    t.r('"Perfect: "+perfT+".  First abundant: 12."','perfT+isareT')
    t.r('      TEXTOUT_P(perfT+isareT','      IF SIZE(perfL)==1 THEN isareT:=" is the only perfect number here."; ELSE isareT:=" are the perfect numbers here."; END;\n      TEXTOUT_P(perfT+isareT')
    t.r('nameL, colL, perfT, ht, shareT;','nameL, colL, perfT, ht, abunT, isareT;'); t.r('shareT','abunT',2)
    t.r('"Classify 1 to "+PNLFmt(nMax)+": sigma(n)/n"','"Sum of all divisors of n, divided by n"')
    t.r('"The mean heads for pi^2/6 = 1.645 as N grows."','"The mean heads for 1.645 as N grows.  Perfect numbers give 2."')
    t.r('PNLBar({"Bars","Hist","Trend","New","","Exit"});','PNLBar({"Bars","Hist","Trend","New","Help","Menu"});')
    t.r('    IF act>=1 AND act<=3 THEN viewNo:=act; END;','    IF act>=1 AND act<=3 THEN viewNo:=act; END;\n    IF act==5 THEN PNLGuide(2); END;')
    t.r('"Gray line: the long-run proportion, about 0.2476."','"As N grows it settles near the gray line, about 0.2476."')
    # mersenne
    t.r('PNLBar({"Table","Patterns","","","","Exit"});','PNLBar({"Table","Patterns","","","Help","Menu"});')
    t.r('    IF act==2 OR act==108 THEN viewNo:=2; END;','    IF act==2 OR act==108 THEN viewNo:=2; END;\n    IF act==5 THEN PNLGuide(3); END;')
    t.r('"In binary: p ones, then p - 1 zeros."','"In binary: p ones, then (p - 1) zeros."')
    # amicable
    t.r('"s(a) = b and s(b) = a: each one\'s proper divisors"','"The divisors of each number, leaving out the number"')
    t.r('"add up to the other.  Pairs found: "','"itself, add up to the other.  Pairs found: "')
    t.r('PNLBar({"New","","","","","Exit"});','PNLBar({"New","","","","Help","Menu"});')
    t.within('PNLAmiScreen()\nBEGIN','PNLChainRun','    IF act==1 THEN\n','    IF act==5 THEN PNLGuide(4); END;\n    IF act==1 THEN\n')
    # chains
    t.r('"The number before 1 is prime, since s(prime) = 1."','"The number before 1 is prime: only 1 is smaller and divides it."')
    t.r('"1 has s(1) = 0."','"Nothing smaller than 1 divides it, so the chain stops."')
    t.r('" is perfect: s(n) = n."','" is perfect, so it makes itself."')
    t.r('"Joins a sociable cycle of "+PNLFmt(cycL)+" numbers."','"Goes around in a loop of "+PNLFmt(cycL)+" numbers."')
    t.r('PNLBar({"New","Plot","List","Back","Next","Exit"});','''IF viewNo==1 THEN
      PNLBar({"New","List","","","Help","Menu"});
    ELSE
      PNLBar({"New","Plot","Back","Next","Help","Menu"});
    END;''')
    t.r('''    IF act==2 THEN viewNo:=1; END;
    IF act==3 THEN viewNo:=2; END;
    IF (act==4 OR''','''    IF act==2 THEN viewNo:=3-viewNo; END;
    IF act==5 THEN PNLGuide(5); END;
    IF (act==3 OR'''); t.r('IF (act==5 OR act==108 OR act==150) AND pgNo<pgMax','IF (act==4 OR act==108 OR act==150) AND pgNo<pgMax')
    # about
    t.r('"p = 2, 3, 5, 7 give 6, 28, 496, 8128."','"p = 2, 3, 5, 7 give 6, 28, 496, 8,128."')
    t.r('"About Perfect Numbers","Exit");','"About Perfect Numbers","Quit");')
    t.within('EXPORT PerfectNumberLab_Claude()','WHILE pickNo','  pickNo:=1;\n','  PNLHello();\n  pickNo:=1;\n')
    t.r('"One Number: try 12, 945, 8128, and 5040."','"One Number: try 12, 945, 8,128, and 5,040."')
    t.r('"Aliquot Chains: start at 12496 (a cycle",\n    "of 5) and at 276 (still unsolved)."','"Aliquot Chains: start at 12,496 (a loop",\n    "of 5) and at 276 (still unsolved)."')
    t.r('"References are in the notes file."','"The next page lists the sources."')
    t.r('"About Perfect Numbers ("+PNLFmt(pgNo)+" of 6)"','"About Perfect Numbers ("+PNLFmt(pgNo)+" of "+PNLFmt(SIZE(pagesL))+")"'); t.r('pgNo<6 THEN','pgNo<SIZE(pagesL) THEN'); t.r('{"Back","Next","","","","Exit"}','{"Back","Next","","","","Menu"}')
    about(t,P,['Euclid, Elements IX.36 (Heath translation, 1956)','Dickson (1919), History of the Theory of Numbers, Vol. 1','Deleglise (1998), Experimental Mathematics 7(2)','Guy (2004), Unsolved Problems in Number Theory','Ochem & Rao (2012), Mathematics of Computation 81(279)','Nielsen (2015), Mathematics of Computation 84(295)','GIMPS, mersenne.org (the Mersenne primes known)','The full references are in the PerfectNumberLab notes.'],6)
    wr('PerfectNumber',k1,t.t)
if __name__=='__main__': go2(1,2)
