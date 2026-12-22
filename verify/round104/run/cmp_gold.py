from cmp_draw import *
import re
S='/home/user/loop/stage/%s/GoldbachLab_Claude.txt'
# numbers: pairs for many n, comet counts and ratios
a=Prog(S%0); b=Prog(S%4)
for p in (a,b): p.cur={}; p.err=None; p.q=[]
fl=a.ns['f_GLSIEVE'](20000); b.ns['f_GDBSIEVE'](20000)
import random
bad=[n for n in [4,6,8,10,12,14,20000,19998]+random.Random(1).sample(range(4,20001,2),150) if a.ns['f_GLPAIRS'](n,fl)!=b.ns['f_GDBPAIRS'](n)]
print('pairs differ at',bad)
for lo,hi in ((4,2000),(4,5000),(6,6),(8,100),(4990,5000),(100,302)):
    r=[]
    for k in (0,4):
        p=go(S%k,([K(30)] if k else [])+[P(3),F(lo,hi),T(2),K(4),P(5)]); assert not p.err,p.err
        s=[s for w,s,n in p.screens if w.startswith('before')]
        r.append((p.G['GL_COUNTS'],[[t[1] for t in visible(x) if '2,000' in t[1] or 'ost' in t[1] or 'ean' in t[1]] for x in s[-2:]],[px(x) for x in s[-2:]]))
    print(lo,hi,'counts same',r[0][0]==r[1][0],r[0][1][-1],r[1][1][-1],[ImageChops.difference(x.crop((0,40,320,205)),y.crop((0,40,320,205))).getbbox() for x,y in zip(r[0][2],r[1][2])])
