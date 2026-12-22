"""fix_CipherLab3.py: builds CipherLab3_Claude 1.03 from 1.02 (round 122)"""
from ck import *
from cshare import *
S = Src('CipherLab3_Claude'); r = S.r
r('// Version 1.02, 21 Dec 2026,', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
//   a Help key on every page, with the words of that page, the limits and the reasons;
//   a race and a chart keep the time limit they were run with (a new limit used to
//     change the words of an old result);
//   a lane says "found" and not "p =", for two runners can find different primes of n;
//   the fitted lines are worked out once; a key left over from a menu is emptied before a
//   run and before a page; a form comes back after a refusal; and a key or a tap without
//   a job draws nothing.
// Version 1.02, 21 Dec 2026,''')
r('// This Lab teaches. Attack practice keys only:', LICENSE + '// This Lab teaches. Attack practice keys only:')
r('LOCAL c3PtL, c3GotL, c3JobBits, c3Live, c3LiveY, c3Rounds;\n', '''LOCAL c3PtL, c3GotL, c3JobBits, c3Live, c3LiveY, c3Rounds;
// the six soft keys; the time limits of the last race and of the chart;
// the fitted lines already worked out (an empty list where there is none yet)
LOCAL c3KeyNm, c3RaceLim, c3SerLim, c3FitC;
''')
r('        s = s + chr(int(v))', '        s = s + chr(int(v + 0.5))')
common(S, 'C3', 'c3')
r('C3Busy(txtS);\n', 'C3Busy(titleTxt, jobS);\nC3Guide(pgNo);\nC3Drain();\nC3BadPrime(numV);\n')
r('// C3Busy: an empty page', '''// C3Drain: empties the keys that are waiting (one second at most), so that the
// Enter that closed a menu cannot stop the run that comes next.
C3Drain()
BEGIN
  LOCAL kc, stopAt;
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
END;

// C3Busy: an empty page''')
# ---- the fits are kept
r('C3FitOf(rr, yKind);\n', 'C3FitOf(rr, yKind);\nC3FitNew(rr, yKind);\n')
r('// C3FitOf: the least-squares line', '''// C3FitOf: the line of C3FitNew, worked out once and then kept until the
// points on the chart change.
C3FitOf(rr, yKind)
BEGIN
  LOCAL kk, fitL;
  kk:=rr+4*(yKind-1);
  fitL:=c3FitC(kk);
  IF SIZE(fitL)==0 THEN
    fitL:=C3FitNew(rr,yKind);
    c3FitC(kk):=fitL;
  END;
  RETURN fitL;
END;

// C3FitNew: the least-squares line''')
i = S.t.index('// C3FitNew: the least-squares line'); S.t = S.t[:i] + S.t[i:].replace('\nC3FitOf(rr, yKind)\nBEGIN', '\nC3FitNew(rr, yKind)\nBEGIN', 1)
r('  fitL:=C3FitOf(3,1);\n  C3_Fit:=', '  c3FitC:=MAKELIST({},kk,1,8,1);\n  fitL:=C3FitOf(3,1);\n  C3_Fit:=')
# ---- the start
r('''  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  c3WidL:=MAKELIST(6,kk,1,95,1);''', '''  C3Busy("CipherLab 3: The Attack","");
  TEXTOUT_P("Getting ready ...",10,40,2,RGB(74,29,79));
  c3KeyNm:={"","","","","",""};
  c3WidL:=MAKELIST(6,kk,1,95,1);''')
r('  c3Limit:=1000; c3PyOK:=-1;\n', '  c3Limit:=1000; c3PyOK:=-1; c3RaceLim:=1000; c3SerLim:=1000;\n  c3FitC:=MAKELIST({},kk,1,8,1);\n')
r('''  TEXTOUT_P("This Lab teaches. Attack practice keys only.",4,188,1,RGB(190,0,0));
  TEXTOUT_P("Part 3 of CipherLab. Press Enter or tap OK to go on.",4,203,1,RGB(90,90,90));
''', '''  TEXTOUT_P("What to do: pick The race in the menu, and tap Go.",4,184,1,RGB(120,0,110));
  TEXTOUT_P("This Lab teaches. Attack practice keys only.",4,195,1,RGB(190,0,0));
  TEXTOUT_P("Part 3 of CipherLab, version 1.03, December 2026.",4,206,1,RGB(90,90,90));
''')
r('  C3Bar({"","","","","","OK"},0);\n  act:=C3Wait();\n', '  C3Bar({"","","","","","OK"});\n  act:=C3Wait(1);\n')
r('  C3Busy("Making a key of "+C3Fmt(bitsV)+" bits...");', '  C3Busy("CipherLab 3: The Attack","Making a key of "+C3Fmt(bitsV)+" bits ...");')
r('CHOOSE(pick,"The Key to Attack","The check key (64 bits)","A new key of 32 bits","A new key of 48 bits","A new key of 80 bits","A new key of 96 bits","A new key of 128 bits","A new key of 256 bits","The key made in Part 2");', 'CHOOSE(pick,"The Key to Attack",{"The check key (64 bits)","A new key of 32 bits","A new key of 48 bits","A new key of 80 bits","A new key of 96 bits","A new key of 128 bits","A new key of 256 bits","The key made in Part 2"});')
r('CHOOSE(pick,"How Long for One Key?","1 second","3 seconds","10 seconds","30 seconds");', 'CHOOSE(pick,"How Long for One Key?",{"1 second","3 seconds","10 seconds","30 seconds"});')
# ---- the small key
S.fn('C3SmallSet', '''
// C3SmallSet: the New key of the small key. Returns 1 when the key changed.
// A number that cannot be used is refused in words, and the form comes back.
C3SmallSet()
BEGIN
  LOCAL pick, pV, qV, okIn, msgS, phiV;
  pick:=0;
  CHOOSE(pick,"The Small Key",{"The usual example (61 x 53)","Choose the two primes","A random small key"});
  IF pick==0 THEN RETURN 0; END;
  IF pick==1 THEN
    c3Sp:=61; c3Sq:=53; c3Se:=17; c3Sm:=65;
    RETURN 1;
  END;
  IF pick==2 THEN
    pV:=c3Sp; qV:=c3Sq; msgS:="?";
    WHILE msgS<>"" DO
      okIn:=INPUT({{pV,[0]},{qV,[0]}},"Two Small Primes",{"p: ","q: "},{"A prime from 11 to 997","A different prime from 11 to 997"});
      IF okIn==0 THEN RETURN 0; END;
      msgS:=C3BadPrime(pV);
      IF msgS=="" THEN msgS:=C3BadPrime(qV); END;
      IF msgS=="" AND pV==qV THEN msgS:="The two primes must be different."; END;
      IF msgS<>"" THEN MSGBOX(msgS); END;
    END;
  ELSE
    pV:=C3RandPrime();
    REPEAT
      qV:=C3RandPrime();
    UNTIL qV<>pV;
  END;
  c3Sp:=pV; c3Sq:=qV; c3Sm:=65;
  phiV:=(pV-1)*(qV-1);
  c3Se:=17;
  IF C3Gcd(17,phiV)<>1 THEN c3Se:=C3FirstE(phiV); END;
  RETURN 1;
END;

// C3BadPrime: why numV cannot be one of the two small primes, "" when it can.
C3BadPrime(numV)
BEGIN
  IF numV<>IP(numV) OR numV<11 OR numV>997 THEN RETURN "p and q are whole numbers from 11 to 997."; END;
  IF C3IsPrime(numV)==0 THEN RETURN C3Fmt(numV)+" is not a prime: "+C3Fmt(C3Factor(numV))+" divides it."; END;
  RETURN "";
END;
''')
r('  act:=0; viewNo:=1; topLn:=1; needDo:=1;\n  WHILE act<>6 DO\n    IF needDo==1 THEN\n      nV:=c3Sp*c3Sq;', '  LOCAL drawV;\n  act:=0; viewNo:=1; topLn:=1; needDo:=1; drawV:=1; maxTop:=1;\n  WHILE act<>6 DO\n    IF needDo==1 THEN\n      nV:=c3Sp*c3Sq;')
S.cut('    C3Title("CipherLab 3: A Small Key");\n    maxTop:=1;', '// ---------------------------------------------------------------\n// Screen: the race.', '''    IF drawV==1 THEN
      C3Title("CipherLab 3: A Small Key");
      maxTop:=1;
      IF viewNo==1 THEN
        maxTop:=MAX(1,SIZE(tryL)-7);
        C3SmallTry(nV,tryL,topLn);
      END;
      IF viewNo==2 THEN
        maxTop:=MAX(1,SIZE(walkL)-6);
        C3SmallWalk(nV,walkL,gV,cV,topLn);
      END;
      IF viewNo==3 THEN C3SmallRho(nV,gV,cV); END;
      IF viewNo==4 THEN C3SmallRead(nV,gV); END;
      C3Bar({"New","Try",IFTE(viewNo==2,"Rho","Walk"),"Read","Help","Menu"});
    END;
    drawV:=0;
    act:=C3Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN needDo:=C3SmallSet(); END;
    IF act==2 THEN viewNo:=1; topLn:=1; END;
    IF act==3 THEN viewNo:=IFTE(viewNo==2,3,2); topLn:=1; END;
    IF act==4 THEN viewNo:=4; topLn:=1; END;
    IF act==5 THEN C3Guide(viewNo); END;
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
r('C3SmallScr()\nBEGIN', '// C3SmallScr: the four views of the small key: 1 Try, 2 Walk, 3 Rho, 4 Read.\nC3SmallScr()\nBEGIN')
# ---- the race
r('RETURN "p = "+C3FmtS(oneR(2)); END;\n', 'RETURN "found "+C3FmtS(oneR(2)); END;\n'); r('RETURN "p = "+C3FmtS(oneR(2))+"   after', 'RETURN "found "+C3FmtS(oneR(2))+" after'); r('RETURN "p = "+C3FmtS(oneR(2))+"   on try', 'RETURN "found "+C3FmtS(oneR(2))+" on try')
r('timeS:="over "+C3MsF(c3Limit);', 'timeS:="over "+C3MsF(c3RaceLim);'); r('"No runner found p in "+C3MsF(c3Limit)+". The key held."', '"No runner found p in "+C3MsF(c3RaceLim)+". The key held."')
r('TEXTOUT_P("running...",4,laneY+12', 'TEXTOUT_P("running ...  this one cannot be stopped",4,laneY+12'); r('"running...   any key stops this runner"', '"running ...  any key stops this runner"')
r('    C3Bar({"","","","","",""},0);\n  ELSE\n    IF c3FoundBy>0', '    C3Bar({"","","","","",""});\n  ELSE\n    IF c3FoundBy>0')
r('  ELSE\n    IF c3FoundBy>0 THEN\n      TEXTOUT_P("Winner: "', '  ELSE\n    oneR:=c3RaceL(4);\n    IF oneR(1)<>-1 AND c3Limit<>c3RaceLim THEN\n      TEXTOUT_P("The next race: "+C3MsF(c3Limit)+" for each runner. Go starts it.",4,205,1,RGB(120,0,110));\n      RETURN 0;\n    END;\n    IF c3FoundBy>0 THEN\n      TEXTOUT_P("Winner: "')
r('  C3Forget();\n  stopV:=0;\n  // 1: PPL\n', '  C3Forget();\n  c3RaceLim:=c3Limit;\n  C3Drain();\n  stopV:=0;\n  // 1: PPL\n')
S.cut('// C3RaceScr: returns 1', '// ---------------------------------------------------------------\n// Screen: read the message.', '''// C3RaceScr: the race. New changes the key or the time limit. Returns 1 when
// Read was pressed, so that the menu can open the Read screen next.
C3RaceScr()
BEGIN
  LOCAL act, drawV, pick;
  act:=0; drawV:=1;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C3RaceDraw(0);
      C3Bar({"New","Go","Read","","Help","Menu"});
    END;
    drawV:=0;
    act:=C3Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 OR act==130 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"The Race",{"Another key","Another limit (now "+C3MsF(c3Limit)+")"});
      IF pick==1 THEN C3PickKey(); END;
      IF pick==2 THEN C3PickLimit(); END;
    END;
    IF act==2 OR act==130 THEN C3RaceRun(); END;
    IF act==3 THEN RETURN 1; END;
    IF act==5 THEN C3Guide(5); END;
  END;
  RETURN 0;
END;

''')
# ---- read
r('  LOCAL oneR;\n  act:=0; topLn:=1; maxTop:=1;\n  WHILE act<>6 DO\n    C3Title("CipherLab 3: Read the Message");\n    nB:=SIZE(c3LockL);\n', '  LOCAL oneR, drawV;\n  act:=0; topLn:=1; maxTop:=1; drawV:=1;\n  WHILE act<>6 DO\n    IF drawV==1 THEN\n    C3Title("CipherLab 3: Read the Message");\n    nB:=SIZE(c3LockL);\n')
r('        C3Busy("Working out d and opening the blocks...");', '        C3Busy("CipherLab 3: Read the Message","Working out d and opening the blocks ...");')
r('"Break runs them again. On the Race screen, Limit gives them longer."', '"Break runs them again. New on the page The Race gives more time."')
r('" found p in "+C3MsF(c3FoundMs)', '" found a prime in "+C3MsF(c3FoundMs)'); r('"Finding p: "+C3MsF', '"Finding a prime: "+C3MsF')
S.cut('    C3Bar({"Key","Break","","","","Exit"},0);', '// ---------------------------------------------------------------\n// Screen: work against key size.', '''    C3Bar({"New","Break","","","Help","Menu"});
    END;
    drawV:=0;
    act:=C3Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      IF C3PickKey()==1 THEN topLn:=1; maxTop:=1; END;
    END;
    IF act==2 THEN
      C3RaceRun();
      C3RaceDraw(0);
      C3Bar({"","","","","","OK"});
      C3Wait(1);
      topLn:=1; maxTop:=1;
    END;
    IF act==5 THEN C3Guide(6); END;
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
i = S.t.index('C3ReadScr()\nBEGIN'); j = S.t.index('// ---------------------------------------------------------------', i); c = S.t[i:j]; x, y = c.split('    IF drawV==1 THEN\n'); y, z = y.split('    END;\n    drawV:=0;\n'); S.t = S.t[:i] + '// C3ReadScr: the message, once a runner has pulled the key apart.\n' + x + '    IF drawV==1 THEN\n' + ''.join('  ' + l + '\n' for l in y.split('\n')[:-1]) + '    END;\n    drawV:=0;\n' + z + S.t[j:]
# ---- work against key size
for a in ('RECT_P(4,193,8,197,C3RunnerCol(2),C3RunnerCol(2));\n    TEXTOUT_P("trying 3, 5, 7, ...",11,190,1,C3RunnerCol(2));', '    C3FitRow("trying 3, 5, 7, ...",C3RunnerCol(2),f2L,52);'): r(a, a.replace('C3RunnerCol(2)', 'C3RunnerCol(C3TryRunner())'))
r('". Limit "+C3MsF(c3Limit)+"."' if '". Limit "+C3MsF(c3Limit)+"."' in S.t else '".  Limit "+C3MsF(c3Limit)+"."', '".  Limit "+C3MsF(c3SerLim)+"."')
r('  IF modeV==1 THEN c3PtL:={}; c3Rounds:=0; END;\n', '  // the rounds of one chart all have the limit of the first\n  IF modeV==1 THEN\n    c3PtL:={}; c3Rounds:=0; c3SerLim:=c3Limit;\n  ELSE\n    c3Limit:=c3SerLim;\n  END;\n  c3FitC:=MAKELIST({},kk,1,8,1);\n')
r('  C3Bar({"","","","","",""},0);\n  C3Note("Making the keys...");', '  C3Bar({"","","","","",""});\n  C3Note("Making the keys ...");')
r('  C3Note("PPL tries 3, 5, 7, ...      Any key stops the run.");\n', '  C3Drain();\n  C3Note("PPL tries 3, 5, 7, ...      Any key stops the run.");\n')
r('      ratV:=(f1L(3)+f1L(2)*32)-(f2L(3)+f2L(2)*32);\n', '      ratV:=(f1L(3)+f1L(2)*32)-(f2L(3)+f2L(2)*32);\n      IF ratV>0 THEN\n'); r('" more bits of key, and no more.",4,168,1,RGB(0,0,0));\n', '" more bits of key, and no more.",4,168,1,RGB(0,0,0));\n      END;\n')
r('    IF f3L(1)>=3 AND (f1L(1)>=3 OR f2L(1)>=3) THEN\n      TEXTOUT_P("Walking is a better method: about half the slope.",4,182,1,RGB(74,29,79));\n    END;\n', '''    // the slope of walking beside that of trying, from the keys on this chart
    IF f2L(1)<3 THEN f2L:=f1L; END;
    IF f3L(1)>=3 AND f2L(1)>=3 THEN
      IF f3L(2)>0 AND f3L(2)<f2L(2) THEN
        TEXTOUT_P("Walking is the better method: its slope is "+C3FmtD(f3L(2)/f2L(2),2)+" of the slope of trying.",4,182,1,RGB(74,29,79));
      END;
    END;
''')
S.cut('C3SizeScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: stretch the line.', '''// C3SizeScr: the chart of all the keys. kindV 1: time; 2: tries and steps.
// fitV 1: the fitted lines in numbers.
C3SizeScr()
BEGIN
  LOCAL act, kindV, fitV, goV, drawV, ttlS;
  ttlS:="CipherLab 3: Work Against Key Size";
  act:=0; kindV:=1; fitV:=0; drawV:=1;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C3Title(ttlS);
      IF fitV==0 THEN
        C3Frame(kindV);
        IF SIZE(c3PtL)>0 THEN C3Note("Drawing the keys and fitting the lines ..."); END;
        C3DrawPts(kindV,1);
        C3ChartNote();
      ELSE
        C3FitDraw(kindV);
      END;
      C3Bar({"Run",IFTE(SIZE(c3PtL)>0,"More",""),IFTE(kindV==1,"Tries","Time"),IFTE(fitV==0,"Fit","Chart"),"Help","Menu"});
    END;
    drawV:=0;
    act:=C3Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 OR act==2 THEN
      goV:=1;
      IF act==1 THEN
        // a fresh start with the check keys
        goV:=C3PickLimit();
        IF goV==1 THEN goV:=2; END;
      ELSE
        IF c3Rounds>=6 THEN
          MSGBOX("Six rounds of keys are on the chart, and that is as many as it holds. Run starts over.");
          goV:=0;
        END;
      END;
      IF goV>0 THEN
        fitV:=0;
        c3LiveY:=kindV;
        C3SeriesRun(goV-1);
      END;
    END;
    IF act==3 THEN kindV:=3-kindV; END;
    IF act==4 THEN fitV:=1-fitV; END;
    IF act==5 THEN C3Guide(IFTE(fitV==1,9,6+kindV)); END;
  END;
  RETURN 0;
END;

''')
# ---- stretch
S.cut('C3StretchScr()\nBEGIN', '// ---------------------------------------------------------------\n// About the attack: pages of plain explanation.', '''// C3StretchScr: the fitted lines carried on: 1 Table, 2 Chart, 3 Record.
C3StretchScr()
BEGIN
  LOCAL act, viewNo, fTL, fWL, tryR, drawV;
  act:=0; viewNo:=1; drawV:=1;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C3Title("CipherLab 3: Stretch the Line");
      tryR:=C3TryRunner();
      fTL:=C3FitOf(tryR,1);
      fWL:=C3FitOf(3,1);
      IF viewNo==1 THEN C3StretchTable(fTL,fWL,tryR); END;
      IF viewNo==2 THEN C3StretchChart(fTL,fWL,tryR); END;
      IF viewNo==3 THEN C3StretchRecord(fWL); END;
      C3Bar({"Run","Table","Chart","Record","Help","Menu"});
    END;
    drawV:=0;
    act:=C3Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      IF C3PickLimit()==1 THEN
        c3LiveY:=1;
        C3SeriesRun(1);
      END;
    END;
    IF act>=2 AND act<=4 THEN viewNo:=act-1; END;
    IF act==5 THEN C3Guide(9+viewNo); END;
  END;
  RETURN 0;
END;

''')
guide(S, 'C3', '// ---------------------------------------------------------------\n// About the attack: pages of plain explanation.\n', [
 ['Small Key, Try', 'n is the product of two primes that nobody told you. Divide', 'n by 3, 5, 7 ... until nothing is left over.', '', 'Even numbers are skipped, for n is odd. The search never', 'has to go past the square root of n: if both primes were', 'larger, their product would be larger than n.', '', 'For n = 3,233 that takes 26 tries. Add two digits to n, and', 'the tries grow ten times. That is all that protects the', 'key.', 'New: two primes from 11 to 997.'],
 ['Small Key, Walk', "John Pollard's method of 1975. Start at 2; each step squares", 'the number, adds 1, and keeps the remainder after a', 'division by n (mod n).', '', 'Two walkers take the same path, one twice as fast. After', 'each turn, look at how far apart their numbers are, and', 'take the gcd of that and n: the largest number that', 'divides both.', 'Once the gcd is more than 1, it is a factor of n.', '', 'It takes about as many turns as the square root of p.'],
 ['Small Key, Rho', 'The same walk, seen with remainders mod p and mod q.', 'There are only p places, so the walk must come back to one', 'it has seen, and from there it goes round a loop.', 'The picture looks like the Greek letter rho.', '', 'On the loop the fast walker catches the slow one. Then', 'their numbers have the same remainder mod p, so p divides', 'the difference, and the gcd shows it.', '', 'Nobody has to know p to walk like this.'],
 ['Small Key, Read', 'With p and q known, the rest is the work of the owner of', 'the key: f = (p-1) x (q-1), then d from the algorithm of', 'Euclid, then m = c^d mod n.', '', 'mod is the remainder of a division: 65 mod 7 = 2.', '', 'So the lock is as strong as the job of finding p and q,', 'and no stronger.'],
 ['The Race', 'Four runners look for a prime of the same n, one after', 'another, and each may use up the time limit.', 'Trying: divide by 3, 5, 7 ... PPL and Python do the same', 'work; Python is quicker at it.', "Walking: Pollard's method, in Python.", 'The CAS: its command ifactors, which uses a sieve.', '', 'A bar is the time on a log scale: each mark is ten times', 'longer. Two runners can find different primes of n.', 'The CAS cannot be stopped by a key.', 'New: another key, or a limit of 1, 3, 10 or 30 seconds.', 'PPL takes part while n has 12 digits or fewer.'],
 ['Read the Message', 'Once a runner has found one prime, the other is n divided', 'by it. Then the program works out d as the owner of the', 'key did, and opens every block of the message.', '', 'If no runner found a prime, the message stays shut.', '', 'New: another key to attack.', 'Break: the four runners try again.'],
 ['Work Against Key Size, Time', 'Every runner is sent up through keys of 16, 18, 20 ... bits', 'until a key takes it longer than the limit.', 'Each dot is one key. The scale at the left is a log scale:', 'each line up is ten times longer. Work that grows by the', 'same factor for each bit gives a straight line here.', '', 'The lines are fitted by least squares.', '', 'Run starts over with the same check keys each time. More', 'adds a round of new keys, up to six rounds.'],
 ['Work Against Key Size, Tries', 'The same keys, but counted: how many numbers were tried,', 'or how many steps the walk took. A count does not depend', 'on how fast the calculator is.', '', 'Trying needs about half of p, and p is near the square root', 'of n: 2 bits more in n means 2 times the tries.', 'Walking needs about the square root of p: 4 bits more in n', 'means 2 times the steps.', '', "The CAS does not tell its steps, so it has no dots here."],
 ['The Fitted Lines', 'x10 every: how many bits more make the work ten times as', 'much. x2 every: how many bits double it.', 'r^2 says how much of the spread in the dots the line', 'accounts for: 1 = all of it.', 's is how far the dots lie from the line, as a rule, in', 'powers of ten: 0.30 is a factor of 2 up or down.', '', 'The 95% interval for the slope: if the runs were made again', 'and again, about 95 in 100 such intervals would hold the', 'true slope.', 'A line needs at least 3 keys.'],
 ['Stretch the Line, Table', 'The fitted lines, read off at the sizes of real keys. The', 'lines come from keys of 16 to about 100 bits, so this goes', 'far beyond what was measured.', '', 'The 95% prediction interval says where one new key of', '2,048 bits would fall if the line held all the way: it', 'takes in the scatter of the dots and the doubt about the', 'line. It cannot take in a better method.'],
 ['Stretch the Line, Chart', 'The same lines on a chart from 0 to 2,048 bits, with years', 'on a log scale: each line up is 10^15 times longer.', 'The small red box at the left is all that was measured.', 'The dashes are the age of the universe.', '', 'The orange curve is the best method known, the number', 'field sieve. It bends: each bit adds less work than the', 'bit before. It is drawn through the record of 2020, by a', 'rule of thumb, and is no more than a rough guide.'],
 ['Stretch the Line, Record', 'A line fitted to one method says nothing about another. The', 'fitted line gives a time for 829 bits that nobody could', 'wait for, and yet a key of 829 bits was pulled apart in', '2020, with a better method and many machines.', '', 'That is the danger of going beyond the data: the line can', 'be right about what was measured and still mislead.']])
about(S, 'C3')
r('  LOCAL pickNo, kk, nameL;\n', '  LOCAL pickNo, kk, nameL;\n  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n')
r('CHOOSE(pickNo,"CipherLab 3: The Attack","Choose the key to attack","A small key, by hand","The race: four runners","Read the message","Work against key size","Stretch the line","About the attack","Exit");', 'CHOOSE(pickNo,"CipherLab 3: The Attack",{"Choose the key to attack","A small key, by hand","The race: four runners","Read the message","Work against key size","Stretch the line","About the attack","Quit"});')
r('  RETURN C3_Bits;\nEND;', '  RETURN "CipherLab 3: see C3_N, C3_P, C3_Q and C3_Fit";\nEND;')
S.save()
