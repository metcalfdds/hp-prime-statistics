"""fix_PiDigitsLab.py: PiDigitsLab, the small faults (round 127)"""
from pk import *
S = Mth('PiDigitsLab', '1.02', '1.03'); r = S.r
S.head('''//   Random Walk: the verdict is whole with 10,000 digits too (its end ran off the screen);
//   where a walk ends where it began, the green square is seen round the red one.''')
r('sayTxt:="This one is typical.";', 'sayTxt:="Here: typical.";')
r('sayTxt:="This one is oddly close.";', 'sayTxt:="Here: oddly close.";')
r('sayTxt:="This one is oddly far.";', 'sayTxt:="Here: oddly far.";')
r('''  RECT_P(IP(ox)-3,IP(oy)-3,IP(ox)+3,IP(oy)+3,RGB(0,140,0),RGB(0,170,0));
''', '''  RECT_P(IP(ox)-5,IP(oy)-5,IP(ox)+5,IP(oy)+5,RGB(0,140,0),RGB(0,170,0));
''')
S.save()
