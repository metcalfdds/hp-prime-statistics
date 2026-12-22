from base import *
K=lambda n:('key',n); P=lambda n:('pick',n); T=lambda n:('tap',int((n-1)*53+20),230); F=lambda *a:('form',list(a))
X=22
S={'CollatzLab':[P(1),K(X),T(4),K(4),P(3),F(1,300),K(X),T(2),K(4),P(5)],
'EuclidLab':[P(1),F(1071,462),K(X),T(2),K(4),P(3),F(1000,1000000),K(X),T(2),K(4),P(4),F(100),K(X),K(4),P(6)],
'FirstDigitLab':[P(1),F(2,1000),K(X),T(2),K(4),P(2),F(1000),K(4),P(7)],
'GoldbachLab':[P(1),K(X),K(4),P(3),F(4,2000),K(X),T(2),K(4),P(5)],
'PerfectNumberLab':[P(1),K(X),K(4),P(2),K(X),T(2),K(4),P(7)],
'PiDigitsLab':[P(2),K(X),T(2),K(4),P(7),K(X),K(4),P(8),K(X),K(4),P(11)],
'PrimeRaceLab':[P(1),K(X),T(2),K(4),P(2),K(X),K(4),P(6)],
'PrimeSpiralLab':[P(1),K(X),T(3),K(4),P(2),K(X),T(3),K(4),P(5)],
'PvsNPLab':[P(1),T(3),K(X),K(4),P(3),T(4),K(X),K(4),P(5)],
'RiemannLab':[P(1),K(X),T(4),K(4),P(2),F(100),K(X),K(4),P(3),K(X),K(4),P(5)],
'TwinPrimeLab':[P(1),K(X),K(4),P(2),K(X),T(3),K(4),P(6)]}
for n,ev in S.items():
    try: p=go(n+'_Claude.txt',ev)
    except Exception as e: print(n,'LOAD',repr(e)[:200]); continue
    print('==',n,'err',p.err,'left',len(p.q)); 
    for w,s,c in p.screens:
        if c>1500: print('   %7.1fs  %s'%(c*.00017,w[:80]))
