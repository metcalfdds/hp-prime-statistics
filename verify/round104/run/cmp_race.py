import sys; from look import *
a,b=[f'/home/user/loop/stage/{k}/PrimeRaceLab_Claude.txt' for k in sys.argv[1:3]]
G='PR_N PR_PRIMES PR_NUMP PR_MOD4 PR_MOD10 PR_PAIRS PR_LEAD4 PR_LEAD10 PR_FIRST1'.split()
for N in (100,101,121,997,1000,9451,9453,26861,30000,100000):
    ev=[P(4),T(2),F(N),K(4),P(6)]
    def r(f):
        s=Prog(f); s.G['PR_N']=0
        s.run([]) if 0 else None
        s.cur={}; s.err=None; s.q=[]; s.snapq=0
        s.ns['f_PRSIEVE'](N); return [s.G[g] for g in G],s.nst
    (x,nx),(y,ny)=r(a),r(b)
    bad=[g for g,u,v in zip(G,x,y) if (u!=v if not isinstance(u,list) else any(abs(p-q)>1e-9 for p,q in zip(u,v)) or len(u)!=len(v))]
    print(N,'same' if not bad else bad,round(nx*.00017,1),round(ny*.00017,1))
