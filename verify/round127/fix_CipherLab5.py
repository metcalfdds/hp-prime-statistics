"""fix_CipherLab5.py: builds version 1.04 of CipherLab5_Claude from version 1.03 (round 127); the file keeps its name"""
from pk import Text
p = Text('cipherlab/CipherLab5_Claude.txt'); r = p.r
r('''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''', '''// Version 1.04, 22 Dec 2026, Roger D. Metcalf and Claude, round 127:
//   How Much Damage with a code of version 20: from the second run on, Python ran out of memory
//     before the patches, and the chart came back with "0 patches" and no reason. The lists of
//     9,409 numbers grew by doubling and asked for 131,072 bytes at once; now they are made in
//     their full size, once. If Python still ends early, the Lab says so;
//   Python's random numbers start from PPL's RANDOM and the clock: they began at the same place each time the
//     calculator was switched on;
//   Digits lists all the parts: with a long message and a key of one's own the eighth, the
//     signature, was missing; and its note names Up and Down only when there is more to see;
//   Seal, Sign, Lock: Up and Down move the boxes that hold more than they show;
//   the touch key Numbers, too wide for its key, is called Stats now.
// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude, round 122, the four-point standard:
''')
r('version 1.03, December 2026.', 'version 1.04, December 2026.')
# ---- Python: the memory, the seed
r('''        rows = [p // n for p in order]
        cols = [p % n for p in order]
        out = []
''', '''        # the lists are made once, in their full size: a list that grows
        # doubles its memory, and 9,409 numbers then ask for 131,072 bytes
        rows = bytearray(nsq)
        cols = bytearray(nsq)
        for i in range(nsq):
            rows[i] = order[i] // n
            cols[i] = order[i] % n
        order = None
        keys = [0] * nsq
        out = []
''')
r('''            keys = [((rows[i] - cr) * (rows[i] - cr) + (cols[i] - cc) * (cols[i] - cc)) * 16384 + i
                    for i in range(nsq)]
            keys.sort()
''', '''            for i in range(nsq):
                keys[i] = ((rows[i] - cr) * (rows[i] - cr) + (cols[i] - cc) * (cols[i] - cc)) * 16384 + i
            keys.sort()
''')
r('''    t0 = ticks()
    pl = plan(v, lv)
    nb = len(pl)
    tcap = [e // 2 for d, e in pl]
''', '''    t0 = ticks()
    # urandom begins at the same place each time the calculator is
    # switched on, and so does PPL's RANDOM; the clock differs
    rnd.seed(int(float(ppl('RANDOM')) * 1000000000) + int(float(ppl('TICKS')) + 0.5) % 1000000007)
    pl = plan(v, lv)
    nb = len(pl)
    tcap = [e // 2 for d, e in pl]
''')
r('''    # two squares wide, from the bottom right corner
    out = []
''', '''    # two squares wide, from the bottom right corner. The list is made in
    # its full size at once (see job_trials)
    k = 0
    for q in f:
        if q == 0:
            k += 1
    out = [0] * k
    k = 0
''')
r('''                out.append(p)
            if f[p - 1] == 0:
                out.append(p - 1)
''', '''                out[k] = p
                k += 1
            if f[p - 1] == 0:
                out[k] = p - 1
                k += 1
''')
r('''    order = order_of(n, f)
    nsq = len(order)
''', '''    order = order_of(n, f)
    f = None
    base = None
    nsq = len(order)
''')
# ---- PPL: Python that ends before its last answer
r('''// they come (C5PYGOT); without Python, PPL runs 20 codes and 5
// patches. c5ExpWay says who ran it: 1 PPL, 2 Python. Returns 0 when
// a key stopped it.
''', '''// they come (C5PYGOT); without Python, PPL runs 20 codes and 5
// patches. c5ExpWay says who ran it: 1 PPL, 2 Python. Returns 0 when
// a key stopped it, and 2 when Python ended before its last answer
// (kind 7), as it does when its memory is full.
''')
r('''    c5ExpWay:=2;
    FOR kk FROM 1 TO SIZE(c5GotL) DO
      oneG:=c5GotL(kk);
      IF oneG(1)==7 THEN
        numL:=oneG(2);
        IF numL(1)<>0 THEN okV:=0; END;
      END;
    END;
''', '''    c5ExpWay:=2;
    okV:=2;
    FOR kk FROM 1 TO SIZE(c5GotL) DO
      oneG:=c5GotL(kk);
      IF oneG(1)==7 THEN
        numL:=oneG(2);
        okV:=IFTE(numL(1)<>0,0,1);
      END;
    END;
''')
r('''      IF okV==0 THEN MSGBOX("Stopped. What was done is kept."); END;
''', '''      IF okV==0 THEN MSGBOX("Stopped. What was done is kept."); END;
      IF okV==2 THEN MSGBOX("Python ended before the job was done; its memory may be full. What was done is kept. Press Run for more."); END;
''')
r('IFTE(c5Rounds>0,"Numbers","")', 'IFTE(c5Rounds>0,"Stats","")')
# ---- the small arrow: in the margin, not on the last letter
r('''  LINE_P(xa,yTop,xa+8,yTop,RGB(120,120,120));
  LINE_P(xa+1,yTop+1,xa+7,yTop+1,RGB(120,120,120));
  LINE_P(xa+2,yTop+2,xa+6,yTop+2,RGB(120,120,120));
  LINE_P(xa+3,yTop+3,xa+5,yTop+3,RGB(120,120,120));
  LINE_P(xa+4,yTop+4,xa+4,yTop+4,RGB(120,120,120));
''', '''  LINE_P(xa,yTop,xa+4,yTop,RGB(120,120,120));
  LINE_P(xa+1,yTop+1,xa+3,yTop+1,RGB(120,120,120));
  LINE_P(xa+2,yTop+2,xa+2,yTop+2,RGB(120,120,120));
''')
r('THEN C5More(304,yTop+nRows*12-3); END;', 'THEN C5More(310,yTop+nRows*12-2); END;')
# ---- Digits: up to eight parts
r('''  LOCAL act, topLn, rowsL, partL, kk, nB;
  LOCAL pV, ownV, ndV, drawV;
''', '''  LOCAL act, topLn, rowsL, partL, kk, nB;
  LOCAL pV, ownV, ndV, drawV, nR;
''')
r('''to "+C5Dig(DIM(c5HandS))+": the signature";
  WHILE act<>6 DO
''', '''to "+C5Dig(DIM(c5HandS))+": the signature";
  // with a long message and a key of one's own there are eight parts, and
  // the box of digits makes room for them
  nR:=IFTE(SIZE(partL)>7,7,8);
  WHILE act<>6 DO
''')
r('''      FOR kk FROM 1 TO MIN(7,SIZE(partL)) DO
''', '''      FOR kk FROM 1 TO SIZE(partL) DO
''')
r('''      C5Box(rowsL,topLn,102,8,RGB(0,0,0));
      C5Note("Up and Down scroll. These digits ride in the code after the #.");
''', '''      C5Box(rowsL,topLn,196-nR*12,nR,RGB(0,0,0));
      C5Note(IFTE(SIZE(rowsL)>nR,"Up and Down scroll. ","")+"These digits ride in the code after the #.");
''')
r('IF act==112 AND topLn+7<SIZE(rowsL) THEN topLn:=topLn+1; drawV:=1; END;', 'IF act==112 AND topLn+nR-1<SIZE(rowsL) THEN topLn:=topLn+1; drawV:=1; END;')
# ---- Seal: Up and Down move the boxes that hold more
r('''// C5SealScr: the message, its fingerprint, the signature and the locked blocks.
C5SealScr()
BEGIN
  LOCAL act, resL, stateS, stateC, pyS, gL;
  LOCAL numL, wdL, drawV;
  act:=0; stateS:=""; stateC:=0; pyS:=""; drawV:=1;
''', '''// C5SealBoxes: the three boxes of the page that can hold more than they
// show, each moved down by topV lines, as far as it goes. Returns the
// most lines that any of them can move.
C5SealBoxes(topV)
BEGIN
  LOCAL lineL, moreA, moreB;
  lineL:=C5Lines(c5MsgL,300);
  moreA:=MAX(0,SIZE(lineL)-2);
  C5Box(lineL,1+MIN(topV,moreA),31,2,RGB(0,0,0));
  C5NumBox(C5_Sig,117,1,1+topV,RGB(0,0,0));
  C5NumBox(c5BlkL(1),149,1,1+topV,RGB(0,0,0));
  moreB:=CEILING(MAX(DIM(C5_Sig),DIM(c5BlkL(1)))/50)-1;
  RETURN MAX(moreA,moreB);
END;

// C5SealScr: the message, its fingerprint, the signature and the locked blocks.
C5SealScr()
BEGIN
  LOCAL act, resL, stateS, stateC, pyS, gL;
  LOCAL numL, wdL, drawV, topV, moreV;
  act:=0; stateS:=""; stateC:=0; pyS:=""; drawV:=1;
  topV:=0; moreV:=0;
''')
r('''      IF C5Envelope()==1 THEN stateS:=""; pyS:=""; END;
      C5Title("CipherLab 5: Seal, Sign, Lock");
      TEXTOUT_P("The message: "+C5Plural(SIZE(c5MsgL)," character"),4,20,1,RGB(74,29,79));
      C5Box(C5Lines(c5MsgL,300),1,31,2,RGB(0,0,0));
''', '''      IF C5Envelope()==1 THEN stateS:=""; pyS:=""; topV:=0; END;
      C5Title("CipherLab 5: Seal, Sign, Lock");
      TEXTOUT_P("The message: "+C5Plural(SIZE(c5MsgL)," character"),4,20,1,RGB(74,29,79));
''')
r('''      C5NumBox(C5_Sig,117,1,1,RGB(0,0,0));
''', '')
r('''      C5NumBox(c5BlkL(1),149,1,1,RGB(0,0,0));
''', '''      moreV:=C5SealBoxes(topV);
''')
r('''    IF act==1 THEN
      IF C5NewFor(0)==1 THEN
        stateS:=""; pyS:="";
''', '''    IF act==102 AND topV>0 THEN topV:=topV-1; C5SealBoxes(topV); END;
    IF act==112 AND topV<moreV THEN topV:=topV+1; C5SealBoxes(topV); END;
    IF act==1 THEN
      IF C5NewFor(0)==1 THEN
        stateS:=""; pyS:=""; topV:=0;
''')
r('C5DigitsScr();\nC5SealScr();\n', 'C5DigitsScr();\nC5SealBoxes(topV);\nC5SealScr();\n')
r('''    "Python. New: another message or signing key."},
''', '''    "Python. New: another message or signing key. Up and Down",
    "move the boxes that hold more than they show."},
''')
p.save()
