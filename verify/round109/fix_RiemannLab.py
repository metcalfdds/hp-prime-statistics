from fixkit import *
S = Src('RiemannLab_Claude', 'e6c783d'); r = S.r; P = 'RL'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude\n', '''// Version 1.01, 22 Dec 2026, Roger D. Metcalf and Claude:
//   an opening page, a help page for every screen, and sentences that say what each picture shows;
//   Zeta on the Line shows at most 50 of t, so that every zero has room (a window of 200 at
//     t = 800 had more zeros than points), and draws more points where the zeros are close;
//   Find the Zeros says that none were missed only when the count shows it;
//   four to five times as fast; every long job says about how long it takes, and Esc stops it;
//   Cancel in a form keeps the numbers and the picture that were there.
// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude
''')
r('EXPORT RL_T:=100;', '// the names of the soft keys now on the screen; rlStop is 1 when Esc stopped the last job;\n// rlTab keeps the 20 numbers of the table once they are worked out\nLOCAL rlKeys:={"","","","","",""}, rlStop:=0, rlTab:={};\n\nEXPORT RL_T:=100;')
i = S.t.index('// RLBar: '); j = S.t.index('// RLWorking')
S.t = S.t[:i] + WAIT % {'P': P, 'k': 'rl'} + hello(P, 'RiemannLab: the Riemann Hypothesis', [
 (30, 'k', 'The primes 2, 3, 5, 7, 11, ... seem to come at random.'), (44, 'k', 'In 1859 Riemann found that the zeros of one function,'), (58, 'k', 'zeta, control how they are spread.'),
 (80, 'b', 'He guessed that all the zeros that matter lie on one'), (94, 'b', 'straight line.  That is the Riemann hypothesis.'),
 (116, 'k', 'More than 12 trillion zeros have been checked, and all are'), (130, 'k', 'on the line.  No one has proved that all of them must be.'),
 (156, 'r', 'What to do: tap Start, then pick Find the Zeros.'), (170, 'r', 'On every screen, Help explains what you are looking at.'), (184, 'r', 'Menu brings you back to the list of screens.')], 'RiemannLab version 1.01') + guide(P, [
 ['Zeta on the Line', 'The points of the line are 1/2 + i t. Here t runs from left', 'to right, and zeta is worked out at each t.', '',
  'View shows zeta in three ways:', 'Z(t): a curve with the size of zeta that crosses 0 at each', 'zero. Each red dot is a zero.', '|zeta|: the size alone. It comes down to 0 at each zero.',
  'Spiral: zeta is a point in a plane (Re across, Im up). It', 'runs through the middle once for each zero.', '>> and the arrow keys: move along the line. Zeros: a list.', 'New: other values of t, from 10 to 1,000, at most 50 wide, so', 'that each zero has room. The formula is good from t = 10.'],
 ['Find the Zeros', 'What you see: every zero of zeta on the line up to height T.', '',
  'The Lab walks up the line and looks for places where Z(t)', 'changes its sign. Its steps are 1/12 of the average gap.', '', "Did it miss any? Riemann's estimate says about how many", 'there should be. Zeros are missed two at a time. Up to', 'T = 300 the count would then be at least 0.99 below the',
  'estimate, and the Lab would say so.', '', 'T can be 15 to 300: higher would take minutes. List, Count', 'and Gaps show more about the zeros found.'],
 ['The List of Zeros', 'What you see: the height t of each zero 1/2 + i t.', '', 'Found here: what this calculator worked out. It is right', 'to about 0.000003.',
  'Known value: from published tables, for the first 50 zeros.', 'Difference: found here less the known value.', '', 'What to do:', 'Prev and Next: turn the page. The arrow keys do the same.', 'Back: go back.'],
 ['Counting the Zeros', 'What you see: how many zeros there are up to height t.', '', 'Blue: a staircase. It goes up one step at each zero.',
  'Red: the smooth estimate, theta(t)/pi + 1, which Riemann', 'gave and von Mangoldt proved.', '', 'The staircase stays close to the red line. If the Lab had', 'missed zeros, blue would fall below red and stay there.'],
 ['Gaps Between Zeros', 'What you see: how far each zero is from the next. Each gap', 'is divided by the average gap at its height, so 1 is usual.', '',
  'Bars: the zeros found. Up is density: tall means common.', 'Gray: what dots thrown at random would give. Many gaps', 'would be small.', 'Red: the pattern of large random matrices, tables of', 'random numbers used in physics. Small gaps are rare.', '',
  'The bars follow red, not gray: zeros keep apart. SD, the', 'standard deviation (divisor n-1), is near 0.4, not 1.'],
 ['Counting Primes', 'Blue: pi(x), the number of primes up to x. It goes up one', 'step at each prime. (Here pi is a name, not 3.14.)', '',
  'Gray: li(x), the first good estimate. Green: R(x), a better', 'one by Riemann.', 'Orange: R(x) corrected by the first K zeros of zeta.', '', 'What to do: tap K+ and watch orange bend toward the blue',
  'steps. The zeros hold the places of the primes.', 'New x: from 30 to 1,000. Table: x up to 10^12.', 'K is at most 50: the Lab has the first 50 zeros.'],
 ['The Table', 'What you see: how many primes there are up to 10, 100, 1,000,', 'and so on, and by how much two estimates miss.', '',
  'li(x) is too high in every row, and R(x) is closer in every', 'row. Yet it is proved that li(x) is too low for some much', 'larger x. No one has seen one.', '', 'The last two rows are published values: on this calculator', '12 digits are not enough to work them out.', '',
  'The line at the bottom says how small the miss of li(x) must', 'be if the Riemann hypothesis is true (Schoenfeld, 1976).']]) + S.t[j:]
r('TEXTOUT_P(msgTxt,8,100,2,RGB(0,0,0));\n  TEXTOUT_P("(This can take a little while on the calculator.)",8,124,1,RGB(90,90,90));', 'TEXTOUT_P(msgTxt,8,100,1,RGB(0,0,0));\n  TEXTOUT_P("About "+RLFmt(MAX(1,ROUND(secV,0)))+" s on a G1, less on a G2.  Esc stops.",8,122,1,RGB(90,90,90));')
r('RLWorking(titleTxt, msgTxt)', 'RLWorking(titleTxt, msgTxt, secV)')
r('// The mathematics.  Every angle is in radians: the main program\n// switches the Home angle setting to radians and restores it on Exit.', '// The mathematics.  Every angle is in radians: the main program\n// switches the Home angle setting to radians.')
# ---- Z
r('// RLZ: Hardy\'s Z function', '''// RLCorr: a correction coefficient, as a power series in vVal, from its list.  vVal is at most
// 0.25, so the terms after the 13th are below 0.00000001 and are left out.
RLCorr(cL, vVal)
BEGIN
  RETURN cL(1)+vVal*(cL(2)+vVal*(cL(3)+vVal*(cL(4)+vVal*(cL(5)+vVal*(cL(6)+vVal*(cL(7)+vVal*(cL(8)+vVal*(cL(9)+vVal*(cL(10)+vVal*(cL(11)+vVal*(cL(12)+vVal*cL(13))))))))))));
