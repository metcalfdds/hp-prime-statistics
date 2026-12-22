"""fix_CipherLab2.py: builds CipherLab2_Claude 1.06 from 1.05 (round 122)"""
from ck import *
from cshare import *
S = Src('CipherLab2_Claude'); r = S.r; TT = 'CipherLab 2: '
r('// Version 1.05, 21 Dec 2026,', '''// Version 1.06, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
//   a Help key on every page, with the words of that page, the limits and the reasons;
//   a very small p-value reads "p < 0.001"; "1 multiplication", not "1 multiplications";
//   the form for e says how large e may be, and a form comes back after a refusal;
//   the Runs chart, full at 400 keys, can be started over; long jobs say so, a key left
//   over from a menu is emptied, and a key or a tap without a job draws nothing.
// Version 1.05, 21 Dec 2026,''')
r('// This Lab teaches how the lock works.', LICENSE + '// This Lab teaches how the lock works.')
r('LOCAL c2PyGot, c2PyMsA, c2PyMsB;\n', 'LOCAL c2PyGot, c2PyMsA, c2PyMsB;\nLOCAL c2KeyNm;   // the names of the six soft keys\n')
r('        s = s + chr(int(v))', '        s = s + chr(int(v + 0.5))')
common(S, 'C2', 'c2')
r('C2Pause(msV);\nC2TextW', 'C2Busy(titleTxt, jobS);\nC2Guide(pgNo);\nC2Pause(msV);\nC2TextW'); r('C2Busy(txtS);\n', '')
r('C2ICof(cntL);\nC2ChiDen', 'C2ICof(cntL);\nC2PTxt(pV);\nC2ChiDen')
r('// C2ChiDen: the height', '''// C2PTxt: a p-value in words: never 0.000 and never 1.000.
C2PTxt(pV)
BEGIN
  IF pV<0.0005 THEN RETURN "p < 0.001"; END;
  IF pV>=0.9995 THEN RETURN "p > 0.999"; END;
  RETURN "p = "+C2FmtD(pV,3);
END;

// C2ChiDen: the height''')
r('+"   p = "+C2FmtD(pV,3),4,159', '+"   "+C2PTxt(pV),4,159')
S.fn('C2PickText', picktext('C2', 'C2_Text', ['A short note (40 characters)', 'Two sentences (145 characters)', 'A paragraph (408 characters)'], 'DIM(newS)==0', 'The message needs at least one character.', 'C2Sample'))
# ---- the start
r('''  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  c2WidL:=MAKELIST(6,kk,1,95,1);''', '''  C2Busy("CipherLab 2: A Modern Lock","");
  TEXTOUT_P("Getting ready ...",10,40,2,RGB(74,29,79));
  c2KeyNm:={"","","","","",""};
  c2WidL:=MAKELIST(6,kk,1,95,1);''')
