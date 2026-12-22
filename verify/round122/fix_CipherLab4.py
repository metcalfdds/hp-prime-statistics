"""fix_CipherLab4.py: builds CipherLab4_Claude 1.04 from 1.03 (round 122)"""
from ck import *
from cshare import *
S = Src('CipherLab4_Claude'); r = S.r
def indent(name, first, note):
    "in the routine NAME: the page is drawn only when drawV is 1"
    i = S.t.index('\n%s()\nBEGIN' % name) + 1; j = S.t.index('// ---------------------------------------------------------------', i); c = S.t[i:j]; x, y = c.split(first); y, z = y.split('    act:=C4Wait();\n'); y = first + y
    c = x + '    IF drawV==1 THEN\n' + ''.join(('  ' + l if l else l) + '\n' for l in y.split('\n')[:-1]) + '    END;\n    drawV:=0;\n    act:=C4Wait(0);\n' + z.replace('    IF act==104 THEN act:=6; END;\n', '    IF act==104 THEN act:=6; END;\n    IF act<6 THEN drawV:=1; END;\n', 1)
    S.t = S.t[:i] + note + c + S.t[j:]
r('// Version 1.03, 21 Dec 2026,', '''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
//   a Help key on every page, with the words of that page, the limits and the reasons;
//   Tests says how often one of its two P-values falls below 0.05 by luck (about 1 run in
//     11; it said 1 in 20, which is right for one test);
//   Seal and Check undoes one change before it makes another (after two changes it used to
//     name only the last one), and Check on the page Sign It asks the CAS and Python;
//   80 people share a birthday with a probability of "over 99.9%", not "100.0%";
//   Rounds draws about three times as fast and says that it is drawing; long jobs say so; a
//   form comes back after a refusal; a key left over from a menu is emptied; and a key or a
//   tap without a job draws nothing.
// Version 1.03, 21 Dec 2026,''')
r('// This Lab teaches. For real evidence', LICENSE + '// This Lab teaches. For real evidence')
r('LOCAL c4ChkL, c4NoPy, c4RndFin;\n', 'LOCAL c4ChkL, c4NoPy, c4RndFin;\nLOCAL c4KeyNm;   // the names of the six soft keys\n')
r('        s = s + chr(int(v))', '        s = s + chr(int(v + 0.5))')
common(S, 'C4', 'c4')
r('C4Busy(txtS);\n', 'C4Busy(titleTxt, jobS);\nC4Guide(pgNo);\nC4Drain();\n')
r('// C4Busy: an empty page', '''// C4Drain: empties the keys that are waiting (one second at most), so that the
// Enter that closed a menu cannot stop the run that comes next.
C4Drain()
BEGIN
  LOCAL kc, stopAt;
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
END;

// C4Busy: an empty page''')
# ---- words
r('''  IF wholeV<=0 THEN RETURN "0.0%"; END;
''', '''  IF wholeV<=0 THEN RETURN "0.0%"; END;
  // nearly all is not all
  IF partV<wholeV AND 100*partV/wholeV>=99.95 THEN RETURN "over 99.9%"; END;
''')
S.fn('C4PText', '''
// C4PText: a P-value in words: never 0.000 and never 1.000.
C4PText(pV)
BEGIN
  IF pV<0.0005 THEN RETURN "P < 0.001"; END;
  IF pV>=0.9995 THEN RETURN "P > 0.999"; END;
  RETURN "P = "+C4FmtD(pV,3);
END;
''')
r('", P = "+C4PText(stL(7))+".    From', '", "+C4PText(stL(7))+".    From'); r('" on 8 degrees of freedom, P = "+C4PText(', '" on 8 degrees of freedom, "+C4PText(')
r('"A P under 0.05. Fair coins do that 1 run in 20: see About."', '"One P is under 0.05. With two tests, coins do that 1 run in 11."')
# ---- the message
pt = picktext('C4', 'C4_Text', ['A short note (40 characters)', "NIST's own example: abc", 'Two sentences (145 characters)', 'A paragraph (408 characters)'], 'DIM(newS)==0', 'The message needs at least one character.', 'C4Sample')
pt = pt.replace('  IF pick<=3 THEN\n    C4_Text:=C4Sample(pick);\n', '  IF pick<=4 THEN\n    newS:=C4Sample(pick);\n    C4Busy("CipherLab 4: Seals","Taking its fingerprint ...");\n    C4SetText(newS);\n').replace('  C4_Text:=newS;\n', '  C4Busy("CipherLab 4: Seals","Taking its fingerprint ...");\n  C4SetText(newS);\n')
assert 'C4_Text:=' not in pt; S.fn('C4PickText', pt)
r('''  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  c4WidL:=MAKELIST(6,kk,1,95,1);''', '''  C4Busy("CipherLab 4: Seals","");
  TEXTOUT_P("Getting ready, and testing itself ...",10,40,2,RGB(74,29,79));
  c4KeyNm:={"","","","","",""};
  c4WidL:=MAKELIST(6,kk,1,95,1);''')