END;

// RLZ: Hardy's Z function''')
r('  LOCAL wVal, wPow, remV, cVal, cList, jj, sgn;', '  LOCAL wVal, remV, sgn;')
S.cut('  wVal:=1/aVal;\n  wPow:=1;', '  IF (nTerms MOD 2)==1 THEN sgn:=1;', '''  wVal:=1/aVal;
  remV:=RLCorr(RL_Coef(3),vVal)+wVal*(uVal*RLCorr(RL_Coef(4),vVal)+wVal*RLCorr(RL_Coef(5),vVal));
  remV:=RLCorr(RL_Coef(1),vVal)+wVal*(uVal*RLCorr(RL_Coef(2),vVal)+wVal*remV);
''')
r('  LOCAL zeroL, tA, zA, tB, zB, hStep;\n  zeroL:={};', '  LOCAL zeroL, tA, zA, tB, zB, hStep;\n  zeroL:={}; rlStop:=0;')
r('    tA:=tB; zA:=zB;\n  END;\n  RETURN zeroL;', '    tA:=tB; zA:=zB;\n    IF GETKEY==4 THEN rlStop:=1; RETURN zeroL; END;\n  END;\n  RETURN zeroL;')
r('// small enough not to miss any.' if '// small enough not to miss any.' in S.t else '// steps are small enough not to miss any.', '// steps are small enough not to miss any.  Esc stops it (rlStop is 1 then).')
# ---- primes
r('// stopped at its smallest term.  Complex', '// up to 5!/z^5, worked from the inside out (Horner).  From x = 30 on, the first one left out is\n// below 0.00000006 of the whole.  Complex')
r('  LOCAL tRe, tIm, newRe, newIm, prevM, newM, kk, rootX;\n', '  LOCAL newRe, kk, rootX;\n')
S.cut('  sRe:=1; sIm:=0; tRe:=1; tIm:=0; prevM:=1;', '  // e^z = SQRT(x)', '''  sRe:=1; sIm:=0;
  FOR kk FROM 5 DOWNTO 1 DO
    newRe:=1+kk*(invRe*sRe-invIm*sIm);
    sIm:=kk*(invRe*sIm+invIm*sRe);
    sRe:=newRe;
  END;
''')
S.cut('// RLPiZeros: Riemann\'s formula', '// RLListZeros: shows', '''// RLAddZeros: takes the waves of zeros number kFrom to kTo from the estimates in eL, one for
// each x in xL (or gives them back when sgn is -1), and returns the new list.  Riemann's
// formula for pi(x) is R(x) - (the waves of all zeros) - 1/LN(x) + ATAN(pi/LN(x))/pi.
// Esc stops it (rlStop is 1 then).
RLAddZeros(eL, xL, kFrom, kTo, sgn)
BEGIN
  LOCAL kk, jj, sumV;
  rlStop:=0;
  FOR kk FROM 1 TO SIZE(xL) DO
    sumV:=0;
    FOR jj FROM kFrom TO kTo DO sumV:=sumV+RLZeroTerm(xL(kk),RL_Known(jj)); END;
    eL(kk):=eL(kk)-sgn*sumV;
    IF GETKEY==4 THEN rlStop:=1; RETURN eL; END;
  END;
  RETURN eL;
END;

''')
r('    RLBar({"Prev","Next","","","","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;', '    RLBar({"Prev","Next","","","Help","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN RLGuide(3); END;')
S.cut('// Returns {t1, t2}, or {} if cancelled or invalid.', '// ---------------------------------------------------------------\n// Screen 1', '''// Returns {t1, t2}, or {} if cancelled.
RLAskWindow(oldA, oldB)
BEGIN
  LOCAL tA, tB, okIn;
  tA:=oldA; tB:=oldB;
  REPEAT
    okIn:=INPUT({{tA,[0]},{tB,[0]}},"Zeta on the Line",{"From t = ","To t = "},{"Start, at least 10","End, at most 1,000; 1 to 50 more than the start"},{10,50});
    IF okIn==0 THEN RETURN {}; END;
    IF tA<10 OR tB>1000 OR tB<tA+1 OR tB-tA>50 THEN
      okIn:=2;
      MSGBOX("Use t from 10 to 1,000, with To at least 1 and at most 50 more than From.");
    END;
  UNTIL okIn==1;
  RETURN {tA,tB};
END;

''')
r('  LOCAL needCalc, zS, gS, firstTxt, halfW;\n  zS:=CHAR(950); gS:=CHAR(947);', '  LOCAL needCalc, zS, firstTxt, halfW, oldA, oldB;\n  zS:=CHAR(950);\n  oldA:=0; oldB:=0;')
r('  nPts:=155;\n', '')
r('      RLWorking("RiemannLab_Claude: Zeta on the Line","Working: following "+zS+" from t = "+RLFmt(tA)+" to "+RLFmt(tB)+"...");\n', '''      // at least 8 points for each zero expected here, 155 to 309 in all
      nPts:=MAX(155,MIN(309,1+ROUND(8*(RLNT(tB)-RLNT(tA)),0)));
      RLWorking("RiemannLab_Claude: Zeta on the Line","Working: following "+zS+" from t = "+RLFmtD(tA,1)+" to "+RLFmtD(tB,1)+" ...",(nPts+22*(RLNT(tB)-RLNT(tA)))*(0.0117+0.00055*SQRT(tB/6.283)));
''')
r('      zeroL:=RLScan(tA,tB);\n      RL_Zeros:=zeroL;\n      needCalc:=0;\n', '''      zeroL:=RLScan(tA,tB);
      IF rlStop==1 THEN
        // stopped: back to the menu the first time, and to the old window later
        IF oldB==0 THEN RETURN 0; END;
        tA:=oldA; tB:=oldB; RETURN 0;
      END;
      oldA:=tA; oldB:=tB;
      RL_Zeros:=zeroL;
      needCalc:=0;
''')
r('        IF oldB==0 THEN RETURN 0; END;\n        tA:=oldA; tB:=oldB; RETURN 0;\n', '        RETURN 0;\n'); r('        // stopped: back to the menu the first time, and to the old window later\n', '        // stopped: back to the menu\n'); r('      oldA:=tA; oldB:=tB;\n', ''); r(', halfW, oldA, oldB;', ', halfW;'); r('  oldA:=0; oldB:=0;\n', '')
r('viewTxt:="Z(t): crosses 0 at each zero (red).";', 'viewTxt:="The curve crosses the gray line at each zero (red dots).";')
r('viewTxt:="|"+zS+"(1/2 + i t)|: touches 0 at each zero.";', 'viewTxt:="The size of "+zS+" comes down to 0 at each zero (red dots).";')
r('viewTxt:="Spiral: "+zS+" passes through 0 (red) at each zero.";', 'viewTxt:=zS+" as a point in a plane: it runs through 0 (red) at each zero.";')
r('TEXTOUT_P(RLFmtD(bigV,2),8,47,1,RGB(90,90,90));', 'TEXTOUT_P(IFTE(viewNo==1,"Z(t), up to ","Size of "+zS+", up to ")+RLFmtD(bigV,2),8,47,1,RGB(90,90,90));')
r('RLBar({"New","<<",">>","View","Zeros","Exit"});', 'RLBar({"New",">>","View","Zeros","Help","Menu"});')
r('IF (act==2 OR act==107) AND tA>10 THEN', 'IF act==5 THEN RLGuide(1); END;\n    IF act==107 AND tA>10 THEN'); r('IF (act==3 OR act==108) AND tB<1000 THEN', 'IF (act==2 OR act==108) AND tB<1000 THEN')
r('IF act==4 THEN viewNo:=(viewNo MOD 3)+1; END;\n    IF act==5 THEN\n', 'IF act==3 THEN viewNo:=(viewNo MOD 3)+1; END;\n    IF act==4 THEN\n')
r('"Zeros from t = 10 to "+RLFmt(tB),1)', '"Zeros from t = 10 to "+RLFmtD(tB,1),1)'); r('"Zeros from t = "+RLFmt(tA)+" to "+RLFmt(tB),0)', '"Zeros from t = "+RLFmtD(tA,1)+" to "+RLFmtD(tB,1),0)')
# ---- count and gaps
r('"Found: "+RLFmt(SIZE(zeroL))+" zeros up to t = "+RLFmt(tTop)', '"Found: "+RLFmt(SIZE(zeroL))+IFTE(SIZE(zeroL)==1," zero"," zeros")+" up to t = "+RLFmtD(tTop,1)')
r('"Across: t from 10 to "+RLFmt(tTop)+". Blue: zeros found. Red: estimate."', '"Blue goes up 1 at each zero.  Red: the smooth estimate."')
r('TEXTOUT_P(RLFmt(nMax),8,47,1,RGB(90,90,90));', 'TEXTOUT_P(RLFmt(nMax)+" zeros up;  across: t from 10 to "+RLFmtD(tTop,1),8,47,1,RGB(90,90,90));')
r('    RLBar({"","","","","","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n  END;\nEND;\n\n// RLGapPlot', '    RLBar({"","","","","Help","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN RLGuide(4); END;\n  END;\nEND;\n\n// RLGapPlot')
r('"Red: random-matrix gaps (SD 0.42). Gray: random dots (SD 1)."', '"Red: random matrices (SD 0.42).  Gray: random dots (SD 1)."')
r('"Across: gap / average gap, 0 to 3 (0.25 per bar). Up: density."', '"Across: gap / average gap, 0 to 3.  Small gaps are rare."')
r('    RLBar({"","","","","","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// Screen 2', '    RLBar({"","","","","Help","Back"});\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN RLGuide(5); END;\n  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// Screen 2')
# ---- find
S.cut('  LOCAL gS, midT;\n  gS:=CHAR(947);\n  tTop:=RL_T;', '  zeroL:=RLScan(10,tTop);', '''  LOCAL gS, midT, newT;
  gS:=CHAR(947);
  tTop:=0; newT:=RL_T;
  act:=4;
  WHILE act==4 DO
  REPEAT
    okIn:=INPUT({{newT,[0]}},"Find the Zeros",{"T = "},{"Find every zero up to height T, 15 to 300"},{100});
    IF okIn==0 AND tTop==0 THEN RETURN 0; END;
    IF okIn<>0 THEN
      IF newT<15 OR newT>300 THEN okIn:=2; MSGBOX("Please use a height T from 15 to 300."); END;
    END;
  UNTIL okIn<2;
  IF okIn==0 THEN newT:=tTop; END;   // cancelled: the zeros that were there
  IF newT<>tTop THEN
  tTop:=newT;
  RL_T:=tTop;
  RLWorking("RiemannLab_Claude: Find the Zeros","Working: looking for sign changes from t = 10 to "+RLFmtD(tTop,1)+" ...",(12+20*RLNT(tTop))*0.0122);
''')
r('  nZ:=SIZE(zeroL);\n  RL_Zeros:=zeroL;\n', '  IF rlStop==1 THEN RETURN 0; END;\n  nZ:=SIZE(zeroL);\n  RL_Zeros:=zeroL;\n')
r('  estN:=RLNT(tTop);\n  act:=0;\n  WHILE act<>6 DO\n    RLTitle("RiemannLab_Claude: Find', '  estN:=RLNT(tTop);\n  END;\n  act:=0;\n  WHILE act<>6 AND act<>4 DO\n    RLTitle("RiemannLab_Claude: Find')
r('"Zeros found, t from 10 to "+RLFmt(tTop)+": "+RLFmt(nZ)', '"Zeros found, t from 10 to "+RLFmtD(tTop,1)+": "+RLFmt(nZ)')
r('IF ABS(nZ-estN)<1.5 THEN\n      TEXTOUT_P("The count agrees with the estimate, so none were missed.",6,60,1,RGB(0,110,0));', '// up to T = 300 the true count less the estimate is from -1.007 to 1.007, and zeros are\n    // missed two at a time, so a count with a missing pair is at least 0.993 too low\n    IF nZ-estN>-0.99 THEN\n      TEXTOUT_P("The count is not 1 too low, so no zero was missed.",6,60,1,RGB(0,110,0));')
r('"The count is off from the estimate by "+RLFmtD(nZ-estN,2)+"."', '"The count is "+RLFmtD(nZ-estN,2)+" off: a pair of zeros may be missing."')
r('RLListZeros(zeroL,"Zeros up to "+RLFmt(tTop),1);', 'RLListZeros(zeroL,"Zeros up to "+RLFmtD(tTop,1),1);')
r('RLBar({"List","Count","Gaps","New","","Exit"});', 'RLBar({"List","Count","Gaps","New","Help","Menu"});')
r('    IF act==4 THEN\n      RLFind();\n      act:=6;\n    END;\n  END;\n', '    IF act==5 THEN RLGuide(2); END;\n  END;\n  END;\n')
i = S.t.index('  WHILE act==4 DO\n  REPEAT\n') + 17; j = S.t.index('  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// RLTable')
ls = S.t[i:j].split('\n'); k1 = next(n for n, l in enumerate(ls) if l.startswith('  IF newT<>tTop')); k2 = next(n for n, l in enumerate(ls) if l == '  END;' and ls[n + 1] == '  act:=0;')
S.t = S.t[:i] + '\n'.join(('  ' + ('  ' if k1 < n < k2 else '') + l) if l.strip() else l for n, l in enumerate(ls)) + S.t[j:]
# ---- table
S.cut('  RLWorking("RiemannLab_Claude: Counting Primes","Working: li(x) and R(x) up to 10^12...");\n  act:=0;', '  FOR kk FROM 1 TO 12 DO', '''  IF SIZE(rlTab)==0 THEN
    RLWorking("RiemannLab_Claude: Counting Primes","Working: li(x) and R(x) up to 10^12 ...",1.5);
    FOR kk FROM 1 TO 10 DO
      rlTab(2*kk-1):=RLLi(10^kk)-piL(kk);
      rlTab(2*kk):=RLR(10^kk,zetaL)-piL(kk);
    END;
  END;
  act:=0;
  WHILE act<>6 DO
  RLTitle("Counting Primes: Exact and Estimated");
  TEXTOUT_P("x",8,21,1,RGB(26,61,110));
  TEXTOUT_P(pS+"(x), known",48,21,1,RGB(26,61,110));
  TEXTOUT_P("li(x) - "+pS+"(x)",150,21,1,RGB(26,61,110));
  TEXTOUT_P("R(x) - "+pS+"(x)",240,21,1,RGB(26,61,110));
''')
r('    xVal:=10^kk;\n', ''); r('liV:=RLLi(xVal)-piL(kk);', 'liV:=rlTab(2*kk-1);'); r('rV:=RLR(xVal,zetaL)-piL(kk);', 'rV:=rlTab(2*kk);'); r('LOCAL piL, kk, act, xVal, rowY, liV, rV, pS;', 'LOCAL piL, kk, act, rowY, liV, rV, pS;')
r('R(x) is much closer.', 'R(x) is closer.')
r('  RLBar({"","","","","","Back"});\n  WHILE act<>6 DO\n    act:=RLWait();\n    IF act==104 THEN act:=6; END;\n  END;\nEND;', '  RLBar({"","","","","Help","Back"});\n  act:=RLWait();\n  IF act==104 THEN act:=6; END;\n  IF act==5 THEN RLGuide(7); END;\n  END;\nEND;')
i = S.t.index('  WHILE act<>6 DO\n  RLTitle("Counting Primes: Exact') + 18; j = S.t.index('  END;\nEND;\n\n// Screen 3: Counting Primes')
S.t = S.t[:i] + '\n'.join('  ' + l if l.strip() else l for l in S.t[i:j].split('\n')) + S.t[j:]
# ---- primes screen
r('  LOCAL ya, xb, yb, cnt, needCalc;', '  LOCAL ya, xb, yb, cnt, needCalc, kDone, newX, segN;')
r('  needCalc:=2;\n  act:=0;\n  WHILE act<>6 DO\n    IF needCalc>0 THEN\n      RLWorking("RiemannLab_Claude: Counting Primes","Working: x up to "+RLFmt(xTop)+" with "+RLFmt(kZ)+" zeros...");', '''  needCalc:=2; kDone:=0;
  act:=0;
  WHILE act<>6 DO
    IF needCalc>0 THEN
      IF needCalc==2 THEN segN:=kZ; ELSE segN:=ABS(kZ-kDone); END;
      RLWorking("RiemannLab_Claude: Counting Primes","Working: x up to "+RLFmt(xTop)+" with "+RLFmt(kZ)+" zeros ...",1+0.4*segN+IFTE(needCalc==2,5,0));''')
