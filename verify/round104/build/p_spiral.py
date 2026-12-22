from common import *
def speed(k0,k1):
    t=T(rd('PrimeSpiral',k0))
    t.r('EXPORT PS_Sims:={};','''EXPORT PS_Sims:={};
EXPORT PS_Lit:={};
EXPORT PS_LitKey:={0,0,0};''')
    t.r('//   PS_Sims    the chi-square of each random spiral, as a list','''//   PS_Sims    the chi-square of each random spiral, as a list
//   PS_Lit     the lit numbers of the last spiral, in order (PS_LitKey says
//              which one it was: start, side, and real or random)''')
    t.r('''//   Lists on the Prime hold at most 10,000 items, so the spiral is sieved
//   in blocks of 5,000 numbers.''','''//   Lists on the Prime hold at most 10,000 items, so the spiral is sieved
//   in blocks of 4,725 odd numbers.''')
    t.func('PSBasePrimes','''PSBasePrimes(limV)
BEGIN
  LOCAL flagL, kk, mm;
  IF limV<2 THEN RETURN {}; END;
  // item k is k itself, or 0 once k is crossed out
  flagL:=MAKELIST(kk,kk,1,limV,1);
  flagL(1):=0;
  FOR kk FROM 2 TO IP(SQRT(limV)) DO
    IF flagL(kk)>0 THEN
      FOR mm FROM kk*kk TO limV STEP kk DO flagL(mm):=0; END;
    END;
  END;
  RETURN PSNonZero(SORT(flagL));
END;''')
    t.r('''// PSBasePrimes: every prime up to limV''','''// PSNonZero: the part of a sorted list after its zeros ({} when all are 0).
PSNonZero(sortL)
BEGIN
  LOCAL i1, i2, ixM;
  i2:=SIZE(sortL);
  IF i2==0 THEN RETURN {}; END;
  IF sortL(i2)==0 THEN RETURN {}; END;
  i1:=0;
  WHILE i2-i1>1 DO
    ixM:=IP((i1+i2)/2);
    IF sortL(ixM)>0 THEN i2:=ixM; ELSE i1:=ixM; END;
  END;
  RETURN SUB(sortL,i2,SIZE(sortL));
END;

// PSBasePrimes: every prime up to limV''')
    # block sieve -> list of primes
    i=t.t.index('// PSBlock: a sieve for'); j=t.t.index('// PSIsPrimeB:')
    t.t=t.t[:i]+'''// PSPrimeList: every prime from lowV to highV, in order, by a sieve of the
// odd numbers in blocks of 4,725.  4,725 is a multiple of 3 x 5 x 7, so the
// multiples of 3, 5, and 7 fall in the same places in every block: they are
// crossed out once and the pattern is used again.
PSPrimeList(lowV, highV)
BEGIN
  LOCAL baseL, outL, oddL, patL, flagL, segLen, lowO, nIn;
  LOCAL kk, pp, mm, ix;
  outL:={};
  IF lowV<=2 AND highV>=2 THEN outL:={2}; END;
  baseL:=PSBasePrimes(IP(SQRT(highV))+1);
  segLen:=4725;
  lowO:=lowV+1-(lowV MOD 2);
  // item k of a block stands for the odd number lowO + oddL(k)
  oddL:=MAKELIST(2*kk-2,kk,1,segLen,1);
  patL:=MAKELIST(1,kk,1,segLen,1);
  FOR pp FROM 3 TO 7 STEP 2 DO
    mm:=CEILING(lowO/pp)*pp;
    IF (mm MOD 2)==0 THEN mm:=mm+pp; END;
    FOR ix FROM (mm-lowO)/2+1 TO segLen STEP pp DO patL(ix):=0; END;
  END;
  WHILE lowO<=highV DO
    nIn:=MIN(segLen,IP((highV-lowO)/2)+1);
    flagL:=patL;
    IF lowO<=7 THEN
      // 3, 5, and 7 are primes themselves, and 1 is not
      FOR pp FROM MAX(3,lowO) TO MIN(7,highV) STEP 2 DO flagL((pp-lowO)/2+1):=1; END;
      IF lowO==1 THEN flagL(1):=0; END;
    END;
    FOR kk FROM 5 TO SIZE(baseL) DO
      pp:=baseL(kk);
      mm:=MAX(pp,CEILING(lowO/pp))*pp;
      IF (mm MOD 2)==0 THEN mm:=mm+pp; END;
      FOR ix FROM (mm-lowO)/2+1 TO nIn STEP pp DO flagL(ix):=0; END;
    END;
    // flag times number is the prime itself or 0; sorting puts the zeros first
    outL:=CONCAT(outL,PSNonZero(SORT(SUB(flagL*(oddL+lowO),1,nIn))));
    lowO:=lowO+2*segLen;
  END;
  RETURN outL;
END;

'''+t.t[j:]
    # the drawing
    i=t.t.index('// ---------------------------------------------------------------\n// PSDraw:'); j=t.t.index('// ---------------------------------------------------------------\n// Screen 1: The Ulam Spiral.')
    t.t=t.t[:i]+DRAW+t.t[j:]
    t.within('PSSpiral()','// PSLeg:','''    IF redraw==1 THEN
      PSDraw(startV,zoomI,diagOn,modeR);''','''    IF redraw>0 THEN
      PSDraw(startV,zoomI,diagOn,modeR,redraw);''')
    t.r('    IF act==3 THEN diagOn:=1-diagOn; redraw:=1; END;','    // the diagonal alone changes, so only it and the side panel are drawn\n    IF act==3 THEN diagOn:=1-diagOn; redraw:=2; END;')
    # formulas
    t.r('''      obsN:=0; expN:=0; varN:=0;
      FOR nn FROM 0 TO kN-1 DO
        fv:=aa*nn*nn+bb*nn+cc;
        obsL(nn+1):=PSIsPrimeB(fv,baseL);
        obsN:=obsN+obsL(nn+1);
''','''      obsN:=0; expN:=0; varN:=0;
      // nB counts the base primes up to the square root of the value; a base
      // prime past the end, too big to matter, saves a test for the end
      nB:=0; baseL(SIZE(baseL)+1):=1000003;
      FOR nn FROM 0 TO kN-1 DO
        fv:=aa*nn*nn+bb*nn+cc;
        WHILE baseL(nB+1)^2<=fv DO nB:=nB+1; END;
        WHILE nB>0 AND baseL(MAX(nB,1))^2>fv DO nB:=nB-1; END;
        isP:=1;
        IF fv<2 THEN isP:=0; END;
        FOR jj FROM 1 TO nB DO
          IF (fv MOD baseL(jj))==0 THEN isP:=0; BREAK; END;
        END;
        obsL(nn+1):=isP;
        obsN:=obsN+isP;
''')
    t.r('  LOCAL ib;\n  aa:=1;','  LOCAL ib, nB, isP;\n  aa:=1;')
    i=t.t.index('// PSIsPrimeB: 1 if'); j=t.t.index('// PSSmallF:'); t.t=t.t[:i]+t.t[j:]
    # simulation
    i=t.t.index('PSSimRun(startV, side, nRep)'); j=t.t.index('PSSim()\nBEGIN')
    t.t=t.t[:i]+SIM+t.t[j:]
    t.within('PSSim()\nBEGIN','// Screen 4:','  side:=99;\n  nRep:=50;','  side:=49;\n  nRep:=25;')
    t.r('"A 99 x 99 run with 50 spirals may take a while on a G1."','"More random spirals, or 99 x 99, take longer."')
    t.r('"10 to 200 random spirals",50)','"10 to 200 random spirals",25)')
    wr('PrimeSpiral',k1,t.t)
