from common import *
def speed(k0,k1):
    t=T(rd('PrimeRace',k0))
    t.r('EXPORT PR_First1:=0;','EXPORT PR_First1:=0;\nEXPORT PR_LeadL:={};')
    t.r('//   PR_First1  the first x where the 4k + 1 primes lead (0 if none up to N)','''//   PR_First1  the first x where the 4k + 1 primes lead (0 if none up to N)
//   PR_LeadL   the mod 4 lead (3s minus 1s) just after each prime in PR_Primes''')
    t.r('''// Between one prime and the next the counts do not change, so each prime
// stands for the whole stretch of x up to the next prime (its "weight").''','''// Between one prime and the next the counts do not change, so the stretch of
// x from one prime up to the next is credited to whoever led after the first.
// Only one digit's count changes at a time, so the leader is kept up to date
// with two comparisons instead of a fresh look at all four counts.''')
    t.func('PRStats','''PRStats()
BEGIN
  LOCAL digIx, c10, pairL, l4, l10, whoL, leadL, primeL;
  LOCAL kk, pp, prevP, ix, rowB, dd, st, best;
  LOCAL bestIx, totX, nP, kStop, m1;
  // position of a last digit in the list {1, 3, 7, 9}; 0 for 2 and 5
  digIx:={1,0,2,0,0,0,3,0,4};
  primeL:=PR_Primes;
  nP:=PR_NumP;
  pairL:=MAKELIST(0,kk,1,16,1);
  leadL:=MAKELIST(0,kk,1,nP,1);
  // where things stand after 2, 3, and 5: one prime ends in 3, and the mod 4
  // race went tie (x = 2), 3s ahead (x = 3, 4), tie (from x = 5)
  leadL(2):=1;
  c10:={0,1,0,0}; best:=1; bestIx:=2; rowB:=4;
  l4:={2,0,1}; l10:={0,2,0,0,1};
  dd:=0; st:=3; prevP:=5;
  // the place in l4 for a lead that is below, at, or above zero
  whoL:={2,3,1};
  kk:=4;
  WHILE kk<=nP DO
    TEXTOUT_P("Working: counting the races... "+PRFmt(kk)+" of "+PRFmt(nP)+" primes   ",8,125,1,RGB(0,0,0),310,RGB(255,255,255));
    kStop:=MIN(nP,kk+499);
    FOR kk FROM kk TO kStop DO
      pp:=primeL(kk);
      l4(st):=l4(st)+pp-prevP;
      l10(bestIx):=l10(bestIx)+pp-prevP;
      prevP:=pp;
      // mod 10: the pair (last prime's digit, this one's), then the count
      ix:=digIx(pp MOD 10);
      pairL(rowB+ix):=pairL(rowB+ix)+1;
      rowB:=4*ix-4;
      c10(ix):=c10(ix)+1;
      // is one digit alone in first place (bestIx 1 to 4) or is it a tie (5)?
      IF c10(ix)>best THEN
        best:=best+1; bestIx:=ix;
      ELSE
        IF c10(ix)==best THEN bestIx:=5; END;
      END;
      // mod 4: the lead goes down 1 for a 4k + 1 prime and up 1 for a 4k + 3
      dd:=dd+(pp MOD 4)-2;
      leadL(kk):=dd;
      st:=whoL(SIGN(dd)+2);
    END;
    kk:=kStop+1;
  END;
  // the last prime stands for every x up to N
  l4(st):=l4(st)+PR_N+1-prevP;
  l10(bestIx):=l10(bestIx)+PR_N+1-prevP;
  // x runs over the whole numbers 2, 3, ..., PR_N
  totX:=PR_N-1;
  m1:=(nP-1-dd)/2;
  PR_Mod4:={m1,m1+dd};
  PR_Mod10:=c10;
  PR_Pairs:=pairL;
  PR_Lead4:=l4*100/totX;
  PR_Lead10:=l10*100/totX;
  // the lead moves by 1 each time, so the first lead by the 1s is a lead of -1
  kk:=POS(leadL,-1);
  IF kk>0 THEN PR_First1:=primeL(kk); ELSE PR_First1:=0; END;
  PR_LeadL:=leadL;
END;''')
    t.r('''// working on odd numbers in blocks of 10,000 numbers (5,000 odd numbers),
// then fills PR_N, PR_Primes, PR_NumP and calls PRStats.''','''// working on odd numbers in blocks of 4,725 odd numbers, then fills PR_N,
// PR_Primes, PR_NumP and calls PRStats.  4,725 is a multiple of 3 x 5 x 7,
// so the multiples of 3, 5, and 7 fall in the same places in every block:
// they are crossed out once and the pattern is used again.''')
    t.func('PRSieve','''PRSieve(nMax)
BEGIN
  LOCAL baseL, pp, segLen, lowV, nIn, flagL, patL, kk;
  LOCAL mm, idx, oddL, primeL, i1, i2;
  PRTitle("PrimeRaceLab_Claude");
  TEXTOUT_P("Working: finding the primes up to "+PRFmt(nMax)+"...",8,110,1,RGB(0,0,0));
  // the primes from 11 up to the square root of nMax, by trial division
  baseL:={};
  FOR pp FROM 11 TO IP(SQRT(nMax)) STEP 2 DO
    IF PRIsPrime(pp)==1 THEN baseL(SIZE(baseL)+1):=pp; END;
  END;
  segLen:=4725;
  // item k of a block stands for the odd number lowV + oddL(k)
  oddL:=MAKELIST(2*kk-2,kk,1,segLen,1);
  patL:=MAKELIST(1,kk,1,segLen,1);
  FOR idx FROM 1 TO segLen STEP 3 DO patL(idx):=0; END;
  FOR idx FROM 2 TO segLen STEP 5 DO patL(idx):=0; END;
  FOR idx FROM 3 TO segLen STEP 7 DO patL(idx):=0; END;
  primeL:={2,3,5,7};
  lowV:=3;
  WHILE lowV<=nMax DO
    nIn:=MIN(segLen,IP((nMax-lowV)/2)+1);
    flagL:=patL;
    // cross out the odd multiples of each base prime in this block
    FOR kk FROM 1 TO SIZE(baseL) DO
      pp:=baseL(kk);
      mm:=MAX(pp,CEILING(lowV/pp))*pp;
      IF (mm MOD 2)==0 THEN mm:=mm+pp; END;
      FOR idx FROM (mm-lowV)/2+1 TO nIn STEP pp DO flagL(idx):=0; END;
    END;
    // flag times number is the prime itself or 0; sorting puts the zeros
    // first, and halving finds where they stop
    flagL:=SORT(SUB(flagL*(oddL+lowV),1,nIn));
    IF flagL(nIn)>0 THEN
      i1:=0; i2:=nIn;
      WHILE i2-i1>1 DO
        idx:=IP((i1+i2)/2);
        IF flagL(idx)>0 THEN i2:=idx; ELSE i1:=idx; END;
      END;
      primeL:=CONCAT(primeL,SUB(flagL,i2,nIn));
    END;
    lowV:=lowV+2*segLen;
  END;
  PR_Primes:=primeL;
  PR_NumP:=SIZE(primeL);
  PR_N:=nMax;
  PRStats();
END;''')
    # default: 30,000 shows the first lead by the 1s (26,861) and is ready in a few seconds
    t.r('IF PR_N==0 THEN nMax:=100000; END;','IF PR_N==0 THEN nMax:=30000; END;',4)
    t.r('"A whole number from 100 to 100,000",100000)','"100 to 100,000. Above 30,000 takes longer.",30000)')
    # race mod 4: columns from the stored leads, and only when something changed
    t.r('''    mnL:=MAKELIST(0,cc,1,nCol,1);
    mxL:=MAKELIST(0,cc,1,nCol,1);
    ptr:=1; dd:=0;
    // run the race up to the left edge of the plot
    WHILE ptr<=PR_NumP AND PR_Primes(MIN(ptr,PR_NumP))<=xLo DO
      pp:=PR_Primes(ptr);
      IF (pp MOD 4)==1 THEN dd:=dd-1; END;
      IF (pp MOD 4)==3 THEN dd:=dd+1; END;
      ptr:=ptr+1;
    END;
    // then one screen column at a time
    FOR cc FROM 1 TO nCol DO
      xe:=PRColEnd(cc,nCol,xLo,xHi,useLog*(1-zoomOn));
      mnV:=dd; mxV:=dd;
      WHILE ptr<=PR_NumP AND PR_Primes(MIN(ptr,PR_NumP))<=xe DO
        pp:=PR_Primes(ptr);
        IF (pp MOD 4)==1 THEN dd:=dd-1; END;
        IF (pp MOD 4)==3 THEN dd:=dd+1; END;
        mnV:=MIN(mnV,dd); mxV:=MAX(mxV,dd);
        ptr:=ptr+1;
      END;
      mnL(cc):=mnV; mxL(cc):=mxV;
    END;
''','''    mnL:=MAKELIST(0,cc,1,nCol,1);
    mxL:=MAKELIST(0,cc,1,nCol,1);
    // the primes and the lead after each, with an end marker past every x
    primeL:=PR_Primes; primeL(PR_NumP+1):=1E9;
    leadL:=PR_LeadL;
    ptr:=1;
    // jump ahead 100 primes at a time, then step to the left edge of the plot
    WHILE ptr+100<=PR_NumP AND primeL(MIN(ptr+100,PR_NumP))<=xLo DO ptr:=ptr+100; END;
    WHILE primeL(ptr)<=xLo DO ptr:=ptr+1; END;
    // then one screen column at a time: the lowest and highest lead in it
    FOR cc FROM 1 TO nCol DO
      xe:=PRColEnd(cc,nCol,xLo,xHi,useLog*(1-zoomOn));
      pp:=MAX(1,ptr-1);
      WHILE primeL(ptr)<=xe DO ptr:=ptr+1; END;
      IF ptr-1>pp THEN
        dd:=SUB(leadL,pp,ptr-1);
        mnL(cc):=MIN(dd); mxL(cc):=MAX(dd);
      ELSE
        mnL(cc):=leadL(pp); mxL(cc):=mnL(cc);
      END;
    END;
''')
    t.r('LOCAL cc, xe, ptr, dd, mnV, mxV, pp, topV;','LOCAL cc, xe, ptr, dd, primeL, leadL, pp, topV;')
    # race mod 10
    t.r('''    cL:={0,0,0,0};
    ptr:=1;
    FOR cc FROM 1 TO nCol DO
      xe:=PRColEnd(cc,nCol,xLo,xHi,useLog);
      WHILE ptr<=PR_NumP AND PR_Primes(MIN(ptr,PR_NumP))<=xe DO
        pp:=PR_Primes(ptr);
        dg:=pp MOD 10;
        IF dg==1 THEN cL(1):=cL(1)+1; END;
        IF dg==3 THEN cL(2):=cL(2)+1; END;
        IF dg==7 THEN cL(3):=cL(3)+1; END;
        IF dg==9 THEN cL(4):=cL(4)+1; END;
        ptr:=ptr+1;
      END;
      avg:=(cL(1)+cL(2)+cL(3)+cL(4))/4;
      v1(cc):=cL(1)-avg;
      v3(cc):=cL(2)-avg;
      v7(cc):=cL(3)-avg;
      v9(cc):=cL(4)-avg;
    END;
''','''    // one count per last digit, 1 to 9 (2 and 5 are counted but never drawn)
    cL:=MAKELIST(0,cc,1,9,1);
    primeL:=PR_Primes; primeL(PR_NumP+1):=1E9;
    ptr:=1;
    FOR cc FROM 1 TO nCol DO
      xe:=PRColEnd(cc,nCol,xLo,xHi,useLog);
      WHILE primeL(ptr)<=xe DO
        dg:=primeL(ptr) MOD 10;
        cL(dg):=cL(dg)+1;
        ptr:=ptr+1;
      END;
      avg:=(cL(1)+cL(3)+cL(7)+cL(9))/4;
      v1(cc):=cL(1)-avg;
      v3(cc):=cL(3)-avg;
      v7(cc):=cL(7)-avg;
      v9(cc):=cL(9)-avg;
    END;
''')
    t.r('LOCAL cc, xe, ptr, cL, pp, dg, avg, topV;','LOCAL cc, xe, ptr, cL, primeL, dg, avg, topV;')
    # working notes on the screens
    for nm in ('PRRace4()','PRRace10()'):
        t.within(nm+'\nBEGIN','RETURN 0;\nEND;','    PREnsure(nMax);\n','    PREnsure(nMax);\n    TEXTOUT_P("Working: drawing the race...",8,204,1,RGB(60,60,60),312,RGB(255,255,255));\n')
    # a key that changes nothing no longer counts the columns again
    for nm,key,last in (('PRRace4()','PR_N+useLog/4+zoomOn/2','topV:=MAX(topV,MAX(ABS(mnL(cc)),ABS(mxL(cc))));\n    END;\n'),
                   ('PRRace10()','PR_N+useLog/4','topV:=MAX(topV,MAX(MAX(ABS(v1(cc)),ABS(v3(cc))),MAX(ABS(v7(cc)),ABS(v9(cc)))));\n    END;\n')):
        i=t.t.index(nm+'\nBEGIN'); a=t.t.index('    TEXTOUT_P("Working: drawing the race',i); b=t.t.index(last,i)+len(last)
        blk=t.t[a:b]; blk=''.join('  '+l+'\n' for l in blk.split('\n')[:-1])
        t.t=t.t[:a]+'    // the columns are counted again only when N or the view has changed\n    IF doneK<>'+key+' THEN\n'+blk+'      doneK:='+key+';\n    END;\n'+t.t[b:]
        j=t.t.index('  act:=0;\n  WHILE',i); t.t=t.t[:j]+'  doneK:=-1;\n'+t.t[j:]
    t.r('  LOCAL yZero, yA, yB, xp, scTxt, firstTxt;','  LOCAL yZero, yA, yB, xp, scTxt, firstTxt, doneK;')
    t.r('  LOCAL yZero, colL, kk, devL, scTxt;','  LOCAL yZero, colL, kk, devL, scTxt, doneK;')
    t.r('N = 100,000. Do repeats get more or','N = 30,000. Do repeats get more or')
    wr('PrimeRace',k1,t.t)
if __name__=='__main__': speed(0,1)
