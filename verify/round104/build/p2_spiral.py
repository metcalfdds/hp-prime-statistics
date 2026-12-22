from lib import *
K='RGB(0,0,0)'; B='RGB(26,61,110)'; R='RGB(190,0,0)'
def go2(k0,k1):
    import re
    s=rd('PrimeSpiral',k0); s=re.sub(r'\bview\b(?! holds)(?=[:=<> ]|$)',lambda m:m.group(0),s)
    t=T(s); P='PS'
    setver(t,'1.01',['an opening page, a help page for every screen, plain wording; the spiral is ready','  in about a tenth of the time; Real vs Random starts at 49 x 49 with 25 random','  spirals; number fields that take only a number; sources and version shown.'],'// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude')
    keys_lib(t,P); base(t,P,'PrimeSpiralLab_Claude','')
    # view is a built-in name
    i=t.t.index('PSFormula()\nBEGIN'); j=t.t.index('// Screen 3: Real vs Random.')
    t.t=t.t[:i]+re.sub(r'(?<!")\bview\b','listOn',t.t[i:j])+t.t[j:]
    # forms
    t.func('PSAskStart',askw(P).split('\n',3)[3]+'''

// PSAskStart: asks for a start number; returns 0 if cancelled.
PSAskStart(titleTxt, oldS)
BEGIN
  RETURN PSAskW(titleTxt,"Start = ",1,1000000,oldS,1);
END;''')
    t.r('// PSAskStart: asks for a start number; returns 0 if cancelled or invalid.\nPSAskW','\n'.join(askw(P).split('\n')[:3])+'\nPSAskW')
    t.r('''      tr:=nRep;
      okIn:=INPUT(tr,"Random Spirals","How many = ","10 to 200 random spirals",25);
      IF okIn==1 THEN
        IF tr<>IP(tr) OR tr<10 OR tr>200 THEN
          MSGBOX("Please enter a whole number from 10 to 200.");
        ELSE
          nRep:=tr; ran:=0;
        END;
      END;''','''      tr:=PSAskW("Random Spirals","How many = ",10,200,nRep,25);
      IF tr>0 THEN nRep:=tr; ran:=0; END;''')
    t.r('  LOCAL okIn;\n  LOCAL simL','  LOCAL simL')
    t.r('''      tk:=kN;
      okIn:=INPUT(tk,"How Many Values","Values = ","n = 0 up to this minus 1; 10 to 1,000",500);
      IF okIn==1 THEN
        IF tk<>IP(tk) OR tk<10 OR tk>1000 THEN
          MSGBOX("Please enter a whole number from 10 to 1,000.");
        ELSE
          IF MAX(ABS(cc),ABS(aa*(tk-1)^2+bb*(tk-1)+cc))>=100000000 THEN
            MSGBOX("That many values would pass 100,000,000. Try fewer.");
          ELSE
            kN:=tk; recalc:=1;
          END;
        END;
      END;''','''      tk:=PSAskW("How Many Values","Values = ",10,1000,kN,500);
      IF tk>0 THEN
        IF MAX(ABS(cc),ABS(aa*(tk-1)^2+bb*(tk-1)+cc))>=100000000 THEN
          MSGBOX("That many values would pass 100,000,000. Try fewer.");
        ELSE
          kN:=tk; recalc:=1;
        END;
      END;''')
    t.r('''        ta:=aa; tb:=bb; tc:=cc;
        okIn:=INPUT({ta,tb,tc},"Your Own Formula",''','''        ta:=aa; tb:=bb; tc:=cc;
        REPEAT
        badN:=0;
        okIn:=INPUT({{ta,[0]},{tb,[0]},{tc,[0]}},"Your Own Formula",''')
    t.r('''            MSGBOX("Please use whole numbers: a 1 to 100, b -10,000 to 10,000, c -1,000,000 to 1,000,000.");
''','''            badN:=1;
            MSGBOX("Please use whole numbers: a 1 to 100, b -10,000 to 10,000, c -1,000,000 to 1,000,000.");
''')
    t.r('''            recalc:=1;
          END;
        END;
      END;''','''            recalc:=1;
          END;
        END;
        UNTIL badN==0;
      END;''')
    t.r('  LOCAL ib, nB, isP;','  LOCAL ib, nB, isP, badN;')
    t.r('IF nB>0','IF nB>0',0)
    # no prime in a small view far out: nothing to scatter (division by zero otherwise); and an end marker on every list
    t.r('  // each cell is lit with probability dens.','  IF nP<1 THEN RETURN {}; END;\n  // each cell is lit with probability dens.')
    t.r('''  litL:=PS_Shown;
  nLit:=SIZE(litL);
  IF zoomI==4 THEN''','''  // the lit numbers, with an end marker past every number of the spiral
  litL:=PS_Shown;
  nLit:=SIZE(litL);
  litL(nLit+1):=1E9;
  IF zoomI==4 THEN''')
    t.r('      litL(nLit+1):=1E9;\n      ptr:=1;','      ptr:=1;'); t.r('      litL:=PS_Shown;\n    END;','    END;')
    t.r('    outL:=CONCAT(outL,PSNonZero(SORT(SUB(flagL*(oddL+lowO),1,nIn))));','''    tmpL:=PSNonZero(SORT(SUB(flagL*(oddL+lowO),1,nIn)));
    IF SIZE(outL)==0 THEN
      outL:=tmpL;
    ELSE
      IF SIZE(tmpL)>0 THEN outL:=CONCAT(outL,tmpL); END;
    END;''')
    t.r('  LOCAL kk, pp, mm, ix;\n  outL:={};','  LOCAL kk, pp, mm, ix, tmpL;\n  outL:={};')
    # the primes of every size already shown for this start are kept
    t.r('''  IF PS_LitKey(1)<>startV OR PS_LitKey(2)<>side OR PS_LitKey(3)<>0 THEN
    PS_Lit:=PSPrimeList(startV,topV);
    PS_LitKey:={startV,side,0};
  END;
  IF modeR==0 THEN RETURN PS_Lit; END;''','''  IF PS_LitKey(1)<>startV OR PS_LitKey(2)<side THEN
    PS_Lit:=PSPrimeList(startV,topV);
    PS_LitKey:={startV,side};
  END;
  // a smaller spiral from the same start is the beginning of a bigger one
  realL:=PS_Lit;
  IF PS_LitKey(2)>side THEN
    nP:=0; sz:=SIZE(realL)+1;
    WHILE sz-nP>1 DO
      vv:=IP((nP+sz)/2);
      IF realL(vv)>topV THEN sz:=vv; ELSE nP:=vv; END;
    END;
    IF nP==0 THEN realL:={}; ELSE realL:=SUB(realL,1,nP); END;
  END;
  IF modeR==0 THEN RETURN realL; END;''')
    t.r('  nP:=SIZE(PS_Lit);','  nP:=SIZE(realL);'); t.r('  LOCAL topV, nP, dens, outL, vv, sz, stepV;','  LOCAL topV, nP, dens, outL, vv, sz, stepV, realL;')
    t.r('EXPORT PS_LitKey:={0,0,0};','EXPORT PS_LitKey:={0,0};')
    # opening page and help pages
    t.before('// ---------------------------------------------------------------\n// PSLit: the lit numbers',hello(P,'PrimeSpiralLab: Ulam Spiral','',[
     ('A prime is a whole number above 1 that only 1 and',30,K),
     ('itself divide: 2, 3, 5, 7, 11, 13, and so on.',44,K),
     ('Write the numbers in a square spiral, 1 in the middle, and',66,B),
     ('color the primes.  Many of them line up on diagonals.',80,B),
     ('Stanislaw Ulam found this in 1963, doodling in a long',102,K),
     ('talk.  Is the pattern real, or does the eye see lines in',116,K),
     ('any scatter of dots?  This Lab lets you find out.',130,K),
     ('What to do: tap Start, then pick The Ulam Spiral.',156,R),
     ('On every screen, Help explains what you are looking at.',170,R),
     ('Menu brings you back to the list of screens.',184,R)]).replace('  PSBar({"","","","","","Start"});','  TEXTOUT_P("PrimeSpiralLab version 1.01, December 2026",10,205,1,RGB(120,120,120));\n  PSBar({"","","","","","Start"});')+'\n\n'+helps(P,[
     ('The Ulam Spiral',[
      'What you see: the numbers wound in a square spiral. The',
      'start number is in the middle, the next is to its right,',
      'then up, around to the left, and so on. Each dot is a',
      'prime. Do the dots line up on diagonals?',
      '',
      'Start: pick the number in the middle. Euler starts at 41',
      'with the diagonal on: 40 primes in a row. The - and +',
      'keys, or the arrows, change it by 1 or by 10.',
      'Zoom: more numbers, fewer, or a grid you can read.',
      'Diag: color one diagonal red. It holds n^2 + n + start.',
      'Random: scatter as many dots by accident. Tap again to',
      'use odd numbers only, and once more for the primes.']),
     ('Prime-Rich Formulas',[
      'What you see: put n = 0, 1, 2, 3, ... into the formula.',
      'How many of the answers are primes?',
      'Blue steps: primes found so far. Red: how many to expect',
      'from random numbers of the same size. Green: what a',
      '1923 formula of Hardy and Littlewood predicts.',
      '',
      'Formula: pick another one, or type your own.',
      'Values: how many values of n to try, up to 1,000.',
      'List: read the answers. Blue is prime. After a gray one,',
      'the smallest number that divides it. Graph: go back.',
      'z: how many standard deviations the primes found are',
      'above random numbers. Past 3 is far more than luck.']),
     ('Real vs Random',[
      'The test: count the dots on every diagonal of the real',
      'spiral. If primes really favor some diagonals, the counts',
      'are uneven. One number, chi-square, measures how uneven.',
      'Then scatter the same number of dots by accident, many',
      'times, and measure each of those.',
      '',
      'What you see: the bars are the random spirals. The red',
      'line is the real one. Far to the right means the pattern',
      'is real. p is the probability that a random spiral is at',
      'least that uneven. SD: how spread out the bars are.',
      'Run: do the test. Start: the middle number. Reps: how',
      'many random spirals. 49x49, 99x99: the size.'])]))
    # spiral screen
    t.r('''    IF act==1 THEN
      newS:=PSAskStart("The Ulam Spiral",startV);
      IF newS>0 THEN startV:=newS; END;
      redraw:=1;
    END;''','''    IF act==1 THEN
      newS:=0;
      CHOOSE(newS,"Number in the Middle","Type a number","Euler: 41, with the diagonal","Back to 1");
      IF newS==1 THEN
        newS:=PSAskStart("The Ulam Spiral",startV);
        IF newS>0 THEN startV:=newS; END;
      ELSE
        IF newS==2 THEN startV:=41; diagOn:=1; modeR:=0; END;
        IF newS==3 THEN startV:=1; END;
      END;
      redraw:=1;
    END;''')
    t.r('    IF act==5 THEN startV:=41; diagOn:=1; modeR:=0; redraw:=1; END;','    IF act==5 THEN PSGuide(1); redraw:=1; END;')
    t.r('PSBar({"Start","Zoom","Diag","Random","Euler","Exit"});','PSBar({"Start","Zoom","Diag","Random","Help","Menu"});')
    t.r('  modeTxt:="Real primes";','  modeTxt:="Each dot is a prime.";'); t.r('modeTxt:="Random dots"; END;','modeTxt:="Dots by accident."; END;'); t.r('modeTxt:="Random odd dots"; END;','modeTxt:="Odd, by accident."; END;')
    t.r('": "+PSFmt(nLit)+" lit, diagonal "+PSFmt(dLit)+" of "+PSFmt(side)','".  Of the "+PSFmt(side)+" red ones, "+PSFmt(dLit)+gridT')
    t.r('": "+PSFmt(nLit)+" lit ("+modeTxt+")"','".  The "+PSFmt(nLit)+" blue ones "+gridT')
    t.r('    IF diagOn==1 THEN\n      TEXTOUT_P(PSFmt(startV)+" to "','    IF modeR==0 THEN gridT:=" are prime."; ELSE gridT:=" were lit by accident."; END;\n    IF diagOn==1 THEN\n      TEXTOUT_P(PSFmt(startV)+" to "')
    t.r('blue ones "+gridT','blue ones"+gridT')
    t.r('LOCAL colLit, colD, colDn, colC, ax, wd, mm, sg;','LOCAL colLit, colD, colDn, colC, ax, wd, mm, sg;\n  LOCAL gridT;')
    t.r('PSFmt(nLit)+" lit",panX,88','PSFmt(nLit)+" dots",panX,88'); t.r('"% of all",','"% of all",'); t.r('"% of odd",','"% of the odd",')
    t.r('PSFmt(dLit)+" of "+PSFmt(side)+" lit",','PSFmt(dLit)+" of "+PSFmt(side)+" have a dot",')
    t.r('    TEXTOUT_P(PSFmt(cellW)+" px per number",panX,190,1,RGB(90,90,90));\n    TEXTOUT_P("-/+ : start -1/+1",panX,202,1,RGB(90,90,90));','''    TEXTOUT_P("Do you see lines?",panX,178,1,RGB(190,0,0));
    TEXTOUT_P("Tap Random to",panX,190,1,RGB(190,0,0));
    TEXTOUT_P("compare.",panX,202,1,RGB(190,0,0));''')
    # formulas screen
    t.r('"Prime: "+PSFmt(obsN)+" of "+PSFmt(kN)+" values ("+PSFmtD(100*obsN/kN,1)+"%)"','PSFmt(obsN)+" of the "+PSFmt(kN)+" values are prime ("+PSFmtD(100*obsN/kN,1)+"%)."')
    t.r('"Random guess "+PSFmtD(expN,1)+":  ratio "+PSFmtD(obsN/expN,2)+",  z = "+PSFmtD(zz,1)','"Random numbers this size: about "+PSFmtD(expN,1)+".  Found / that = "+PSFmtD(obsN/expN,2)')
    t.r('"Random guess 0 (no values of 2 or more)"','"No value is 2 or more, so none can be prime."')
    t.r('"Hardy-Littlewood guess "+PSFmtD(hlC*expN,1)+"  (C = "+PSFmtD(hlC,2)+")"','"The 1923 formula predicts about "+PSFmtD(hlC*expN,1)+".   z = "+PSFmtD(zz,1)')
    t.r('"Blue: primes found  Red: random  Green: H-L"','"Blue: primes found.  Red: random numbers.  Green: predicted."')
    t.r('TEXTOUT_P(PSFmt(topV),8,71,1','TEXTOUT_P("Top: "+PSFmtD(topV,1),8,71,1')
    t.r('PSBar({"Formula","Values","List","","","Exit"});','PSBar({"Formula","Values","List","","Help","Menu"});')
    t.r('PSBar({"Formula","Values","Graph","Back","Next","Exit"});','PSBar({"Graph","","Back","Next","Help","Menu"});')
    t.r('''    IF act==3 THEN
      IF listOn==0 THEN listOn:=1; ELSE listOn:=0; END;
    END;
    IF listOn==1 THEN
      IF (act==4 OR act==107 OR act==145) AND pgNo>1 THEN pgNo:=pgNo-1; END;
      IF (act==5 OR act==108 OR act==150) AND pgNo<pgMax THEN pgNo:=pgNo+1; END;
    END;
''','''    IF act==5 THEN PSGuide(2); END;
    IF listOn==1 THEN
      // on the list the keys are Graph, Back, and Next
      IF (act==3 OR act==107 OR act==145) AND pgNo>1 THEN pgNo:=pgNo-1; END;
      IF (act==4 OR act==108 OR act==150) AND pgNo<pgMax THEN pgNo:=pgNo+1; END;
      IF act==1 THEN listOn:=0; END;
      IF act<>6 THEN act:=0; END;
    END;
    IF act==3 THEN listOn:=1; END;
''')
    t.r('rowY:=71+((slot-1) MOD 11)*12;','rowY:=69+((slot-1) MOD 11)*12;')
    t.r('".  Blue: prime.  (p): smallest factor"','".  Blue: prime.  In brackets: a number that divides it."')
    # real vs random
    t.r('    IF side==99 THEN\n      PSBar({"Run","Start","Reps","49x49","","Exit"});','    IF side==99 THEN\n      PSBar({"Run","Start","Reps","49x49","Help","Menu"});'); t.r('PSBar({"Run","Start","Reps","99x99","","Exit"});','PSBar({"Run","Start","Reps","99x99","Help","Menu"});')
    t.within('PSSim()\nBEGIN','PSAbout()','    IF act==1 THEN\n      nLit','    IF act==5 THEN PSGuide(3); END;\n    IF act==1 THEN\n      nLit')
    i=t.t.index('      TEXTOUT_P("Primes (except 2) are odd, and the odd cells of the"'); j=t.t.index('      TEXTOUT_P("Start "+PSFmt(startV)+",  "+PSFmt(side)+" x "+PSFmt(side)+",  "+PSFmt(nRep)+" random spirals"')
    t.t=t.t[:i]+'''      TEXTOUT_P("Every prime but 2 is odd, and the odd numbers sit like",6,44,1,RGB(0,0,0));
      TEXTOUT_P("the black squares of a checkerboard.  So even dots",6,56,1,RGB(0,0,0));
      TEXTOUT_P("scattered by accident seem to line up.",6,68,1,RGB(0,0,0));
      TEXTOUT_P("The fair test: put the same number of dots on odd",6,86,1,RGB(0,0,0));
      TEXTOUT_P("squares by accident, many times, and see whether any",6,98,1,RGB(0,0,0));
      TEXTOUT_P("of them favors some diagonals as much as the primes do.",6,110,1,RGB(0,0,0));
'''+t.t[j:]
    t.r('TEXTOUT_P("Run computes the real spiral, then the random ones.",6,160,1,RGB(90,90,90));','TEXTOUT_P("Tap Run to start the test.",6,160,1,RGB(190,0,0));')
    t.r('"Start "+PSFmt(startV)+",  "+PSFmt(side)+" x "+PSFmt(side)+":  "+PSFmt(nLit)+" odd primes"','"Start "+PSFmt(startV)+", "+PSFmt(side)+" x "+PSFmt(side)+", with "+PSFmt(nLit)+" odd primes."')
    t.r('"Real spiral: "+PSFmtD(PS_Chi,1)+".  Random: mean "+PSFmtD(mn,1)+", SD "+PSFmtD(sdv,1)','"Chi-square: real "+PSFmtD(PS_Chi,1)+".  Random: mean "+PSFmtD(mn,1)+", SD "+PSFmtD(sdv,1)')
    t.r('"Random at or above real: "+PSFmt(cntHi)+" of "+PSFmt(nRep)+"  (p = "+PSFmtD(pv,3)+")"','"As uneven as the real one: "+PSFmt(cntHi)+" of "+PSFmt(nRep)+" random spirals (p = "+PSFmtD(pv,3)+")."')
    t.r('"Bars: random odd-dot spirals.  Red line: the real one."','"Bars: random spirals.  Red line far right: the pattern is real."')
    # about
    t.r('"Start the spiral at 41 (the Euler key) and"','"Start the spiral at 41 (Start, Euler) and"')
    t.r('"Spiral: press Random twice. The Random",\n    "odd dots keep the checkerboard look but"','"Spiral: tap Random twice. Dots on the odd",\n    "numbers keep the checkerboard look but"')
    t.r('"Start 17 and press Diag. How long is the"','"Start 17 and tap Diag. How long is the"')
    t.r('"References are in the PrimeSpiralLab notes."','"The next page lists the sources."')
    t.r('"About the Spiral ("+PSFmt(pgNo)+" of 6)"','"About the Spiral ("+PSFmt(pgNo)+" of "+PSFmt(SIZE(pagesL))+")"'); t.r('pgNo<6 THEN','pgNo<SIZE(pagesL) THEN'); t.r('{"Back","Next","","","","Exit"}','{"Back","Next","","","","Menu"}'); t.r('"About the Spiral","Exit");','"About the Spiral","Quit");')
    about(t,P,['Stein, Ulam & Wells (1964), American Mathematical','  Monthly 71(5)','Gardner (1964), Scientific American 210(3)','Hardy & Littlewood (1923), Acta Mathematica 44','Bateman & Horn (1962), Mathematics of Computation 16','Landau (1912), Jahresbericht der Deutschen','  Mathematiker-Vereinigung 21','The full references are in the PrimeSpiralLab notes.'],6)
    t.within('EXPORT PrimeSpiralLab_Claude()','WHILE pickNo','  pickNo:=1;\n','  PSHello();\n  pickNo:=1;\n')
    wr('PrimeSpiral',k1,t.t)
if __name__=='__main__': go2(1,2)
