import sys; from ppl import *
L=ROOT+'math-theory-claude/'
def go(f,ev,**k):
    p=Prog(f if '/' in f else L+f,**k); p.run(ev); return p
if __name__=='__main__':
    K=lambda n:('key',n); P=lambda n:('pick',n); T=lambda n:('tap',int((n-1)*53+20),230); F=lambda *a:('form',list(a))
    for f,ev in [('TwinPrimeLab_Claude.txt',[P(1),T(3),K(4),P(2),T(3),K(22),T(1),F(100000),K(4),P(3),T(2),K(4),P(4),T(3),K(4),P(5),T(2),K(4),P(6)]),
      ('GoldbachLab_Claude.txt',[P(1),T(3),T(1),F(20000),K(22),K(4),P(2),F(100),T(1),K(4),P(3),F(4,2000),T(2),K(4),P(5)]),
      ('PerfectNumberLab_Claude.txt',[P(1),T(1),F(99999999),T(4),K(4),P(2),T(2),T(3),K(4),P(3),K(4),P(4),K(4),P(5),T(3),K(4),P(7)]),
      ('PrimeRaceLab_Claude.txt',[P(1),K(22),T(2),T(3),K(4),P(2),K(22),K(4),P(3),T(1),K(4),P(4),K(4),P(6)]),
      ('PrimeSpiralLab_Claude.txt',[P(1),T(2),T(3),K(22),K(4),P(2),T(3),K(4),P(3),T(4),T(1),K(4),P(5)])]:
        p=go(f,ev); print('==',f,'err',p.err,'ended',p.ended,'left',p.q)
        for w,s,n in p.screens: print('  %8d st %6.1fs G1  %s'%(n,n*.00017,w[:90]))
