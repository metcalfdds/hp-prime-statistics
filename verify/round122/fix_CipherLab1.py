"""fix_CipherLab1.py: builds CipherLab1_Claude 1.04 from 1.03 (round 122)"""
from ck import *
S = Src('CipherLab1_Claude'); r = S.r
S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.03, 21 Dec 2026,', '''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
//   a Help key on every page, with the words of that page, the limits and the reasons;
//   Length takes the shortest length whose bar reaches English's own 0.066 (it took the
//     shortest one near the tallest bar, and for the keyword A it said 5);
//   Slide, Break and Enigma no longer judge a message by the 5% line of chi-square,
//     which the page A Caution about Chi-Square says not to do;
//   Weigh the Evidence draws the new letter alone, and the Homophonic Code works out only
//     what the page shows; long jobs say so, and a key left over from a menu is emptied;
//   a form comes back after a refusal, and a key or a tap without a job draws nothing.
// Version 1.03, 21 Dec 2026,''')
r('//                chi-square fall\n', '//                chi-square fall; the lowest so far is kept in sight\n')
r('''//      change the
//                key''' if '//      change the\n//                key' in S.t else '//                change the key\n', '//                change the key; New types one\n')
r('// This Lab teaches how codes are broken.', '''// Soft keys: New changes the message, the shift, the keyword or the key;
// Help explains the page in sight; Menu, or Esc, goes back to the menu.
//
// FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with the file and
// credit the author if you pass it on.  Provided as is, with no warranty.
// A teaching aid: not validated for forensic, clinical or legal use.
//
// This Lab teaches how codes are broken.''')
r('LOCAL c1HKey, c1HNum, c1HPool, c1HTab, c1HX0;\n', '''LOCAL c1HKey, c1HNum, c1HPool, c1HTab, c1HX0;
// the names of the six soft keys; how often each code was used in the last
// lock; how many letters the chart of evidence in G2 holds (-1: none)
LOCAL c1KeyNm, c1HCnt, c1BanN;
''')
for a, b in (('C1Bar(keyNames, hiNo);', 'C1Bar(keyNames);'), ('C1Wait();\nC1Pause', 'C1Wait(useV);\nC1Busy(titleTxt, jobS);\nC1Guide(pgNo);\nC1Pause'), ('C1DrawSlide(cntL, nLet, tryS);\n', 'C1DrawSlide(cntL, nLet, tryS, lowV, lowS);\n'), ('C1BanSeg(xa, dbA, xb, dbB, colr, thickV);\nC1BanDraw(letL, nRead, nShow);', 'C1BanSeg(xa, dbA, xb, dbB, colr, onV);\nC1BanDraw(histL, nRead, nShow);')): r(a, b)
# ---- the length of the keyword
S.fn('C1PickLen', '''
// C1PickLen: the shortest length whose bar reaches the rate of English, 0.0655;
// when none does, the shortest one whose bar is within 0.006 of the tallest.
// (Version 1.03 used the second rule alone, and took a taller bar further on
// for the answer when a shorter keyword was right: verify/round122 has the
// trial, in which the keyword was found more often at every size of message.)
C1PickLen(icL)
BEGIN
  LOCAL kk, needV;
  needV:=MIN(0.0655,MAX(icL)-0.006);
  FOR kk FROM 1 TO SIZE(icL) DO
    IF icL(kk)>=needV THEN RETURN kk; END;
  END;
  RETURN 1;
END;
''')
# ---- homophonic: the counts are taken while locking
r('''  LOCAL outS, xV, kk, ch, gapV, poolL, nTok;
  outS:=""; xV:=c1HX0; gapV:=0; nTok:=0;
''', '''  LOCAL outS, xV, kk, ch, gapV, poolL;
  LOCAL nTok, cV;
  outS:=""; xV:=c1HX0; gapV:=0; nTok:=0;
  c1HCnt:=MAKELIST(0,kk,1,100,1);
''')
r('''      outS:=outS+C1HTwo(poolL((xV MOD SIZE(poolL))+1));
''', '''      cV:=poolL((xV MOD SIZE(poolL))+1);
      c1HCnt(cV+1):=c1HCnt(cV+1)+1;
      outS:=outS+C1HTwo(cV);
''')
r('// between two letters becomes one /. Returns the codes as text.', '// between two letters becomes one /. Returns the codes as text, and leaves\n// how often each code was used in c1HCnt.')
S.cut('// C1HCount: how often each code', '// C1HIC:', ''); r('C1HCount(txtS);\n', '')
# ---- the soft keys, the wait, the note for a long job
S.fn('C1Bar', '''
// C1Bar: the six soft keys.  keyNames is a list of six names; an empty name
// leaves a key blank.
C1Bar(keyNames)
BEGIN
  c1KeyNm:=keyNames;
  DRAWMENU(keyNames);
END;
''')
S.fn('C1Wait', '''
// C1Wait: waits for something that has a job.  Keys left over from a menu, a
// form or a long job are emptied first (one second at most), and a finger still
// on the screen has to lift.  useV 0: the soft keys that have a name, Esc, Enter
// and the arrows; useV 1: also a tap above the soft keys; useV 2: also the keys
// that carry a letter.  Anything else is passed over.  Returns 1 to 6 for the
// soft keys, 199 for a tap (its place is left in c1TapX and c1TapY), or 100 +
// key number for a key (Esc 104, Enter 130, Up 102, Left 107, Right 108, Down 112).
C1Wait(useV)
BEGIN
  LOCAL kc, mseL, tapPt, slotN, got, stopAt;
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
  REPEAT mseL:=MOUSE; UNTIL SIZE(mseL(1))==0;
  got:=0;
  WHILE got==0 DO
    kc:=GETKEY;
    IF kc>=0 THEN
      IF POS({2,4,7,8,12,30},kc)>0 THEN got:=100+kc; END;
      IF useV==2 THEN
        IF C1KeyLetter(kc)>=0 THEN got:=100+kc; END;
      END;
    END;
    mseL:=MOUSE;
    tapPt:=mseL(1);
    IF got==0 AND SIZE(tapPt)>1 THEN
      c1TapX:=tapPt(1);
      c1TapY:=tapPt(2);
      IF c1TapY>=219 THEN
        slotN:=MAX(1,MIN(6,IP(c1TapX/53.3)+1));
        IF c1KeyNm(slotN)<>"" THEN got:=slotN; END;
      ELSE
        IF useV>0 THEN got:=199; END;
      END;
      // Wait for the finger to lift, so a lift cannot fall on the next
      // screen (a CHOOSE box, say) and cancel it.
      REPEAT mseL:=MOUSE; UNTIL SIZE(mseL(1))==0;
    END;
  END;
  RETURN got;
END;

// C1Busy: an empty page that says what the program is working on.
C1Busy(titleTxt, jobS)
BEGIN
  C1Title(titleTxt);
  TEXTOUT_P(jobS,10,96,2,RGB(74,29,79));
END;
''')
# ---- lines of text: word by word
S.fn('C1Lines', '''
// C1Lines: breaks a message into lines no wider than maxPx screen
// points, at spaces where it can. Returns a list of strings.
// (Version 1.04 goes word by word, with the widths summed up once.)
C1Lines(codeL, maxPx)
BEGIN
  LOCAL lineL, txtS, sumL, nCh, kk, aa;
  LOCAL zz, curA, curZ, cutN;
  lineL:={}; nCh:=SIZE(codeL);
  IF nCh==0 THEN RETURN lineL; END;
  txtS:=CHAR(codeL)+" ";
  // sumL(k): how wide the first k - 1 characters are
  sumL:=MAKELIST(0,kk,1,nCh+1,1);
  FOR kk FROM 1 TO nCh DO sumL(kk+1):=sumL(kk)+c1WidL(MAX(1,MIN(95,codeL(kk)-31))); END;
  aa:=1; curA:=0; curZ:=0;
  WHILE aa<=nCh DO
    IF codeL(aa)==32 THEN
      aa:=aa+1;
    ELSE
      // the word goes from aa to zz
      zz:=aa+INSTRING(MID(txtS,aa,nCh+2-aa)," ")-2;
      IF curA==0 THEN
        curA:=aa;
      ELSE
        IF sumL(zz+1)-sumL(curA)>maxPx THEN
          lineL(SIZE(lineL)+1):=MID(txtS,curA,curZ-curA+1);
          curA:=aa;
        END;
      END;
      curZ:=zz;
      WHILE sumL(curZ+1)-sumL(curA)>maxPx DO
        // a word too long for one line is cut here
        cutN:=curA;
        WHILE sumL(cutN+2)-sumL(curA)<=maxPx DO cutN:=cutN+1; END;
        lineL(SIZE(lineL)+1):=MID(txtS,curA,cutN-curA+1);
        curA:=cutN+1;
      END;
      aa:=zz+1;
    END;
  END;
  IF curA>0 THEN lineL(SIZE(lineL)+1):=MID(txtS,curA,curZ-curA+1); END;
  RETURN lineL;
END;
''')
# ---- the message
S.fn('C1PickText', '''
// C1PickText: chooses the message. Returns 1 if it changed.
C1PickText()
BEGIN
  LOCAL pick, txtS, newS, okIn, doneV;
  pick:=0;
  CHOOSE(pick,"Choose the Message",{"A short note (33 letters)","Two sentences (114 letters)","A paragraph (331 letters)","Type my own"});
  IF pick==0 THEN RETURN 0; END;
  IF pick<=3 THEN
    C1_Text:=C1Sample(pick);
    RETURN 1;
  END;
  txtS:=""; doneV:=0;
  WHILE doneV==0 DO
    okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 450 characters"});
    IF okIn==0 THEN RETURN 0; END;
    newS:=C1Clean(txtS);
    IF C1Total(C1CountL(ASC(newS+" ")))==0 THEN
      MSGBOX("The message needs at least one letter from A to Z.");
    ELSE
      doneV:=1;
      IF DIM(txtS)>450 THEN MSGBOX("The message was longer than 450 characters, so its end was left out."); END;
    END;
  END;
  C1_Text:=newS;
  RETURN 1;
END;
''')
# ---- the start
r('''  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  c1WidL:=MAKELIST(6,kk,1,95,1);''', '''  C1Busy("CipherLab 1: Old Codes","");
  TEXTOUT_P("Getting ready ...",10,40,2,RGB(74,29,79));
  c1KeyNm:={"","","","","",""}; c1BanN:=-1;
  c1WidL:=MAKELIST(6,kk,1,95,1);''')