DRAW='''// ---------------------------------------------------------------
// PSLit: the lit numbers of a spiral of side x side numbers from startV,
// in order.  modeR 0: the primes; 1: random dots on any cell; 2: random
// dots on odd cells only, in both cases with the density of the primes.
// The real primes are kept, so a change of view does not sieve again.
PSLit(startV, side, modeR)
BEGIN
  LOCAL topV, nP, dens, outL, vv, sz, stepV;
  topV:=startV+side*side-1;
  IF PS_LitKey(1)<>startV OR PS_LitKey(2)<>side OR PS_LitKey(3)<>0 THEN
    PS_Lit:=PSPrimeList(startV,topV);
    PS_LitKey:={startV,side,0};
  END;
  IF modeR==0 THEN RETURN PS_Lit; END;
  nP:=SIZE(PS_Lit);
  IF modeR==1 THEN
    dens:=nP/(side*side); stepV:=1; vv:=startV-1;
  ELSE
    IF startV<=2 AND topV>=2 THEN nP:=nP-1; END;
    dens:=nP/(IP((topV+1)/2)-IP(startV/2)); stepV:=2; vv:=startV-1-(startV MOD 2);
  END;
  // each cell is lit with probability dens. Instead of asking cell by cell,
  // draw how far it is to the next lit cell (a geometric random number).
  outL:={}; sz:=0;
  dens:=LN(1-dens);
  vv:=vv+stepV*(1+IP(LN(1-RANDOM)/dens));
  WHILE vv<=topV DO
    sz:=sz+1; outL(sz):=vv;
    vv:=vv+stepV*(1+IP(LN(1-RANDOM)/dens));
  END;
  RETURN outL;
END;

// PSDraw: draws one spiral view and its side panel.
//   startV  the number at the center
//   zoomI   1: 1 pixel per number (199 x 199), 2: 2 pixels (99 x 99),
//           3: 4 pixels (49 x 49), 4: a 7 x 7 grid with the numbers
//   diagOn  1 to show the diagonal n^2 + n + startV in red
//   modeR   0: real primes, 1: random dots on any cell,
//           2: random dots on odd cells only
//   redraw  1: a new spiral, 2: the same one with the diagonal switched
// The spiral: startV at the center, the next number to its right, then
// up, left, down, ... in runs of 1, 1, 2, 2, 3, 3, ... cells.
PSDraw(startV, zoomI, diagOn, modeR, redraw)
BEGIN
  LOCAL cellW, side, hh, nTot, x0, y0, topV, litL;
  LOCAL oddN, kk, vv, nLit, nLitOdd, dLit, panX, modeTxt;
  LOCAL cx, cy, px, py, armN, armEnd, dirN, ptr;
  LOCAL colLit, colD, colDn, colC, ax, wd, mm, sg;
  IF zoomI==1 THEN cellW:=1; side:=199; END;
  IF zoomI==2 THEN cellW:=2; side:=99; END;
  IF zoomI==3 THEN cellW:=4; side:=49; END;
  IF zoomI==4 THEN cellW:=45; side:=7; END;
  hh:=(side-1)/2;
  nTot:=side*side;
  topV:=startV+nTot-1;
  oddN:=IP((topV+1)/2)-IP(startV/2);
  colLit:=RGB(10,30,120);
  colD:=RGB(215,0,0);
  colDn:=RGB(255,195,195);
  modeTxt:="Real primes";
  IF modeR==1 THEN modeTxt:="Random dots"; END;
  IF modeR==2 THEN modeTxt:="Random odd dots"; END;
  x0:=2; y0:=20;

  IF redraw==1 THEN
    PSTitle("PrimeSpiralLab_Claude: Ulam Spiral");
    TEXTOUT_P("Working: finding the lit cells...",8,110,1,RGB(0,0,0));
    PS_Shown:=PSLit(startV,side,modeR);
    PSTitle("PrimeSpiralLab_Claude: Ulam Spiral");
  END;
  litL:=PS_Shown;
  nLit:=SIZE(litL);
  IF zoomI==4 THEN
    dLit:=PSGrid(startV,diagOn,litL);
  ELSE
    // the center cell's corner; wd is the cell width less 1
    cx:=x0+hh*cellW; cy:=y0+hh*cellW; wd:=cellW-1;
    IF redraw==1 THEN
      RECT_P(x0-1,y0-1,x0+side*cellW,y0+side*cellW,RGB(170,170,170),RGB(255,255,255));
      // the spiral is a chain of straight arms of 1, 1, 2, 2, 3, 3, ... cells.
      // Along an arm only one coordinate changes, so it is found from the number.
      litL(nLit+1):=1E9;
      ptr:=1;
      IF litL(1)==startV THEN RECT_P(cx,cy,cx+wd,cy+wd,colLit,colLit); ptr:=2; END;
      px:=cx; py:=cy; armEnd:=startV; dirN:=1;
      FOR armN FROM 1 TO 2*side-1 DO
        // from the cell of armEnd: right (1), up (2), left (3), or down (4)
        kk:=IP((armN+1)/2);
        IF armN==2*side-1 THEN kk:=side-1; END;
        ax:=armEnd; armEnd:=armEnd+kk;
        IF dirN==1 OR dirN==4 THEN sg:=cellW; ELSE sg:=-cellW; END;
        IF (dirN MOD 2)==1 THEN
          WHILE litL(ptr)<=armEnd DO
            vv:=px+(litL(ptr)-ax)*sg; ptr:=ptr+1;
            RECT_P(vv,py,vv+wd,py+wd,colLit,colLit);
          END;
          px:=px+kk*sg;
        ELSE
          WHILE litL(ptr)<=armEnd DO
            vv:=py+(litL(ptr)-ax)*sg; ptr:=ptr+1;
            RECT_P(px,vv,px+wd,vv+wd,colLit,colLit);
          END;
          py:=py+kk*sg;
        END;
        dirN:=(dirN MOD 4)+1;
      END;
      litL:=PS_Shown;
    END;
    // the diagonal n^2 + n + startV, n = 0 to side - 1: its cells lie 1, 2,
    // 3, ... steps up-right for odd n, and down-left for even n
    dLit:=0;
    FOR kk FROM 0 TO side-1 DO
      mm:=IP((kk+1)/2)*cellW;
      IF (kk MOD 2)==0 THEN mm:=-mm; END;
      colC:=RGB(255,255,255);
      IF POS(litL,startV+kk*(kk+1))>0 THEN
        dLit:=dLit+1;
        IF diagOn==1 THEN colC:=colD; ELSE colC:=colLit; END;
      ELSE
        IF diagOn==1 THEN colC:=colDn; END;
      END;
      IF diagOn==1 OR redraw==2 THEN RECT_P(cx+mm,cy-mm,cx+mm+wd,cy-mm+wd,colC,colC); END;
    END;
  END;

  // how many of the lit numbers are odd: all but 2, or count them
  nLitOdd:=nLit;
  IF modeR==0 AND startV<=2 THEN nLitOdd:=nLit-1; END;
  IF modeR==1 THEN
    nLitOdd:=0;
    FOR kk FROM 1 TO nLit DO nLitOdd:=nLitOdd+(litL(kk) MOD 2); END;
  END;
  PS_Start:=startV;
  PS_Side:=side;
  PS_Count:=nLit;
  PS_Diag:=dLit;

  IF zoomI==4 THEN
    // the numbers fill the screen, so the counts go in the title bar
    RECT_P(0,0,319,17,RGB(26,61,110),RGB(26,61,110));
    IF diagOn==1 THEN
      TEXTOUT_P(PSFmt(startV)+" to "+PSFmt(topV)+": "+PSFmt(nLit)+" lit, diagonal "+PSFmt(dLit)+" of "+PSFmt(side),4,3,1,RGB(255,255,255));
    ELSE
      TEXTOUT_P(PSFmt(startV)+" to "+PSFmt(topV)+": "+PSFmt(nLit)+" lit ("+modeTxt+")",4,3,1,RGB(255,255,255));
    END;
  ELSE
    // the side panel
    panX:=206;
    RECT_P(panX,20,319,216,RGB(255,255,255),RGB(255,255,255));
    TEXTOUT_P("Center number",panX,22,1,RGB(90,90,90));
    TEXTOUT_P(PSFmt(startV),panX,34,1,RGB(0,0,0));
    TEXTOUT_P("Last "+PSFmt(topV),panX,46,1,RGB(0,0,0));
    TEXTOUT_P(PSFmt(side)+" x "+PSFmt(side)+" = "+PSFmt(nTot),panX,58,1,RGB(0,0,0));
    TEXTOUT_P(modeTxt,panX,76,1,colLit);
    TEXTOUT_P(PSFmt(nLit)+" lit",panX,88,1,RGB(0,0,0));
    TEXTOUT_P(PSFmtD(100*nLit/nTot,1)+"% of all",panX,100,1,RGB(0,0,0));
    TEXTOUT_P(PSFmtD(100*nLitOdd/oddN,1)+"% of odd",panX,112,1,RGB(0,0,0));
    IF diagOn==1 THEN
      TEXTOUT_P("Diagonal (red)",panX,130,1,colD);
      TEXTOUT_P("n^2+n+"+PSFmt(startV),panX,142,1,RGB(0,0,0));
      TEXTOUT_P(PSFmt(dLit)+" of "+PSFmt(side)+" lit",panX,154,1,RGB(0,0,0));
      TEXTOUT_P(PSFmtD(100*dLit/side,1)+"%",panX,166,1,RGB(0,0,0));
    ELSE
      TEXTOUT_P("Diag shows the",panX,130,1,RGB(90,90,90));
      TEXTOUT_P("line n^2+n+"+PSFmt(startV),panX,142,1,RGB(90,90,90));
    END;
    TEXTOUT_P(PSFmt(cellW)+" px per number",panX,190,1,RGB(90,90,90));
    TEXTOUT_P("-/+ : start -1/+1",panX,202,1,RGB(90,90,90));
  END;
END;

'''
GRID='''// PSGrid: the 7 x 7 view, with the numbers written in, one cell at a time.
// Returns how many cells of the diagonal are lit.
PSGrid(startV, diagOn, litL)
BEGIN
  LOCAL xx, yy, dxL, dyL, dirN, runL, stepN, turnN;
  LOCAL idx, vv, lit, onD, dLit, px, py, fillC;
  LOCAL txC;
  dxL:={1,0,-1,0};
  dyL:={0,1,0,-1};
  xx:=0; yy:=0; dirN:=1; runL:=1; stepN:=0; turnN:=0;
  dLit:=0;
  FOR idx FROM 0 TO 48 DO
    IF idx>0 THEN
      xx:=xx+dxL(dirN);
      yy:=yy+dyL(dirN);
      stepN:=stepN+1;
      IF stepN==runL THEN
        stepN:=0;
        dirN:=(dirN MOD 4)+1;
        turnN:=turnN+1;
        IF (turnN MOD 2)==0 THEN runL:=runL+1; END;
      END;
    END;
    vv:=startV+idx;
    IF POS(litL,vv)>0 THEN lit:=1; ELSE lit:=0; END;
    onD:=0;
    IF xx==yy THEN dLit:=dLit+lit; onD:=diagOn; END;
    px:=2+(3+xx)*45;
    py:=20+(3-yy)*28;
    fillC:=RGB(255,255,255);
    txC:=RGB(160,160,160);
    IF lit==1 THEN fillC:=RGB(210,225,255); txC:=RGB(10,30,120); END;
    IF onD==1 THEN
      fillC:=RGB(255,225,225);
      IF lit==1 THEN fillC:=RGB(255,190,190); txC:=RGB(215,0,0); END;
    END;
    RECT_P(px,py,px+44,py+27,RGB(200,200,200),fillC);
    TEXTOUT_P(PSPlain(vv),px+3,py+8,1,txC);
    IF idx==0 THEN
      // a black frame marks the center cell
      LINE_P(px,py,px+44,py,RGB(0,0,0));
      LINE_P(px,py+27,px+44,py+27,RGB(0,0,0));
      LINE_P(px,py,px,py+27,RGB(0,0,0));
      LINE_P(px+44,py,px+44,py+27,RGB(0,0,0));
    END;
  END;
  RETURN dLit;
END;

'''
DRAW=DRAW.replace('// PSDraw: draws one spiral view',GRID+'// PSDraw: draws one spiral view')
SIM='''PSSimRun(startV, side, nRep)
BEGIN
  LOCAL topV, litL, kk, jj, ii, nOdd, nLit, nLines;
  LOCAL lineA, lineB, invA, invB, useA, useB, cntA, cntB;
  LOCAL dens, chiV, simL, permL, rep, rr, tmp, zeroL;
  LOCAL dA, dB, armN, vA, vB, ax, firstO, dirN;
  topV:=startV+side*side-1;
  nLines:=2*side-1;
  PSTitle("PrimeSpiralLab_Claude: Real vs Random");
  TEXTOUT_P("Working: the real spiral...",8,110,1,RGB(0,0,0));
  // the odd primes; prime p is odd cell number (p - firstO)/2 + 1
  litL:=PSLit(startV,side,0);
  IF litL(1)==2 THEN litL:=SUB(litL,2,SIZE(litL)); END;
  nLit:=SIZE(litL);
  firstO:=startV+1-(startV MOD 2);
  nOdd:=IP((topV-firstO)/2)+1;
  // lineA and lineB: each odd cell's line, 1 to 2 side - 1, in the two
  // diagonal directions (x - y + side and x + y + side).  Along each arm
  // of the spiral both change by a steady 1 per cell, so 2 per odd cell.
  lineA:=MAKELIST(0,kk,1,nOdd,1);
  lineB:=lineA;
  zeroL:=MAKELIST(0,kk,1,nLines,1);
  invA:=zeroL; invB:=zeroL;
  vA:=side; vB:=side;    // the line numbers of the cell where the arm begins
  ii:=0; ax:=startV; dirN:=1;
  IF (startV MOD 2)==1 THEN ii:=1; lineA(1):=side; lineB(1):=side; invA(side):=1; invB(side):=1; END;
  FOR armN FROM 1 TO 2*side-1 DO
    kk:=IP((armN+1)/2);
    IF armN==2*side-1 THEN kk:=side-1; END;
    // right: x + 1, up: y + 1, left: x - 1, down: y - 1
    dA:=1; dB:=1;
    IF dirN==2 OR dirN==3 THEN dA:=-1; END;
    IF dirN>2 THEN dB:=-1; END;
    FOR jj FROM 1+(ax MOD 2) TO kk STEP 2 DO
      ii:=ii+1;
      tmp:=vA+dA*jj; lineA(ii):=tmp; invA(tmp):=invA(tmp)+1;
      tmp:=vB+dB*jj; lineB(ii):=tmp; invB(tmp):=invB(tmp)+1;
    END;
    vA:=vA+dA*kk; vB:=vB+dB*kk; ax:=ax+kk;
    dirN:=(dirN MOD 4)+1;
  END;
  // turn each line's length into 1 / (dots expected on it), and list the
  // lines that hold odd cells: only every other line does
  dens:=nLit/nOdd;
  useA:={}; useB:={};
  FOR kk FROM 1 TO nLines DO
    IF invA(kk)>0 THEN invA(kk):=1/(invA(kk)*dens); useA(SIZE(useA)+1):=kk; END;
    IF invB(kk)>0 THEN invB(kk):=1/(invB(kk)*dens); useB(SIZE(useB)+1):=kk; END;
  END;

  // the statistic: the sum of (O - E)^2 / E over a set of lines equals the
  // sum of O^2 / E less the number of dots, since the E add up to the dots
  cntA:=zeroL; cntB:=zeroL;
  FOR jj FROM 1 TO nLit DO
    kk:=(litL(jj)-firstO)/2+1;
    cntA(lineA(kk)):=cntA(lineA(kk))+1;
    cntB(lineB(kk)):=cntB(lineB(kk))+1;
  END;
  chiV:=-2*nLit;
  FOR kk FROM 1 TO SIZE(useA) DO tmp:=useA(kk); chiV:=chiV+cntA(tmp)^2*invA(tmp); END;
  FOR kk FROM 1 TO SIZE(useB) DO tmp:=useB(kk); chiV:=chiV+cntB(tmp)^2*invB(tmp); END;
  PS_Chi:=chiV;

  // random spirals: nLit odd cells picked at random (a partial shuffle)
  permL:=MAKELIST(kk,kk,1,nOdd,1);
  simL:=MAKELIST(0,kk,1,nRep,1);
  FOR rep FROM 1 TO nRep DO
    IF (rep MOD 5)==1 THEN
      RECT_P(0,130,319,150,RGB(255,255,255),RGB(255,255,255));
      TEXTOUT_P("Random spiral "+PSFmt(rep)+" of "+PSFmt(nRep)+"...",8,135,1,RGB(0,0,0));
    END;
    cntA:=zeroL; cntB:=zeroL;
    FOR jj FROM 1 TO nLit DO
      rr:=RANDINT(jj,nOdd);
      tmp:=permL(rr);
      permL(rr):=permL(jj);
      permL(jj):=tmp;
      cntA(lineA(tmp)):=cntA(lineA(tmp))+1;
      cntB(lineB(tmp)):=cntB(lineB(tmp))+1;
    END;
    chiV:=-2*nLit;
    FOR kk FROM 1 TO SIZE(useA) DO tmp:=useA(kk); chiV:=chiV+cntA(tmp)^2*invA(tmp); END;
    FOR kk FROM 1 TO SIZE(useB) DO tmp:=useB(kk); chiV:=chiV+cntB(tmp)^2*invB(tmp); END;
    simL(rep):=chiV;
  END;
  PS_Sims:=simL;
  RETURN nLit;
END;

'''
_s=speed
def speed(k0,k1):
    _s(k0,k1); t=T(rd('PrimeSpiral',k1))
    t.r('EXPORT PS_LitKey:={0,0,0};','EXPORT PS_LitKey:={0,0,0};\nEXPORT PS_Shown:={};')
    t.r('//              which one it was: start, side, and real or random)','//              which start and side it was)\n//   PS_Shown   the lit numbers on the screen now (PS_Lit, or random dots)')
    t.r('//   PS_Lit     the lit numbers of the last spiral, in order (PS_LitKey says','//   PS_Lit     the primes of the last spiral, in order (PS_LitKey says')
    wr('PrimeSpiral',k1,t.t)
if __name__=='__main__': speed(0,1)
