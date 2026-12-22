from fixkit import *
S = Src('EuclidLab_Claude', 'e6c783d'); r = S.r; P = 'EL'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say', '''// Version 1.02, 22 Dec 2026, Roger D. Metcalf and Claude:
//   an opening page, a help page for every screen, and a sentence under each picture;
//   the smallest pair that takes 1 step is 1 and 1 (the table said 2 and 1); the table
//     now goes to 57 steps, for F(59) = 956,722,026,041 also has 12 digits;
//   the About pages: only the last quotient of a Fibonacci pair is 2, not 1, and
//     1,000,000 and 1 make a million small squares, not a giant one;
//   the p-value is called a p-value, so that it is not taken for the proportion p;
//   Random Pairs starts at 30 pairs, so that its test and interval hold;
//   Every Pair takes a fifth of the time and Random Pairs two thirds, and Esc stops them;
//   Cancel in a form keeps the numbers and the picture that were there.
// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say''')
r('//   Step Through Euclid: whole numbers 1 to 999,999,999,999 (12 digits,\n//   all the Prime holds exactly). Random pairs: 10 to 5,000 pairs a run,', '//   Step Through Euclid: whole numbers 1 to 999,999,999,999 (12 digits,\n//   all the Prime holds exactly). Random pairs: 30 to 5,000 pairs a run,')
r('EXPORT EL_GCD:=21;', '// the names of the soft keys now on the screen\nLOCAL elKeys:={"","","","","",""};\n// the random pairs of the run: the proportion after each pair, how many took 1, 2, 3, ... steps, and the counts\nLOCAL elRunL:={}, elStepC:={}, elTot:=0, elCop:=0;\n\nEXPORT EL_GCD:=21;')
r('''// ELPTxt: "p = 0.8412", "p < 0.0001" or "p > 0.9999".
ELPTxt(pVal)
BEGIN
  IF pVal<0.0001 THEN RETURN "p < 0.0001"; END;
  IF pVal>0.9999 THEN RETURN "p > 0.9999"; END;
  RETURN "p = "+ELFmtD(pVal,4);
END;''', '''// ELPTxt: "p-value = 0.8412", "p-value < 0.0001" or "p-value > 0.9999". A p-value that
// would round to 0.0500 gets two more decimals, so that it can be told from 0.05.
ELPTxt(pVal)
BEGIN
  IF pVal<0.0001 THEN RETURN "p-value < 0.0001"; END;
  IF pVal>0.9999 THEN RETURN "p-value > 0.9999"; END;
  IF ROUND(pVal,4)==0.05 THEN RETURN "p-value = "+ELFmtD(pVal,6); END;
  RETURN "p-value = "+ELFmtD(pVal,4);
END;''')
r('F(1) to F(57) as a list.\n// F(57) = 365,435,296,162 is the largest that fits in 12 digits.', 'F(1) to F(59) as a list.\n// F(59) = 956,722,026,041 is the largest that fits in 12 digits.')
r('FOR kk FROM 3 TO 57 DO', 'FOR kk FROM 3 TO 59 DO')
S.cut('// ELBar: draws six touch keys', '// ELColor: one of six', WAIT % {'P': P, 'k': 'el'} + hello(P, 'EuclidLab: the Oldest Algorithm', [
 (30, 'k', 'The gcd (greatest common divisor) of two whole numbers is'), (44, 'k', 'the largest number that divides both: gcd(12, 18) = 6.'),
 (66, 'b', "Euclid's way to find it is about 2,300 years old: divide,"), (80, 'b', 'keep the remainder, and repeat until it is 0.'),
 (102, 'k', 'Two numbers with gcd 1 are called coprime.  Pick two'), (116, 'k', 'numbers at random: the probability that they are coprime'), (130, 'k', 'is 6/pi^2, about 0.61.  This Lab lets you see why pi is there.'),
 (156, 'r', 'What to do: tap Start, then pick Step Through Euclid.'), (170, 'r', 'On every screen, Help explains what you are looking at.'), (184, 'r', 'Menu brings you back to the list of screens.')], 'EuclidLab version 1.02') + guide(P, [
 ['Step Through Euclid', 'What you see: the larger number a is divided by the smaller', 'number b. a = q x b + r: q is the quotient, r the remainder.', 'Then b is divided by r, and so on. The last divisor is the gcd.', '',
  'Steps: the divisions. Tap it again for the next page.', 'Squares: the same steps as a picture. A rectangle a by b is', 'cut into the largest squares that fit, then the rest again.', 'Facts: the gcd, the least common multiple (lcm), and the',
  'numbers x and y with a(x) + b(y) = gcd (Bezout).', "Lame's bound: there are never more steps than 5 times the", 'digits of b. New: other numbers, of up to 12 digits, the', 'most that the calculator holds exactly.'],
 ['Worst Case', 'What you see: for each number of steps k, the smallest pair', 'of numbers that needs so many. From 2 steps on they are', 'neighbors in the Fibonacci numbers 1, 1, 2, 3, 5, 8, 13, ...,',
  'where each is the sum of the two before it.', '', 'Table: Back and Next turn the page. 57 steps is the most', 'that numbers of 12 digits can take.', "5 x d is Lame's bound: 5 times the digits of b.",
  'Chart: each blue dot is one pair of the table. Across is', 'LOG(b), about how many digits b has. Up is the number of', 'steps. No dot is above the red line.'],
 ['Random Pairs', 'What you see: pairs of numbers drawn at random. The Lab', 'counts how many are coprime (gcd 1).', '', 'Chart: the proportion so far. The gray lines hold 95% of',
  'such proportions, at each number of pairs.', 'Test: is the proportion far from 6/pi^2 (H0)? A p-value', 'below 0.05 says so. The 95% interval is p-hat +/- 1.96 SE.', 'Steps: how many divisions the pairs took.',
  'More: draw as many pairs again, up to 10,000.', 'At least 30 pairs, or the test and the interval would be', 'rough. For other numbers: Menu, then this screen again.'],
 ['Every Pair up to N', 'What you see: a square of N rows and N columns. The cell in', 'row i and column j is dark when i and j are coprime, which', 'means that no prime number divides both.', '',
  'Look for the pale lines: row 30 is pale at every multiple', 'of 2, of 3 and of 5, because 30 = 2 x 3 x 5.', '', 'This is a count of all pairs, not a sample, so there is no', 'interval and no test. As N grows, the proportion gets close',
  'to 6/pi^2 = 0.6079.', 'New: another N, up to 180, the most dots that fit.']]))
