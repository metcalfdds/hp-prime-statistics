from look import *
import sys
ev=[K(30),P(1),T(5),K(4),T(1),F([3,4]),T(1),F(0),F(1),T(1),F(7),T(1),F(99999999),T(1),F(99999989),T(1),F(73513440),K(12),K(12),K(2),K(22),T(1),F(8128),T(4),T(4),K(4),P(2),T(5),K(4),T(2),T(3),T(4),F(10000),T(1),T(2),T(4),F(10),T(2),T(3),K(4),P(3),T(5),K(4),T(2),K(4),P(4),T(5),K(4),T(1),F(10000),K(4),P(5),T(5),K(4),T(2),T(4),T(1),F(1),F(276),T(2),T(1),F(25),T(1),F(2),T(1),F(999983),T(1),F(6),T(1),F(220),T(1),F(999999),K(4),P(6),*[T(2)]*7,K(4),P(7)]
p=show(f'/home/user/loop/stage/{sys.argv[1]}/PerfectNumberLab_Claude.txt',ev,'/tmp/p.png',5); print(p.msgs)
