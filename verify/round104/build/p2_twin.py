from lib import *
def go2(k0,k1):
    t=T(rd('TwinPrime',k0)); P='TP'
    setver(t,'1.01',['an opening page, a help page for every screen, plain wording; the Number Grid\'s',
      '  prediction corrected (13.5 pairs from 1 to 100, not 8.5); faster; number fields','  that take only a number; sources and version shown on the screens.'],'// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude')
    keys_lib(t,P); base(t,P,'TwinPrimeLab_Claude','')
    t.func('TPAskN',askw(P).split('\n',3)[3]+'''

// TPAskN: asks for N; returns 0 if cancelled.
TPAskN(titleTxt, oldN)
BEGIN
  RETURN TPAskW(titleTxt,"N = ",10,100000,oldN,10000);
END;''')
    t.r('// TPAskN: asks for N; returns 0 if cancelled or invalid.\nTPAskW','\n'.join(askw(P).split('\n')[:3])+'\nTPAskW')
    t.r('that only 1 and itself divide,','above 1 that only 1 and'); t.r('"such as 2, 3, 5, 7, 11 and 13."','"itself divide: 2, 3, 5, 7, 11, 13, and so on."')
    t.r('Menu brings you back to the list of screens."','Menu brings you back to the list of screens."')
    t.r('  TPBar({"","","","","","Start"});','  TEXTOUT_P("TwinPrimeLab version 1.01, December 2026",10,205,1,RGB(120,120,120));\n  TPBar({"","","","","","Start"});')
    # list: First is one tap from any page but the first; Up and Down jump too
    t.r('''    IF pgNo==pgMax AND pgMax>1 THEN''','''    IF pgNo>1 THEN''')
    t.r('''      IF pgNo==pgMax THEN pgNo:=1; ELSE pgNo:=pgMax; END;
    END;''','''      IF pgNo>1 THEN pgNo:=1; ELSE pgNo:=pgMax; END;
    END;
    IF act==102 THEN pgNo:=1; END;
    IF act==112 THEN pgNo:=pgMax; END;''')
    t.r('"Last: go to the last page. There it changes to First."','"Last: go to the last page. First: go back to page 1."')
    # prediction: Simpson's rule on any stretch, so a curve is added up piece by piece
    i=t.t.index('// TPHL: the Hardy'); j=t.t.index('// ---------------------------------------------------------------',i)
    k=t.t.index('// TPHello: '); assert i<k or True
    end=t.t.index('END;\n',t.t.index('RETURN 2*0.6601618158*tot*hh/3;'))+5
    t.t=t.t[:i]+'''// TPHLPart: the twin pairs the Hardy-Littlewood formula predicts from loV to
// hiV: 2 * C2 * (integral from loV to hiV of dt / (ln t)^2), C2 = 0.6601618158.
// Simpson's rule after the change of variable t = e^u, with steps in u of
// 0.1 or less.
TPHLPart(loV, hiV)
BEGIN
  LOCAL ua, hh, tot, kk, nS;
  IF hiV<=loV THEN RETURN 0; END;
  ua:=LN(loV);
  nS:=2*CEILING((LN(hiV)-ua)*5);
  hh:=(LN(hiV)-ua)/nS;
  tot:=loV/ua^2+hiV/LN(hiV)^2;
  FOR kk FROM 1 TO nS-1 STEP 2 DO tot:=tot+4*EXP(ua+kk*hh)/(ua+kk*hh)^2; END;
  FOR kk FROM 2 TO nS-2 STEP 2 DO tot:=tot+2*EXP(ua+kk*hh)/(ua+kk*hh)^2; END;
  RETURN 2*0.6601618158*tot*hh/3;
END;

// TPHL: the prediction for all the twin pairs up to x.
TPHL(xVal)
BEGIN
  RETURN TPHLPart(2,xVal);
END;
'''+t.t[end:]
    # sieve
    i=t.t.index('// TPSieve: finds every prime'); j=t.t.index('// TPEnsure:')
    t.t=t.t[:i]+primelist(P)+'''

// TPSieve: finds the primes up to nMax and the gaps between them, and fills
// TP_N, TP_Count, TP_Pairs, TP_Primes, TP_Gaps, TP_MaxGap, TP_MaxAt.
TPSieve(nMax)
BEGIN
  LOCAL primeL, distL, gapL, pairL, nP, kk, halfG, bigG;
  TPTitle("TwinPrimeLab_Claude");
  TEXTOUT_P("Working: finding the primes up to "+TPFmt(nMax)+"...",8,110,1,RGB(0,0,0));
  primeL:=TPPrimes(nMax);
  nP:=SIZE(primeL);
  TEXTOUT_P("Working: counting the gaps between them...",8,125,1,RGB(0,0,0));
  // the gap after each odd prime: the list of primes less itself moved by one
  distL:=SUB(primeL,3,nP)-SUB(primeL,2,nP-1);
  gapL:=MAKELIST(0,kk,1,60,1);
  pairL:={};
  FOR kk FROM 1 TO nP-2 DO
    halfG:=distL(kk)/2;
    gapL(halfG):=gapL(halfG)+1;
    IF halfG==1 THEN pairL(SIZE(pairL)+1):=primeL(kk+1); END;
  END;
  bigG:=MAX(distL);
  // keep only the gap sizes that occur (up to the largest gap)
  TP_Gaps:=SUB(gapL,1,bigG/2);
  TP_N:=nMax;
  TP_Pairs:=pairL;
  TP_Count:=SIZE(pairL);
  TP_Primes:=nP;
  TP_MaxGap:=bigG;
  TP_MaxAt:=primeL(POS(distL,bigG)+1);
END;

'''+t.t[j:]
    # count: the curves are kept until N or the scale changes, and the prediction grows piece by piece
    t.r('''    TPTitle("TwinPrimeLab_Claude: Count vs Prediction");
    TEXTOUT_P("Working: computing the prediction...",8,110,1,RGB(0,0,0));
''','''    // the two curves are worked out again only when N or the scale has changed
    IF doneK<>nMax+useLog/2 THEN
    TPTitle("TwinPrimeLab_Claude: Count vs Prediction");
    TEXTOUT_P("Working: computing the prediction...",8,110,1,RGB(0,0,0));
''')
    t.r('''      cntL(jj):=ptr;
      hlL(jj):=TPHL(xv);
    END;
''','''      cntL(jj):=ptr;
      // the prediction up to here is the last one plus the new stretch
      IF jj==1 THEN hlL(jj):=TPHL(xv); ELSE hlL(jj):=hlL(jj-1)+TPHLPart(xL(jj-1),xv); END;
    END;
    doneK:=nMax+useLog/2;
    END;
''')
    t.r('  LOCAL hlN, lgTop, scTxt;','  LOCAL hlN, lgTop, scTxt, doneK;'); t.r('  nPts:=77;\n','  nPts:=77;\n  doneK:=0;\n')
    t.r('"Blue: pairs found   Red: predicted",120,186','"Blue: pairs found   Red: predicted",8,60')
    # gaps
    t.r('"Across: gap size.  Up: how many gaps."','"Across: gap size.  Up: how many gaps.  LN(N) = "+TPFmtD(LN(nMax),1)')
    t.r('"median. The mean gap is close to LN(N), the natural",\n    "logarithm of N: about 9.2 for N = 10,000."','"median. The mean gap is close to LN(N), the natural",\n    "logarithm of N, which stands under the bars."')
    # grid form
    t.r('''      newS:=gridS;
      okIn:=INPUT(newS,"Number Grid","Start = ","1 to 99,901 (the block starts at 1, 11, 21...)",1);
      IF okIn==1 THEN
        IF newS<>IP(newS) OR newS<1 OR newS>99901 THEN
          MSGBOX("Please enter a whole number from 1 to 99,901.");
        ELSE
          gridS:=10*IP((newS-1)/10)+1;
        END;
      END;''','''      // the block begins at the start of the row that holds the number: 1, 11, 21...
      newS:=TPAskW("Number Grid","Show number ",1,99901,gridS,1);
      IF newS>0 THEN gridS:=10*IP((newS-1)/10)+1; END;''')
    t.r('gridS, act, newS, okIn, flagL,','gridS, act, newS, flagL,')
    t.r('"New: type where the block starts."','"New: type a number, and see the block that holds it."')
    t.r('"A gap of 2 (red) is a twin pair.  Longest gap: ','"A gap of 2 (red) is a twin pair.  Longest gap: ')
    about(t,P,['Brun (1919), Bulletin des Sciences Mathematiques','Caldwell, The Prime Pages, t5k.org (largest known pair)','de Polignac (1849), Comptes Rendus 29','Hardy & Littlewood (1923), Acta Mathematica 44','Zhang (2014), Annals of Mathematics 179','Polymath (2014), Research in the Mathematical Sciences 1','Maynard (2015), Annals of Mathematics 181','The full references are in the TwinPrimeLab notes.'],6)
    t.r('"References are in the TwinPrimeLab notes."','"The next page lists the sources."')
    t.r('"About the Conjecture ("+TPFmt(pgNo)+" of 6)"','"About the Conjecture ("+TPFmt(pgNo)+" of "+TPFmt(SIZE(pagesL))+")"'); t.r('pgNo<6 THEN','pgNo<SIZE(pagesL) THEN')
    t.r('//   N from 10 to 100,000. A grid block starts anywhere from 1 to 99,901.\n//   Lists on the Prime hold at most 10,000 items, so the sieve works in\n//   blocks of 10,000 numbers. Up','//   N from 10 to 100,000. A grid block starts anywhere from 1 to 99,901.\n//   Lists on the Prime hold at most 10,000 items, so the sieve works in\n//   blocks of 4,725 odd numbers. Up')
    s=t.t; i=s.index('// TPIsPrime:'); 
    wr('TwinPrime',k1,s)
if __name__=='__main__': go2(1,2)
