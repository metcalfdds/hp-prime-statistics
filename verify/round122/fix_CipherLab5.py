"""fix_CipherLab5.py: builds CipherLab5_Claude 1.03 from 1.02 (round 122)"""
from ck import *
from cshare import *
S = Src('CipherLab5_Claude'); r = S.r
def indent(name, first, note, tapv=0):
    "in the routine NAME: the page is drawn only when drawV is 1"
    i = S.t.index('\n%s()\nBEGIN' % name) + 1; j = S.t.index('// ---------------------------------------------------------------', i); c = S.t[i:j]; x, y = c.split(first); y, z = y.split('    act:=C5Wait();\n'); y = first + y
    c = x + '    IF drawV==1 THEN\n' + ''.join(('  ' + l if l else l) + '\n' for l in y.split('\n')[:-1]) + '    END;\n    drawV:=0;\n    act:=C5Wait(%d);\n' % tapv + z.replace('    IF act==104 THEN act:=6; END;\n', '    IF act==104 THEN act:=6; END;\n    IF act<6 THEN drawV:=1; END;\n', 1)
    S.t = S.t[:i] + note + c + S.t[j:]
r('// Version 1.02, 21 Dec 2026,', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
//   a Help key on the pages, with the words of that page, the limits and the reasons;
//   a level at which the envelope does not fit is no dead end any more: the program goes
//     down to the highest level that fits, and says so;
//   How Much Damage counts the amounts that were done (after a stop it used to say 21), and
//     gives the smallest and the largest number of codes when they differ;
//   Path, Masks and Damage keep the picture of the code (G1 and G2) and draw only what
//     changes, where each key used to redraw every square; long jobs say what they do;
//   Check on the pages Seal and Damage asks PPL with the CAS, and then Python; the answer of
//     Python on the page Damage is one line, for the longer one ran under the soft keys;
//   a form comes back after a refusal; a message over 195 characters is cut with a sentence;
//     a key left over from a menu is emptied; and a key or a tap without a job draws nothing.
// Version 1.02, 21 Dec 2026,''')
r('// This Lab teaches. The CipherLab key', LICENSE + '// This Lab teaches. The CipherLab key')
r('// Angle Measure Radians, Entry Textbook. It draws the code into the\n// picture variables G1 and G2.\n', '// Angle Measure Radians, Entry Textbook. It keeps two pictures of the\n// code in G1 and G2.\n')
r('//   C5_Stat    {codes tried at each amount,', '//   C5_Stat    {codes tried at the first amount,')
r('LOCAL c5ExpWay, c5Prog0, c5ProgN;\n', 'LOCAL c5ExpWay, c5Prog0, c5ProgN;\nLOCAL c5KeyNm;           // the names of the six soft keys\nLOCAL c5Pic0, c5Pic1;    // which pictures are kept in G2 and G1\n')
r('        s = s + chr(int(v))', '        s = s + chr(int(v + 0.5))'); r('    return [int(v) for v in r]', '    return [int(v + 0.5) for v in r]')
common(S, 'C5', 'c5')
r('C5Busy(txtS);\n', 'C5Busy(titleTxt, jobS);\nC5Guide(pgNo);\nC5Drain();\nC5NewFor(withV);\nC5Picture(modeV, px, kV);\nC5OneSq(pV, px, colr);\nC5WordMark(wV, px);\nC5TurnedDraw(px);\nC5CodesWords();\n')
r('C5NoFit();\n', '', 7) if False else None
r('C5DrawColour(mL, x0, y0, px, modeV, curW);\n', 'C5DrawColour(mL, x0, y0, px, modeV);\n')
r('// C5Busy: an empty page', '''// C5Drain: empties the keys that are waiting (one second at most), so that the
// Enter that closed a menu cannot stop the run that comes next.
C5Drain()
BEGIN
  LOCAL kc, stopAt;
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
END;

// C5Busy: an empty page''')
# ---- words
r('''  IF wholeV<=0 THEN RETURN "0.0%"; END;
''', '''  IF wholeV<=0 THEN RETURN "0.0%"; END;
  // nearly all is not all
  IF partV<wholeV AND 100*partV/wholeV>=99.95 THEN RETURN "over 99.9%"; END;
''')
S.fn('C5PText', '''
// C5PText: a P-value in words: never 0.000 and never 1.000.
C5PText(pV)
BEGIN
  IF pV<0.0005 THEN RETURN "P < 0.001"; END;
  IF pV>=0.9995 THEN RETURN "P > 0.999"; END;
  RETURN "P = "+C5FmtD(pV,3);
END;
''')
# ---- a level that fits
S.fn('C5Ensure', '''
// C5Ensure: makes the envelope and builds its code when either is out
// of date. When the envelope is too long for the level in use, it goes
// down to the highest level that holds it, and says so. Returns 1 when
// there is a code to show.
C5Ensure()
BEGIN
  LOCAL lvV;
  IF c5EnvFor<>C5_N+"|"+C5_Text THEN C5Busy("CipherLab 5: The Finale","Signing and locking the message ..."); END;
  C5Envelope();
  lvV:=c5Lv;
  WHILE lvV>=0 AND C5VerFor(MAX(0,lvV))==0 DO lvV:=lvV-1; END;
  IF lvV<0 THEN
    MSGBOX("The envelope ("+C5Fmt(DIM(C5_Digits))+" digits) does not fit in a code of version 20, the largest this Lab draws. Choose a shorter message, or the CipherLab key.");
    c5Ver:=0;
    RETURN 0;
  END;
  IF lvV<c5Lv THEN
    MSGBOX("At level "+C5LvName(c5Lv)+" the envelope ("+C5Fmt(DIM(C5_Digits))+" digits) needs a bigger code than this Lab draws. The highest level that fits is "+C5LvName(lvV)+", so that is used.");
    c5Lv:=lvV;
  END;
  IF c5BuiltFor<>C5_Digits+"|"+C5Dig(c5Lv) THEN
    C5Busy("CipherLab 5: The Finale","Building the code ...");
    TEXTOUT_P("The first time takes a while. Then the code is kept.",10,120,1,RGB(90,90,90));
    C5Build(c5Lv);
  END;
  IF c5Ver==0 THEN RETURN 0; END;
  RETURN 1;
END;
''')
S.cut('// C5NoFit: says that the envelope does not fit.\n', '// C5Init: the settings', ''); r('C5NoFit();\n', '')if S.t.count('\nC5NoFit();\n') == 1 and S.t.count('C5NoFit();\n') == 1 else None
S.t = S.t.replace('IF C5Ensure()==0 THEN RETURN C5NoFit(); END;', 'IF C5Ensure()==0 THEN RETURN 0; END;').replace('IF C5Ensure()==0 THEN C5NoFit(); RETURN 0; END;', 'IF C5Ensure()==0 THEN RETURN 0; END;').replace('\nC5NoFit();\n', '\n'); assert 'C5NoFit' not in S.t
# ---- pictures
S.fn('C5DrawColour', '''
// C5DrawColour: the code mL square by square, in colour.
//   modeV 1 (Parts): each fixed part in its own colour.
//   modeV 2 (Path): each word by what it carries.
C5DrawColour(mL, x0, y0, px, modeV)
BEGIN
  LOCAL nn, pV, kV, vV, colr, kindL;
  LOCAL kk, xa, ya, wd, rr, cc;
  nn:=c5N;
  wd:=(nn+8)*px;
  RECT_P(x0,y0,x0+wd-1,y0+wd-1,RGB(255,255,255),RGB(255,255,255));
  // what each word carries, worked out once; the last place is for the
  // few squares left over after the last word
  kindL:={};
  IF modeV==2 THEN kindL:=MAKELIST(C5Kind(kk),kk,1,c5NW+1,1); END;
  FOR rr FROM 0 TO nn-1 DO
    ya:=y0+(rr+4)*px;
    FOR cc FROM 0 TO nn-1 DO
      pV:=rr*nn+cc+1;
      kV:=c5FnL(pV);
      vV:=mL(pV);
      colr:=RGB(255,255,255);
      IF vV==1 THEN colr:=RGB(0,0,0); END;
      IF kV>0 THEN
        IF modeV==1 THEN
          colr:=c5ColL(kV);
          IF vV==1 THEN colr:=c5ColD(kV); END;
        ELSE
          IF vV==1 THEN colr:=RGB(150,150,150); END;
        END;
      ELSE
        IF modeV==2 THEN
          kV:=kindL(IP((c5SqFor(pV)-1)/8)+1);
          colr:=c5HueL(kV+1);
          IF vV==1 THEN colr:=c5HueD(kV+1); END;
        END;
      END;
      IF colr<>RGB(255,255,255) THEN
        xa:=x0+(cc+4)*px;
        RECT_P(xa,ya,xa+px-1,ya+px-1,colr,colr);
      END;
    END;
  END;
  RETURN wd;
END;

// C5Picture: the code at the left of a page, its corner at (0,19). modeV 0 in
// black and white (kept in G2), 1 the parts, 2 the path, 3 with mask kV (the
// last of these is kept in G1). A picture that is kept is only copied.
C5Picture(modeV, px, kV)
BEGIN
  LOCAL wd, yb, keyS;
  wd:=(c5N+8)*px; yb:=19+wd;
  keyS:=c5BuiltFor+"|"+C5Dig(px)+"|"+C5Dig(modeV)+"|"+C5Dig(kV);
  IF modeV==0 THEN
    IF c5Pic0==keyS THEN
      BLIT_P(G0,0,19,wd,yb,G2,0,19,wd,yb);
    ELSE
      C5Note("Drawing the code ...");
      C5DrawCode(c5ModL,0,19,px);
      DIMGROB_P(G2,320,240,RGB(255,255,255));
      BLIT_P(G2,0,19,wd,yb,G0,0,19,wd,yb);
      c5Pic0:=keyS;
    END;
    RETURN wd;
  END;
  IF c5Pic1==keyS THEN
    BLIT_P(G0,0,19,wd,yb,G1,0,19,wd,yb);
    RETURN wd;
  END;
  IF modeV==3 THEN
    C5Note("Laying mask "+C5Dig(kV)+" over the words ...");
    C5DrawCode(C5Finish(kV),0,19,px);
  ELSE
    C5Note("Colouring "+C5Fmt(c5N^2)+" squares ...");
    C5DrawColour(c5ModL,0,19,px,modeV);
  END;
  DIMGROB_P(G1,320,240,RGB(255,255,255));
  BLIT_P(G1,0,19,wd,yb,G0,0,19,wd,yb);
  c5Pic1:=keyS;
  RETURN wd;
END;

// C5OneSq: one square of the picture drawn again: the square at place pV (from
// 1, row by row) in the colour colr.
C5OneSq(pV, px, colr)
BEGIN
  LOCAL xa, ya;
  xa:=(((pV-1) MOD c5N)+4)*px;
  ya:=19+(IP((pV-1)/c5N)+4)*px;
  RECT_P(xa,ya,xa+px-1,ya+px-1,colr,colr);
END;

// C5WordMark: the eight squares of word wV in yellow.
C5WordMark(wV, px)
BEGIN
  LOCAL ii, pV;
  FOR ii FROM 8*wV-7 TO 8*wV DO
    pV:=c5OrdL(ii);
    C5OneSq(pV,px,IFTE(c5ModL(pV)==1,RGB(230,170,0),RGB(255,240,150)));
  END;
END;

// C5TurnedDraw: the squares turned over, in red, or in green once a reading has
// put their word right.
C5TurnedDraw(px)
BEGIN
  LOCAL ii, pV, wV, nF, okV;
  nF:=SIZE(c5FixL);
  FOR ii FROM 1 TO SIZE(c5HitL) DO
    IF c5HitL(ii)==1 THEN
      pV:=c5OrdL(ii);
      wV:=IP((ii-1)/8)+1;
      okV:=0;
      IF wV<=nF AND wV<=c5NW THEN okV:=c5FixL(wV); END;
      IF okV==1 THEN
        C5OneSq(pV,px,IFTE(c5ModL(pV)==0,RGB(0,140,60),RGB(150,230,170)));
      ELSE
        C5OneSq(pV,px,IFTE(c5ModL(pV)==0,RGB(200,0,0),RGB(255,160,160)));
      END;
    END;
  END;
END;
''')
# ---- the message, the key, the level
pt = picktext('C5', 'C5_Text', ['A short note: 40 characters', 'One word: NOON', 'Two sentences: 145 characters'], 'DIM(newS)==0', 'The message needs at least one character.', 'C5Sample').replace('450', '195')
BU = 'C5Busy("CipherLab 5: The Finale","Taking its fingerprint ...");\n'
pt = pt.replace('    C5_Text:=C5Sample(pick);\n', '    newS:=C5Sample(pick);\n    ' + BU + '    C5SetText(newS);\n').replace('  C5_Text:=newS;\n', '  ' + BU + '  C5SetText(newS);\n'); assert 'C5_Text:=' not in pt; S.fn('C5PickText', pt)
r('CHOOSE(pick,"The Signing Key","The CipherLab key (320 bits)","A new key of 320 bits","A new key of 512 bits","The key made in Part 2");', 'CHOOSE(pick,"The Signing Key",{"The CipherLab key (320 bits)","A new key of 320 bits","A new key of 512 bits","The key made in Part 2"});')
r('  C5Busy("Making the signing key...");', '  C5Busy("CipherLab 5: Seal, Sign, Lock","Making the signing key ...");')
r('CHOOSE(pick,"Level of Check Words","L: rated to put right 7% of words","M: rated for 15%","Q: rated for 25%","H: rated for 30%");', 'CHOOSE(pick,"Level of Check Words",{"L: rated for 7% of the words","M: rated for 15% of the words","Q: rated for 25% of the words","H: rated for 30% of the words"});')
r('// C5Init: the settings', '''// C5NewFor: the New key: another level (withV 1 or 2), message or signing key, or
// empty counts (withV 2). Returns 1 when something changed, 2 for empty counts.
C5NewFor(withV)
BEGIN
  LOCAL pick, itemL;
  itemL:={"Another message","Another signing key"};
  IF withV>0 THEN itemL:=CONCAT({"Another level of check words"},itemL); END;
  IF withV==2 THEN itemL:=CONCAT(itemL,{"Empty the counts, start over"}); END;
  pick:=0;
  CHOOSE(pick,"What Shall Change?",itemL);
  IF pick==0 THEN RETURN 0; END;
  IF withV==0 THEN pick:=pick+1; END;
  IF pick==1 THEN RETURN C5PickLevel(); END;
  IF pick==2 THEN RETURN C5PickText(); END;
  IF pick==3 THEN RETURN C5PickKey(); END;
  RETURN 2;
END;

// C5Init: the settings''')
r('''  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  c5WidL:=MAKELIST(6,kk,1,95,1);''', '''  C5Busy("CipherLab 5: The Finale","");
  TEXTOUT_P("Getting ready, and testing itself ...",10,40,2,RGB(74,29,79));
  c5KeyNm:={"","","","","",""};
  c5Pic0:=""; c5Pic1:="";
  c5WidL:=MAKELIST(6,kk,1,95,1);''')
# ---- the opening page
r('''  TEXTOUT_P("This Lab teaches. Its key is printed in the program.",4,188,1,RGB(190,0,0));
  C5Note("Part 5 of CipherLab. Press Enter or tap OK to go on.");
''', '''  TEXTOUT_P("This Lab teaches. Its key is printed in the program.",4,182,1,RGB(190,0,0));
  TEXTOUT_P("What to do: pick Build the code in the menu.",4,194,1,RGB(120,0,110));
  TEXTOUT_P("Part 5 of CipherLab, version 1.03, December 2026.",4,206,1,RGB(90,90,90));
''')
r('  C5Bar({"","","","","","OK"},0);\n  act:=C5Wait();\n', '  C5Bar({"","","","","","OK"});\n  act:=C5Wait(1);\n')
# ---- seal, sign, lock
r('  LOCAL pV, ownV, ndV;\n  topLn:=1; act:=0;\n', '  LOCAL pV, ownV, ndV, drawV;\n  topLn:=1; act:=0; drawV:=1;\n')
i = S.t.index('C5DigitsScr()\nBEGIN'); j = S.t.index('\nEND;\n', i) + 6; c = S.t[i:j]; x, y = c.split('    C5Title("The Envelope: '); y, z = y.split('    act:=C5Wait();\n')
y = ''.join('  ' + l + '\n' for l in ('    C5Title("The Envelope: ' + y).split('\n')[:-1]).replace('C5Bar({"","","","","","Back"},0);', 'C5Bar({"","","","","Help","Back"});')
z = z.replace('topLn:=topLn-1; END;', 'topLn:=topLn-1; drawV:=1; END;').replace('topLn:=topLn+1; END;', 'topLn:=topLn+1; drawV:=1; END;    IF act==5 THEN C5Guide(2); drawV:=1; END;'.replace('END;    IF', 'END;\n    IF'))
S.t = S.t[:i] + x + '    IF drawV==1 THEN\n' + y + '    END;\n    drawV:=0;\n    act:=C5Wait(0);\n' + z + S.t[j:]
r('  LOCAL numL, wdL;\n  act:=0; stateS:=""; stateC:=0; pyS:="";\n', '  LOCAL numL, wdL, drawV;\n  act:=0; stateS:=""; stateC:=0; pyS:=""; drawV:=1;\n  C5Busy("CipherLab 5: Seal, Sign, Lock","Signing and locking the message ...");\n')
indent('C5SealScr', '    IF C5Envelope()==1 THEN stateS:=""; pyS:=""; END;\n', '// C5SealScr: the message, its fingerprint, the signature and the locked blocks.\n')
S.cut('      IF c5TamNo<2 THEN\n        C5Bar({"Key"', '    END;\n    drawV:=0;', '      C5Bar({"New",IFTE(c5TamNo<2,"Tamper","Undo"),"Check","Digits","Help","Menu"});\n')
S.cut('      IF C5PickKey()==1 THEN stateS:=""; pyS:=""; END;\n', '    END;\n', '      IF C5NewFor(0)==1 THEN\n        stateS:=""; pyS:="";\n        C5Busy("CipherLab 5: Seal, Sign, Lock","Signing and locking the message ...");\n      END;\n')
S.cut('    IF act==3 THEN\n      C5Note("Opening the envelope, as a reader would...");', '  END;\n  RETURN 0;\nEND;\n\n', '''    IF act==3 THEN
      C5Note("Opening the envelope, as a reader would ...");
      resL:=C5Open(c5HandS);
      gL:=C5OpenWords(resL);
      stateS:="Check: "+gL(1); stateC:=gL(2);
      C5Note("Python opens the envelope by itself ...");
      C5_Hand:=c5HandS;
      C5RunPy("4");
      pyS:="Python did not answer.";
      IF c5PyOK==1 THEN
        gL:=c5GotL(1);
        numL:=gL(2);
        gL:=C5OpenWords(numL);
        pyS:="Python: "+gL(1);
      END;
    END;
    IF act==4 THEN C5DigitsScr(); END;
    IF act==5 THEN C5Guide(1); END;
''')
# ---- into code words
r('  LOCAL blkL, iV, used, cn, blkS;\n', '  LOCAL blkL, iV, used, cn, blkS, drawV;\n'); r('  act:=0; modeV:=1; topLn:=1; blkNo:=1;\n', '  act:=0; modeV:=1; topLn:=1; blkNo:=1; drawV:=1;\n')
indent('C5WordsScr', '    C5Title("CipherLab 5: Into Code Words");\n', '// C5WordsScr: 1 the data words, 2 the check words of one block.\n')
r('C5Bar({"Level","Data","Check","","","Exit"},modeV+1);', 'C5Bar({"New",IFTE(modeV==1,"Check","Data"),"","","Help","Menu"});')
r('''      IF C5PickLevel()==1 THEN
        IF C5Ensure()==0 THEN RETURN 0; END;
        topLn:=1; blkNo:=1;
''', '''      IF C5NewFor(1)==1 THEN
        IF C5Ensure()==0 THEN RETURN 0; END;
        topLn:=1; blkNo:=1;
''')
r('    IF act==2 THEN modeV:=1; topLn:=1; END;\n    IF act==3 THEN modeV:=2; topLn:=1; END;\n    IF act==102 AND topLn>1 THEN topLn:=topLn-1; END;\n    IF act==112 AND topLn+8<nRows THEN topLn:=topLn+1; END;\n', '    IF act==2 THEN modeV:=3-modeV; topLn:=1; END;\n    IF act==5 THEN C5Guide(2+modeV); END;\n    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;\n    IF act==112 AND topLn+8<nRows THEN topLn:=topLn+1; drawV:=1; END;\n')
r('AND blkNo>1 THEN blkNo:=blkNo-1; END;', 'AND blkNo>1 THEN blkNo:=blkNo-1; drawV:=1; END;'); r('AND blkNo<c5NB THEN blkNo:=blkNo+1; END;', 'AND blkNo<c5NB THEN blkNo:=blkNo+1; drawV:=1; END;')
# ---- build the code
r('  LOCAL kV, mL, sL, t0, oldL, sameV;\n  LOCAL wdR, bb, pl, idx, chkS;\n', '  LOCAL kV, sL, t0, oldL, sameV;\n  LOCAL wdR, bb, pl, chkS, drawV;\n'); r('  act:=0; viewV:=0; curW:=1; kV:=c5Mask; chkS:="";\n', '  act:=0; viewV:=0; curW:=1; kV:=c5Mask; chkS:=""; drawV:=1;\n')
indent('C5BuildScr', '    C5Title("CipherLab 5: Build the Code");\n', '// C5BuildScr: 0 the code, 1 its parts, 2 the path of the words, 3 the masks.\n')
S.cut('      mL:=c5ModL;\n      IF viewV==3 THEN\n', '      xr:=(c5N+8)*px+4;\n', '''      IF viewV==3 AND kV==c5Mask THEN C5Picture(0,px,0); ELSE C5Picture(viewV,px,IFTE(viewV==3,kV,0)); END;
      IF viewV==2 THEN C5WordMark(curW,px); END;
''')
r('"A mask turns over a fixed pattern of squares, so the code has no long runs or false corners. The lowest score wins."', '"A mask turns over a fixed pattern of squares, against long runs and false corners. The lowest score wins."')
r('C5Bar({"Parts","Path","Masks","Check","Level","Exit"},viewV);', 'C5Bar({"New",IFTE(viewV==1 OR viewV==3,"Code","Parts"),IFTE(viewV==2,"Code","Path"),IFTE(viewV==3,"Check","Masks"),"Help","Menu"});')
r('''    IF act>=1 AND act<=3 THEN
      IF viewV==act THEN viewV:=0; ELSE viewV:=act; END;
      kV:=c5Mask;
    END;
    IF act==107 THEN
''', '''    IF act==5 THEN C5Guide(5+viewV); END;
    IF act==4 AND viewV==3 THEN act:=9; END;
    IF act>=2 AND act<=4 THEN
      IF viewV==act-1 OR (viewV==3 AND act==2) THEN viewV:=0; ELSE viewV:=act-1; END;
      kV:=c5Mask;
    END;
    IF viewV>=2 AND (act==107 OR act==108) THEN drawV:=1; END;
    IF viewV==2 AND (act==102 OR act==112) THEN drawV:=1; END;
    IF act==107 THEN
''')
r('''    IF act==4 THEN
      // PPL scores''', '''    IF act==9 THEN
      drawV:=1;
      // PPL scores''')
r('      C5Busy("PPL scores the eight masks...");\n', '      C5Busy("CipherLab 5: Build the Code","PPL scores the eight masks ...");\n      TEXTOUT_P("This can take a few minutes.",10,120,1,RGB(90,90,90));\n')
r('"Check: PPL scored the 8 masks in "+C5Ms(t0)+": the same 40 numbers as Python."', '"PPL scored the 8 masks in "+C5Ms(t0)+": the same 40 numbers as Python."'); r('"Check: PPL\'s scores do NOT match Python\'s."', '"PPL\'s scores do NOT match Python\'s."')
r('''    IF act==5 THEN
      IF C5PickLevel()==1 THEN
        IF C5Ensure()==0 THEN RETURN 0; END;
''', '''    IF act==1 THEN
      IF C5NewFor(1)==1 THEN
        IF C5Ensure()==0 THEN RETURN 0; END;
''')
# ---- show it to a phone
r('TEXTOUT_P("Any key: back",xr,222,1,RGB(120,120,120));', 'TEXTOUT_P("Enter: back",xr,222,1,RGB(120,120,120));'); r('  act:=C5Wait();\n  RETURN act;\nEND;\n\n// ---------------------------------------------------------------\n// Screen: damage and repair.', '  act:=C5Wait(1);\n  RETURN act;\nEND;\n\n// ---------------------------------------------------------------\n// Screen: damage and repair.')
# ---- damage and repair
r('  LOCAL rr, cc, hitW;\n', '  LOCAL rr, cc, hitW, drawV;\n'); r('  act:=0; pyS:="";\n  WHILE act<>6 DO\n    C5Title("CipherLab 5: Damage and Repair");', '  act:=0; pyS:=""; drawV:=1;\n  WHILE act<>6 DO\n    C5Title("CipherLab 5: Damage and Repair");')
indent('C5DamageScr', '    C5Title("CipherLab 5: Damage and Repair");\n', '// C5DamageScr: squares turned over, and the check words that put them right.\n', 1)
r('      C5DrawColour(C5Damaged(),0,19,px,3,0);\n', '      C5Picture(0,px,0);\n      IF c5NHit>0 THEN C5TurnedDraw(px); END;\n')
r('"Wrong words in each block. The red line: "+C5Dig(IP(c5EC/2))+", the most a block can put right."', '"Wrong words in each block. The line: "+C5Dig(IP(c5EC/2))+", the most it can put right."')
r('"NOT read: a block has more wrong words than it can put right."', '"NOT read: a block has too many wrong words."')
r('C5Bar({"Snow","Patch","Read","Undo","Python","Exit"},0);', 'C5Bar({"Snow","Patch","Read",IFTE(c5NHit>0,"Undo",""),"Help","Menu"});')
r('''      c5DamL:={};
      IF cV>0 THEN c5DamL:={cV}; END;
''', '''      IF cV>0 OR SIZE(c5DamL)>0 THEN drawV:=1; END;
      c5DamL:={};
      IF cV>0 THEN c5DamL:={cV}; END;
''')
S.cut('    IF act==3 THEN\n      C5Note("Reading the code, and putting it right...");', '    IF act==4 THEN\n      C5ClearDamage();', '''    IF act==3 THEN
      C5Note("Reading the code, and putting it right ...");
      c5ReadL:=C5ReadCode(C5Damaged());
      C5Note("Python reads the same squares by itself ...");
      C5_Rows:=C5Pack(C5Damaged());
      C5RunPy("3 "+C5Dig(c5N));
      pyS:="Python did not answer.";
      IF c5PyOK==1 THEN
        gL:=c5GotL(1);
        numL:=gL(2);
        sameV:=0;
        IF SIZE(numL)==SIZE(c5ReadL)+1 THEN
          sameV:=1;
          IF numL(1)<>c5ReadL(1) THEN sameV:=0; END;
          FOR kk FROM 5 TO SIZE(c5ReadL) DO
            IF numL(kk+1)<>c5ReadL(kk) THEN sameV:=0; END;
          END;
        END;
        pyS:="Python does NOT agree.";
        IF sameV==1 THEN pyS:="Python agrees."; END;
      END;
    END;
''')
S.cut('    IF act==5 THEN\n      IF SIZE(c5ReadL)<4 THEN', '  END;\n  RETURN 0;\nEND;\n\n', '    IF act==5 THEN C5Guide(9); END;\n')
r('      C5Note("Turning over a patch...");', '      C5Note("Turning over a patch ...");')
# ---- how much damage
r('// C5StatScr: what the experiment found, in words.\n', '''// C5CodesWords: how many codes were damaged, at how many amounts, in words. A
// run that was stopped has done only the first amounts.
C5CodesWords()
BEGIN
  LOCAL kk, loV, hiV, cntV, outS;
  loV:=0; hiV:=0; cntV:=0;
  FOR kk FROM 1 TO 21 DO
    IF c5SnN(kk)>0 THEN
      cntV:=cntV+1;
      IF cntV==1 THEN loV:=c5SnN(kk); ELSE loV:=MIN(loV,c5SnN(kk)); END;
      hiV:=MAX(hiV,c5SnN(kk));
    END;
  END;
  IF cntV==0 THEN RETURN "no codes yet"; END;
  outS:=C5Fmt(hiV)+" codes at ";
  IF loV<hiV THEN outS:=C5Fmt(loV)+" to "+outS; END;
  IF cntV==21 THEN RETURN outS+"each of 21 amounts"; END;
  IF cntV==1 THEN RETURN outS+"the first amount only"; END;
  RETURN outS+"each of the first "+C5Dig(cntV)+" amounts";
END;

// C5StatScr: what the experiment found, in words.
''')
r('  tS:="Scattered: "+C5Fmt(c5SnN(1))+" codes at each of 21 amounts. ";\n', '  tS:="Scattered: "+C5CodesWords()+". ";\n')
r('" (those where it expects at least 5 read and 5 not), P = "+C5PText(fitL(3))+". A small P says the codes do not behave as the model says."', '" (those where it expects at least 5 read and 5 not), "+C5PText(fitL(3))+". A small P says the codes do not behave as the model says."')
r('at least 5 codes read and 5 not read. Run more."', 'at least 5 codes read and 5 not read. Press Run again."')
r('  C5Bar({"","","","","","Back"},0);\n  act:=C5Wait();\n  RETURN act;\nEND;\n', '''  C5Bar({"","","","","Help","Back"});
  act:=C5Wait(0);
  WHILE act<>5 AND act<>6 AND act<>104 AND act<>130 DO act:=C5Wait(0); END;
  IF act==5 THEN C5Guide(11); END;
  RETURN act;
END;
''')
S.cut('C5ExpScr()\nBEGIN', '// ---------------------------------------------------------------\n// About the finale', '''// C5ExpScr: the experiment: its chart, and the numbers one key away.
C5ExpScr()
BEGIN
  LOCAL act, okV, wayS, drawV, chgV;
  IF C5Ensure()==0 THEN RETURN 0; END;
  IF c5ExpFor<>C5Dig(c5Ver)+"|"+C5Dig(c5Lv) OR SIZE(c5SnN)<>21 THEN C5ExpClear(); C5ExpExport(); END;
  act:=0; drawV:=1;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C5Title("How Much Damage? Version "+C5Dig(c5Ver)+", level "+C5LvName(c5Lv));
      C5ChartDraw();
      IF c5Rounds==0 THEN
        C5Note("Run damages codes at 21 amounts, then grows 40 patches.");
      ELSE
        wayS:=" (PPL)";
        IF c5ExpWay==2 THEN wayS:=" (Python)"; END;
        C5Note(C5CodesWords()+", "+IFTE(SIZE(c5BrkL)==1,"1 patch",C5Fmt(SIZE(c5BrkL))+" patches")+wayS);
      END;
      C5Bar({"New","Run",IFTE(c5Rounds>0,"Numbers",""),"","Help","Menu"});
    END;
    drawV:=0;
    act:=C5Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      chgV:=C5NewFor(2);
      IF chgV==1 THEN
        IF C5Ensure()==0 THEN RETURN 0; END;
        IF c5ExpFor<>C5Dig(c5Ver)+"|"+C5Dig(c5Lv) THEN C5ExpClear(); C5ExpExport(); END;
      END;
      IF chgV==2 THEN C5ExpClear(); C5ExpExport(); END;
    END;
    IF act==2 THEN
      C5Drain();
      okV:=C5ExpRun();
      IF okV==0 THEN MSGBOX("Stopped. What was done is kept."); END;
    END;
    IF act==3 THEN
      act:=5;
      WHILE act==5 DO act:=C5StatScr(); END;
      act:=0;
    END;
    IF act==5 THEN C5Guide(10); END;
  END;
  RETURN 0;
END;

''')
guide(S, 'C5', '// ---------------------------------------------------------------\n// About the finale: pages of plain explanation.\n', [
 ['Seal, Sign, Lock', 'The fingerprint h is a number worked out from the message', 'by a fixed recipe (SHA-256, Part 4).', 'Signing: h to the power d, mod n. mod n is the remainder', 'after a division by n. n and d belong to the key of the', 'sender; n is public, and d is kept private.', 'Locking: the message, read as numbers m, to the power', '65,537, mod the n of the CipherLab key.', '', 'Tamper changes one digit of a locked block; the next time', 'the last digit of the signature; then Undo.', 'Check opens it as a reader would: PPL with the CAS, then', 'Python. New: another message or signing key.'],
 ['The Envelope', 'All that the code carries after the # of the address, as one', 'row of digits.', '', 'Digit 1: the kind of envelope. Digit 2: 0 when the', 'CipherLab key signed, 1 for another key. Digit 3: how many', 'locked blocks follow.', '', 'A key of your own travels along, so that the page can check', 'the signature. The CipherLab key is known to the page.', '', 'Up and Down scroll.'],
 ['Into Code Words, Data', 'A word is 8 bits, written here as two hex digits.', 'A version is a size: version 1 has 21 squares a side, and', 'each step adds 4. This Lab draws versions 1 to 20 and takes', 'the smallest that fits.', 'The level says how many check words go in: L the fewest, H', 'the most. A higher level needs a bigger code.', '', 'The words are cut into blocks, so that damage in one place', 'is spread over all of them.', '', 'New: another level, message or signing key.', 'Up and Down scroll.'],
 ['Into Code Words, Check', 'Each block gets its own check words: the remainder when the', 'block, taken as a polynomial, is divided by a fixed one', '(Reed and Solomon, 1960).', '', 'With e check words a block can put right e/2 wrong words,', 'wherever they are. One word is wrong as soon as one of its', '8 squares is.', '', 'Left and Right: the other blocks. The page Damage and', 'repair shows the check words at work.'],
 ['Build the Code', 'The words become dark and light squares: dark is 1 and light', 'is 0, turned over where the mask says so.', '', 'PPL and Python each build the code from the message alone,', 'and then every square is compared. If they agree, a slip in', 'one of them is very unlikely.', '', 'The mask is one of eight patterns, and its score counts what', 'would make a code hard to read. Low is good.', '', 'Parts, Path and Masks show how it is put together.', 'New: another level, message or signing key.'],
 ['Build the Code, Parts', 'Some squares carry no words. They help the reader.', '', 'Corner targets: where the code is, and which way up.', 'Timing lines: dark and light by turns, to count squares.', 'Small targets: for a code that is bent or tilted.', 'Format: the level and the mask, written twice.', 'Version: the size, written twice, from version 7 on.', '', 'Black and white squares carry the words. Code goes back to', 'the plain picture.'],
 ['Build the Code, Path', 'The words go in from the bottom right, in a path two squares', 'wide that runs up, then down, and so on to the left.', '', 'The blocks take turns: word 1 of each block, then word 2 of', 'each block. So a stain on one spot hits every block a', 'little, and none of them too much.', '', 'The word in yellow is the one described at the right. Left', 'and Right move one word, Up and Down ten.', '', 'Grey: squares that carry no words.'],
 ['Build the Code, Masks', 'A mask turns over the squares of a fixed pattern, so that the', 'picture has fewer long runs and shapes like a corner. The', 'reader turns them back.', '', 'Four things cost points: runs of five or more squares of one', 'colour, 2 x 2 blocks of one colour, shapes that look like a', 'corner target, and too much dark or light. The lowest total', 'is picked.', '', 'Left and Right: the eight masks. Check: PPL scores all', 'eight by itself and compares with Python.'],
 ['Damage and Repair', 'Snow turns over 1% of the squares, scattered. Patch turns', 'over 5% in one place: tap the code first to aim it.', 'A square turned over makes its whole word wrong.', '', 'Read reads the squares as they are now, by PPL and then by', 'Python. The bars count the wrong words of each block. Up to', 'the line a block is put right; past it the whole code', 'is lost.', '', 'The targets, timing lines and format are left alone here. A', 'real scratch can hit them too. Undo takes all damage away.', 'For another level, go to Build the code, New.'],
 ['How Much Damage?', 'Codes are damaged at 21 amounts, from 0.1% to 31.6% of the', 'squares. Black: the proportion still read, with its 95%', 'interval. Red: the model, if each square is turned over by', 'itself with the same probability.', 'Blue: patches grown square by square until the code breaks,', 'and the proportion of them not broken yet.', '', 'The scale across is a log scale.', 'Run: 100 codes at each amount and 40 patches, or 20 and 5', 'when Python does not answer. Another Run adds to the counts.', 'New: another level or message, or empty counts.', 'A key stops a run, and what was done is kept.'],
 ['How Much Damage, Numbers', 'Half were still read: the amount of damage at which the black', 'marks cross 50%, and the same for the red curve.', '', 'The chi-square test adds (seen - expected)^2 / expected. P is', 'the probability of counts this far off, or further, if the', 'model is right. Below 0.05 happens in 1 run of 20 even then,', 'so one small P proves little. Press Run again, and see if it', 'stays small.', '', 'The rating of a level is for words, not squares. One wrong', 'square spoils a word of 8, so scattered damage stops a code', 'long before that part of its squares is hit.']])
about(S, 'C5')
r('    "Check on the Build screen has PPL score the",\n    "eight masks too.', '    "Check, on the page Masks, has PPL score the",\n    "eight masks too.')
r('  LOCAL pickNo, kk, nameL;\n', '  LOCAL pickNo, kk, nameL;\n  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n')
r('CHOOSE(pickNo,"CipherLab 5: The Finale","Choose the message","Seal, sign and lock","Into code words","Build the code","Show it to a phone","Damage and repair","How much damage?","About the finale","Exit");', 'CHOOSE(pickNo,"CipherLab 5: The Finale",{"Choose the message","Seal, sign and lock","Into code words","Build the code","Show it to a phone","Damage and repair","How much damage?","About the finale","Quit"});')
r('  RETURN C5_Code;\nEND;', '  RETURN "CipherLab 5: see C5_Digits, C5_Code and C5_Stat";\nEND;')
r('  LOCAL wordL, colL, perRow, nRows, xa, cb;\n','  LOCAL wordL, perRow, nRows, xa, cb;\n'); r('  LOCAL nO, cntV, cV, rdL, okS, okC;\n','  LOCAL nO, cV, okS, okC;\n'); r('  LOCAL fV, nB, sL, xv, cntV, pctV;\n','  LOCAL fV, nB, sL, pctV;\n')
r('"One patch: "+C5Plural(SIZE(brL)," patch")+" grown square by square until the code broke.', '"One patch: "+IFTE(SIZE(brL)==1,"1 patch",C5Fmt(SIZE(brL))+" patches")+" grown square by square until the code broke.')
r('"Across: squares turned over"', '"Across: turned over"')
r('  LINE_P(xa,yLine,xa+bw*c5NB+2,yLine,RGB(200,0,0));\n', '  LINE_P(xa,yLine,xa+bw*c5NB+2,yLine,RGB(0,0,0));\n')
S.save()