# ---- screen 1
r('  LOCAL eqTxt, bzTxt, perPg, firstK, lastK;\n  numA:=1071; numB:=462;\n  act:=5;\n  WHILE act==5 DO\n    okIn:=INPUT({numA,numB},"Step Through Euclid",{"a: ","b: "},{"A whole number, 1 to 999,999,999,999","A whole number, 1 to 999,999,999,999"},{1071,462});\n    IF okIn==0 THEN RETURN 0; END;\n'
  '    IF numA<>IP(numA) OR numB<>IP(numB) OR numA<1 OR numB<1 OR numA>999999999999 OR numB>999999999999 THEN\n      MSGBOX("Use two whole numbers from 1 to 999,999,999,999.");\n      RETURN 0;\n    END;\n    swapped:=0;\n',
  '''  LOCAL eqTxt, bzTxt, perPg, firstK, lastK, newA, newB;
  numA:=0; numB:=0;
  newA:=1071; newB:=462;
  act:=4;
  WHILE act==4 DO
    REPEAT
      okIn:=INPUT({{newA,[0]},{newB,[0]}},"Step Through Euclid",{"a = ","b = "},{"A whole number, 1 to 999,999,999,999","A whole number, 1 to 999,999,999,999"},{1071,462});
      IF okIn==0 AND numA==0 THEN RETURN 0; END;
      IF okIn<>0 THEN
        IF newA<>IP(newA) OR newB<>IP(newB) OR newA<1 OR newB<1 OR newA>999999999999 OR newB>999999999999 THEN
          okIn:=2;
          MSGBOX("Use two whole numbers from 1 to 999,999,999,999.");
        END;
      END;
    UNTIL okIn<2;
    IF okIn==0 THEN newA:=numA; newB:=numB; END;   // cancelled: the pair that was there
    numA:=newA; numB:=newB;
    swapped:=0;
''')
r('    WHILE act<>5 AND act<>6 DO\n      ELTitle("Step Through Euclid");', '    WHILE act<>4 AND act<>6 DO\n      ELTitle("Step Through Euclid");')
r('Page "+ELFmt(pgNo)+" of "+ELFmt(nPg)+". More shows the next page."', 'Page "+ELFmt(pgNo)+" of "+ELFmt(nPg)+". Tap Steps for the next page."')
r('sc:=MIN(300/numA,166/numB);', 'sc:=MIN(300/numA,156/numB);')
r('TEXTOUT_P("One color for each step. The smallest squares are",4,196,1,RGB(60,60,60));', 'TEXTOUT_P("One color for each step. The smallest squares are",4,195,1,RGB(60,60,60));')
r('''          TEXTOUT_P("Smallest pair needing "+ELFmt(nS)+" steps: "+ELFmt(fibL(nS+2))+" and "+ELFmt(fibL(nS+1)),4,126,1,RGB(0,0,0));
          TEXTOUT_P("(Fibonacci numbers: they are the worst case.)",4,137,1,RGB(110,110,110));''', '''          IF nS==1 THEN
            TEXTOUT_P("Smallest pair needing 1 step: 1 and 1",4,126,1,RGB(0,0,0));
          ELSE
            TEXTOUT_P("Smallest pair needing "+ELFmt(nS)+" steps (Fibonacci numbers):",4,126,1,RGB(0,0,0));
            TEXTOUT_P(ELFmt(fibL(nS+2))+" and "+ELFmt(fibL(nS+1)),14,138,1,RGB(0,0,0));
          END;''')
