from look import *
import sys
ev=[K(30),P(1),T(1),F([5,6]),T(1),F(5),F(100000),K(12),T(5),K(4),K(2),K(4),P(2),T(5),K(4),K(22),T(2),T(3),T(2),T(4),K(4),P(3),T(5),K(4),T(2),K(4),P(4),T(5),K(4),T(1),F(99901),T(1),F(57),K(4),P(5),*[T(2)]*7,K(4),P(6)]
p=show(f'/home/user/loop/stage/{sys.argv[1]}/TwinPrimeLab_Claude.txt',ev,'/tmp/t.png',4); print(p.msgs)