r('''  TEXTOUT_P("Part 4 of CipherLab. Press Enter or tap OK to go on.",4,203,1,RGB(90,90,90));
''', '''  TEXTOUT_P("What to do: pick Change one letter in the menu, and tap Next.",4,194,1,RGB(120,0,110));
  TEXTOUT_P("Part 4 of CipherLab, version 1.04, December 2026.",4,206,1,RGB(90,90,90));
''')
r('  C4Bar({"","","","","","OK"},0);\n  act:=C4Wait();\n', '  C4Bar({"","","","","","OK"});\n  act:=C4Wait(1);\n')
# ---- the fingerprint
r('  C4Busy("Working it out three ways...");', '  C4Busy("CipherLab 4: The Fingerprint","Working it out three ways ...");\n  C4Drain();')
r('"Python did not answer: it needs firmware from 2021 or later."', '"Python did not answer. It needs firmware from 2021 or later."')
r('  act:=0; viewNo:=1; topLn:=1; blkNo:=1; nLn:=1; nBlk:=1;\n', '  LOCAL drawV;\n  act:=0; viewNo:=1; topLn:=1; blkNo:=1; nLn:=1; nBlk:=1; drawV:=1;\n')
indent('C4PrintScr', '    C4Title("CipherLab 4: The Fingerprint");\n    IF viewNo==1 THEN\n', '// C4PrintScr: 1 the fingerprint, 2 one block, 3 the check.\n')
r('C4Bar({"Text","Print","Block","Check","","Exit"},viewNo+1);', 'C4Bar({"New","Print","Block","Check","Help","Menu"});')
r('''      IF act==102 AND topLn>1 THEN topLn:=topLn-1; END;
      IF act==112 AND topLn+3<=nLn THEN topLn:=topLn+1; END;
''', '''      IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
      IF act==112 AND topLn+3<=nLn THEN topLn:=topLn+1; drawV:=1; END;
''')
r('AND blkNo>1 THEN blkNo:=blkNo-1; END;', 'AND blkNo>1 THEN blkNo:=blkNo-1; drawV:=1; END;'); r('AND blkNo<nBlk THEN blkNo:=blkNo+1; END;', 'AND blkNo<nBlk THEN blkNo:=blkNo+1; drawV:=1; END;')
r('    IF act>=2 AND act<=4 THEN viewNo:=act-1; END;\n  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// Screen: change one letter.', '    IF act>=2 AND act<=4 THEN viewNo:=act-1; END;\n    IF act==5 THEN C4Guide(viewNo); END;\n  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// Screen: change one letter.')
# ---- change one letter
S.fn('C4PickChange', '''
// C4PickChange: which letter changes, and to what. Returns 1 when a change
// was chosen. What cannot be used is refused in words, and the form comes back.
C4PickChange()
BEGIN
  LOCAL posV, newS, okIn, cdL, nCh, msgS;
  nCh:=SIZE(c4MsgL);
  posV:=1; newS:=""; msgS:="?";
  WHILE msgS<>"" DO
    okIn:=INPUT({{posV,[0]},{newS,[2]}},"Change One Letter",{"Letter: ","Becomes: "},{"Which letter: 1 to "+C4Fmt(nCh),"The one character to put there"});
    IF okIn==0 THEN RETURN 0; END;
    msgS:="";
    cdL:=C4Codes(newS);
    IF posV<>IP(posV) OR posV<1 OR posV>nCh THEN
      msgS:="The letter number is a whole number from 1 to "+C4Fmt(nCh)+".";
    ELSE
      IF SIZE(cdL)<>1 THEN
        msgS:="Type one character for the letter to become.";
      ELSE
        IF cdL(1)<32 OR cdL(1)>126 THEN
          msgS:="Use a plain keyboard character.";
        ELSE
          IF cdL(1)==c4MsgL(posV) THEN msgS:="Letter "+C4Fmt(posV)+" is already "+C4CharName(cdL(1))+". Choose a different character."; END;
        END;
      END;
    END;
    IF msgS<>"" THEN MSGBOX(msgS); END;
  END;
  c4CusPos:=posV; c4CusCode:=cdL(1);
  RETURN 1;
END;
''')
r('  LOCAL lastR, nBlk, blkV;\n', '  LOCAL lastR, nBlk, blkV, runL, nibV, oneL;\n  // the runs of 1 bits in four bits, counted from the right: {from, to}\n  runL:={{0,0},{1,1},{0,1},{2,2},{0,0,2,2},{1,2},{0,2},{3,3},{0,0,3,3},{1,1,3,3},{0,1,3,3},{2,3},{0,0,2,3},{1,3},{0,3}};\n  TEXTOUT_P("Drawing the 64 rounds, from the top down ...",4,178,1,RGB(74,29,79));\n')
r('''        IF (xV MOD 2)==1 THEN LINE_P(xx,yy,xx,yy+1,RGB(210,0,0)); END;
        xV:=IP(xV/2);
        xx:=xx-1;
''', '''        nibV:=xV MOD 16;
        IF nibV>0 THEN
          oneL:=runL(nibV);
          RECT_P(xx-oneL(2),yy,xx-oneL(1),yy+1,RGB(210,0,0),RGB(210,0,0));
          IF SIZE(oneL)>2 THEN RECT_P(xx-oneL(4),yy,xx-oneL(3),yy+1,RGB(210,0,0),RGB(210,0,0)); END;
        END;
        xV:=IP(xV/16);
        xx:=xx-4;
''')
r('  lastR:=MIN(64,wordV+5);\n', '  RECT_P(0,178,319,200,RGB(255,255,255),RGB(255,255,255));\n  lastR:=MIN(64,wordV+5);\n')
r('  LOCAL headS;\n  act:=0; viewNo:=1;\n', '  LOCAL headS, drawV, pick;\n  act:=0; viewNo:=1; drawV:=1;\n')
indent('C4ChangeScr', '    maxT:=94*SIZE(c4MsgL);\n', '// C4ChangeScr: 1 the two seals, 2 the change going through the 64 rounds.\n')
r('C4Bar({"Text","Next","Pick","Seals","Rounds","Exit"},viewNo+3);', 'C4Bar({"New","Next",IFTE(viewNo==1,"Rounds","Seals"),"","Help","Menu"});')
r('    IF act==1 THEN C4PickText(); END;\n    IF act==2 OR act==108 OR act==130 THEN\n', '''    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"Change One Letter",{"Another message","Pick the letter and its change"});
      IF pick==1 THEN C4PickText(); END;
      IF pick==2 THEN C4PickChange(); END;
    END;
    IF act==107 OR act==108 OR act==130 THEN drawV:=1; END;
    IF act==2 OR act==108 OR act==130 THEN
''')
r('    IF act==3 THEN C4PickChange(); END;\n    IF act==4 THEN viewNo:=1; END;\n    IF act==5 THEN viewNo:=2; END;\n', '    IF act==3 THEN viewNo:=3-viewNo; END;\n    IF act==5 THEN C4Guide(3+viewNo); END;\n')
# ---- a thousand changes
r('  LOCAL act, viewNo, maxV;\n  act:=0; viewNo:=1;\n', '  LOCAL act, viewNo, maxV, drawV;\n  act:=0; viewNo:=1; drawV:=1;\n')
indent('C4ThousandScr', '    maxV:=C4MaxChg();\n', '// C4ThousandScr: 1 the curve, 2 the two tests, 3 the 256 bits.\n')
r('C4Bar({"Run","More","Curve","Tests","Bits","Exit"},viewNo+2);', 'C4Bar({"Run",IFTE(c4FlipN>0,"More",""),IFTE(viewNo==1,"Tests","Curve"),IFTE(viewNo==3,"","Bits"),"Help","Menu"});')
r('        C4Note("Changing one letter at a time...      Any key stops it.");\n', '        C4Note("Changing one letter at a time ...      Any key stops it.");\n        C4Drain();\n')
r('    IF act>=3 AND act<=5 THEN viewNo:=act-2; END;\n', '    IF act==3 THEN viewNo:=IFTE(viewNo==1,2,1); END;\n    IF act==4 THEN viewNo:=3; END;\n    IF act==5 THEN C4Guide(5+viewNo); END;\n')
# ---- birthdays
r('"No rooms filled yet. Room fills one; x 100 fills a hundred."', '"No rooms filled yet. Room fills one, x 100 a hundred."')
S.cut('C4RoomScr()\nBEGIN', '// ---------------------------------------------------------------\n// Screen: two notes, one fingerprint.', '''// C4RoomScr: rooms full of people with random birthdays.
C4RoomScr()
BEGIN
  LOCAL act, nP, okIn, drawV, pick, doneV;
  act:=0; drawV:=1;
  WHILE act<>6 DO
    IF drawV==1 THEN
      C4Title("CipherLab 4: The Birthday Surprise");
      C4RoomDraw();
      C4Note("365 days: 23 people. 2^b fingerprints: about 1.2 x 2^(b/2).");
      C4Bar({"New","Room","x 100","x 1000","Help","Menu"});
    END;
    drawV:=0;
    act:=C4Wait(0);
    IF act==104 THEN act:=6; END;
    IF act<6 THEN drawV:=1; END;
    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"The Birthday Surprise",{"Another number of people","Empty the count, start over"});
      IF pick==1 THEN
        nP:=c4RoomK; doneV:=0;
        WHILE doneV==0 DO
          okIn:=INPUT({{nP,[0]}},"How Many People?",{"People: "},{"A whole number from 2 to 80"});
          doneV:=1;
          IF okIn==1 THEN
            IF nP<>IP(nP) OR nP<2 OR nP>80 THEN
              MSGBOX("The number of people is a whole number from 2 to 80.");
              doneV:=0;
            ELSE
              IF nP<>c4RoomK THEN c4RoomK:=nP; c4RoomNL:={0,0}; c4RoomHL:={}; END;
            END;
          END;
        END;
      END;
      IF pick==2 THEN c4RoomNL:={0,0}; c4RoomHL:={}; END;
    END;
    IF act==2 THEN C4RoomFill(1); END;
    IF act==3 OR act==4 THEN
      C4Note("Filling "+IFTE(act==3,"100","1,000")+" rooms ...      Any key stops it.");
      C4Drain();
      C4RoomFill(IFTE(act==3,100,1000));
    END;
    IF act==5 THEN C4Guide(9); END;
  END;
  RETURN 0;
END;

''')
# ---- two notes
r('  C4Bar({"","","","","",""},0);\n  listS:="";\n', '  C4Bar({"","","","","",""});\n  C4Drain();\n  listS:="";\n')
r('"Searching: "+C4MethodName(mm)+"...   Any key stops."', '"Searching: "+C4MethodName(mm)+" ...   Any key stops."')
r('"Python did not answer, so PPL searched: same counts, slower."', '"Python did not answer. PPL searched: same counts, slower."')
r('  LOCAL oneP;\n  act:=0; viewNo:=1; ptNo:=0;\n', '  LOCAL oneP, drawV;\n  act:=0; viewNo:=1; ptNo:=0; drawV:=1;\n')
indent('C4NotesScr', '    C4Title("CipherLab 4: Two Notes, One Fingerprint");\n', '// C4NotesScr: 1 the chart, 2 the fitted lines, 3 one pair, 4 real sizes.\n')
r('C4Bar({"Run","Chart","Fit","Pair","Reach","Exit"},viewNo+1);', 'C4Bar({"Run",IFTE(viewNo==1,"Fit","Chart"),"Pair","Reach","Help","Menu"});')
r('CHOOSE(pick,"How Long For One Size?","1 second, and start over","5 seconds, and start over","20 seconds, and start over","Add a round of new notes");', 'CHOOSE(pick,"How Long For One Size?",{"1 second, and start over","5 seconds, and start over","20 seconds, and start over","Add a round of new notes"});')
r('      IF act==107 THEN\n        ptNo:=ptNo-1;\n', '      IF act==107 OR act==108 THEN drawV:=1; END;\n      IF act==107 THEN\n        ptNo:=ptNo-1;\n')
r('    IF act>=2 AND act<=5 THEN viewNo:=act-1; END;\n', '    IF act==2 THEN viewNo:=IFTE(viewNo==1,2,1); END;\n    IF act==3 OR act==4 THEN viewNo:=act; END;\n    IF act==5 THEN C4Guide(9+viewNo); END;\n')
# ---- seal and check
r('  LOCAL cdL, txtS, okIn, nLn;\n  act:=0; topLn:=1;\n', '  LOCAL cdL, txtS, okIn, nLn, drawV, sameV;\n  LOCAL newS, doneV, pick;\n  act:=0; topLn:=1; drawV:=1;\n')
indent('C4SealScr', '    cdL:=C4Codes(c4FileS);\n    lineL:=C4Lines(cdL,300);\n', '// C4SealScr: a file, its seal, and what a change does to it. Once the file is\n// no longer the one that was sealed, the third key undoes that.\n')
r('      C4Bar({"Seal","Tamper","Undo","Check","Edit","Exit"},0);\n', '      sameV:=1;\n      IF SIZE(sealL)==8 AND c4FileS<>c4SealS THEN sameV:=0; END;\n      C4Bar({"New","Seal",IFTE(sameV==1,"Tamper","Undo"),"Check","Help","Menu"});\n')
r('''            C4Note("Sealed. Tamper changes one character; Edit, what you like.");
''', '''            IF c4FileS==c4SealS THEN
              C4Note("Sealed. Tamper changes one character; New, what you like.");
            ELSE
              C4Note("The file was edited after it was sealed. Press Check.");
            END;
''')
S.cut('    IF act==1 THEN\n      c4TraceBlk:=0;\n      C4_Seal:=', '    IF act==102 AND topLn>1', '''    IF act==1 THEN
      pick:=0;
      CHOOSE(pick,"Seal and Check a File",{"Edit the file","Another message as the file"});
      IF pick==2 THEN
        IF C4PickText()==1 THEN topLn:=1; END;
      END;
      IF pick==1 THEN
        txtS:=c4FileS; doneV:=0;
        WHILE doneV==0 DO
          okIn:=INPUT({{txtS,[2]}},"Edit the File",{"File: "},{"Up to 450 characters"});
          doneV:=1;
          IF okIn==1 THEN
            newS:=C4Clean(txtS);
            IF DIM(newS)==0 THEN
              MSGBOX("The file needs at least one character.");
              doneV:=0;
            ELSE
              IF DIM(txtS)>450 THEN MSGBOX("The file was longer than 450 characters, so its end was left out."); END;
              c4FileS:=newS;
              c4Checked:=0; c4TamL:={};
            END;
          END;
        END;
      END;
    END;
    IF act==2 THEN
      c4TraceBlk:=0;
      C4_Seal:=C4Hex(C4Sha(cdL));
      c4SealS:=c4FileS;
      c4Checked:=0; c4TamL:={};
    END;
    IF act==3 THEN
      IF SIZE(sealL)<>8 THEN
        MSGBOX("Seal the file first: press Seal.");
      ELSE
        IF sameV==1 THEN
          C4Tamper();
        ELSE
          c4FileS:=c4SealS;
          c4Checked:=0; c4TamL:={};
        END;
      END;
    END;
    IF act==4 THEN
      IF SIZE(sealL)==8 THEN
        c4Checked:=1;
      ELSE
        MSGBOX("There is no seal to check against. Press Seal first.");
      END;
    END;
    IF act==5 THEN C4Guide(14); END;
''')
r('''    IF act==102 AND topLn>1 THEN topLn:=topLn-1; END;
    IF act==112 AND topLn+5<=nLn THEN topLn:=topLn+1; END;
''', '''    IF act==102 AND topLn>1 THEN topLn:=topLn-1; drawV:=1; END;
    IF act==112 AND topLn+5<=nLn THEN topLn:=topLn+1; drawV:=1; END;
''')
# ---- sign it
r('CHOOSE(pick,"The Signing Key","The check key (320 bits)","A new key of 320 bits","A new key of 512 bits","The key made in Part 2");', 'CHOOSE(pick,"The Signing Key",{"The check key (320 bits)","A new key of 320 bits","A new key of 512 bits","The key made in Part 2"});')
r('  C4Busy("Making the signing key...");\n  okV:=0;', '  C4Busy("CipherLab 4: Sign It","Making the signing key ...");\n  okV:=0;'); r('    C4Title("CipherLab 4: Sign It");\n    C4Busy("Making the signing key...");\n', '    C4Busy("CipherLab 4: Sign It","Making the signing key ...");\n')
r('  LOCAL chgL, tNo, baseL, pyS, keyS;\n', '  LOCAL chgL, tNo, baseL, pyS, keyS, drawV;\n  LOCAL pick;\n'); r('  act:=0; stateV:=0; tNo:=0; pyS:="";\n', '  act:=0; stateV:=0; tNo:=0; pyS:=""; drawV:=1;\n')
indent('C4SignScr', '    cdL:=C4Codes(c4HandS);\n    c4TraceBlk:=0;\n', '// C4SignScr: the message in hand, its fingerprint, and the signature.\n')
r('''      IF c4HandS==baseS THEN
        C4Bar({"Key","Sign","Tamper","Check","Python","Exit"},0);
      ELSE
        C4Bar({"Key","Sign","Undo","Check","Python","Exit"},0);
      END;
''', '      C4Bar({"New","Sign",IFTE(c4HandS==baseS,"Tamper","Undo"),"Check","Help","Menu"});\n')
r('      IF C4PickKey()==1 THEN stateV:=0; pyS:=""; END;\n', '''      pick:=0;
      CHOOSE(pick,"Sign It",{"Another message","Another signing key"});
      IF pick==1 THEN
        IF C4PickText()==1 THEN stateV:=0; pyS:=""; tNo:=0; END;
      END;
      IF pick==2 THEN
        IF C4PickKey()==1 THEN stateV:=0; pyS:=""; END;
      END;
''')
r('      C4Note("Signing...");', '      C4Note("Signing ...");')
S.cut('    IF act==4 OR act==5 THEN\n      IF C4AllDigits(C4_Sig)==0 THEN', '  END;\n  RETURN 0;\nEND;\n\n', '''    IF act==4 THEN
      IF C4AllDigits(C4_Sig)==0 THEN
        MSGBOX("There is no signature to check yet. Press Sign first.");
      ELSE
        // the CAS checks it, and then Python with its own whole numbers
        C4_Hand:=c4HandS;
        C4Note("The CAS checks it, and then Python ...");
        verL:=C4Verify();
        stateV:=2-verL(1);
        C4RunPy("8");
        pyS:="Python did not answer.";
        IF c4PyOK==1 THEN
          verL:=c4GotL(1);
          verL:=verL(2);
          pyS:="Python: it does NOT hold.";
          IF verL(1)==1 THEN pyS:="Python: it holds."; END;
        END;
      END;
    END;
    IF act==5 THEN C4Guide(15); END;
''')
guide(S, 'C4', '// ---------------------------------------------------------------\n// About seals: pages of plain explanation.\n', [
 ['The Fingerprint', 'A fingerprint, or hash, is a number of 256 bits worked out', 'from a message by a fixed recipe, SHA-256. The same', 'message always gives the same fingerprint.', 'Hex digits write four bits each: 0 to 9, then a to f for', '10 to 15. 64 of them make 256 bits.', '', 'The seal is a picture of the same bits.', '', 'Nobody knows a way to get the message back from it, or to', 'make a message with a fingerprint chosen beforehand.', 'New: another message, up to 450 characters.'],
 ['The Fingerprint, Block', 'The message is cut into blocks of 64 characters. After the', 'last one come a mark (80), filler (00) and the length of', 'the message in bits. All of it is shown in hex.', '', 'Each block is stirred into eight numbers of 32 bits in 64', 'rounds. The eight numbers at the end are the fingerprint.', '', 'XOR compares two bits: 1 when they differ, 0 when they', 'are the same.', 'Left and Right: the other blocks.'],
 ['The Fingerprint, Check', 'Three programs work out the same fingerprint: the rounds', 'written out in PPL, the same in Python, and the one built', 'into Python. If they agree, a slip is very unlikely.', '', 'NIST, the office that sets the standard, publishes the', 'fingerprint of the message abc. All three must give it.', '', 'The times are for one fingerprint.'],
 ['Change One Letter', 'One letter of the message is changed, and nothing else.', 'About half of the 256 bits flip, as if a coin had been', 'thrown for each bit. So two nearly equal messages have', 'fingerprints with nothing in common.', '', '128 flips is what coins give on average, and 112 to 144 in', '96 of 100 throws.', '', 'Next, or the arrows: another change. New: another message,', 'or a letter and a change of your own.', 'Rounds shows how the change spreads.'],
 ['Change One Letter, Rounds', 'Each row is the 256 working bits after one more round. A', 'red mark is a bit that differs from the unchanged message.', 'The bar at the right counts them.', '', 'At the top nothing differs. Then the changed letter comes', 'in, and each round spreads the change. After about six', 'rounds half of the bits differ, and it stays that way.', '', 'The picture takes a few seconds to draw.'],
 ['A Thousand Changes, Curve', 'Each change of one letter flips some number of the 256', 'bits. The bars count how often each number came up.', 'The red curve is what 256 fair coins would give.', '', 'If the bars follow the curve, the fingerprint hides how', 'small the change was.', '', 'SD: how far the counts spread around their mean, as a', 'rule. For 256 coins it is 8.', 'Run starts over. More adds up to 1,000. The chart holds', '94 changes for each character, and 5,000 at most.'],
 ['A Thousand Changes, Tests', 'Two questions. z: is the mean 128, as for coins? The', 'chi-square test: do the nine classes fill up as for coins?', 'It adds (seen - expected)^2 / expected.', '', 'P is the probability of a result this far off or further', 'when they are fair coins. Below 0.05 is rare for one test:', '1 run in 20.', 'Here are two tests, and the chance is higher that at', 'least one of them falls below 0.05: about 1 run in 11.', 'So one small P proves nothing. Press More, and see if it', 'stays small.'],
 ['A Thousand Changes, Bits', 'Now each of the 256 bits by itself: in how many of the', 'changes did it flip? A fair coin gives half, more or less.', 'The 95% band is where 95 of 100 fair coins would fall.', '', 'So about 5 of 100 fair coins fall outside, and with 256', 'bits that makes about 13. Red and blue squares are no sign', 'of a fault as long as there are about that many.'],
 ['The Birthday Surprise', 'How many people must be in a room before two of them', 'probably share a birthday? 23 are enough for 1 in 2, for', '23 people make 253 pairs.', 'The curve is worked out. The red bar is what the rooms', 'filled at random gave, with its 95% interval.', 'All 365 days count as equally likely.', '', 'For fingerprints it means: to find any two messages with', 'the same one takes far fewer tries than to match a given', 'one. New: 2 to 80 people, or an empty count.'],
 ['Two Notes, Chart', 'Only the first b bits of each fingerprint are kept, so two', 'notes can have the same one. How many must be tried?', 'Match a given note: one note is fixed.', 'Two alike: any two notes will do. The table remembers all', 'that came before; the walk needs no memory.', '', 'The scale at the left is a log scale. The pale lines are', 'the theory. Run: how long one size may take.', 'The first round uses the same notes every time, so a class', 'gets the same counts. The table holds 20,000 notes.'],
 ['Two Notes, Fit', 'A slope of 0.3010 means: one bit more, twice the work. A', 'slope of 0.1505: two bits more, twice the work.', 'r^2 says how much of the spread the line accounts for.', '', 'The 95% interval for the slope would hold the true slope', 'in about 95 of 100 repeats. It misses now and then.', '', 'On a fast calculator (34 bits and more) the interval of the', 'first round is such a miss: it stops just under 0.1505.', 'It comes from the same notes every time. Add a round of new', 'notes, and it holds 0.1505.'],
 ['Two Notes, Pair', 'Two notes with different amounts and the same short', 'fingerprint. If only so many bits were kept, one note', 'could be put in the place of the other, and nobody could', 'tell.', '', 'The green bits agree. Of the rest about half differ, as', 'for any two messages.', '', 'Left and Right: the other pairs that were found.'],
 ['Two Notes, Reach', 'The two lines carried on to the sizes of real', 'fingerprints, at the speed of this calculator.', '', 'MD5 and SHA-1 are older recipes. Both were broken with', 'less work than this table says, for weak spots were found', 'in the way they mix. A long fingerprint is needed, and a', 'good recipe as well.', '', 'The lines go far beyond what was measured, so take them as', 'a rough guide.'],
 ['Seal and Check a File', 'Seal takes the fingerprint of the file and keeps it.', 'Tamper changes one character somewhere. Check takes the', 'fingerprint again and compares.', '', 'One changed character flips about half of the bits, so it', 'cannot stay hidden. Digital evidence is checked like this.', '', 'The seal says that something changed. It cannot say what', 'or who, and it must be kept where nobody can change it.', '', 'Undo brings the sealed file back. New: edit the file, or', 'take another message.'],
 ['Sign It', 'The key of Part 2, used the other way round. The owner', 'raises the fingerprint h to the private power d: that is', 'the signature s. mod n is the remainder after a division', 'by n.', 'Anyone can raise s to the public power 65,537 and must get', 'h back. So it holds only for this message and this key.', '', 'Tamper changes the message after it was signed.', 'Check asks the CAS, and then Python.', 'New: another message or key. The key made here has 320 or', '512 bits: enough to learn with, not to sign with.']])
S.t = S.t.replace('Here are two tests, and the chance is higher that at', 'Here are two tests, and it is more probable that at')
about(S, 'C4')
r('  LOCAL pickNo, kk, nameL;\n', '  LOCAL pickNo, kk, nameL;\n  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n')
r('CHOOSE(pickNo,"CipherLab 4: Seals","Choose the message","The fingerprint","Change one letter","A thousand changes","The birthday surprise","Two notes, one fingerprint","Seal and check a file","Sign it","About seals","Exit");', 'CHOOSE(pickNo,"CipherLab 4: Seals",{"Choose the message","The fingerprint","Change one letter","A thousand changes","The birthday surprise","Two notes, one fingerprint","Seal and check a file","Sign it","About seals","Quit"});')
r('  RETURN C4_Print;\nEND;', '  RETURN "CipherLab 4: see C4_Print, C4_Seal and C4_Sig";\nEND;')
S.save()