r('  TEXTOUT_P("This Lab teaches. Its codes keep no real secret.",4,186,1,RGB(190,0,0));\n  TEXTOUT_P("Part 1 of CipherLab. Press Enter or tap OK to go on.",4,203,1,RGB(90,90,90));\n', '''  TEXTOUT_P("What to do: pick Shift code in the menu, and tap Break.",4,181,1,RGB(120,0,110));
  TEXTOUT_P("This Lab teaches. Its codes keep no real secret.",4,193,1,RGB(190,0,0));
  TEXTOUT_P("Part 1 of CipherLab, version 1.04, December 2026.",4,205,1,RGB(90,90,90));
''')
r('  C1Bar({"","","","","","OK"},0);\n  act:=C1Wait();\n', '  C1Bar({"","","","","","OK"});\n  act:=C1Wait(1);\n')
# ---- slide and break
S.cut('  IF chiV<=37.65 THEN\n    TEXTOUT_P("At or under', '  TEXTOUT_P("Slide with Left and Right,', '''  // version 1.04: no verdict from the 5% line, which holds for long texts only;
  // the lowest place so far is what the student looks for
  TEXTOUT_P("Smaller = closer to English. Lowest so far: "+C1FmtD(lowV,1)+", moved back "+C1Fmt(lowS)+".",4,177,1,RGB(0,110,0));
''')
r('C1DrawSlide(cntL, nLet, tryS)\nBEGIN', 'C1DrawSlide(cntL, nLet, tryS, lowV, lowS)\nBEGIN')
r('// C1BreakFrame: the axis, the shift numbers and the 5% line.', '// C1BreakFrame: the axis and the shift numbers.'); S.cut('  yc:=118-IP(LOG(37.65)', 'END;\n\nC1ShiftScr()', ''); r('  LOCAL ss, yc, xa;\n  LINE_P(4,118', '  LOCAL ss, xa;\n  LINE_P(4,118'); r('C1BreakFrame(hiV)\nBEGIN', 'C1BreakFrame()\nBEGIN'); r('C1BreakFrame(hiV);\nC1ShiftScr();', 'C1BreakFrame();\nC1ShiftScr();')
r('  TEXTOUT_P("Left, Right: change the shift.  Up, Down: move the text.",4,195,1,RGB(90,90,90));\n', '  TEXTOUT_P("Left, Right: change the shift.  Up, Down: move the text.",4,195,1,RGB(90,90,90));\n')
S.cut('C1ShiftScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: the keyword code.', '''// C1ShiftScr: the three views of the shift code.  Each number is worked out
// when a page needs it, and a page is drawn when something on it changed.
C1ShiftScr()
BEGIN
  LOCAL act, viewNo, plainL, lockL, cntL, chiL;
  LOCAL tryS, bestS, nextS, nLet, hiV, topLn;
  LOCAL linesA, linesB, linesU, headL, runSweep, skipA;
  LOCAL newTxt, newKey, needChi, drawV, rowsV, maxTop;
  LOCAL lowV, lowS, kk, ss, okIn, shiftV;
  LOCAL pick, ttlS;
  ttlS:="CipherLab 1: Shift Code";
  act:=0; viewNo:=1; tryS:=0; topLn:=1; runSweep:=0; drawV:=1;
  newTxt:=1; newKey:=1; needChi:=1; lowV:=-1; lowS:=0;
  WHILE act<>6 DO
    IF newTxt==1 THEN
      C1Busy(ttlS,"Locking the message ...");
      plainL:=ASC(C1_Text);
      linesA:=C1Lines(plainL,300);
      newTxt:=0; newKey:=1;
    END;
    IF newKey==1 THEN
      lockL:=C1ShiftL(plainL,c1LockS);
      C1_Locked:=CHAR(lockL);
      cntL:=C1CountL(lockL);
      C1_Counts:=cntL;
      nLet:=C1Total(cntL);
      C1_IC:=C1ICof(cntL);
      linesB:=C1Lines(lockL,300);
      topLn:=1; lowV:=-1;
      newKey:=0; needChi:=1;
    END;
    IF viewNo==3 AND needChi==1 THEN
      C1Busy(ttlS+", Break","Trying the 26 shifts ...");
      chiL:=C1ChiL(cntL);
      bestS:=C1Best(chiL);
      nextS:=C1Next(chiL,bestS);
      linesU:=C1Lines(C1ShiftL(lockL,-bestS),300);
      headL:=SUB(lockL,1,MIN(70,SIZE(lockL)));
      hiV:=MAX(2,CEILING(LOG(MAX(1,MAX(chiL)))));
      C1_Chi:=chiL;
      C1_Shift:=bestS;
      needChi:=0;
    END;
    IF viewNo==1 THEN rowsV:=4; END;
    IF viewNo==2 THEN rowsV:=99; END;
    IF viewNo==3 THEN rowsV:=3; END;
    IF drawV==1 AND viewNo==1 THEN
      C1Title(ttlS+", Lock");
      C1DrawLock(linesA,linesB,topLn);
    END;
    IF drawV==1 AND viewNo==2 THEN
      shiftV:=C1ChiAt(cntL,nLet,tryS);
      IF lowV<0 OR shiftV<lowV THEN lowV:=shiftV; lowS:=tryS; END;
      C1Title(ttlS+", Slide");
      C1DrawSlide(cntL,nLet,tryS,lowV,lowS);
    END;
    IF drawV==1 AND viewNo==3 THEN
      C1Title(ttlS+", Break");
      TEXTOUT_P("Chi-square for each shift (log scale). Smaller = closer to English.",4,20,1,RGB(0,0,0));
      C1BreakFrame();
      IF runSweep==1 THEN
        skipA:=0;
        FOR ss FROM 0 TO 25 DO
          C1BreakBar(ss,chiL(ss+1),hiV,RGB(150,150,150));
          IF skipA==0 THEN
            RECT_P(0,141,319,216,RGB(255,255,255),RGB(255,255,255));
            TEXTOUT_P("Trying shift "+C1Fmt(ss)+":  chi-square "+C1FmtD(chiL(ss+1),1),4,143,2,RGB(0,0,0));
            TEXTOUT_P(CHAR(C1ShiftL(headL,-ss)),4,162,1,RGB(90,90,90),308);
            skipA:=C1Pause(130);
          END;
        END;
        runSweep:=0;
        RECT_P(0,141,319,216,RGB(255,255,255),RGB(255,255,255));
      ELSE
        FOR ss FROM 0 TO 25 DO
          C1BreakBar(ss,chiL(ss+1),hiV,RGB(150,150,150));
        END;
      END;
      // The lowest bar is only a guess until it stands well clear of
      // the next one. Three times is the rule used here: in 3,200 trials
      // on English text of 5 to 60 letters, every lowest bar that passed
      // it was the right shift (the notes give the counts).
      IF chiL(nextS+1)>=3*chiL(bestS+1) THEN
        C1BreakBar(bestS,chiL(bestS+1),hiV,RGB(0,160,0));
        TEXTOUT_P("Lowest bar: shift "+C1Fmt(bestS)+", chi-square "+C1FmtD(chiL(bestS+1),1),4,143,2,RGB(0,110,0));
        TEXTOUT_P("Next lowest: shift "+C1Fmt(nextS)+" at "+C1FmtD(chiL(nextS+1),1)+". A clear winner.",4,160,1,RGB(90,90,90));
        C1Box(linesU,topLn,172,3,RGB(0,90,0));
      ELSE
        C1BreakBar(bestS,chiL(bestS+1),hiV,RGB(225,130,0));
        TEXTOUT_P("Lowest bar: shift "+C1Fmt(bestS)+", chi-square "+C1FmtD(chiL(bestS+1),1),4,143,2,RGB(170,90,0));
        TEXTOUT_P("Next lowest: shift "+C1Fmt(nextS)+" at "+C1FmtD(chiL(nextS+1),1)+". Too close: read it and judge.",4,160,1,RGB(190,0,0));
        C1Box(linesU,topLn,172,3,RGB(110,70,0));
      END;
    END;
    IF drawV==1 THEN C1Bar({"New","Lock","Slide","Break","Help","Menu"}); END;
    drawV:=0;
    act:=C1Wait(IFTE(viewNo==2,1,0));
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"Shift Code",{"Another message","Another shift (now "+C1Fmt(c1LockS)+")"});
      IF pick==1 THEN newTxt:=C1PickText(); END;
      IF pick==2 THEN
        shiftV:=c1LockS; okIn:=1; kk:=0;
        WHILE okIn==1 AND kk==0 DO
          okIn:=INPUT({{shiftV,[0]}},"Shift Code",{"Shift: "},{"A whole number from 0 to 25"});
          IF okIn==1 THEN
            IF shiftV<>IP(shiftV) OR shiftV<0 OR shiftV>25 THEN
              MSGBOX("The shift is a whole number from 0 to 25.");
            ELSE
              kk:=1; c1LockS:=shiftV; newKey:=1;
            END;
          END;
        END;
      END;
      IF viewNo==3 AND (newTxt==1 OR newKey==1) THEN runSweep:=1; END;
    END;
    IF act==2 THEN viewNo:=1; topLn:=1; END;
    IF act==3 THEN viewNo:=2; END;
    IF act==4 THEN viewNo:=3; runSweep:=1; topLn:=1; END;
    IF act==5 THEN C1Guide(viewNo); END;
    IF act==107 OR act==108 OR act==199 THEN
      ss:=IFTE(act==107,25,1);
      IF act==199 THEN ss:=IFTE(c1TapX<160,25,1); END;
      IF viewNo==1 THEN c1LockS:=(c1LockS+ss) MOD 26; newKey:=1; drawV:=1; END;
      IF viewNo==2 THEN
        IF act<>199 OR (c1TapY>30 AND c1TapY<158) THEN tryS:=(tryS+ss) MOD 26; drawV:=1; END;
      END;
    END;
    maxTop:=MAX(1,SIZE(linesA)-rowsV+1);
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
  END;
  RETURN 0;
END;

''')
# ---- the keyword code
r('  TEXTOUT_P("letters match as often as English. Up, Down: another length.",4,195,1,RGB(90,90,90));\n', '  TEXTOUT_P("letters match as often as English. Up, Down: another length.",4,195,1,RGB(90,90,90));\n')
r('  TEXTOUT_P("Up, Down: move the text. Length: try another length.",4,201,1,RGB(90,90,90));', '  TEXTOUT_P("Up, Down: move the text. On Length, Up and Down try another L.",4,203,1,RGB(90,90,90));')
S.cut('C1KeyScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: Enigma.', '''// C1KeyScr: the three views of the keyword code.
C1KeyScr()
BEGIN
  LOCAL act, viewNo, plainL, lockL, letL, cntL;
  LOCAL icL, pickLen, resL, foundL, chiCL, linesB;
  LOCAL linesU, topLn, needDo, needLen, needBrk, drawV;
  LOCAL kk, txtS, okIn, newL, maxTop, rowsV;
  LOCAL backL, okV, pick, ttlS;
  ttlS:="CipherLab 1: Keyword Code";
  act:=0; viewNo:=1; topLn:=1; needDo:=1; needLen:=1; needBrk:=1; drawV:=1;
  pickLen:=1; okV:=0; linesU:={};
  WHILE act<>6 DO
    IF needDo==1 THEN
      C1Busy(ttlS,"Locking the message ...");
      plainL:=ASC(C1_Text);
      lockL:=C1KeyCode(plainL,c1KeyL,1);
      C1_Locked:=CHAR(lockL);
      cntL:=C1CountL(lockL);
      C1_Counts:=cntL;
      C1_IC:=C1ICof(cntL);
      letL:=C1OnlyLet(lockL);
      linesB:=C1Lines(lockL,300);
      topLn:=1;
      needDo:=0; needLen:=1; needBrk:=1;
    END;
    IF viewNo>=2 AND needLen==1 THEN
      C1Busy(ttlS+", Length","Trying keyword lengths 1 to 12 ...");
      icL:=C1IcByLen(letL,12);
      pickLen:=C1PickLen(icL);
      needLen:=0; needBrk:=1;
    END;
    IF viewNo==3 AND needBrk==1 THEN
      C1Busy(ttlS+", Break","Finding the shift of each column ...");
      resL:=C1FindKey(letL,pickLen);
      foundL:=resL(1);
      chiCL:=resL(2);
      backL:=C1KeyCode(lockL,foundL,-1);
      linesU:=C1Lines(backL,300);
      okV:=0;
      IF CHAR(backL)==C1_Text THEN okV:=1; END;
      C1_Key:=C1KeyName(foundL);
      needBrk:=0;
    END;
    rowsV:=IFTE(viewNo==1,6,7);
    IF drawV==1 THEN
      IF viewNo==1 THEN
        C1Title(ttlS+", Lock");
        C1DrawKLock(plainL,lockL,linesB,topLn);
      END;
      IF viewNo==2 THEN
        C1Title(ttlS+", Length");
        C1DrawKLen(icL,pickLen);
      END;
      IF viewNo==3 THEN
        C1Title(ttlS+", Break");
        C1DrawKBreak(foundL,chiCL,pickLen,linesU,topLn,okV);
      END;
      C1Bar({"New","Lock","Length","Break","Help","Menu"});
    END;
    drawV:=0;
    act:=C1Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"Keyword Code",{"Another message","Another keyword"});
      IF pick==1 THEN needDo:=C1PickText(); END;
      IF pick==2 THEN
        txtS:=C1KeyName(c1KeyL); okIn:=1; kk:=0;
        WHILE okIn==1 AND kk==0 DO
          okIn:=INPUT({{txtS,[2]}},"Keyword",{"Keyword: "},{"1 to 12 letters, such as CRIME"});
          IF okIn==1 THEN
            newL:=C1OnlyLet(ASC(C1Clean(txtS)+" "));
            IF SIZE(newL)<1 OR SIZE(newL)>12 THEN
              MSGBOX("The keyword needs 1 to 12 letters from A to Z.");
            ELSE
              kk:=1; c1KeyL:=newL; needDo:=1;
            END;
          END;
        END;
      END;
    END;
    IF act==2 THEN viewNo:=1; topLn:=1; END;
    IF act==3 THEN viewNo:=2; END;
    IF act==4 THEN viewNo:=3; topLn:=1; END;
    IF act==5 THEN C1Guide(3+viewNo); END;
    IF viewNo==2 THEN
      IF act==102 AND pickLen<12 THEN pickLen:=pickLen+1; needBrk:=1; drawV:=1; END;
      IF act==112 AND pickLen>1 THEN pickLen:=pickLen-1; needBrk:=1; drawV:=1; END;
    ELSE
      maxTop:=MAX(1,SIZE(IFTE(viewNo==1,linesB,linesU))-rowsV+1);
      IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
      IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
    END;
  END;
  RETURN 0;
END;

''')
r('  TEXTOUT_P("Each of the "+C1Fmt(pickLen)+" columns is a shift code. Chi-square finds each shift.",4,20,1,RGB(0,0,0));', '  TEXTOUT_P(IFTE(pickLen==1,"With one column the whole message is one shift code.","Each of the "+C1Fmt(pickLen)+" columns is a shift code. Chi-square finds each shift."),4,20,1,RGB(0,0,0));')
# ---- Enigma
S.fn('C1EnSet', '''
// C1EnSet: changes the rotors, the start letters or the plugs.
// Returns 1 if anything changed.
C1EnSet()
BEGIN
  LOCAL pick, ordV, okIn, txtS, dL, doneV;
  LOCAL newL, kk;
  pick:=0;
  CHOOSE(pick,"Enigma Setting",{"Rotor order (now "+C1RotName()+")","Start letters (now "+C1PosName(c1StartL)+")","Plugs (now "+C1PlugShort(3)+")","Clear the letters typed","Back to I II III, A A A"});
  IF pick==0 THEN RETURN 0; END;
  doneV:=0;
  IF pick==1 THEN
    ordV:=c1RotL(1)*100+c1RotL(2)*10+c1RotL(3);
    WHILE doneV==0 DO
      okIn:=INPUT({{ordV,[0]}},"Rotor Order",{"Rotors: "},{"Three different digits, 1 to 5: 312"});
      IF okIn==0 THEN RETURN 0; END;
      IF ordV==IP(ordV) AND ordV>=123 AND ordV<=543 THEN
        dL:={IP(ordV/100),IP(ordV/10) MOD 10,ordV MOD 10};
        doneV:=1;
        FOR kk FROM 1 TO 3 DO
          IF dL(kk)<1 OR dL(kk)>5 THEN doneV:=0; END;
        END;
        IF dL(1)==dL(2) OR dL(1)==dL(3) OR dL(2)==dL(3) THEN doneV:=0; END;
      END;
      IF doneV==0 THEN MSGBOX("The rotors are three different digits from 1 to 5, such as 123 or 351."); END;
    END;
    c1RotL:=dL;
  END;
  IF pick==2 THEN
    txtS:=CHAR(65+c1StartL(1))+CHAR(65+c1StartL(2))+CHAR(65+c1StartL(3));
    WHILE doneV==0 DO
      okIn:=INPUT({{txtS,[2]}},"Start Letters",{"Letters: "},{"Three letters, such as AAA or KEY"});
      IF okIn==0 THEN RETURN 0; END;
      newL:=C1OnlyLet(ASC(C1Clean(txtS)+" "));
      IF SIZE(newL)==3 THEN
        doneV:=1;
      ELSE
        MSGBOX("The start is exactly three letters, one for each rotor.");
      END;
    END;
    c1StartL:=newL;
  END;
  IF pick==3 THEN
    txtS:=c1PlugS;
    WHILE doneV==0 DO
      okIn:=INPUT({{txtS,[2]}},"Plug Pairs",{"Pairs: "},{"Such as AB CD EF; empty for none"});
      IF okIn==0 THEN RETURN 0; END;
      newL:=C1PlugSet(txtS);
      IF SIZE(newL)>0 THEN
        doneV:=1;
      ELSE
        MSGBOX("Each plug joins two different letters, and a letter can be in one pair only.");
      END;
    END;
    c1PlugL:=newL;
    c1PlugS:=C1PlugName();
    IF c1PlugS=="none" THEN c1PlugS:=""; END;
  END;
  IF pick==5 THEN
    c1RotL:={1,2,3};
    c1StartL:={0,0,0};
    c1PlugL:=MAKELIST(kk-1,kk,1,26,1);
    c1PlugS:="";
  END;
  C1EnSetup();
  c1PosL:=c1StartL;
  RETURN 1;
END;
''')
r('''  LOCAL jj, xa, yMax, hA, hB, needDo;
  act:=0; needDo:=1; showBack:=0; topLn:=1;
  WHILE act<>6 DO
    IF needDo==1 THEN
''', '''  LOCAL jj, xa, yMax, hA, hB, needDo;
  LOCAL drawV, chiP;
  act:=0; needDo:=1; showBack:=0; topLn:=1; drawV:=1;
  WHILE act<>6 DO
    IF needDo==1 THEN
      C1Busy("CipherLab 1: Enigma, Whole Message","Sending the letters through ...");
''')
r('''      chiL:=C1ChiL(cntL);
      bestS:=C1Best(chiL);
      sameN:=0;
''', '''      chiL:=C1ChiL(cntL);
      bestS:=C1Best(chiL);
      // the same message in a shift code, moved back the right number of places
      chiP:=C1ChiAt(C1CountL(plainL),nLet,0);
      sameN:=0;
''')
r('    C1Title("CipherLab 1: Enigma, Whole Message");\n    TEXTOUT_P("Rotors "', '    IF drawV==1 THEN\n    C1Title("CipherLab 1: Enigma, Whole Message");\n    TEXTOUT_P("Rotors "')
r('+"  (English: 37.7 or less)",4,122', '+"  (as a shift code: "+C1FmtD(chiP,1)+")",4,122')
r('''    IF showBack==0 THEN
      C1Bar({"Text","Unlock","","","","Back"},0);
    ELSE
      C1Bar({"Text","Locked","","","","Back"},0);
    END;
    act:=C1Wait();
    IF act==104 THEN act:=6; END;
''', '''    C1Bar({"New",IFTE(showBack==0,"Unlock","Locked"),"","","Help","Back"});
    END;
    drawV:=0;
    act:=C1Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==5 THEN C1Guide(9); END;
''')
r('''    maxTop:=MAX(1,SIZE(linesL)-3);
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; END;
''', '''    maxTop:=MAX(1,SIZE(linesL)-3);
    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
''')
r('  LOCAL didSet;\n', '  LOCAL didSet, drawV;\n'); r('  lampC:=-1; keyC:=-1; msgS:="";\n  c1PosL:=c1StartL;\n', '  lampC:=-1; keyC:=-1; msgS:=""; drawV:=1;\n  c1PosL:=c1StartL;\n')
r('''    IF viewNo==1 THEN
      C1Title("CipherLab 1: Enigma");
      C1EnMachine(inL,outL,selR,lampC,keyC,msgS);
      C1Bar({"Message","Set","Wiring","Unlock","Reset","Exit"},0);
    ELSE
      C1Title("CipherLab 1: Enigma Wiring");
      C1EnWiring(pathL,inL,outL);
      C1Bar({"Message","Set","Machine","Unlock","Reset","Exit"},0);
    END;
    act:=C1Wait();
    msgS:="";
''', '''    IF drawV==1 THEN
      IF viewNo==1 THEN
        C1Title("CipherLab 1: Enigma");
        C1EnMachine(inL,outL,selR,lampC,keyC,msgS);
      ELSE
        C1Title("CipherLab 1: Enigma Wiring");
        C1EnWiring(pathL,inL,outL);
      END;
      C1Bar({"Message","Set",IFTE(viewNo==1,"Wiring","Machine"),"Unlock","Help","Menu"});
    END;
    drawV:=0;
    act:=C1Wait(2);
    IF act<6 THEN drawV:=1; msgS:=""; END;
''')
r('      keyC:=letV;\n      lampC:=pathL(10);\n    END;\n', '      keyC:=letV;\n      lampC:=pathL(10);\n      drawV:=1; msgS:="";\n    END;\n')
r('IF act==107 AND selR>1 THEN selR:=selR-1; END;', 'IF act==107 AND selR>1 THEN selR:=selR-1; drawV:=1; END;'); r('IF act==108 AND selR<3 THEN selR:=selR+1; END;', 'IF act==108 AND selR<3 THEN selR:=selR+1; drawV:=1; END;')
r('      // turning a rotor by hand starts a new message from there\n', '      // turning a rotor by hand starts a new message from there\n      drawV:=1; msgS:="";\n')
r('''    IF act==5 THEN
      c1PosL:=c1StartL;
      inL:={}; outL:={}; pathL:={}; lampC:=-1; keyC:=-1;
    END;
''', '''    IF act==5 THEN C1Guide(6+viewNo); END;
''')
r('  TEXTOUT_P("Left, Right pick a rotor. Up, Down turn it (a new message).",4,204,1,RGB(90,90,90));', '  TEXTOUT_P("Left, Right pick a rotor. Up, Down turn it (a new message).",4,204,1,RGB(90,90,90));')
# ---- the evidence
S.cut('// C1BanSeg: one piece of a path', 'C1BanSeg(xa, dbA', '''// C1BanSeg: one piece of a path on the chart, cut off at the chart's
// edges (-60 decibans at the bottom, c1BanTop at the top). onV 0 draws it in
// the chart kept in G2; onV 1 draws it on the screen, two points thick.
''')
r('C1BanSeg(xa, dbA, xb, dbB, colr, thickV)\nBEGIN', 'C1BanSeg(xa, dbA, xb, dbB, colr, onV)\nBEGIN')
r('''  LINE_P(pa,qa,pb,qb,colr);
  IF thickV==1 THEN LINE_P(pa,qa+1,pb,qb+1,colr); END;
''', '''  IF onV==1 THEN
    LINE_P(pa,qa,pb,qb,colr);
    LINE_P(pa,qa+1,pb,qb+1,colr);
  ELSE
    LINE_P(G2,pa,qa,pb,qb,colr);
  END;
''')
S.fn('C1BanDraw', '''
// C1BanDraw: the chart. One path for each of the 26 shifts, across the
// first nRead letters; the leader's path is drawn again in red. histL(k)
// holds the 26 totals, in bans, after k - 1 letters. The gray paths are kept
// in the graphic G2, where a new letter adds its 26 lines and a letter taken
// back is wiped off, so that no letter is drawn twice.
C1BanDraw(histL, nRead, nShow)
BEGIN
  LOCAL nn, ss, kk, xa, xb, pxPer;
  LOCAL yZero, yLine, oldL, newL, leadS;
  // the zero line and the 20-deciban line move with the top of the chart
  yZero:=IP(146-60/(c1BanTop+60)*122+0.5);
  yLine:=IP(146-80/(c1BanTop+60)*122+0.5);
  pxPer:=282/nShow;
  IF c1BanN<0 OR c1BanN>nRead THEN
    IF c1BanN<0 OR c1BanN>nRead+1 THEN
      c1BanN:=0;
      DIMGROB_P(G2,320,240,RGB(255,255,255));
      RECT_P(G2,30,24,312,146,RGB(160,160,160),RGB(252,252,252));
      TEXTOUT_P("+"+C1Fmt(c1BanTop),G2,4,20,1,RGB(90,90,90));
      TEXTOUT_P("+20",G2,10,yLine-5,1,RGB(0,130,0));
      TEXTOUT_P("0",G2,22,yZero-5,1,RGB(90,90,90));
      TEXTOUT_P("-60",G2,10,137,1,RGB(90,90,90));
      TEXTOUT_P("decibans",G2,34,26,1,RGB(130,130,130));
    ELSE
      // one letter back: its strip and the empty part after it are wiped
      xa:=IP(30+nRead*pxPer+0.5)+1;
      RECT_P(G2,xa,25,311,145,RGB(252,252,252),RGB(252,252,252));
      c1BanN:=nRead;
      IF nRead<4 THEN TEXTOUT_P("decibans",G2,34,26,1,RGB(130,130,130)); END;
    END;
    LINE_P(G2,31,yZero,311,yZero,RGB(130,130,130));
    FOR kk FROM 0 TO 34 DO
      LINE_P(G2,32+kk*8,yLine,36+kk*8,yLine,RGB(0,150,0));
    END;
  END;
  WHILE c1BanN<nRead DO
    c1BanN:=c1BanN+1;
    oldL:=histL(c1BanN); newL:=histL(c1BanN+1);
    xa:=30+(c1BanN-1)*pxPer;
    xb:=30+c1BanN*pxPer;
    FOR ss FROM 1 TO 26 DO
      C1BanSeg(xa,10*oldL(ss),xb,10*newL(ss),RGB(175,175,175),0);
    END;
  END;
  BLIT_P(G0,0,18,320,148,G2,0,18,320,148);
  c1PassAt:=0;
  IF nRead>0 THEN
    leadS:=C1Lead(histL(nRead+1))+1;
    newL:=histL(1);
    FOR nn FROM 1 TO nRead DO
      oldL:=newL; newL:=histL(nn+1);
      C1BanSeg(30+(nn-1)*pxPer,10*oldL(leadS),30+nn*pxPer,10*newL(leadS),RGB(210,0,0),1);
      IF c1PassAt==0 AND MAX(newL)>=2 THEN c1PassAt:=nn; END;
    END;
  END;
  RETURN 0;
END;
''')
r('    C1Bar({"","","","","","Back"},0);\n    act:=C1Wait();\n    IF act==104 THEN act:=6; END;\n  END;\n  RETURN 0;\nEND;\n\nC1BansScr()', '    C1Bar({"","","","","Help","Back"});\n    act:=C1Wait(0);\n    WHILE act>6 AND act<>104 DO act:=C1Wait(0); END;\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN C1Guide(11); END;\n  END;\n  RETURN 0;\nEND;\n\nC1BansScr()')
S.cut('C1BansScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: the homophonic code.', '''// C1BansScr: the totals after every letter are worked out once, and the page
// adds one letter at a time to the chart.
C1BansScr()
BEGIN
  LOCAL act, letL, nAll, nShow, nRead, histL;
  LOCAL kk, ss, cc, needDo, hit, lockL;
  LOCAL peakV, drawV, oneL, ttlS;
  ttlS:="CipherLab 1: Weigh the Evidence";
  act:=0; needDo:=1; nRead:=0; drawV:=2;
  WHILE act<>6 DO
    IF needDo==1 THEN
      C1Busy(ttlS,"Locking the message ...");
      lockL:=C1ShiftL(ASC(C1_Text),c1LockS);
      C1_Locked:=CHAR(lockL);
      C1_Counts:=C1CountL(lockL);
      letL:=C1OnlyLet(lockL);
      nAll:=MIN(60,SIZE(letL));
      nShow:=MAX(20,nAll);
      histL:=MAKELIST(0,kk,1,nAll+1,1);
      oneL:=MAKELIST(0,ss,1,26,1);
      histL(1):=oneL;
      peakV:=0;
      FOR kk FROM 1 TO nAll DO
        cc:=letL(kk)+26;
        oneL:=oneL+MAKELIST(c1BanL(((cc-ss) MOD 26)+1),ss,0,25,1);
        histL(kk+1):=oneL;
        peakV:=MAX(peakV,MAX(oneL));
      END;
      // the top of the chart, so that the leader's path stays on it
      c1BanTop:=100;
      IF 10*peakV>100 THEN c1BanTop:=160; END;
      IF 10*peakV>160 THEN c1BanTop:=220; END;
      nRead:=0; c1BanN:=-1; drawV:=2;
      needDo:=0;
    END;
    IF drawV==2 THEN C1Title(ttlS); END;
    IF drawV==1 THEN RECT_P(0,149,319,217,RGB(255,255,255),RGB(255,255,255)); END;
    IF drawV>0 THEN
      C1BanDraw(histL,nRead,nShow);
      C1BanRead(letL,nRead,nAll,histL(nRead+1));
      C1Bar({"New",IFTE(nRead<nAll,"Step","Again"),IFTE(nRead<nAll,"Run",""),"Table","Help","Menu"});
    END;
    drawV:=0;
    act:=C1Wait(0);
    IF act==104 THEN act:=6; END;
    IF act==1 THEN
      needDo:=C1PickText(); drawV:=2;
    END;
    IF act==2 OR act==108 OR act==130 THEN
      IF nRead<nAll THEN
        nRead:=nRead+1; drawV:=1;
      ELSE
        IF act==2 THEN nRead:=0; drawV:=1; END;
      END;
    END;
    IF act==107 AND nRead>0 THEN nRead:=nRead-1; drawV:=1; END;
    IF act==3 THEN
      hit:=0; drawV:=1;
      WHILE nRead<nAll AND hit==0 DO
        nRead:=nRead+1;
        RECT_P(0,149,319,217,RGB(255,255,255),RGB(255,255,255));
        C1BanDraw(histL,nRead,nShow);
        C1BanRead(letL,nRead,nAll,histL(nRead+1));
        hit:=C1Pause(170);
      END;
    END;
    IF act==4 THEN C1BanTable(); drawV:=2; END;
    IF act==5 THEN C1Guide(10); drawV:=2; END;
  END;
  RETURN 0;
END;

''')
# ---- the homophonic code
r('  TEXTOUT_P("Enter: type a key, a whole number from 1 to 9999.",4,205,1,RGB(90,90,90));', '  TEXTOUT_P("New, or Enter: type a key, a whole number from 1 to 9999.",4,205,1,RGB(90,90,90));')
r('  TEXTOUT_P("Unlock again: back to the locked message.",4,205,1,RGB(90,90,90));', '  TEXTOUT_P("Lock, then Unlock: back to the locked message.",4,205,1,RGB(90,90,90));')
S.cut('C1HomoScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: About Old Codes.', '''// C1HomoScr: the four views of the homophonic code: 1 Lock, 2 Pools, 3 Unlock,
// 4 Counts.  Each number is worked out when a page needs it.
C1HomoScr()
BEGIN
  LOCAL act, viewNo, plainL, lockS, linesA, linesB;
  LOCAL topLn, newTxt, newKey, nLet, usedN, shCnt;
  LOCAL topP, unS, ownV, linesC, linesR, sameV;
  LOCAL kk, okIn, keyV, txtS, maxTop, needUn;
  LOCAL backS, needB, drawV, pick, ttlS;
  ttlS:="CipherLab 1: Homophonic Code";
  act:=0; viewNo:=1; topLn:=1; topP:=1; ownV:=0; maxTop:=1; drawV:=1;
  newTxt:=1; newKey:=1; needUn:=1; needB:=1; unS:="";
  WHILE act<>6 DO
    IF newTxt==1 THEN
      C1Busy(ttlS,"Locking the message ...");
      plainL:=ASC(C1_Text);
      linesA:=C1Lines(plainL,300);
      shCnt:=C1CountL(C1ShiftL(plainL,3));
      nLet:=C1Total(shCnt);
      newTxt:=0; newKey:=1;
    END;
    IF newKey==1 THEN
      C1HTable(c1HKey);
      lockS:=C1HLock(plainL);
      C1_Homo:=lockS;
      C1_HCounts:=c1HCnt;
      usedN:=0;
      FOR kk FROM 1 TO 100 DO
        IF c1HCnt(kk)>0 THEN usedN:=usedN+1; END;
      END;
      newKey:=0; needB:=1; needUn:=1;
    END;
    IF viewNo==1 AND needB==1 THEN linesB:=C1Lines(ASC(lockS),300); needB:=0; END;
    IF viewNo==3 AND needUn==1 THEN
      C1Busy(ttlS+", Unlock","Looking up each code ...");
      IF ownV==0 THEN unS:=lockS; END;
      linesC:=C1Lines(ASC(unS),300);
      backS:=C1HUnlock(unS);
      linesR:=C1Lines(ASC(backS+" "),300);
      sameV:=0;
      IF backS==C1HNorm(plainL) THEN sameV:=1; END;
      needUn:=0;
    END;
    IF drawV==1 THEN
      IF viewNo==1 THEN C1Title(ttlS+", Lock"); C1HDrawLock(linesA,linesB,topLn,nLet,usedN); END;
      IF viewNo==2 THEN C1Title(ttlS+", Pools"); C1HDrawPools(topP); END;
      IF viewNo==3 THEN C1Title(ttlS+", Unlock"); C1HDrawUnlock(linesC,linesR,topLn,ownV,sameV); END;
      IF viewNo==4 THEN C1Title(ttlS+", Counts"); C1HDrawCounts(shCnt,c1HCnt); END;
      C1Bar({"New","Pools",IFTE(viewNo==1,"Unlock","Lock"),"Counts","Help","Menu"});
    END;
    drawV:=0;
    IF viewNo==1 THEN maxTop:=MAX(1,SIZE(linesB)-5); END;
    IF viewNo==3 THEN maxTop:=MAX(1,SIZE(linesC)-3); END;
    act:=C1Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    pick:=0;
    IF act==1 THEN
      CHOOSE(pick,"Homophonic Code",{"Another message","Another key (now "+C1HInt(c1HKey)+")","Codes of my own to unlock"});
      IF pick==1 THEN
        IF C1PickText()==1 THEN newTxt:=1; ownV:=0; topLn:=1; END;
      END;
    END;
    IF act==130 AND viewNo==2 THEN pick:=2; drawV:=1; END;
    IF act==130 AND viewNo==3 THEN pick:=3; drawV:=1; END;
    IF pick==2 THEN
      keyV:=c1HKey; okIn:=1; kk:=0;
      WHILE okIn==1 AND kk==0 DO
        okIn:=INPUT({{keyV,[0]}},"Homophonic Code",{"Key: "},{"A whole number from 1 to 9999"});
        IF okIn==1 THEN
          IF keyV<>IP(keyV) OR keyV<1 OR keyV>9999 THEN
            MSGBOX("The key is a whole number from 1 to 9999.");
          ELSE
            kk:=1; c1HKey:=keyV; newKey:=1;
          END;
        END;
      END;
    END;
    IF pick==3 THEN
      txtS:="";
      okIn:=INPUT({{txtS,[2]}},"Unlock Codes",{"Codes: "},{"2 digits a letter; . or / ends a word"});
      IF okIn==1 AND DIM(txtS)>0 THEN unS:=C1Clean(txtS); ownV:=1; needUn:=1; topLn:=1; viewNo:=3; END;
    END;
    IF act==2 THEN viewNo:=2; topP:=1; END;
    IF act==3 THEN
      viewNo:=IFTE(viewNo==1,3,1); topLn:=1;
      IF ownV==1 THEN ownV:=0; needUn:=1; END;
    END;
    IF act==4 THEN viewNo:=4; END;
    IF act==5 THEN C1Guide(11+viewNo); END;
    IF (viewNo==1 OR viewNo==2) AND (act==107 OR act==108) THEN
      c1HKey:=c1HKey+IFTE(act==107,-1,1);
      IF c1HKey<1 THEN c1HKey:=9999; END;
      IF c1HKey>9999 THEN c1HKey:=1; END;
      newKey:=1; drawV:=1; topLn:=1;
    END;
    IF viewNo==2 THEN
      IF act==102 AND topP>1 THEN topP:=topP-1; drawV:=1; END;
      IF act==112 AND topP<15 THEN topP:=topP+1; drawV:=1; END;
    END;
    IF viewNo==1 OR viewNo==3 THEN
      IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
      IF act==112 AND topLn<maxTop THEN topLn:=topLn+1; drawV:=1; END;
    END;
  END;
  RETURN 0;
END;

''')
# ---- help
PG = [
 ['Shift Code, Lock', 'Each letter moves the same number of places along the', 'alphabet. That number, from 0 to 25, is the shift. With', 'shift 3, A becomes D and B becomes E; after Z comes A.', 'The top row has the plain letters, and the row under it', 'the letters that take their place.', '', 'New: another message or another shift.', 'Slide: line the letter counts up with English by hand.', 'Break: the calculator tries all 26 shifts.', 'A message has up to 450 characters. Only the letters A', 'to Z are changed; the rest passes through.'],
 ['Shift Code, Slide', 'Gray bars: how often each letter should turn up in', 'English. Purple bars: how often it turns up in the', 'locked message, moved back by the number shown.', 'Press Right until the two shapes match.', '', 'Chi-square is one number for how far the two shapes are', 'apart: for each letter, (count - expected)^2 / expected,', 'and all 26 added up. Smaller = closer to English.', 'The right shift nearly always gives the smallest one.', 'A short message can fool it, for its counts are uneven.'],
 ['Shift Code, Break', 'One bar for each of the 26 shifts. The lowest bar is the', 'shift that makes the message look most like English.', 'The bars are on a log scale: the same step up is always', 'the same number of times more.', '', '"A clear winner": the next lowest chi-square is at least', '3 times as large. In 3,200 trials on English text every', 'such answer was right.', '"Too close": read the words below and judge for yourself.', 'With few letters, or with FUZZY JAZZ QUIZ, the lowest', 'bar can be the wrong one.'],
 ['Keyword Code, Lock', 'The letters of the keyword are the shifts, used in turn:', 'A moves a letter 0 places, B 1 place, Z 25 places.', 'So E becomes one letter here and another one there, and', 'counting the letters of the whole message does not help.', '', 'The index of coincidence is the probability that two', 'letters picked at random from a text are the same. It is', 'about 0.066 in English and 0.038 when all letters are', 'equally common. A long keyword brings it down.', 'New: another message, or a keyword of 1 to 12 letters.'],
 ['Keyword Code, Length', 'Which letters were moved by the same letter of the', 'keyword? With a keyword of 5 letters, numbers 1, 6, 11 ...', 'So the letters are dealt out into L columns. With the', 'right L, two letters of a column match as often as in', 'English: the bar reaches the green line, 0.066.', '', 'The program takes the first bar that reaches the line.', 'If none does, it takes the first one near the tallest.', 'Twice the right length works too, so later bars are high.', 'A short message can fool it: 114 letters in 8 columns', 'leave 14 in each. Up and Down try another length.'],
 ['Keyword Code, Break', 'Each column is a shift code of its own. The program finds', 'its shift by chi-square, as on the page of the shift code,', 'and the shifts spell the keyword.', '', '"It unlocks the message": the program locked the message', 'itself, so it can tell. A real codebreaker has to read the', 'words and judge.', '"Wrong": the length is wrong, or the columns are too', 'short. Try another length on the page Length, or take the', 'paragraph as the message.'],
 ['Enigma', 'Tap a letter, or press the key that carries it. The right', 'rotor turns by one letter, current runs through the', 'machine, and a lamp lights: that is the code letter.', 'The next letter meets other wires, so the same key lights', 'another lamp.', '', 'Unlock sends the lit letters back in from the same start,', 'and the letters typed come back.', 'Set: rotors I to V, start letters, up to 13 plug pairs.', 'Set also clears what was typed.', 'The rings of the rotors stay at A, and the reflector is B.'],
 ['Enigma, Wiring', 'The three bands are the rotors, the right one at the', 'bottom. Each has 26 wires, drawn as they stand now.', 'Red: the current goes in, from the key, through the plugs', 'and up through the rotors. At the top the reflector sends', 'it back. Blue: it comes down on another way to a lamp.', '', 'The way back is never the way in, so no letter can light', 'itself. That helped to break the machine.', '', 'Tap a letter at the bottom to send it through.'],
 ['Enigma, Whole Message', 'The whole message goes through the machine from the start', 'letters. The purple bars count its code letters; the gray', 'ones are English.', '', 'The index of coincidence is near 0.038, as if each letter', 'had been drawn at random.', 'The lowest chi-square of the 26 shifts stays large. The', 'number after it is the same message in a shift code, with', 'the right shift.', 'So counting letters gives nothing away here.'],
 ['Weigh the Evidence', 'Which of the 26 shifts was used? Each letter read is a bit', 'of evidence. A shift that makes it a common letter goes', 'up; a shift that makes it a rare one goes down.', 'Turing counted in bans: 1 ban is 10 times as likely, and', 'a deciban is a tenth of a ban. 20 decibans = 100 to 1.', '', 'The likelihood ratio says how many times as likely these', 'letters are under that shift as among random letters.', 'The probability takes the 26 shifts as equally likely at', 'the start. It is another number and answers another', 'question. The first 60 letters are read.'],
 ['What a Letter Is Worth', 'E is 12.7% of English, and 1 in 26 letters, or 3.8%, when', 'all are equally common. So an E is 3.3 times as likely in', 'English: 10 x log10(3.3) = 5 decibans.', 'Z is 0.07% of English, 52 times less than 3.8%: minus 17', 'decibans.', '', 'A few rare letters can sink a wrong shift. The right', 'shift gains 1.6 decibans a letter on average, so 20', 'decibans take about 13 letters, and often more or fewer.'],
 ['Homophonic Code, Lock', 'Each letter has its own set of two-digit codes, and one of', 'them is picked at random each time. E has 12 codes and Z', 'has 1, so every code turns up about equally often.', 'A / stands between words.', '', 'The key, 1 to 9999, sets how the 100 codes are dealt out.', 'New: another message, another key, or codes of your own.', 'Pools: which letter has which codes.', 'Unlock: the codes read back. Counts: why it is harder to', 'break.'],
 ['Homophonic Code, Pools', 'The table of the key: each letter, how often it turns up', 'in English, and its codes.', 'A letter that makes up 8% of English gets 8 of the 100', 'codes. Every letter gets at least 1.', '', 'The person who reads the message needs the same table,', 'so both must know the key.', '', 'Left and Right take the next key. New, or Enter, types', 'one.'],
 ['Homophonic Code, Unlock', 'Each code is looked up in the table, and stands for one', 'letter only. So reading back is easy with the key.', '', 'Press Enter to type codes of your own: two digits for', 'each letter with a space between them, and a dot or a /', 'between words. A group that is no code from 00 to 99', 'becomes a question mark.', '', 'With another key the same codes give other letters.'],
 ['Homophonic Code, Counts', 'Top: the message in a shift code. The tall bars are the', 'common letters, and they give the shift away.', 'Bottom: the same message in the homophonic code, on the', 'same scale. The bars are low and nearly even.', '', 'Two codes match with a probability of about 0.01, for', 'there are 100 of them; two letters with about 0.066.', 'The code still falls to someone who counts pairs of codes,', 'because pairs of letters keep the pattern of English.']]
