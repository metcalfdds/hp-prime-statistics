"""fix_FirstDigitLab.py: FirstDigitLab, the small faults (round 127)"""
from pk import *
S = Mth('FirstDigitLab', '1.03', '1.04'); r = S.r
S.head('''//   an empty D1 is filled in the Statistics 1Var app, and the box now says so (it named the
//     List Editor, which holds L0 to L9 only).''')
r('''    MSGBOX(srcTxt+" is empty. Enter your data in the List Editor first.");
''', '''    MSGBOX(srcTxt+" is empty. Enter your data in the "+IFTE(pickL==11,"Statistics 1Var app","List Editor")+" first.");
''')
S.save()
