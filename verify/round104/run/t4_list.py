from ppl2 import *
import sys
class R(Walker):
    tmax=40; k=0; S=['b2','b3']
    def d_choose(s,t,*it):
        s.n=getattr(s,'n',0)+1; it=it[0] if isinstance(it[0],list) else it; r={1:2}.get(s.n,PK if 'ormula' in t else 0); s.snapw(('pick',t)); return r
    def nextev(s):
        s.k+=1; T=lambda n:('tap',int((n-1)*53+26),230)
        e=[('key',30),T(1),T(3),T(4),T(4)]; e=e[s.k-1] if s.k<=5 else ('key',4)
        if s.k>=4:
            for it in [i for i in s.cur['G0'] if i[0]=='T' and ': ' in i[1] and i[5-1]==1 and i[3]>=69 and i[3]<200]:
                if it[2]+tw(it[1],1)>317 or it[2]+tw(it[1],1)>it[2]+(104 if any(j[2]==214 for j in s.cur['G0'] if j[0]=='T' and ': ' in j[1]) else 156): print('WIDE',it[:4],tw(it[1],1))
            if s.k<8: print(s.k,[i[1] for i in s.cur['G0'] if i[0]=='T' and ('Page' in i[1])][-1:],s.nst)
        s.snapw(e); return e
for PK in (int(sys.argv[1]),):
    w=R('/home/user/loop/stage/4/PrimeSpiralLab_Claude.txt',seed=1,events=12,maxst=3e6).go(); print(PK,w.err,w.trace)
