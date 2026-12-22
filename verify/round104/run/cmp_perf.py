from look import *
S='/home/user/loop/stage/%s/PerfectNumberLab_Claude.txt'
a=Prog(S%0); b=Prog(S%4)
for p in (a,b): p.cur={}; p.err=None; p.q=[]
import random
ns=[2,3,4,6,12,16,97,945,8128,99999989,73513440,100000000,1000000007,999966000289]+random.Random(2).sample(range(2,10**8),40)
for f in ('SIGMA','DIVS','FACTORTXT'):
    print(f,[n for n in ns if a.ns['f_PN'+f](n)!=b.ns['f_PNL'+f](n)])
for N in (10,11,99,100,945,5000,9999,10000):
    r=[]
    for k in (0,4):
        ev=([K(30)] if k else [])+[P(2),T(4),F(N),T(1),T(2),T(3),K(4),P(4),K(4),P(7)]
        p=Prog(S%k); p.G['PN_MAX']=0; 
        if k==0: p.src
        p.run(ev); assert not p.err,(k,p.err)
        sc=[s for w,s,n in p.screens if w.startswith('before')]
        paint([z for z in sc[-2] if z[0]!='T'],'/tmp/x%s.png'%k,1); paint([z for z in sc[-3] if z[0]!='T'],'/tmp/y%s.png'%k,1)
        r.append((p.G['PN_COUNTS'],p.G['PN_PERFECT'],p.G['PN_S'],p.G['PN_AMICABLE'],[t[1] for t in visible(sc[-3]) if 'Mean' in t[1]]))
    from PIL import ImageChops
    print(N,[x==y for x,y in zip(*r)],r[1][0],r[1][4],[ImageChops.difference(Image.open('/tmp/%s0.png'%c).crop((0,40,320,217)),Image.open('/tmp/%s4.png'%c).crop((0,40,320,217))).getbbox() for c in 'xy'])