r('  IF c2CasOK==1 THEN\n    IF C2MakeKey', '  IF c2CasOK==1 THEN\n    TEXTOUT_P("Making a first key of 256 bits ...",10,96,2,RGB(74,29,79));\n    IF C2MakeKey')
r('''  TEXTOUT_P("This Lab teaches. Do not keep a real secret with it.",4,186,1,RGB(190,0,0));
  TEXTOUT_P("Part 2 of CipherLab. Press Enter or tap OK to go on.",4,203,1,RGB(90,90,90));
''', '''  TEXTOUT_P("What to do: pick A small lock in the menu, and tap Lock.",4,181,1,RGB(120,0,110));
  TEXTOUT_P("This Lab teaches. Do not keep a real secret with it.",4,193,1,RGB(190,0,0));
  TEXTOUT_P("Part 2 of CipherLab, version 1.06, December 2026.",4,205,1,RGB(90,90,90));
''')
r('  C2Bar({"","","","","","OK"},0);\n  act:=C2Wait();\n', '  C2Bar({"","","","","","OK"});\n  act:=C2Wait(1);\n')
# ---- the small lock: its forms
S.fn('C2SmallSet', '''
// C2SmallSet: the New key of the small lock. Returns 1 when the lock changed.
// A number that cannot be used is refused in words, and the form comes back.
C2SmallSet()
BEGIN
  LOCAL pick, pV, qV, eV, mV, okIn;
  LOCAL nV, phiV, msgS, gV;
  pick:=0;
  CHOOSE(pick,"The Small Lock",{"The usual example (61 x 53)","Choose the two primes","Choose e, the lock number","Choose m, the number to lock","A random small lock"});
  IF pick==0 THEN RETURN 0; END;
  nV:=c2Sp*c2Sq;
  phiV:=(c2Sp-1)*(c2Sq-1);
  IF pick==1 THEN
    c2Sp:=61; c2Sq:=53; c2Se:=17; c2Sm:=65;
    RETURN 1;
  END;
  IF pick==2 THEN
    pV:=c2Sp; qV:=c2Sq; msgS:="?";
    WHILE msgS<>"" DO
      okIn:=INPUT({{pV,[0]},{qV,[0]}},"Two Small Primes",{"p: ","q: "},{"A prime from 11 to 997","A different prime from 11 to 997"});
      IF okIn==0 THEN RETURN 0; END;
      msgS:=C2BadPrime(pV);
      IF msgS=="" THEN msgS:=C2BadPrime(qV); END;
      IF msgS=="" AND pV==qV THEN msgS:="The two primes must be different."; END;
      IF msgS<>"" THEN MSGBOX(msgS); END;
    END;
    c2Sp:=pV; c2Sq:=qV;
    phiV:=(pV-1)*(qV-1);
    IF c2Sm>=pV*qV THEN
      c2Sm:=65;
      MSGBOX("m has to be below n, so it is now 65.");
    END;
    IF c2Se>=phiV OR C2Gcd(c2Se,phiV)<>1 THEN
      c2Se:=C2FirstE(phiV);
      MSGBOX("e is now "+C2Fmt(c2Se)+", the smallest odd number that shares no factor with (p-1) x (q-1).");
    END;
    RETURN 1;
  END;
  IF pick==3 THEN
    eV:=c2Se; msgS:="?";
    WHILE msgS<>"" DO
      okIn:=INPUT({{eV,[0]}},"The Lock Number e (f = "+C2Fmt(phiV)+")",{"e: "},{"3 to "+C2Fmt(phiV-1)+", no factor shared with f"});
      IF okIn==0 THEN RETURN 0; END;
      msgS:="";
      IF eV<>IP(eV) OR eV<3 OR eV>=phiV THEN
        msgS:="e is a whole number from 3 to "+C2Fmt(phiV-1)+".";
      ELSE
        gV:=C2Gcd(eV,phiV);
        IF gV<>1 THEN msgS:=C2Fmt(eV)+" and f = "+C2Fmt(phiV)+" share the factor "+C2Fmt(gV)+", so no d would undo it. Try "+C2Fmt(C2FirstE(phiV))+"."; END;
      END;
      IF msgS<>"" THEN MSGBOX(msgS); END;
    END;
    c2Se:=eV;
    RETURN 1;
  END;
  IF pick==4 THEN
    mV:=c2Sm; msgS:="?";
    WHILE msgS<>"" DO
      okIn:=INPUT({{mV,[0]}},"The Number to Lock",{"m: "},{"A whole number from 2 to "+C2Fmt(nV-1)});
      IF okIn==0 THEN RETURN 0; END;
      msgS:="";
      IF mV<>IP(mV) OR mV<2 OR mV>=nV THEN
        msgS:="m is a whole number from 2 to "+C2Fmt(nV-1)+".";
        MSGBOX(msgS);
      END;
    END;
    c2Sm:=mV;
    RETURN 1;
  END;
  // a random small lock
  pV:=C2RandPrime();
  REPEAT
    qV:=C2RandPrime();
  UNTIL qV<>pV;
  phiV:=(pV-1)*(qV-1);
  REPEAT
    eV:=2*RANDINT(1,49)+1;
  UNTIL C2Gcd(eV,phiV)==1;
  c2Sp:=pV; c2Sq:=qV; c2Se:=eV;
  c2Sm:=RANDINT(2,pV*qV-1);
  RETURN 1;
END;

// C2BadPrime: why numV cannot be one of the two small primes, "" when it can.
C2BadPrime(numV)
BEGIN
  IF numV<>IP(numV) OR numV<11 OR numV>997 THEN RETURN "p and q are whole numbers from 11 to 997."; END;
  IF C2IsPrime(numV)==0 THEN RETURN C2Fmt(numV)+" is not a prime: "+C2Fmt(C2Factor(numV))+" divides it."; END;
  RETURN "";
END;
''')
r('C2SmallSet();\n', 'C2SmallSet();\nC2BadPrime(numV);\n')
r('C2Fmt(nSq)+" squarings and "+C2Fmt(nMul)+" multiplications do the work of "', 'C2Plural(nSq," squaring")+" and "+C2Plural(nMul," multiplication")+" do the work of "')
# ---- why: a line while it draws, and wiped before the last three lines
r('  accV:=1;\n  FOR lapNo FROM 1 TO 2 DO\n', '  TEXTOUT_P("Drawing two laps of the ring ...",4,188,1,RGB(74,29,79));\n  accV:=1;\n  FOR lapNo FROM 1 TO 2 DO\n')
r('  edV:=c2Se*dV;\n  TEXTOUT_P("f = "+C2Fmt(phiV)+" is "', '  RECT_P(0,176,319,217,RGB(255,255,255),RGB(255,255,255));\n  edV:=c2Se*dV;\n  TEXTOUT_P("f = "+C2Fmt(phiV)+" is "')
r('Press Set and choose another m', 'Press New and choose another m')
S.cut('C2SmallScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: make a key.', '''// C2SmallScr: the four views of the small lock: 1 Key, 2 Lock, 3 Unlock, 4 Why.
// A page is drawn when something on it changed.
C2SmallScr()
BEGIN
  LOCAL act, viewNo, topLn, needDo, nV, phiV;
  LOCAL dV, cV, eucL, lockL, unlockL, ordV;
  LOCAL maxTop, drawV, ttlS;
  ttlS:="CipherLab 2: Small Lock, ";
  act:=0; viewNo:=1; topLn:=1; needDo:=1; drawV:=1; maxTop:=1;
  WHILE act<>6 DO
    IF needDo==1 THEN
      nV:=c2Sp*c2Sq;
      phiV:=(c2Sp-1)*(c2Sq-1);
      eucL:=C2Euclid(phiV,c2Se);
      dV:=C2SmallD(eucL,phiV);
      lockL:=C2PowSteps(c2Sm,c2Se,nV);
      cV:=C2RowVal(lockL(SIZE(lockL)));
      unlockL:=C2PowSteps(cV,dV,nV);
      ordV:=-1;
      C2_Small:={c2Sp,c2Sq,nV,c2Se,dV,c2Sm,cV};
      topLn:=1;
      needDo:=0;
    END;
    IF drawV==1 THEN
      IF viewNo==1 THEN
        maxTop:=MAX(1,SIZE(eucL)-5);
        C2Title(ttlS+"Key");
        C2SmallKey(eucL,dV,topLn);
      END;
      IF viewNo==2 THEN
        maxTop:=MAX(1,SIZE(lockL)-7);
        C2Title(ttlS+"Lock");
        C2SmallPow(1,lockL,topLn,c2Sm,c2Se,nV);
      END;
      IF viewNo==3 THEN
        maxTop:=MAX(1,SIZE(unlockL)-7);
        C2Title(ttlS+"Unlock");
        C2SmallPow(2,unlockL,topLn,cV,dV,nV);
      END;
      IF viewNo==4 THEN
        maxTop:=1;
        C2Title(ttlS+"Why");
        IF ordV<0 THEN ordV:=C2Order(c2Sm,c2Sp,c2Sq); END;
        C2SmallWhy(nV,phiV,dV,ordV);
      END;
      C2Bar({"New","Key",IFTE(viewNo==2,"Unlock","Lock"),"Why","Help","Menu"});
    END;
    drawV:=0;
    act:=C2Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN needDo:=C2SmallSet(); END;
    IF act==2 THEN viewNo:=1; topLn:=1; END;
    IF act==3 THEN viewNo:=IFTE(viewNo==2,3,2); topLn:=1; END;
    IF act==4 THEN viewNo:=4; topLn:=1; END;
    IF act==5 THEN C2Guide(viewNo); END;
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
# ---- make a key
r('  C2Busy("Looking for two primes of "+C2Fmt(bitsV/2)+" bits...");\n', '  C2Busy("CipherLab 2: Make a Key","Looking for two primes of "+C2Fmt(bitsV/2)+" bits ...");\n')
r('"d is the one number with  e x d = 1  (mod (p-1) x (q-1))."', '"d is the one number below (p-1) x (q-1) that makes"'); r('"Euclid\'s algorithm finds it at once, for the owner of p and q."', '"e x d leave the remainder 1. Euclid finds it from p and q."')
S.cut('C2KeyScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: lock and unlock the message.', '''// C2KeyScr: the three views of the key: 1 p and q, 2 n and e, 3 d.
C2KeyScr()
BEGIN
  LOCAL act, viewNo, topLn, pick, sizeL, maxTop;
  LOCAL nameL, drawV;
  act:=0; viewNo:=1; topLn:=1; maxTop:=1; drawV:=1;
  sizeL:={64,128,256,512,1024,2048};
  nameL:={"64 bits (n has 20 digits)","128 bits (39 digits)","256 bits (77 or 78 digits)","512 bits (154 or 155 digits)","1,024 bits (309 digits)","2,048 bits (617 digits)"};
  // a G1 would need too long for the largest size
  IF C2OnG1()==1 THEN sizeL:=SUB(sizeL,1,5); nameL:=SUB(nameL,1,5); END;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C2Title("CipherLab 2: Make a Key");
      IF viewNo==1 THEN maxTop:=C2DrawPQ(topLn); END;
      IF viewNo==2 THEN maxTop:=C2DrawNE(topLn); END;
      IF viewNo==3 THEN maxTop:=C2DrawD(topLn); END;
      C2Bar({"New","p q","n e","d","Help","Menu"});
    END;
    drawV:=0;
    act:=C2Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"A New Key: How Large?",CONCAT({"Another one of "+C2Fmt(c2NBits)+" bits"},CONCAT(nameL,{"The check key (256 bits)"})));
      IF pick==1 THEN C2NewKey(c2NBits,0); END;
      IF pick>1 AND pick<=SIZE(sizeL)+1 THEN C2NewKey(sizeL(pick-1),0); END;
      IF pick==SIZE(sizeL)+2 THEN C2NewKey(256,1); END;
      IF pick>0 THEN topLn:=1; END;
    END;
    IF act>=2 AND act<=4 THEN viewNo:=act-1; topLn:=1; END;
    IF act==5 THEN C2Guide(4+viewNo); END;
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
r('  LOCAL hb, tries, okV, tA, msA, msB;\n  hb:=bitsV/2;', '  LOCAL hb, tries, okV, tA, msA, msB;\n  LOCAL okP, okQ;\n  hb:=bitsV/2;')
r('    C2Do("c2zp:=nextprime(c2za)");', '    okP:=C2Do("c2zp:=nextprime(c2za)");'); r('    C2Do("c2zq:=nextprime(c2zb)");', '    okQ:=C2Do("c2zq:=nextprime(c2zb)");')
r('    IF C2Cas("gcd(65537,c2zf)")=="1" AND C2Cas("c2zp-c2zq")<>"0" THEN\n', '    IF okP==1 AND okQ==1 AND C2Cas("gcd(65537,c2zf)")=="1" AND C2Cas("c2zp-c2zq")<>"0" THEN\n')
r('  IF okV==0 THEN RETURN 0; END;\n  c2Mode:=modeV;', '  IF okV==0 THEN\n    // the key from before goes back into the CAS\n    IF C2_N<>"" THEN C2Do("c2zn:="+C2_N); C2Do("c2zd:="+C2_D); END;\n    RETURN 0;\n  END;\n  c2Mode:=modeV;')
# ---- lock and unlock
S.cut('C2MsgScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: count the letters of the locked text.', '''// C2MsgScr: the three views of one block: 1 Number, 2 Lock, 3 Unlock.
C2MsgScr()
BEGIN
  LOCAL act, viewNo, topLn, blkNo, nB, maxTop;
  LOCAL drawV, ttlS;
  ttlS:="CipherLab 2: Lock and Unlock";
  act:=0; viewNo:=1; topLn:=1; blkNo:=1; maxTop:=1; drawV:=1;
  WHILE act<>6 DO
    IF c2MsgFor<>C2_N+"|"+C2_Text THEN
      C2Busy(ttlS,"Locking and unlocking the message ...");
      C2MakeBlocks();
      blkNo:=1; topLn:=1;
    END;
    nB:=SIZE(c2MsgL);
    IF drawV==1 THEN
      C2Title(ttlS);
      IF viewNo==1 THEN maxTop:=C2DrawNumber(blkNo,topLn); END;
      IF viewNo==2 THEN maxTop:=C2DrawLock(blkNo,topLn); END;
      IF viewNo==3 THEN maxTop:=C2DrawUnlock(blkNo,topLn); END;
      C2Bar({"New","Number",IFTE(viewNo==2,"Unlock","Lock"),IFTE(nB>1,"Block",""),"Help","Menu"});
    END;
    drawV:=0;
    act:=C2Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN C2PickText(); END;
    IF act==2 THEN viewNo:=1; topLn:=1; END;
    IF act==3 THEN viewNo:=IFTE(viewNo==2,3,2); topLn:=1; END;
    IF act==5 THEN C2Guide(7+viewNo); END;
    IF nB>1 AND (act==4 OR act==107 OR act==108) THEN
      blkNo:=blkNo+IFTE(act==107,-1,1);
      IF blkNo>nB THEN blkNo:=1; END;
      IF blkNo<1 THEN blkNo:=nB; END;
      topLn:=1; drawV:=1;
    END;
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
# ---- count
S.cut('C2CountScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: a second opinion from MicroPython.', '''// C2CountScr: the letter counts of the locked blocks (view 1), and the
// chi-squares of many keys (view 2).
C2CountScr()
BEGIN
  LOCAL act, viewNo, kk, nAdd, chiV, drawV;
  LOCAL pick, ttlS;
  ttlS:="CipherLab 2: Count the Letters";
  act:=0; viewNo:=1; drawV:=1;
  WHILE act<>6 DO
    IF c2MsgFor<>C2_N+"|"+C2_Text THEN
      C2Busy(ttlS,"Locking the message ...");
      C2MakeBlocks();
    END;
    IF c2CntFor<>c2MsgFor THEN
      c2CntL:=C2Count26(c2LockL,c2Keep);
      C2_Counts:=c2CntL;
      C2_Chi:=C2ChiFlat(c2CntL);
      c2RunL:={C2_Chi};
      C2_Runs:=c2RunL;
      c2CntFor:=c2MsgFor;
    END;
    IF drawV==1 THEN
      C2Title(ttlS);
      IF viewNo==1 THEN C2DrawCount(); END;
      IF viewNo==2 THEN C2DrawRuns(); END;
      C2Bar({"New",IFTE(viewNo==1,"Runs","Chart"),"+1","+20","Help","Menu"});
    END;
    drawV:=0;
    act:=C2Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"Count the Letters",{"Another message","Start the Runs chart over"});
      IF pick==1 THEN C2PickText(); END;
      IF pick==2 THEN c2CntFor:=""; viewNo:=2; END;
    END;
    IF act==2 THEN viewNo:=3-viewNo; END;
    IF act==5 THEN C2Guide(10+viewNo); END;
    IF act==3 OR act==4 THEN
      IF SIZE(c2RunL)>=400 THEN
        MSGBOX("The chart is full at 400 keys. New can start it over.");
      ELSE
        IF viewNo==1 THEN C2Title(ttlS); C2DrawRuns(); END;
        viewNo:=2;
        nAdd:=MIN(IFTE(act==4,20,1),400-SIZE(c2RunL));
        kk:=1;
        WHILE kk<=nAdd DO
          RECT_P(0,190,319,217,RGB(255,255,255),RGB(255,255,255));
          TEXTOUT_P("Key "+C2Fmt(kk)+" of "+C2Fmt(nAdd)+": making it, locking, counting. Any key stops.",4,197,1,RGB(74,29,79));
          chiV:=C2OneRun();
          IF chiV>=0 THEN c2RunL(SIZE(c2RunL)+1):=chiV; END;
          kk:=kk+1;
          IF kk<=nAdd THEN
            C2Title(ttlS);
            C2DrawRuns();
            IF C2Pause(1)==1 THEN kk:=nAdd+1; END;
          END;
        END;
        C2_Runs:=c2RunL;
      END;
    END;
  END;
  RETURN 0;
