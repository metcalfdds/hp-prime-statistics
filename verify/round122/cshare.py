"""cshare.py: what CipherLab 2 to 5 share: license, soft keys, wait, busy page, word by word lines, message form, help pages, About. The words are those of CipherLab1_Claude 1.04."""
LICENSE = '''// Soft keys: New changes what the page works on; Help explains the page in
// sight; Menu, or Esc, goes back to the menu.
//
// FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with the file and
// credit the author if you pass it on.  Provided as is, with no warranty.
// A teaching aid: not validated for forensic, clinical or legal use.
//
'''
def common(S, C, c, lines=True, tap199='above the soft keys'):
    r = S.r
    r('%sBar(keyNames, hiNo);' % C, '%sBar(keyNames);' % C); r('\n%sWait();\n' % C, '\n%sWait(useV);\n' % C)
    S.fn(C + 'Bar', '''
// C1Bar: the six soft keys.  keyNames is a list of six names; an empty name
// leaves a key blank.
C1Bar(keyNames)
BEGIN
  c1KeyNm:=keyNames;
  DRAWMENU(keyNames);
END;
'''.replace('C1', C).replace('c1', c))
    S.fn(C + 'Wait', '''
// C1Wait: waits for something that has a job.  Keys left over from a menu, a
// form or a long job are emptied first (one second at most), and a finger still
// on the screen has to lift.  useV 0: the soft keys that have a name, Esc, Enter
// and the arrows; useV 1: also a tap above the soft keys.  Anything else is
// passed over.  Returns 1 to 6 for the soft keys, 199 for a tap (its place is
// left in c1TapX and c1TapY), or 100 + key number for a key (Esc 104, Enter 130,
// Up 102, Left 107, Right 108, Down 112).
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
'''.replace('C1', C).replace('c1', c))
    S.fn(C + 'Busy', '''
// C1Busy: an empty page that says what the program is working on.
C1Busy(titleTxt, jobS)
BEGIN
  C1Title(titleTxt);
  TEXTOUT_P(jobS,10,96,2,RGB(74,29,79));
END;
'''.replace('C1', C).replace('c1', c))
    if lines:
        t = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'fix_CipherLab1.py'), encoding='utf-8').read(); a = t.index("S.fn('C1Lines', '''") + len("S.fn('C1Lines', '''"); S.fn(C + 'Lines', t[a:t.index("''')", a)].replace('C1', C).replace('c1', c).replace('// (Version 1.04 goes word', '// (This version goes word'))
def picktext(C, var, items, badtest, badwords, sample):
    return '''
// C1PickText: chooses the message. Returns 1 if it changed.
C1PickText()
BEGIN
  LOCAL pick, txtS, newS, okIn, doneV;
  pick:=0;
  CHOOSE(pick,"Choose the Message",{ITEMS,"Type my own"});
  IF pick==0 THEN RETURN 0; END;
  IF pick<=3 THEN
    VAR:=SAMPLE(pick);
    RETURN 1;
  END;
  txtS:=""; doneV:=0;
  WHILE doneV==0 DO
    okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 450 characters"});
    IF okIn==0 THEN RETURN 0; END;
    newS:=C1Clean(txtS);
    IF BADTEST THEN
      MSGBOX("BADWORDS");
    ELSE
      doneV:=1;
      IF DIM(txtS)>450 THEN MSGBOX("The message was longer than 450 characters, so its end was left out."); END;
    END;
  END;
  VAR:=newS;
  RETURN 1;
END;
'''.replace('ITEMS', ','.join('"%s"' % i for i in items)).replace('BADTEST', badtest).replace('BADWORDS', badwords).replace('SAMPLE', sample).replace('VAR', var).replace('C1', C)
def guide(S, C, before, PG):
    for p in PG: assert len(p) <= 13, (p[0], len(p)); assert all('"' not in l for l in p), p[0]
    t = '// C1Guide: the help page of one screen, one tap away from it (the Help key).\nC1Guide(pgNo)\nBEGIN\n  LOCAL pagesL, oneP, kk, act;\n  pagesL:={\n'.replace('C1', C) + ',\n'.join('   {' + ',\n    '.join('"%s"' % l for l in p) + '}' for p in PG) + '''
  };
  oneP:=pagesL(pgNo);
  C1Title("Help: "+oneP(1));
  FOR kk FROM 2 TO SIZE(oneP) DO
    TEXTOUT_P(oneP(kk),6,24+(kk-2)*16,1,RGB(0,0,0));
  END;
  C1Bar({"","","","","","Back"});
  act:=C1Wait(1);
END;

'''.replace('C1', C)
    S.r(before, '// ---------------------------------------------------------------\n' + t + before)
def about(S, C):
    S.r('''    C1Bar({"Back","Next","","","","Exit"},0);
    act:=C1Wait();
    IF act==104 THEN act:=6; END;
'''.replace('C1', C), '''    C1Bar({IFTE(pgNo>1,"Back",""),IFTE(pgNo<nPg,"Next",""),"","","","Menu"});
    act:=C1Wait(0);
    WHILE act>6 AND act<>104 AND act<>107 AND act<>108 DO act:=C1Wait(0); END;
    IF act==104 THEN act:=6; END;
'''.replace('C1', C))