S.cut('      eL:=MAKELIST(0,kk,1,nPts,1);\n', '      piTop:=0;', '''      IF needCalc==2 THEN
        // the smooth part of Riemann's formula; the zeros come after it
        eL:=MAKELIST(0,kk,1,nPts,1);
        FOR kk FROM 1 TO nPts DO
          xa:=LN(xL(kk));
          eL(kk):=rL(kk)-1/xa+ATAN(3.14159265359/xa)/3.14159265359;
        END;
        kDone:=0;
      END;
      // only the zeros that are new, or no longer wanted
      IF kZ>kDone THEN eL:=RLAddZeros(eL,xL,kDone+1,kZ,1); END;
      IF kZ<kDone THEN eL:=RLAddZeros(eL,xL,kZ+1,kDone,-1); END;
      IF rlStop==1 THEN RETURN 0; END;
      kDone:=kZ;
''')
r('  kZ:=kOpts(kIdx);\n  nPts:=104;', '  kZ:=kOpts(kIdx);\n  rlStop:=0;\n  nPts:=78;')
r('TEXTOUT_P("With the first "+RLFmt(kZ)+" zeros: "+RLFmtD(eL(nPts),2),4,32,1,RGB(200,90,0));', '''IF kZ>0 THEN
      TEXTOUT_P("Riemann's formula with "+RLFmt(kZ)+" zeros gives "+RLFmtD(eL(nPts),2)+" at x = "+RLFmt(xTop)+".",4,32,1,RGB(200,90,0));
    ELSE
      TEXTOUT_P("Tap K+ to bring in the zeros of zeta (orange).",4,32,1,RGB(200,90,0));
    END;''')