END;

''')
# ---- python
r('  LOCAL yy, tA, msA, msB, maxTop, sameV;\n  act:=0; blkNo:=1; needRun:=1; topLn:=1; msA:=0; msB:=0;\n  WHILE act<>6 DO\n    C2Title("CipherLab 2: A Second Opinion");\n', '  LOCAL yy, tA, msA, msB, maxTop, sameV;\n  LOCAL drawV, ttlS;\n  ttlS:="CipherLab 2: A Second Opinion";\n  act:=0; blkNo:=1; needRun:=1; topLn:=1; msA:=0; msB:=0; drawV:=1;\n  WHILE act<>6 DO\n')
r('      C2Busy("Locking the message...");', '      C2Busy(ttlS,"Locking the message ...");'); r('      C2Busy("Python is locking and unlocking block "+C2Fmt(blkNo)+"...");', '      C2Busy(ttlS,"Python is locking and unlocking block "+C2Fmt(blkNo)+" ...");')
r('      needRun:=0;\n      topLn:=1;\n      C2Title("CipherLab 2: A Second Opinion");\n    END;\n', '      needRun:=0;\n      topLn:=1;\n    END;\n    IF drawV==1 THEN\n    C2Title(ttlS);\n')
S.cut('    C2Bar({"Again","Block","","","","Exit"},0);', '    IF act==102 AND topLn>1', '''    C2Bar({"New","Again",IFTE(nB>1,"Block",""),"","Help","Menu"});
    END;
    drawV:=0;
    act:=C2Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN C2PickText(); END;
    IF act==2 THEN needRun:=1; END;
    IF act==5 THEN C2Guide(13); END;
    IF nB>1 AND (act==3 OR act==107 OR act==108) THEN
      blkNo:=blkNo+IFTE(act==107,-1,1);
      IF blkNo>nB THEN blkNo:=1; END;
      IF blkNo<1 THEN blkNo:=nB; END;
      needRun:=1; drawV:=1;
    END;
