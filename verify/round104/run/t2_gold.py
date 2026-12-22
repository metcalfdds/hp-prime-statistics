from look import *
import sys
ev=[K(30),P(1),T(5),K(4),T(3),T(4),T(5),K(4),T(6),K(22),T(1),F([4]),T(1),F(7),F(20000),T(4),T(2),K(4),T(1),F(4),T(1),F(6),K(4),P(2),F(100),T(1),T(2),T(1),T(5),K(4),K(4),P(2),F(12),T(1),T(1),T(1),T(5),K(4),T(1),K(4),P(3),F(4,2001),F(4,2000),T(5),K(4),T(2),T(3),('form',None),T(3),F(4,5000),T(3),F(100,100),T(2),T(3),F(4,4),T(2),K(4),P(3),('form',None),P(4),T(2),T(2),T(2),T(2),T(2),K(4),P(5)]
p=show(f'/home/user/loop/stage/{sys.argv[1]}/GoldbachLab_Claude.txt',ev,'/tmp/g.png',5); print(p.msgs)
