from look import *
import sys
a,b=[f'/home/user/loop/stage/{k}/TwinPrimeLab_Claude.txt' for k in sys.argv[1:3]]
G='TP_N TP_COUNT TP_PAIRS TP_PRIMES TP_GAPS TP_MAXGAP TP_MAXAT'.split()
for N in (10,11,13,100,101,9450,9453,9999,10000,31397,31469,100000):
    r=[]
    for f in (a,b):
        s=Prog(f); s.cur={}; s.q=[]; s.err=None; s.ns['f_TPSIEVE'](N); r.append([s.G[g] for g in G]); 
    print(N,[g for g,x,y in zip(G,*r) if x!=y] or 'same',end='; ')
P1=[Prog(f) for f in (a,b)]
print(); print([(x,round(P1[0].ns['f_TPHL'](x),5),round(P1[1].ns['f_TPHL'](x),5)) for x in (3,10,100,1000,1e5,1e7)])