''')
i = S.t.index('C2PyScr()\nBEGIN'); a, b = S.t[:i], S.t[i:]; j = b.index('// ---------------------------------------------------------------'); c = b[:j]
c = c.replace('IF act==102 AND topLn>1 THEN topLn:=topLn-1; END;', 'IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;').replace('IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; END;', 'IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;')
x, y = c.split('    IF drawV==1 THEN\n    C2Title(ttlS);\n'); y, z = y.split('    END;\n    drawV:=0;\n'); c = x + '    IF drawV==1 THEN\n      C2Title(ttlS);\n' + ''.join('  ' + l + '\n' if l else '\n' for l in y.split('\n')[:-1]) + '    END;\n    drawV:=0;\n' + z; S.t = a + '// C2PyScr: one block locked by the CAS and by MicroPython.\n' + c + b[j:]
# ---- help
guide(S, 'C2', '// ---------------------------------------------------------------\n// About the modern lock: pages of plain explanation.\n', [
 ['Small Lock, Key', 'mod is the remainder of a division: 65 mod 7 = 2, since', '65 = 9 x 7 + 2.', 'p and q are two primes, numbers that only 1 and they', 'themselves divide. n = p x q is public.', '', "Euclid's algorithm: divide, keep the remainder, divide", 'again, until nothing is left. The right column says how', "many e's each remainder is worth. The row that ends in 1", 'gives d, and then e x d leaves the remainder 1 after a', 'division by f.', 'New: p and q from 11 to 997, e above 2 and below f.'],
 ['Small Lock, Lock', 'c = m^e mod n: multiply m by itself e times, and keep the', 'remainder after a division by n. Taking the remainder at', 'every step gives the same answer, so no number gets long.', '', 'The short way: write e in base 2. Each bit is one row.', 'Square the number so far; where the bit is 1, multiply by', 'm once more. For e = 17 that is 5 steps and not 16.', '', 'Anyone can do this: e and n are public.'],
 ['Small Lock, Unlock', 'The same sum with d in place of e: m = c^d mod n.', 'The number that was locked comes back.', '', 'Only someone who knows d can do it. d comes from p and q,', 'and those are secret.', '', 'With small primes the lock is easy to break: divide n by', '3, 5, 7, 11 ... until one of them fits. With primes of', 'hundreds of digits nobody can.'],
 ['Small Lock, Why', 'Take the powers of m: m, m^2, m^3 ... and keep the', 'remainders after a division by n. Sooner or later one of', 'them is 1, and from there the same numbers come again.', 'Each dot is one power; its height is the remainder.', 'The second picture is the next lap, and it is the same.', '', 'e x d is a whole number of laps and 1 step more. So m', 'raised to the power e x d stops on m.', '', 'New can choose another m.'],
 ['Make a Key, p and q', 'Two primes, picked at random. The program takes a random', 'number of the right length and goes up from it until it', 'meets a prime; the line above each box says how far.', 'The CAS calls a number a prime after tests that a number', 'with factors has almost no way to pass.', '', 'A bit is one digit in base 2. A key of 256 bits is a', 'number n of 77 or 78 digits. New makes another key.', 'On a G1 the largest size is 1,024 bits.', 'Up and Down move through a long number.'],
 ['Make a Key, n and e', 'The public key is n and e. Print it in the newspaper if', 'you like: it can lock a message, and cannot open one.', '', 'e is 65,537 for every key. It is a prime, and in base 2', 'it is a 1, fifteen 0s and a 1, so locking is quick.', '', 'To open a message you need d, and to find d you need p and', 'q. n is p x q, but getting p and q back from a long n is', 'the hard part.'],
 ['Make a Key, d', 'The private key. Whoever holds d can open every message', 'that was locked with n and e.', '', "It comes from Euclid's algorithm on e and (p-1) x (q-1),", 'the same steps as in the small lock.', '', 'The check line: e x d divided by (p-1) x (q-1) leaves the', 'remainder 1. That is what makes d undo e.', '', 'A real private key never leaves its owner. This one is', 'here to look at, so keep no secret with it.'],
 ['Lock and Unlock, Number', 'RSA locks numbers, so the text becomes a number first.', 'Every character has a code: A is 65, B is 66, a space 32.', 'The codes are read as the digits of one long number in', 'base 256, as 3 5 2 is read as 352 in base 10.', '', 'The number m has to be smaller than n. A long message is', 'cut into blocks that fit.', '', 'Block, or Left and Right: the next block.', 'New: another message, up to 450 characters.'],
 ['Lock and Unlock, Lock', 'c = m^65,537 mod n: raise m to the power 65,537 and keep', 'the remainder after a division by n. That is the locked', 'block.', '', 'The time is the CAS working on all the blocks.', '', 'The same words in the same place give the same number. A', 'listener could see that, and could try out guesses. Real', 'systems mix fresh random digits into every block first.'],
 ['Lock and Unlock, Unlock', 'c^d mod n gives m back, and m read in base 256 is the text', 'again.', '', 'The program puts all the blocks together and compares them', 'with the message, character for character. The line at the', 'end says what it found.', '', 'Unlocking takes longer than locking, for d is as long as n', 'and e has 5 digits.'],
 ['Count the Letters, Chart', 'The locked numbers are written in base 26 and read as the', 'letters A to Z. If the lock hides everything, all 26 turn', 'up about equally often.', 'Chi-square measures how far the counts are from equal ones:', '(count - expected)^2 / expected, added up over 26 letters.', '', 'p is the probability of a chi-square this large or larger', 'when all letters are equally likely. Below 0.05 is rare,', 'but it still happens for 1 key in 20.', 'The index of coincidence is the probability that two', 'letters picked at random are the same.'],
 ['Count the Letters, Runs', 'One key can give a large chi-square by luck. So lock the', 'same message with many keys, and look at all of them.', 'Each mark is one key. The curve is what random letters', 'give: about 25 on average, over 37.7 for 1 in 20.', '', 'If the lock let something through, the marks would lie to', 'the right of the curve.', '', '+1 and +20 make more keys; any key on the calculator stops', 'them. The chart holds 400. New can start it over.'],
 ['A Second Opinion', 'A program can be wrong in a way that its own checks miss.', 'So the block is locked once more by another program, in', 'MicroPython, which has whole numbers of any length.', 'If both give the same digits, a slip in one of them is', 'very unlikely.', '', 'Python also checks the key: p x q = n, both are primes,', 'e x d leaves the remainder 1, and unlocking gives m back.', '', 'New: another message. Again: the same block once more.', 'Block, or Left and Right: the next block.']])
about(S, 'C2')
# ---- the end
r('  LOCAL pickNo, kk, nameL;\n', '  LOCAL pickNo, kk, nameL;\n  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n')
r('CHOOSE(pickNo,"CipherLab 2: A Modern Lock","Choose the message","A small lock, worked by hand","Make a key","Lock and unlock the message","Count the locked letters","A second opinion: Python","About the modern lock","Exit");', 'CHOOSE(pickNo,"CipherLab 2: A Modern Lock",{"Choose the message","A small lock, worked by hand","Make a key","Lock and unlock the message","Count the locked letters","A second opinion: Python","About the modern lock","Quit"});')
r('  RETURN C2_Bits;\nEND;', '  RETURN "CipherLab 2: see C2_N, C2_D and C2_Locked";\nEND;')
S.t = re.sub(r'\bc2PyGot\b', 'c2PyAns', S.t)     # it differed from the routine C2PYGOT in its case only
S.save()