r('IF nS<=55 THEN', 'IF nS<=57 THEN')
r('''      ELBar({"Steps","Squares","Facts","More","New","Exit"});
      act:=ELWait();
      IF act==104 THEN act:=6; END;
      IF act>=1 AND act<=3 THEN viewNo:=act; END;
      IF act==4 OR act==108 THEN
        viewNo:=1;
        pgNo:=pgNo+1;
        IF pgNo>nPg THEN pgNo:=1; END;
      END;
''', '''      ELBar({"Steps","Squares","Facts","New","Help","Menu"});
      act:=ELWait();
      IF act==104 THEN act:=6; END;
      IF act==5 THEN ELGuide(1); END;
      IF (act==1 OR act==108) AND viewNo==1 THEN
        pgNo:=pgNo+1;
        IF pgNo>nPg THEN pgNo:=1; END;
      END;
      IF act>=1 AND act<=3 THEN viewNo:=act; END;
''')
r('    // act is 5 (New: ask again) or 6 (Exit)', '    // act is 4 (New: ask again) or 6 (Menu)')
r('at most 5 x "+ELFmt(nDig)+" digits of b = "+ELFmt(5*nDig)+" steps"', 'at most 5 x (digits of b) = 5 x "+ELFmt(nDig)+" = "+ELFmt(5*nDig)+" steps"')
r('      IF nS==1 THEN headTxt:=headTxt+" step"; ELSE headTxt:=headTxt+" steps"; END;', '      IF DIM(headTxt)>50 THEN headTxt:="gcd(a, b) = "+ELFmt(gVal)+" in "+ELFmt(nS); END;\n      IF nS==1 THEN headTxt:=headTxt+" step"; ELSE headTxt:=headTxt+" steps"; END;')
# ---- screen 2
r('''// The smallest pair that needs k division steps is F(k+2) and F(k+1),
// two consecutive Fibonacci numbers: every quotient is 1, so the
// numbers shrink as slowly as possible.''', '''// From k = 2 on, the smallest pair that needs k division steps is F(k+2) and
// F(k+1), two consecutive Fibonacci numbers: every quotient is 1 but the last,
// which is 2, so the numbers shrink as slowly as possible. (1 and 1 need 1 step.)''')
r('perPg:=11; nPg:=5;', 'perPg:=11; nPg:=6;')
r('"The smallest pair (a, b) needing k steps:"', '"The smallest pair (a, b) that needs k steps:"')
r('TEXTOUT_P("Steps",4,34,1,RGB(26,61,110));', 'TEXTOUT_P("k",12,34,1,RGB(26,61,110));')
r('TEXTOUT_P("a = F(k+2)",40,34', 'TEXTOUT_P("a",40,34'); r('TEXTOUT_P("b = F(k+1)",134,34', 'TEXTOUT_P("b",134,34'); r('TEXTOUT_P("Digits",230', 'TEXTOUT_P("d, digits of b",214')
r('TEXTOUT_P("5 x d",276,34', 'TEXTOUT_P("5 x d",286,34'); r('TEXTOUT_P(ELFmt(5*nDig),284,rowY', 'TEXTOUT_P(ELFmt(5*nDig),290,rowY')
r('lastK:=pgNo*perPg;\n      FOR', 'lastK:=MIN(57,pgNo*perPg);\n      FOR')
r('TEXTOUT_P(ELFmt(fibL(kk+2)),40,rowY', 'TEXTOUT_P(IFTE(kk==1,"1",ELFmt(fibL(kk+2))),40,rowY')
r('"Page "+ELFmt(pgNo)+" of 5. Steps never pass 5 x d (Lame)."', '"Page "+ELFmt(pgNo)+" of 6. The steps k never pass 5 x d (Lame, 1844)."')
r('TEXTOUT_P("Blue: Fibonacci pairs   Red: Lame\'s bound, 5 x digits",4,20', 'TEXTOUT_P("Blue: the pairs of the table.  Red: Lame\'s bound, 5 x digits.",4,20')
r('TEXTOUT_P(ELFmt(dd),xa-3,199,1', 'TEXTOUT_P(ELFmt(dd),xa-IFTE(dd>9,8,3),199,1')
r('FOR kk FROM 1 TO 55 DO\n        xa:=IP(30+LOG', 'FOR kk FROM 1 TO 57 DO\n        xa:=IP(30+LOG')
r('RECT_P(30,36,312,196,RGB(160,160,160),RGB(248,248,248));\n      FOR dd', 'RECT_P(30,36,312,196,RGB(160,160,160),RGB(248,248,248));\n      TEXTOUT_P("No dot is above the red line: the steps never pass it.",70,180,1,RGB(26,61,110));\n      FOR dd')
r('    ELBar({"Table","Chart","Back","Next","","Exit"});\n    act:=ELWait();\n    IF act==104 THEN act:=6; END;', '    ELBar({"Table","Chart","Back","Next","Help","Menu"});\n    act:=ELWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN ELGuide(2); END;')
# ---- screen 3
r('  LOCAL topC, bw, nAdd, goNew;\n  LOCAL decTxt, nDig, ySc, gg;', '  LOCAL topC, bw, nAdd;\n  LOCAL decTxt, nDig, ySc, gg;')
S.cut('  goNew:=1;\n  act:=0;\n  WHILE goNew==1 DO', '    nTot:=0; nCop:=0; runL:={};', '''  act:=0;
  REPEAT
    okIn:=INPUT({{nPairs,[0]},{maxM,[0]}},"Random Pairs: Coprime?",{"Pairs: ","Largest: "},{"How many pairs, 30 to 5,000","Numbers are drawn from 1 to this, 10 to 1,000,000,000"},{1000,1000000});
    IF okIn==0 THEN RETURN 0; END;
    IF nPairs<>IP(nPairs) OR maxM<>IP(maxM) OR nPairs<30 OR nPairs>5000 OR maxM<10 OR maxM>1000000000 THEN
      okIn:=2;
      MSGBOX("Use 30 to 5,000 pairs, and a largest number from 10 to 1,000,000,000. Both must be whole numbers.");
    END;
  UNTIL okIn==1;
''')
r('''    nAdd:=nPairs;
    act:=0;
    WHILE act<>5 AND act<>6 DO''', '''    nAdd:=nPairs; viewNo:=1;
    WHILE act<>6 DO''')
