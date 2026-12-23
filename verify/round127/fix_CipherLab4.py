"""fix_CipherLab4.py: builds version 1.05 of CipherLab4_Claude from version 1.04 (round 127); the file keeps its name"""
from pk import Text
p = Text('cipherlab/CipherLab4_Claude.txt'); r = p.r
r('''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''', '''// Version 1.05, 22 Dec 2026, Roger D. Metcalf and Claude, round 127:
//   The Birthday Surprise with 80 people said "fill more" for the interval, but only 1 room in
//     11,700 has no shared day, and the interval needs 10 of them; the page now says that;
//   Sign It: Up and Down move the message and the signature when they are longer than their
//     boxes (a key of 512 bits makes 154 digits, and the box shows 100);
//   the small arrow for "more below" stands in the margin, not on the last letter.
// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''')
r('version 1.04, December 2026.', 'version 1.05, December 2026.')
r('''  LINE_P(xa,yTop,xa+8,yTop,RGB(120,120,120));
  LINE_P(xa+1,yTop+1,xa+7,yTop+1,RGB(120,120,120));
  LINE_P(xa+2,yTop+2,xa+6,yTop+2,RGB(120,120,120));
  LINE_P(xa+3,yTop+3,xa+5,yTop+3,RGB(120,120,120));
  LINE_P(xa+4,yTop+4,xa+4,yTop+4,RGB(120,120,120));
''', '''  LINE_P(xa,yTop,xa+4,yTop,RGB(120,120,120));
  LINE_P(xa+1,yTop+1,xa+3,yTop+1,RGB(120,120,120));
  LINE_P(xa+2,yTop+2,xa+2,yTop+2,RGB(120,120,120));
''')
r('THEN C4More(304,yTop+nRows*12-3); END;', 'THEN C4More(310,yTop+nRows*12-2); END;')
r('''      TEXTOUT_P("Too few rooms yet for a fair interval: fill more.",4,188,1,RGB(90,90,90));
''', '''      // the interval needs 10 rooms of each kind; with many people a room
      // without a shared day is so rare that no filling reaches 10
      seV:=1-C4RoomP(c4RoomK);
      IF seV<0.002 THEN
        TEXTOUT_P("No fair interval: about 1 room in "+C4Fmt(100*ROUND(0.01/seV,0))+" has no shared day.",4,188,1,RGB(90,90,90));
      ELSE
        TEXTOUT_P("Too few rooms yet for a fair interval: fill more.",4,188,1,RGB(90,90,90));
      END;
''')
r('C4RoomScr();\nC4', 'C4RoomScr();\nC4SignBoxes(cdL, topV);\nC4')
r('''C4SignScr()
BEGIN
  LOCAL act, cdL, hL, verL, stateV, baseS;
  LOCAL chgL, tNo, baseL, pyS, keyS, drawV;
  LOCAL pick;
''', '''C4SignScr()
BEGIN
  LOCAL act, cdL, hL, verL, stateV, baseS;
  LOCAL chgL, tNo, baseL, pyS, keyS, drawV;
  LOCAL pick, topV, moreV;
''')
r('act:=0; stateV:=0; tNo:=0; pyS:=""; drawV:=1;\n  WHILE act<>6 DO\n    IF drawV==1 THEN\n      cdL:=C4Codes(c4HandS);', 'act:=0; stateV:=0; tNo:=0; pyS:=""; drawV:=1;\n  topV:=0; moreV:=0;\n  WHILE act<>6 DO\n    IF drawV==1 THEN\n      cdL:=C4Codes(c4HandS);')
r('''      C4Box(C4Lines(cdL,300),1,31,2,RGB(0,0,0));
      TEXTOUT_P("Its fingerprint: the number h that gets signed",4,62,1,RGB(74,29,79));
''', '''      moreV:=C4SignBoxes(cdL,topV);
      TEXTOUT_P("Its fingerprint: the number h that gets signed",4,62,1,RGB(74,29,79));
''')
r('''        C4NumBox(C4_Sig,117,2,1,RGB(0,0,0));
''', '')
r('''        IF C4PickText()==1 THEN stateV:=0; pyS:=""; tNo:=0; END;
      END;
      IF pick==2 THEN
        IF C4PickKey()==1 THEN stateV:=0; pyS:=""; END;
      END;
''', '''        IF C4PickText()==1 THEN stateV:=0; pyS:=""; tNo:=0; topV:=0; END;
      END;
      IF pick==2 THEN
        IF C4PickKey()==1 THEN stateV:=0; pyS:=""; topV:=0; END;
      END;
''')
r('''      C4Note("Signing ...");
      C4Sign();
      stateV:=0; pyS:=""; tNo:=0;
    END;
''', '''      C4Note("Signing ...");
      C4Sign();
      stateV:=0; pyS:=""; tNo:=0; topV:=0;
    END;
    IF act==102 AND topV>0 THEN topV:=topV-1; C4SignBoxes(cdL,topV); END;
    IF act==112 AND topV<moreV THEN topV:=topV+1; C4SignBoxes(cdL,topV); END;
''')
r('''    "512 bits: enough to learn with, not to sign with."}
''', '''    "512 bits: enough to learn with, not to sign with.",
    "Up and Down move the boxes that hold more than they show."}
''')
i = p.t.index('C4SignScr()\nBEGIN'); j = p.t.rindex('\n\n', 0, i) + 2
p.t = p.t[:j] + '''// C4SignBoxes: the message and the signature of the page Sign It, moved
// down by topV lines, as far as each goes. Returns the most lines that
// either of them can move.
C4SignBoxes(cdL, topV)
BEGIN
  LOCAL lineL, moreA, moreB;
  lineL:=C4Lines(cdL,300);
  moreA:=MAX(0,SIZE(lineL)-2); moreB:=0;
  C4Box(lineL,1+MIN(topV,moreA),31,2,RGB(0,0,0));
  IF C4AllDigits(C4_Sig)==1 THEN
    moreB:=MAX(0,CEILING(DIM(C4_Sig)/50)-2);
    C4NumBox(C4_Sig,117,2,1+topV,RGB(0,0,0));
  END;
  RETURN MAX(moreA,moreB);
END;

''' + p.t[j:]
p.save()
