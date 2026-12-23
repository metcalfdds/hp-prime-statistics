"""fix_TwinPrimeLab.py: TwinPrimeLab, the small faults (round 127)"""
from pk import *
S = Mth('TwinPrimeLab', '1.03', '1.04'); r = S.r
S.head('''//   Number Grid from 10,001 on: the columns are shaded in turn, so that a row of five-digit
//     numbers no longer reads like one long number, and the last digits are whole.''')
r('''        RECT_P(colX,rowY,colX+30,rowY+15,RGB(220,220,220),RGB(255,255,255));
        IF flagL(kk)==1 THEN txC''', '''        IF gridS>=10000 THEN
          txC:=IFTE(((kk-3) MOD 2)==1,RGB(230,233,240),RGB(255,255,255));
          RECT_P(colX,rowY,colX+30,rowY+15,txC,txC);
        ELSE
          RECT_P(colX,rowY,colX+30,rowY+15,RGB(220,220,220),RGB(255,255,255));
        END;
        IF flagL(kk)==1 THEN txC''')
r('TEXTOUT_P(TPPlain(vv),colX+2,rowY+2,1,txC);', 'TEXTOUT_P(TPPlain(vv),colX+IFTE(vv>=10000,1,2),rowY+2,1,txC);')
S.save()