S.cut('        TEXTOUT_P("Working: drawing "', '        // the numbers for every view', '''        TEXTOUT_P("Working: "+ELFmt(nAdd)+" random pairs ...",8,100,2,RGB(0,0,0));
        TEXTOUT_P("About "+ELFmt(MAX(1,ROUND(nAdd*(0.0027+0.0008*LOG(maxM)),0)))+" s on a G1, less on a G2.  Esc stops.",8,122,1,RGB(110,110,110));
        ELDraw(nAdd,maxM);
        nTot:=elTot; nCop:=elCop; runL:=elRunL; stepC:=elStepC;
        nAdd:=0;
        sumS:=0; sumS2:=0; maxS:=1;
        FOR kk FROM 1 TO 60 DO
          IF stepC(kk)>0 THEN sumS:=sumS+kk*stepC(kk); sumS2:=sumS2+kk*kk*stepC(kk); maxS:=kk; END;
        END;
''')
r('        IF act==0 THEN viewNo:=1; END;\n', '')
r('"  Target 60.79%  pi est. "', '"  6/pi^2 is 60.79%.  pi: about "') if '"  Target 60.79%  pi est. "' in S.t else r('%)  Target 60.79%  pi est. "', '%).  6/pi^2 = 60.79%.  pi: about "')
r('TEXTOUT_P("Left: pair 1.  Right: pair "+ELFmt(nTot)+".",4,209,1,RGB(110,110,110));', 'TEXTOUT_P(IFTE(maxM<1000,"Numbers this small: blue ends near the red line, not on it.","With more pairs, blue should come close to red.  Right end: "+ELFmt(nTot)),4,209,1,RGB(26,61,110));')
r('"p-hat = "+ELFmt(nCop)+" / "+ELFmt(nTot)+" = "+ELFmtD(pHat,4)', '"p-hat = "+ELFmt(nCop)+" / "+ELFmt(nTot)+" = "+ELFmtD(pHat,5)')
r('"95% CI for p: "+ELFmtD(loP,4)+" to "+ELFmtD(hiP,4)', '"95% interval for p: "+ELFmtD(loP,5)+" to "+ELFmtD(hiP,5)')
r('"pi estimate = SQRT(6 / p-hat) = "+ELFmtD(piHat,4)', '"pi estimate = SQRT(6 / p-hat) = "+ELFmtD(piHat,3)')
r('"95% CI for pi: "+ELFmtD(piLo,3)+" to "+ELFmtD(piHi,3)+"   (pi = 3.1416)"', '"95% interval for pi: "+ELFmtD(piLo,3)+" to "+IFTE(loP>0,ELFmtD(piHi,3),"no upper end")+"   (pi = 3.142)"')
r('"H0: p = 6/pi^2 = 0.6079   Ha: p is not 0.6079"', '"H0: p = 6/pi^2 = 0.60793    Ha: p is not 6/pi^2"')
r('decTxt:="p < 0.05: reject H0.";', 'decTxt:="p-value below 0.05: reject H0.";'); r('decTxt:="p >= 0.05: do not reject H0.";', 'decTxt:="p-value not below 0.05: do not reject H0.";')
r('"The CI width shrinks like 1/SQRT(n): 4 times",4,176', '"The width shrinks like 1/SQRT(n): 4 times as many",4,176'); r('"as many pairs makes it half as wide.",4,187', '"pairs make the interval half as wide.",4,187')
r('"Each extra digit in M adds about 1.94 steps to",4,197', '"Each extra digit in the largest number adds about 1.94",4,197'); r('"the mean. Lame\'s bound here: "+ELFmt(5*nDig)+" steps."', '"steps to the mean.  Lame\'s bound here: "+ELFmt(5*nDig)+" steps."')
S.cut('      ELBar({"Chart","Test","Steps","More","New","Exit"});', '  RETURN pHat;', '''      ELBar({"Chart","Test","Steps","More","Help","Menu"});
      act:=ELWait();
      IF act==104 THEN act:=6; END;
      IF act==5 THEN ELGuide(3); END;
      IF act>=1 AND act<=3 THEN viewNo:=act; END;
      IF act==107 THEN viewNo:=MAX(1,viewNo-1); END;
      IF act==108 THEN viewNo:=MIN(3,viewNo+1); END;
      IF act==4 THEN
        IF nTot+nPairs>10000 THEN
          MSGBOX("10,000 pairs is the most that a list holds. To start again, tap Menu and pick Random Pairs.");
        ELSE
          nAdd:=nPairs;
        END;
      END;
    END;
''')
r('    sumS:=0; sumS2:=0; maxS:=0;\n', '')
r('// Screen 3: Random Pairs: Coprime?\n', """// ELDraw: draws nAdd more random pairs from 1 to maxM, and adds them to elRunL,
// elStepC, elTot and elCop. Esc stops it once there are 30 pairs.
ELDraw(nAdd, maxM)
BEGIN
  LOCAL kk, wa, wb, tmp, ns;
  FOR kk FROM 1 TO nAdd DO
    wa:=RANDINT(1,maxM);
    wb:=RANDINT(1,maxM);
    IF wa<wb THEN tmp:=wa; wa:=wb; wb:=tmp; END;
    ns:=0;
    // two divisions a turn
    REPEAT
      wa:=wa MOD wb;
      IF wa==0 THEN
        ns:=ns+1; wa:=wb; wb:=0;
      ELSE
        wb:=wb MOD wa; ns:=ns+2;
      END;
    UNTIL wb==0;
    elTot:=elTot+1;
    IF wa==1 THEN elCop:=elCop+1; END;
    elRunL(elTot):=elCop/elTot;
    elStepC(ns):=elStepC(ns)+1;
    IF (kk MOD 50)==0 AND elTot>=30 THEN IF GETKEY==4 THEN RETURN 0; END; END;
  END;
  RETURN 1;
END;

// ---------------------------------------------------------------
// Screen 3: Random Pairs: Coprime?
""")
r('    nTot:=0; nCop:=0; runL:={};\n    stepC:=MAKELIST(0,kk,1,60,1);\n', '    elTot:=0; elCop:=0; elRunL:={}; elStepC:=MAKELIST(0,kk,1,60,1);\n')
# ---- screen 4
S.cut('// Runs Euclid\'s algorithm on all N x N pairs', 'ELGrid()', '''// ELCount: draws the grid and returns the number of coprime pairs, or 0 when Esc stops it.
// Counts the coprime pairs (i, j) among all N x N exactly. Two numbers are
// coprime when no prime divides both, so for row i only the primes of i are
// tried: a number up to 180 has three different ones at most. Dark cells are
// coprime pairs; each cell above the diagonal is copied below it.
ELCount(nMax, cs, dark)
BEGIN
  LOCAL ii, jj, wa, pr, nCop, xa, ya;
  LOCAL pA, pB, pC;
  // 1 and 1 is the only coprime pair on the diagonal
  RECT_P(10,34,9+cs,33+cs,dark,dark);
  nCop:=1;
  FOR ii FROM 1 TO nMax DO
    IF GETKEY==4 THEN RETURN 0; END;
    // the primes of ii; 1000 stands for "none", and divides nothing here
    pA:=1000; pB:=1000; pC:=1000; wa:=ii; pr:=2;
    WHILE wa>1 DO
      IF pr*pr>wa THEN pr:=wa; END;
      IF (wa MOD pr)==0 THEN
        pC:=pB; pB:=pA; pA:=pr;
        REPEAT wa:=wa/pr; UNTIL (wa MOD pr)<>0;
      END;
      pr:=pr+1;
    END;
    ya:=34+(ii-1)*cs; xa:=10+(ii-1)*cs;
    FOR jj FROM ii+1 TO nMax DO
      IF (jj MOD pA)<>0 AND (jj MOD pB)<>0 AND (jj MOD pC)<>0 THEN
        nCop:=nCop+2;
        // cell (row ii, column jj) and its mirror (row jj, column ii)
        IF cs==1 THEN
          PIXON_P(9+jj,ya,dark);
          PIXON_P(xa,33+jj,dark);
        ELSE
          RECT_P(10+(jj-1)*cs,ya,9+jj*cs,ya+cs-1,dark,dark);
          RECT_P(xa,34+(jj-1)*cs,xa+cs-1,33+jj*cs,dark,dark);
        END;
      END;
    END;
  END;
  RETURN nCop;
END;

''')
S.cut('  LOCAL nMax, okIn, cs, ii, jj, wa, wb, rr;', '    shareV:=nCop/(nMax*nMax);', '''  LOCAL nMax, okIn, cs, newN;
  LOCAL nCop, xa, shareV, act;
  LOCAL dark, pale, piEst;
  nMax:=0; newN:=90;
  act:=1;
  WHILE act==1 DO
    REPEAT
      okIn:=INPUT({{newN,[0]}},"Every Pair up to N",{"N = "},{"A whole number from 2 to 180"},{90});
      IF okIn==0 AND nMax==0 THEN RETURN 0; END;
      IF okIn<>0 THEN
        IF newN<>IP(newN) OR newN<2 OR newN>180 THEN okIn:=2; MSGBOX("Use a whole number N from 2 to 180."); END;
      END;
    UNTIL okIn<2;
    IF okIn==0 THEN newN:=nMax; END;   // cancelled: the N that was there
    nMax:=newN;
    cs:=MAX(1,IP(180/nMax));
    dark:=RGB(26,61,110); pale:=RGB(225,232,242);
    ELTitle("Every Pair up to N: working...");
    TEXTOUT_P("About "+ELFmt(MAX(1,ROUND(nMax*nMax/2300,0)))+" s on a G1.  Esc stops.",10,20,1,RGB(110,110,110));
    RECT_P(10,34,9+nMax*cs,33+nMax*cs,pale,pale);
    nCop:=ELCount(nMax,cs,dark);
    IF nCop==0 THEN RETURN 0; END;
    // a copy of the picture, for the way back from the help page
    DIMGROB_P(G1,320,240);
    BLIT_P(G1,0,0,G0);
''')
S.cut('    RECT_P(0,0,319,17,RGB(26,61,110),RGB(26,61,110));\n    TEXTOUT_P("Every Pair up to N",4,2,2', '  RETURN EL_GridShare;', '''    act:=0;
    WHILE act<>1 AND act<>6 DO
      BLIT_P(G0,0,0,G1);
      RECT_P(0,0,319,33,RGB(255,255,255),RGB(255,255,255));
      RECT_P(0,0,319,17,RGB(26,61,110),RGB(26,61,110));
      TEXTOUT_P("Every Pair up to N",4,2,2,RGB(255,255,255));
      TEXTOUT_P("Row i, column j:",10,20,1,RGB(60,60,60));
      TEXTOUT_P("dark if gcd(i, j) = 1",96,20,1,RGB(26,61,110));
      xa:=MAX(196,20+nMax*cs);
      TEXTOUT_P("N = "+ELFmt(nMax),xa,40,2,RGB(0,0,0));
      TEXTOUT_P("Pairs: "+ELFmt(nMax*nMax),xa,62,1,RGB(0,0,0));
      TEXTOUT_P("Coprime: "+ELFmt(nCop),xa,76,1,RGB(26,61,110));
      TEXTOUT_P("Proportion: "+ELFmtD(shareV,4),xa,94,1,RGB(26,61,110));
      TEXTOUT_P("6/pi^2 = 0.6079",xa,108,1,RGB(190,0,0));
      TEXTOUT_P("SQRT(6 x Pairs /",xa,128,1,RGB(0,0,0));
      TEXTOUT_P("Coprime) = "+ELFmtD(piEst,4),xa,141,1,RGB(190,0,0));
      TEXTOUT_P("pi = 3.1416",xa,154,1,RGB(190,0,0));
      TEXTOUT_P("An exact count,",xa,176,1,RGB(110,110,110));
      TEXTOUT_P("not a sample.",xa,189,1,RGB(110,110,110));
      ELBar({"New","","","","Help","Menu"});
      act:=ELWait();
      IF act==104 THEN act:=6; END;
      IF act==5 THEN ELGuide(4); END;
    END;
  END;
''')
# ---- about
r('"the gcd is the largest square tile that fits."', '"the gcd is the largest tile that covers it all."')
r('"3, 5, 8, 13, ..., where every quotient is 1",\n    "and the numbers shrink as slowly as they can.",', '"3, 5, 8, 13, .... Each quotient is 1 (only the",\n    "last is 2), so the numbers shrink slowly.",')
r('"sequence: 9 steps, every quotient 1.",\n    "Try 1,000,000 and 1: 1 step, 1 giant square.",', '"sequence: 9 steps, and 8 quotients of 1.",\n    "1,000,000 and 1: 1 step, a million squares.",')
r('ELBar({"Back","Next","","","","Exit"});', 'ELBar({"Back","Next","","","","Menu"});')
r('  LOCAL pickNo;\n  pickNo:=1;', '  LOCAL pickNo;\n' + SET + '  ELHello();\n  pickNo:=1;')
r('"About Euclid\'s Algorithm","Exit");', '"About Euclid\'s Algorithm","Quit");')
r('  LOCAL kk, wa, wb, rr, tmp, ns, viewNo, act;\n  LOCAL pHat', '  LOCAL kk, viewNo, act;\n  LOCAL pHat')
i = S.t.index('  UNTIL okIn==1;\n    elTot') + 18; j = S.t.index('  RETURN pHat;')
S.t = S.t[:i] + '\n'.join(l[2:] if l.startswith('    ') else l for l in S.t[i:j].split('\n')) + S.t[j:]
finish(S)

