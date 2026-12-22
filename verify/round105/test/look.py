from base import *
from PIL import Image
import os
TMP="/tmp/_p%d.png"%os.getpid()
K=lambda n:('key',n); P=lambda n:('pick',n); T=lambda n:('tap',int((n-1)*53+20),230); F=lambda *a:('form',list(a))
def check(p,name):
    bad=[]
    for w,s,n in p.screens:
        v=visible(s)
        for it in v:
            _,t,x,y,f,c,wd,ln=it
            if x+tw(t,f)>319: bad.append('OFF %s line %d x=%d w=%d: %s'%(name,ln,x,tw(t,f),t))
        for i,a in enumerate(v):
            for b in v[i+1:]:
                if a[1].strip() and b[1].strip() and abs(a[3]-b[3])<8 and a[2]<b[2]+tw(b[1],b[4])-1 and b[2]<a[2]+tw(a[1],a[4])-1:
                    bad.append('OVER %s %d/%d: %s || %s'%(name,a[7],b[7],a[1],b[1]))
    for b in dict.fromkeys(bad): print(b)
    return bad
def sheet(p,fn,cols=3,pick=None,k=2):
    ims=[]
    for i,(w,s,n) in enumerate(p.screens):
        if w.startswith(('CHOOSE','INPUT','MSGBOX')): continue
        if pick and i not in pick: continue
        paint(s,TMP,k); ims.append(Image.open(TMP).copy())
    if not ims: return
    W,H=ims[0].size; r=(len(ims)+cols-1)//cols; o=Image.new('RGB',(cols*(W+8),r*(H+8)),(120,120,120))
    for i,m in enumerate(ims): o.paste(m,((i%cols)*(W+8),(i//cols)*(H+8)))
    o.save(fn)
def show(f,ev,fn,cols=3,**k):
    p=go(f,ev,**k); print(p.err,p.ended,p.q); check(p,f.split('/')[-1][:9]); sheet(p,fn,cols)
    for i,(w,s,n) in enumerate(p.screens): print('  %2d %8d %6.1fs %s'%(i,n,n*.00017,w[:70]))
    return p
