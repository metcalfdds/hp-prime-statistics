import ppl2,sys
from ppl2 import *
class R(Walker):
    tmax=50
    def d_choose(s,t,*it): s.n1=getattr(s,'n1',0)+1; s.snapw(('pick',t)); return 2 if s.n1==1 else 5
    def d_input(s,vs,t,*r): s.snapw(('form',)); return 1,[NN]
    def txt(s): return [i for i in s.cur.get('G0',[])]
    def nextev(s):
        s.k=getattr(s,'k',0)+1
        if s.k==1: e=('key',30)
        elif s.k==2: s.s0=s.nst; e=('tap',73,230)
        elif s.k==3:
            s.s1=s.nst; s.t=[i for i in s.cur['G0'] if i[0]=='T']; s.m=[(i[1],i[2],i[4]) for i in s.cur["G0"] if i[0]=="L" and i[4] in(142,190)]; e=("key",4)
        else: e=("key",4)
        s.snapw(e); return e
    def poll(s,kind):
        if s.k==2 and kind=='key' or s.k==2:
            if not any(i[0]=='T' and str(i[1]).startswith('Done') for i in s.cur['G0'][-400:]): s.fr=getattr(s,'fr',0)+1; return None
        return super().poll(kind)
    k=0
for NN in (int(sys.argv[2]),):
  for st in (int(sys.argv[1]),):
    w=R('/home/user/loop/stage/%d/GoldbachLab_Claude.txt'%st,seed=1,maxst=2e7,events=60).go()
    print(NN,'stage',st,w.err,'statements in Run',w.s1-w.s0,'= %.0f s'%((w.s1-w.s0)*.00017),'frames',w.fr//2,[i[1] for i in w.t if "tried:" in i[1] or i[1].startswith("Done") or "pair" in i[1]][-3:],"marks",len(set(w.m)),hash(tuple(sorted(set(w.m)))))