META = dict(ver='1.02', new=[
 'It opens with a page that says what the Lab is for and what to do first. Every working screen has a Help key and a Menu key, and a sentence under each picture says what it shows.',
 'Step Through Euclid and Worst Case: the smallest pair that takes 1 step is 1 and 1 (they said 2 and 1). The table goes to k = 57, because F(59) = 956,722,026,041 also has 12 digits; it stopped at 55, and this file called F(57) the largest.',
 'About: "9 steps, every quotient 1" for 89 and 55 is now "9 steps, and 8 quotients of 1" (the last is 2). 1,000,000 and 1 make a million squares, not one giant square.',
 'Random Pairs takes 30 to 5,000 pairs (it was 10 to 5,000): with 30, at least 10 pairs of each kind are expected, so the z test and the interval hold. The p-value is called "p-value", so that it is not read as the proportion p. The proportion has five decimals and pi three, so that SQRT(6 / p-hat) can be checked by hand.',
 'Random Pairs has the keys Chart, Test, Steps, More, Help, Menu. For other numbers: Menu, then the screen again. Step Through Euclid has Steps, Squares, Facts, New, Help, Menu; tap Steps again for the next page.',
 'Every Pair up to N uses the prime factors of each row in place of Euclid for each pair: two numbers are coprime when no prime divides both. The counts are the same; N = 100 takes 26,000 statements, not 117,000 (about 5 s on a G1, not 20 s). It opens with N = 90, whose cells are 2 dots wide. Esc stops it, and stops Random Pairs.',
 'Cancel in a form, or a number that is not allowed, keeps the picture and the numbers that were there. A key pressed while the Lab works no longer closes the next screen.'],
 fixed=[('The smallest pair of numbers that needs 1 step was given as 2 and 1; it is 1 and 1', 'The rule with Fibonacci numbers starts at 2 steps'),
  ('About said that every quotient of 89 and 55 is 1; the last one is 2', 'The rule was shortened'), ('About said that 1,000,000 and 1 make one giant square; they make a million small ones', 'The picture was not worked out'),
  ('The table of worst cases stopped at 55 steps; numbers of 12 digits can take 57', 'F(57) was taken for the last Fibonacci number with 12 digits; it is F(59)'),
  ('With 10 pairs the interval for pi could end at 0.000', 'A lower limit below 0 was set to 0; at least 30 pairs are drawn now'),
  ('The letter p stood for the proportion and for the p-value on one page', 'Both are usual names'),
  ('The second of the two numbers on the Facts page ran off the screen for long numbers', 'The line was made for short ones')],
 steps=['Step Through Euclid: 1071 and 462, then Steps, Squares, Facts, Help. Then New: 999999999999 and 999999999999; the top line is whole.', 'New: 956722026041 and 591286729879: 57 steps on 6 pages; tap Steps to turn the page. On Facts the line with the smallest pair is whole.', 'New: 89 and 55, Squares: the picture does not touch the words below it.',
  'Worst Case: page 6 ends with k = 57. Chart: the 12 at the right end is whole.', 'Random Pairs: 1,000 and 1,000,000; write down the seconds (about 8 s expected on a G1). Then Test and Steps. Then 5,000 pairs: press Esc before it ends; the page counts the pairs drawn so far.', 'Every Pair: 90, then Help and Back: the picture is still there. 180: write down the seconds.'],
 choices=[], limits='')
