from look import *
from PIL import ImageChops
def px(s):
    paint([i for i in s if i[0]!='T'],TMP,1); return Image.open(TMP).copy()
def cmpd(a,b,pre,ev):
    out=[]
    for f in (a,b):
        p=Prog(f); p.cur={}; p.err=None; p.q=[]; pre(p); p.run(ev); assert not p.err,p.err; out.append(p)
    A,B=[[s for w,s,n in p.screens if w.startswith('before')] for p in out]
    assert len(A)==len(B)
    for i,(x,y) in enumerate(zip(A,B)):
        d=ImageChops.difference(px(x),px(y)).getbbox()
        tx=[t[1] for t in visible(x)]; ty=[t[1] for t in visible(y)]
        print(i,'pixels',d,'text same' if sorted(tx)==sorted(ty) else sorted(set(tx)^set(ty)))
