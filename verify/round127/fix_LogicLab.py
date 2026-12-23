"""fix_LogicLab.py: LogicLab, the small faults (round 127)"""
from pk import *
S = Mth('LogicLab', '1.03', '1.04'); r = S.r
S.head('''//   with many rows, the list of rows beside a table stops after some and says how many more
//     there are (it ran into the line below it, and "Page 1 of 2" ran under the touch keys);
//   a typed line that was refused still says why after Help and Back (it said "Complete");
//   Venn: Syllogisms with two Some premises: x? for the first and y? for the second.''')
r('''LLNums(numL);
''', '''LLNums(numL);
LLNumsX(numL, mxN, whereS);
''')
r('''LLNums(numL)
BEGIN
''', '''// Version 1.04: the first mxN numbers of a list, and how many more there are
LLNumsX(numL, mxN, whereS)
BEGIN
  LOCAL kk;
  IF SIZE(numL)<=mxN THEN RETURN LLNums(numL); END;
  RETURN LLNums(MAKELIST(numL(kk),kk,1,mxN))+" and "+LLFmt(SIZE(numL)-mxN)+" more ("+whereS+")";
END;

LLNums(numL)
BEGIN
''')
r('''LLSplit("Red rows differ: "+LLNums(diffL),28)''', '''LLSplit("Red rows differ: "+LLNumsX(diffL,14,"see Facts"),28)''')
r('''LLSplit("Counterexample rows: "+LLNums(ctrL),21)''', '''LLSplit("Counterexample rows: "+LLNumsX(ctrL,8,"red rows"),21)''')
r('''        IF st(2)==0 AND st(3)==0 THEN
          msgS:="Complete. Tap Done, or keep going."; msgC:=RGB(0,120,0);
''', '''        IF st(1)==0 THEN
          msgS:=st(4); msgC:=RGB(200,0,0);
        ELSE
        IF st(2)==0 AND st(3)==0 THEN
          msgS:="Complete. Tap Done, or keep going."; msgC:=RGB(0,120,0);
''')
r('''          msgC:=RGB(90,90,90);
        END;
      END;
    END;
    TEXTOUT_P(msgS,4,87,1,msgC);
''', '''          msgC:=RGB(90,90,90);
        END;
        END;
      END;
    END;
    TEXTOUT_P(msgS,4,87,1,msgC);
''')
r('''        TEXTOUT_P(IFTE(importOn==1,"Gray: empty.  X: has members (blue: by Import).  x?: one of these.","Gray: empty.  X: has members.  x?: one of these."),4,18,1,RGB(90,90,90));
        LLVennDraw(''', '''        LLVennDraw(''')
r('''        xL:={0,0,0,0,0,0,0,0};
        FOR jj FROM 1 TO 2 DO
''', '''        xL:={0,0,0,0,0,0,0,0};
        qMk:=0; qL:={0,0,0,0,0,0,0,0};
        FOR jj FROM 1 TO 2 DO
''')
r('''            FOR kk FROM 1 TO SIZE(candL) DO
              IF SIZE(candL)==1 THEN
''', '''            IF SIZE(candL)>1 THEN qMk:=qMk+1; END;
            FOR kk FROM 1 TO SIZE(candL) DO
              IF SIZE(candL)==1 THEN
''')
r('''                TEXTOUT_P("x?",labX(candL(kk))-6,labY(candL(kk))+5,1,RGB(220,110,0));
              END;
            END;
          END;
        END;
''', '''                TEXTOUT_P(IFTE(qMk==1,"x?","y?"),labX(candL(kk))-6,labY(candL(kk))+5+10*qL(candL(kk)),1,RGB(220,110,0));
                qL(candL(kk)):=1;
              END;
            END;
          END;
        END;
        TEXTOUT_P("Gray: empty.  X: "+IFTE(qMk==2,"members","has members")+IFTE(importOn==1,IFTE(qMk==2," (blue: Import)"," (blue: by Import)"),"")+IFTE(qMk==2,".  x?: in one; y?: in one.",".  x?: one of these."),4,18,1,RGB(90,90,90));
''')
r('''  LOCAL nameL;
  LOCAL labX, labY, ctrL''', '''  LOCAL nameL, qMk, qL;
  LOCAL labX, labY, ctrL''')
S.save()