for p in PG: assert len(p) <= 13, (p[0], len(p))
guide = '// C1Guide: the help page of one screen, one tap away from it (the Help key).\nC1Guide(pgNo)\nBEGIN\n  LOCAL pagesL, oneP, kk, act;\n  pagesL:={\n' + ',\n'.join('   {' + ',\n    '.join('"%s"' % l.replace('"', "'") for l in p) + '}' for p in PG) + '''
  };
  oneP:=pagesL(pgNo);
  C1Title("Help: "+oneP(1));
  FOR kk FROM 2 TO SIZE(oneP) DO
    TEXTOUT_P(oneP(kk),6,24+(kk-2)*16,1,RGB(0,0,0));
  END;
  C1Bar({"","","","","","Back"});
  act:=C1Wait(1);
END;

'''
r('// ---------------------------------------------------------------\n// Screen: About Old Codes. Twelve pages of plain explanation.\n', '// ---------------------------------------------------------------\n' + guide + '// ---------------------------------------------------------------\n// Screen: About Old Codes. Twelve pages of plain explanation.\n')
r('''  WHILE act<>6 DO
    oneP:=pagesL(pgNo);
''', '''  kk:=0;
  WHILE act<>6 DO
    oneP:=pagesL(pgNo);
''')
r('''    C1Bar({"Back","Next","","","","Exit"},0);
    act:=C1Wait();
    IF act==104 THEN act:=6; END;
''', '''    C1Bar({IFTE(pgNo>1,"Back",""),IFTE(pgNo<nPg,"Next",""),"","","","Menu"});
    act:=C1Wait(0);
    WHILE act>6 AND act<>104 AND act<>107 AND act<>108 DO act:=C1Wait(0); END;
    IF act==104 THEN act:=6; END;
''')
r('''  kk:=0;
  WHILE act<>6 DO
    oneP:=pagesL(pgNo);
''', '''  WHILE act<>6 DO
    oneP:=pagesL(pgNo);
''')
# ---- the start and the end
r('  LOCAL pickNo;\n  C1Init();\n', '  LOCAL pickNo;\n  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n  C1Init();\n')
r('CHOOSE(pickNo,"CipherLab 1: Old Codes","Choose the message","Shift code: lock it, break it","Keyword code: lock it, break it","Enigma machine","Weigh the evidence (bans)","Homophonic code: flat counts","About old codes","Exit");', 'CHOOSE(pickNo,"CipherLab 1: Old Codes",{"Choose the message","Shift code: lock it, break it","Keyword code: lock and break","Enigma machine","Weigh the evidence (bans)","Homophonic code: flat counts","About old codes","Quit"});')
r('  RETURN C1_Shift;\nEND;', '  RETURN "CipherLab 1: see C1_Text, C1_Locked and C1_Counts";\nEND;')
S.save()