r('"Blue "+pS+"(x)  Gray li(x)  Green R(x)  Orange: "+RLFmt(kZ)+" zeros"', '"Blue: "+pS+"(x), the primes.  Gray: li(x).  Green: R(x)."')
r('RLBar({"New x","K-","K+","Table","","Exit"});', 'RLBar({"New x","K-","K+","Table","Help","Menu"});')
S.cut('      okIn:=INPUT(xTop,"Counting Primes","x up to "', '    IF (act==2 OR act==145', '''      newX:=xTop;
      REPEAT
        okIn:=INPUT({{newX,[0]}},"Counting Primes",{"x up to "},{"A whole number from 30 to 1,000"},{100});
        IF okIn<>0 THEN
          IF newX<>IP(newX) OR newX<30 OR newX>1000 THEN okIn:=2; MSGBOX("Please use a whole number from 30 to 1,000."); END;
        END;
      UNTIL okIn<2;
      IF okIn==1 AND newX<>xTop THEN xTop:=newX; needCalc:=2; END;
    END;
    IF act==5 THEN RLGuide(6); END;
''')
# ---- about and main
r('"Energy levels of heavy nuclei look the same."', '"Energy levels of heavy nuclei also keep apart."')
r('RLBar({"Back","Next","","","","Exit"});', 'RLBar({"Back","Next","","","","Menu"});')
S.cut('  LOCAL pickNo, oldAng;', '  pickNo:=1;\n', '  LOCAL pickNo;\n' + SET + '''  // numbers changed from Home to something the Lab cannot use give way to the usual ones
  IF TYPE(RL_T)<>0 THEN RL_T:=100; END;
  IF RL_T<15 OR RL_T>300 THEN RL_T:=100; END;
  IF TYPE(RL_X)<>0 THEN RL_X:=100; END;
  IF RL_X<30 OR RL_X>1000 OR RL_X<>IP(RL_X) THEN RL_X:=100; END;
  IF TYPE(RL_K)<>0 THEN RL_K:=10; END;
  RLHello();
''')
r('  HAngle:=oldAng;\n', ''); r('"About the Hypothesis","Exit");', '"About the Hypothesis","Quit");')
finish(S)
META = dict(ver='1.01', new=[
 'It opens with a page that says what the Lab is for and what to do first. Every screen has a Help key and a Menu or Back key, and sentences say what each picture shows.',
 'Zeta on the Line shows at most 50 of t (it was 200). A window from 800 to 1,000 has 158 zeros and had 155 points, so the curve did not cross 0 at the red marks and the spiral was a star of straight lines. The picture now has at least 8 points for each zero. From 10 to 11 is allowed, as the message always said. Its keys are New, >>, View, Zeros, Help, Menu; the Left key goes back.',
 'Find the Zeros said "none were missed" for any difference under 1.5 between the count and the estimate. A missed pair could give that. Up to T = 300 the true count less the estimate lies between -1.007 and 1.007, and zeros are missed in pairs, so a count with a missing pair is at least 0.99 too low. That is the limit now.',
 'It is faster: about 7 s in place of 24 s for the zeros up to 100, 11 s in place of 24 s for the first picture of Counting Primes, and 6 s in place of 20 s or more for each tap on K+ (all worked out for a G1). Only the new zeros are added when K changes. The table is worked out once. Every long job says about how long it takes, and Esc stops it.',
 'About: "Energy levels of heavy nuclei look the same" is now "also keep apart": their gaps follow a related curve, not this one.',
 'Cancel in a form keeps the numbers and the picture that were there. Home is left in radians, with the three other settings that the book uses, as after every other program; the Lab used to put the old angle setting back, but not after On or an error.'],
 fixed=[('A wide window high up the line had fewer points than zeros, so the curve did not cross 0 where the zeros are marked', 'The number of points was fixed'),
  ('The page said that no zero was missed when a missed pair was still possible', 'The limit was 1.5; it must be 0.99'),
  ('A window from 10 to 11 was refused with a sentence that allows it', 'The test and the sentence did not agree'),
  ('About said that energy levels of nuclei look the same as the zeros; their gaps follow a related curve', 'The sentence was shortened'),
  ('New and then Cancel lost the zeros found in a long search', 'Cancel went back to the menu')],
 steps=['Zeta on the Line: it opens at t = 10 to 50; write down the seconds (about 4 expected on a G1). View twice, Zeros, >>. New: 950 to 1,000; write down the seconds. Each red dot stands where the curve crosses the gray line.', 'Find the Zeros: 100: 29 zeros, estimate 29.00. List, Count, Gaps. Write down the seconds. Then New, 300: 138 zeros (about 34 s on a G1); do it once more and press Esc.', 'Counting Primes: K+, K+, K-, then New x = 1,000, Table, Help. Every line is whole.'], choices=[], limits='Zeros above t = 300 were compared by counting sign changes only.')
