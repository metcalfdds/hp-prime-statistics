"""ppl2.py -- ppl.py plus what the bigger programs use: CASE, STRING, WAIT(-1), distributions, #PYTHON blocks blanked, off-screen graphics,
and a 'student' that walks every menu, form, soft key and arrow key on its own (monkey)."""
import ppl, re, math, random
from ppl import *
ppl.TOK=re.compile(r'\s+|//[^\n]*|"(?:[^"\\]|\\.)*"|#[0-9A-Fa-f]+(?::\d*)?h?|\d+\.?\d*(?:[Eᴇ][-+]?\d+)?|\.\d+(?:[Eᴇ][-+]?\d+)?|[A-Za-z_\u0370-\u03ff\u2080-\u2089\u00c0-\u024f][A-Za-z_0-9\u0370-\u03ff\u2080-\u2089\u00c0-\u024f]*(?:\.[A-Za-z]\w*)?|:=|==|<=|>=|<>|.',re.S)
_lex=ppl.lex
def lex(t):
    t=re.sub(r'(?ms)^\s*#PYTHON.*?^\s*#END.*?$',lambda m:'\n'*m.group(0).count('\n'),t)
    t=re.sub(r'(?m)^\s*VIEW\s+"[^"]*"\s*,?','',t)
    ICONS.update(re.findall(r'(?m)^ICON\s+(\w+)\s+[0-9A-Fa-f]+;',t))
    t=re.sub(r'(?m)^ICON\s+\w+\s+[0-9A-Fa-f]+;.*$','',t)
    out=[]
    for s,ln in _lex(t):
        s={'≤':'<=','≥':'>=','≠':'<>','−':'-'}.get(s,s)
        if s[0]=='#' : s='#'+re.sub(r':\d*','',s[1:])
        out.append((s.replace('ᴇ','E') if s[0].isdigit() else s,ln))
    return out
def _split(toks):
    "PPL names are case sensitive; the runner's globals are not. Two declared names that differ only in case get two names here."
    dec={}; i=0; n=len(toks)
    while i<n:
        if toks[i][0].upper() in('LOCAL','EXPORT'):
            i+=1; d=0
            while i<n and toks[i][0]!=';' and toks[i][0].upper()!='BEGIN':
                t=toks[i][0]
                if t in '([{': d+=1
                elif t in ')]}': d-=1
                elif d==0 and re.match(r'[A-Za-z_]',t) and toks[i-1][0] in(',','LOCAL','EXPORT'): dec.setdefault(t.upper(),[]).append(t) if t not in dec.get(t.upper(),[]) else 0
                i+=1
        i+=1
    for i in range(n-2):   # routine definitions: NAME ( a, b ) BEGIN
        if toks[i+1][0]=='(' and re.match(r'[A-Za-z_]',toks[i][0]) and (i==0 or toks[i-1][0] in(';','EXPORT','LOCAL') or toks[i-1][0].startswith('#')):
            j=i+2
            while j<n and toks[j][0] not in(')','(',';'): j+=1
            if j+1<n and toks[j][0]==')' and toks[j+1][0].upper()=='BEGIN':
                t=toks[i][0]; l=dec.setdefault(t.upper(),[])
                if t in l: l.remove(t)
                l.insert(0,t)
    ren={v:v+'_cs%d'%k for u,l in dec.items() if len(l)>1 for k,v in enumerate(l) if k}
    return [(ren.get(t,t),ln) for t,ln in toks]
_lexa=lex
def lex(t): return _split(_lexa(t))
ppl.lex=lex
_stmt=Parser.stmt
def stmt(s):
    if s.pk()=='CASE':
        ln=s.t[s.i][1]; s.nx(); arms=[]; d=[]
        while s.pk()!='END':
            if s.pk()=='IF':
                s.nx(); c=s.expr(); s.ex('THEN'); b=s.block({'END'}); s.nx()
                if s.pk()==';': s.nx()
                arms.append((c,b))
            elif s.pk()=='DEFAULT': s.nx(); d=s.block({'END'})
            elif s.pk()==';': s.nx()
            else: raise PPLError('CASE line %d: %s'%(ln,s.pk()))
        s.nx(); 
        if s.pk()==';': s.nx()
        e=d
        for c,b in reversed(arms): e=[('if',ln,c,b,e)]
        return ('if',ln,('num','1'),e,[])
    if s.pk()=='CONTINUE': ln=s.t[s.i][1]; s.nx(); s.ex(';'); return ('continue',ln)
    if s.pk()=='KILL': ln=s.t[s.i][1]; s.nx(); s.ex(';'); return ('exp',ln,('call',('name','KILL'),[],ln))
    return _stmt(s)
Parser.stmt=stmt
_un=Parser.p_un
def p_un(s):
    if s.pk()=='√': s.nx(); return ('call',('name','SQRT'),[s.p_post()],s.t[s.i-1][1])
    return _un(s)
Parser.p_un=p_un
_blk=Parser.block
def block(s,ends): return _blk(s,ends|({'DEFAULT'} if False else set()))
# ---- distributions, written here from the series and continued fractions
def betacf(a,b,x):
    fp=1e-300; qab=a+b; qap=a+1; qam=a-1; c=1.0; d=1-qab*x/qap; d=1/(d if abs(d)>fp else fp); h=d
    for m in range(1,3000):
        m2=2*m; aa=m*(b-m)*x/((qam+m2)*(a+m2)); d=1+aa*d; d=d if abs(d)>fp else fp; c=1+aa/c; c=c if abs(c)>fp else fp; d=1/d; h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2)); d=1+aa*d; d=d if abs(d)>fp else fp; c=1+aa/c; c=c if abs(c)>fp else fp; d=1/d; de=d*c; h*=de
        if abs(de-1)<1e-15: break
    return h
def ibeta(a,b,x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    return bt*betacf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-bt*betacf(b,a,1-x)/b
def igam(a,x):
    if x<=0: return 0.0
    if x<a+1:
        t=s=1/a; n=a
        for _ in range(100000):
            n+=1; t*=x/n; s+=t
            if abs(t)<abs(s)*1e-16: break
        return s*math.exp(-x+a*math.log(x)-math.lgamma(a))
    b=x+1-a; c=1e300; d=1/b; h=d
    for i in range(1,100000):
        an=-i*(i-a); b+=2; d=an*d+b; d=d if abs(d)>1e-300 else 1e-300; c=b+an/c; c=c if abs(c)>1e-300 else 1e-300; d=1/d; de=d*c; h*=de
        if abs(de-1)<1e-15: break
    return 1-math.exp(-x+a*math.log(x)-math.lgamma(a))*h
def solve(f,p,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)<p: lo=m
        else: hi=m
    return (lo+hi)/2
Phi=lambda z: 0.5*math.erfc(-z/math.sqrt(2))
def tcdf(n,x): 
    p=0.5*ibeta(n/2,0.5,n/(n+x*x)); return 1-p if x>0 else p
fcdf=lambda n,d,x: ibeta(n/2,d/2,n*x/(n*x+d)) if x>0 else 0.0
ccdf=lambda k,x: igam(k/2,x/2)
def rngcdf(F,a):
    if len(a)==1: return F(a[0])
    return F(a[1])-F(a[0])
P=Prog
def nn(s,*a): return [s.num(z) for z in a]
def N3(s,a): return ((0,1)+tuple(a)) if len(a) in(1,2) and len(a)<3 else tuple(a)
P.b_NORMALD=lambda s,*a: (lambda m,sg,x: math.exp(-((x-m)/sg)**2/2)/sg/math.sqrt(2*math.pi))(*( (0,1,a[0]) if len(a)==1 else a))
def nc(s,*a):
    a=nn(s,*a)
    if len(a)<=2: m,sg,r=0,1,a
    else: m,sg,r=a[0],a[1],a[2:]
    return Phi((r[0]-m)/sg) if len(r)==1 else (Phi((r[1]-m)/sg)-Phi((r[0]-m)/sg) if (r[0]-m)<0 else Phi(-(r[0]-m)/sg)-Phi(-(r[1]-m)/sg))
P.b_NORMALD_CDF=nc
def ni(s,*a):
    a=nn(s,*a); m,sg,p=(0,1,a[0]) if len(a)==1 else a
    if not 0<p<1: raise PPLError('line %d: NORMALD_ICDF of %r'%(s.ln,p))
    return m+sg*solve(Phi,p,-40,40)
P.b_NORMALD_ICDF=ni
P.b_STUDENT=lambda s,n,x: math.exp(math.lgamma((n+1)/2)-math.lgamma(n/2)-(n+1)/2*math.log1p(x*x/n))/math.sqrt(n*math.pi)
def df1(s,f,n):
    """The calculator's STUDENT_CDF and STUDENT_ICDF refuse fewer than 1 degree of freedom: "Invalid input" for 0.5 to 0.99, while 1, 1.01 and 1.5 are taken
    (Virtual Calculator, 22 Dec 2026; round 126: it stopped TDist3D and StatDist). STUDENT itself takes them."""
    if s.num(n)<1: raise PPLError('line %d: Invalid input (%s with df = %r, below 1)'%(s.ln,f,n))
    return n
P.b_STUDENT_CDF=lambda s,n,*a: df1(s,'STUDENT_CDF',n) and rngcdf(lambda x:tcdf(n,x),nn(s,*a))
P.b_STUDENT_ICDF=lambda s,n,p: df1(s,'STUDENT_ICDF',n) and solve(lambda x:tcdf(n,x),s.num(p),-1e6 if n<3 else -1e4,1e6 if n<3 else 1e4)
def rd12(s,a,n,rd=P.b_ROUND):
    """The calculator's ROUND takes at most 12 decimals: "Invalid input" for 13 or more, and for -13 or less, whatever the number is (Virtual Calculator,
    25 Dec 2026, diagnostics/RoundLimit_beta1.txt: it stopped JuryLab beta ver01, and no simulation had seen it)."""
    if abs(s.num(n))>12: raise PPLError('line %d: Invalid input (ROUND to %r decimals; 12 is the most)'%(s.ln,n))
    return rd(s,a,n)
P.b_ROUND=rd12
P.b_CHISQUARE=lambda s,k,x: math.exp((k/2-1)*math.log(x)-x/2-k/2*math.log(2)-math.lgamma(k/2)) if x>0 else 0
P.b_CHISQUARE_CDF=lambda s,k,*a: rngcdf(lambda x:ccdf(k,x),nn(s,*a))
P.b_CHISQUARE_ICDF=lambda s,k,p: solve(lambda x:ccdf(k,x),s.num(p),0,1e5)
P.b_FISHER=lambda s,n,d,x: math.exp(math.lgamma((n+d)/2)-math.lgamma(n/2)-math.lgamma(d/2)+n/2*math.log(n/d)+(n/2-1)*math.log(x)-(n+d)/2*math.log1p(n*x/d)) if x>0 else 0
P.b_FISHER_CDF=lambda s,n,d,*a: rngcdf(lambda x:fcdf(n,d,x),nn(s,*a))
P.b_FISHER_ICDF=lambda s,n,d,p: solve(lambda x:fcdf(n,d,x),s.num(p),0,1e6)
def bpm(n,p,k):
    if k<0 or k>n or k!=int(k): return 0.0
    if p<=0: return float(k==0)
    if p>=1: return float(k==n)
    return math.exp(math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)+k*math.log(p)+(n-k)*math.log1p(-p))
P.b_BINOMIAL=lambda s,n,p,k: bpm(n,p,k)
P.b_BINOMIAL_CDF=lambda s,n,p,*k: sum(bpm(n,p,i) for i in range(0 if len(k)==1 else int(k[0]),int(k[-1])+1))
P.b_POISSON=lambda s,m,k: math.exp(-m+k*math.log(m)-math.lgamma(k+1)) if m>0 else float(k==0)
P.b_POISSON_CDF=lambda s,m,*k: sum(P.b_POISSON(s,m,i) for i in range(0 if len(k)==1 else int(k[0]),int(k[-1])+1))
P.b_COMB=lambda s,n,k: math.comb(int(n),int(k)) if 0<=k<=n else 0
P.b_PERM=lambda s,n,k: math.perm(int(n),int(k))
P.b_FP=lambda s,a: s.num(a)-int(s.num(a))
P.b_ASC=lambda s,a: [ord(c) for c in a]
P.b_RIGHT=lambda s,a,n: a[-int(n):] if n>0 else a
P.b_BITXOR=lambda s,a,b:int(a)^int(b); P.b_BITAND=lambda s,a,b:int(a)&int(b); P.b_BITNOT=lambda s,a:~int(a)&0xffffffff; P.b_BITSL=lambda s,a,b=1:(int(a)<<int(b))&0xffffffff; P.b_BITSR=lambda s,a,b=1:int(a)>>int(b); P.b_BITOR=lambda s,a,b:int(a)|int(b)
P.b_LNP1=lambda s,a: s._p(1+s.num(a),lambda z: math.log1p(a)); P.b_EXPM1=lambda s,a: math.expm1(a)
P.b_ASIN=lambda s,a: math.asin(a); P.b_ACOS=lambda s,a: math.acos(a); P.b_TAN=lambda s,a: math.tan(a); P.b_ALOG=lambda s,a:10**a
P.b_RANDSEED=lambda s,*a: s.rng.seed(a[0] if a else 1) or 0
P.b_RANDOM=lambda s,*a: s.rng.random()*(a[-1]-(a[0] if len(a)>1 else 0))+(a[0] if len(a)>1 else 0)
P.b_RANDNORM=lambda s,m=0,sg=1: s.rng.gauss(m,sg)
P.b_VERSION=lambda s,*a: '2.4.2'; P.b_PYTHON=lambda s,*a: (_ for _ in ()).throw(PPLError('PYTHON not modelled'))
P.b_KILL=lambda s: (_ for _ in ()).throw(Done())
class Mat(list): pass
P.cp=lambda s,a: Mat(s.cp(z) for z in a) if isinstance(a,Mat) else [s.cp(z) for z in a] if isinstance(a,list) else a
_sz=P.b_SIZE
P.b_SIZE=lambda s,a: ([len(a),len(a[0])] if a and isinstance(a[0],list) else [len(a)]) if isinstance(a,Mat) else _sz(s,a)
_ty=P.b_TYPE
P.b_TYPE=lambda s,a: 4 if isinstance(a,Mat) else _ty(s,a)
P.b_FREEZE=lambda s: 0; P.b_PRINT=lambda s,*a: s.prints.append(a) ; P.b_STARTVIEW=lambda s,*a:0; P.b_STARTAPP=lambda s,*a:0
P.b_UPPER=lambda s,a:a.upper(); P.b_LOWER=lambda s,a:a.lower(); P.b_REPLACE=lambda s,a,b,c:a.replace(b,c)
P.b_ISKEYDOWN=lambda s,k:0
P.b_DROP=lambda s,*a:0
def fmt(x,mode=1,prec=None):
    if isinstance(x,list): return '{'+','.join(fmt(z) for z in x)+'}'
    if isinstance(x,str): return '"'+x+'"'
    if mode==2 and prec is not None: 
        r='%.*f'%(int(prec),x); return r.rstrip('0').rstrip('.') if False else r
    if mode==3: return ('%.*E'%(int(prec or 11),x))
    r='%.12g'%x
    if 'e' in r:
        m,e=r.split('e'); r=m+'E'+str(int(e))
    return r.replace('-','-')
P.b_STRING=lambda s,x,*a: fmt(x,*a[:2])
def b_expr(s,t):
    m=re.fullmatch(r'\s*-?[\d.]+(?:E-?\d+)?\s*',t)
    if m: return s.nrm(float(t))
    m=re.match(r'CAS\("(\w+)\((.*)\)"\)',t.replace('\x22','"'))
    raise PPLError('line %d: EXPR(%r) not modelled'%(s.ln,t))
P.b_EXPR=b_expr
def poly(s,*a):
    g,a=s._g(a,3); pts=a[0]; col=a[1] if len(a)>1 else 0
    for i in range(len(pts)): s.put(g,('L',*pts[i][:2],*pts[(i+1)%len(pts)][:2],col))
P.b_FILLPOLY_P=poly
_poly=poly
def poly2(s,*a):
    g,b=s._g(a,3); pts=b[0]
    if pts and not isinstance(pts[0],list): pts=[pts[i:i+2] for i in range(0,len(pts)-1,2)]
    return _poly(s,g,pts,*b[1:])
P.b_FILLPOLY_P=poly2
P.b_CHAR=lambda s,a: ''.join(chr(int(c)) for c in a) if isinstance(a,list) else chr(int(a))
_txo=P.b_TEXTOUT_P
P.b_TEXTOUT_P=lambda s,t,*a: _txo(s,t if isinstance(t,(str,list)) else fmt(t),*(list(a)+[2,0][len(a)-(3 if a and isinstance(a[0],str) else 2):] if len(a)-(1 if a and isinstance(a[0],str) else 0)<4 else a))
def tri(s,*a): 
    g,a=s._g(a,7); a=a[:7]; s.put(g,('L',a[0],a[1],a[2],a[3],a[6] if len(a)>6 else 0))
P.b_TRIANGLE_P=tri; P.b_ARC_P=lambda s,*a: s.put(s._g(a,4)[0],('A',*s._g(a,4)[1])); P.b_INVERT_P=lambda s,*a:0; P.b_GETPIX_P=lambda s,*a:0; P.b_GROBW_P=lambda s,g='G0':320; P.b_GROBH_P=lambda s,g='G0':240
_rect=P.b_RECT_P
def rect(s,*a):
    g,b=s._g(a,6); 
    if len(b)==0: b=[0,0,319,239,0xffffff]
    if len(b)==1: b=[0,0,319,239,b[0]]
    if len(b)==4: b=b+[0xffffff]
    return _rect(s,g,*b)
P.b_RECT_P=rect
def blit(s,*a):
    src=[z for z in a if isinstance(z,str)][-1]; g='G0'
    b=list(a)
    if isinstance(b[0],str): g=b.pop(0)
    b=[z for z in b if not isinstance(z,str)]
    it=s.cur.get(src,[])
    if len(b)<=2 and (not b or (b[0]==0 and b[1]==0)): s.cur[g]=list(it)
    elif len(b)>=8 and b[:4]==b[4:8]:
        # a part of a graphic copied to the same place: what lies in that part goes along, cut at its edges
        x0,y0,x1,y1=b[0],b[1],b[2]-1,b[3]-1; o=s.cur.setdefault(g,[]); o.append(('R',x0,y0,x1,y1,0xffffff,0xffffff))
        for z in it:
            if z[0]=='R':
                if z[3]>=x0 and z[1]<=x1 and z[4]>=y0 and z[2]<=y1: o.append(('R',max(z[1],x0),max(z[2],y0),min(z[3],x1),min(z[4],y1),*z[5:]))
            elif z[0]=='T':
                if x0<=z[2]<=x1 and y0<=z[3]<=y1: o.append(z)
            elif z[0]!='L' or (min(z[2],z[4])>=y0 and max(z[2],z[4])<=y1): o.append(z)
    else: s.cur.setdefault(g,[]).extend([])
# On a freshly started calculator G1 to G9 are 0 x 0: nothing drawn in them is seen until DIMGROB_P has given
# them a size (Virtual Calculator, 22 Dec 2026: the theta plot of DNAMixLR never appeared).  Here it is an error.
def sized(s,g):
    if g!='G0' and g not in s.cur and not getattr(s,'call',None): raise PPLError('line %s: %s is drawn in before DIMGROB_P gave it a size'%(getattr(s,'ln',0),g))
# A picture inside the program (an ICON line) is drawn by its name; the runner notes the name and draws nothing.
ICONS=set()
def blit2(s,*a):
    b=list(a); src=[z for z in b if isinstance(z,str)][-1]
    if src in ICONS: s.icons=getattr(s,'icons',[])+[src]; return blit(s,*a)
    if isinstance(b[0],str) and len([z for z in b if isinstance(z,str)])>1: sized(s,b[0])
    sized(s,src); return blit(s,*a)
P.b_BLIT_P=blit2
_put=P.put
def put2(s,g,it): sized(s,g); return _put(s,g,it)
P.put=put2
def dimgrob(s,g,w=320,h=240,c=0xffffff,*r): s.cur[g]=[('R',0,0,w-1,h-1,c if not isinstance(c,list) else 0xffffff,c if not isinstance(c,list) else 0xffffff)]
P.b_DIMGROB_P=dimgrob
# ---- polling: keys, taps and WAIT(-1) all go through the walker
class Stop(Exception): pass
def wait(s,n=0):
    if n==-1 or (n==0):
        e=s.nextev()
        if e is None: s.snap('end'); raise Done()
        s.snap('before '+str(e))
        if e[0]=='key': return e[1]
        return [3,e[1],e[2]] 
    s.ticks+=n*1000; return 0
P.b_WAIT=wait
_bi=P.builtin0
def builtin0(s,u):
    if u=='E': return math.e if False else s.H.get('E',math.e)
    if u in('Π','π'): return math.pi
    if u=='WAIT': return s.b_WAIT(0)
    if u=='FREEZE': return 0
    if u in('RANDINT',): return s.rng.randint(0,1)
    if u=='VERSION': return '2.4.2'
    if u=='PRINT': s.prints.append(()); return 0
    if u in('HDIGITS','HCOMPLEX','HLANGUAGE','AANGLE','AFORMAT','ADIGITS'): return s.H.get(u,4 if 'DIG' in u else 0)
    if u=='HVARS': return []
    if re.fullmatch(r'[CDMLEFXYRTUSH]\d',u): return s.H.get(u,[])
    if u=='RECT_P': return s.b_RECT_P()
    return _bi(s,u)
P.builtin0=builtin0
_hv=P.hv
def hv(s,n,ln):
    u=n.upper()
    if re.fullmatch(r'[CDMLEFXYRTUSHZ]\d',u): s.H.setdefault(u,[]); return 'R.H[%r]'%u
    return _hv(s,n,ln)
P.hv=hv
_lv=P.lv
def lv(s,n,sc):
    if n not in sc and n.upper() not in s.gn: return s.hv(n,0)
    return _lv(s,n,sc)
P.lv=lv
_e=P.e
def e(s,x,sc):
    if x[0]=='num' and ('E' in x[1]) and float(x[1])>1e300: return '1e300'
    if x[0]=='call' and x[1][0]=='name' and x[1][1] not in sc:
        u=x[1][1].upper()
        if u in('G0','G1','G2') and False: pass
        if u not in s.gn and u not in s.p.funcs:
            if u=='IFTE': return '(%s if R.tr(%s) else %s)'%(s.e(x[2][1],sc),s.e(x[2][0],sc),s.e(x[2][2],sc))
            if re.fullmatch(r'[CDMLEFXYRTUSHZ]\d',u): return 'R.ix(R.builtin0(%r),%s)'%(u,','.join(s.e(a,sc) for a in x[2]))
            if u=='INPUT':
                a=x[2]; t=a[0]; its=t[1] if t[0]=='list' else [t]; names=[]
                for it in its:
                    ty=0
                    if it[0]=='list': ty=2 if re.findall(r"[\d.]+",str(it[1][1]))==['2'] else 1; it=it[1][0]        # 1 a number field [0], 2 a text field [2]
                    names.append((it[1],ty))
                return ('INPUT',names,[s.e(q,sc) for q in a[1:]],sc)
    return _e(s,x,sc)
P.e=e
_st=P.st
def st(s,b,sc,ind,fn,o):
    pre='    '*ind
    for x in b:
        if x[0]=='continue': o.append(pre+'continue')
        elif x[0]=='if' and x[2]==('num','1') and not x[4]: o.append(pre+'if 1:'); o.append(pre+'    pass'); s.st(x[3],sc,ind+1,fn,o)
        elif x[0]=='exp' and x[2][0]=='call' and x[2][1][0]=='name' and x[2][1][1].upper() in('INPUT','CHOOSE') and x[2][1][1] not in sc and False: pass
        else: _st(s,[x],sc,ind,fn,o)
P.st=st
_lex2=ppl.lex
def _asc(s):
    if s[0]=='"' or s.isascii(): return s
    if s in('π','Π'): return 'PI__'
    if s in ('√',): return s
    return ''.join(c if c.isascii() else ('u%x'%ord(c) if c.isalnum() or 0x2080<=ord(c)<=0x2089 else c) for c in s)
ppl.lex=lambda t:[(_asc(s),ln) for s,ln in _lex2(t)]
_bi2=P.builtin0
P.builtin0=lambda s,u: math.pi if u=='PI__' else _bi2(s,u)
_hv2=P.hv
def hv3(s,n,ln):
    if n.upper() in('HDIGITS','HCOMPLEX','HLANGUAGE','AANGLE','AFORMAT','ADIGITS'): return 'R.H[%r]'%n.upper()
    return _hv2(s,n,ln)
P.hv=hv3
_e2=P.e
def e3(s,x,sc):
    r=_e2(s,x,sc)
    if isinstance(r,tuple):
        def setx(n,v):
            t=s.lv(n,sc)
            return '(%s:=%s)'%(t,v) if t.startswith('v_') else 'R.setg(%r,%s)'%(n.upper(),v)
        if r[0]=='INPUT':
            nm=r[1]
            return '[(v__r:=R.d_input([%s],*R.fchk(%s))),%s,v__r[0]][-1]'%(','.join('(%r,%s,%d)'%(n,s.lv(n,sc),ty) for n,ty in nm),','.join(r[2]),','.join(setx(n,'v__r[1][%d]'%i) for i,(n,_) in enumerate(nm)))
        return '[(v__r:=R.d_choose(%s)),%s,(1 if v__r>0 else 0)][-1]'%(','.join(r[2]),setx(r[1],'v__r'))
    return r
P.e=e3
def setg(s,n,v):
    if n in s.gn: s.G[n]=v
    else: s.H[n]=v
P.setg=setg
_cmp=P.cmp
def cmp2(s,o,a,b):
    if (isinstance(a,list))!=(isinstance(b,list)) and o in('==','='): return 0
    if (isinstance(a,list))!=(isinstance(b,list)) and o=='<>': return 1
    return _cmp(s,o,a,b)
P.cmp=cmp2
class Walker(Prog):
    tmax=20; keep=None
    "a student who tries everything"
    def __init__(s,path,seed=1,maxst=3000000,events=400,**k):
        super().__init__(path,seed=seed,**k); s.w=random.Random(seed); s.lim=maxst; s.evn=events; s.prints=[]; s.seen=set(); s.trace=[]; s.menus=set(); s.soft=set(); s.idle=0; s.cnt=0; s.overs={}; s.slow=[]; s.last=0; s.lastev='start'; s.pickn={}
        if seed%2==0:
            q=random.Random(seed)
            for k in range(10):
                m=q.choice([5,8,12,20]) if k!=2 else 8
                s.H['D%d'%k]=[round(q.gauss(50+k,10),1) for _ in range(m)]
                s.H['C%d'%k]=[round(q.gauss(20+k,4),1) for _ in range(12)]
            s.H['M1']=Mat([[12,7,5],[8,14,9]])
    def enter(s,n):
        s.seen.add(n)
        if s.nst>s.lim: raise Done()
    def snapw(s,ev):
        d=s.nst-s.last
        if d>6000: s.slow.append((d,s.lastev))
        s.last=s.nst; s.lastev=str(ev)[:90]; s.trace.append(ev); s.cnt+=1
        scr=s.cur.get('G0',[])
        if s.keep is not None and ev[0] not in('pick','form','msg'):
            v=visible(scr); ti=re.sub(r'[\d.,]+','#',str(v[0][1])[:30]) if v else ''; k=(ti,tuple(map(str,s.labels())),len(v)//6)
            if v and k not in s.keep and sum(1 for q in s.keep if q[0]==ti)<4: s.keep[k]=list(scr)
        for bad in overs(scr): s.overs.setdefault(bad,str(s.trace[-4:-1])[:160])
        if s.cnt>s.evn or s.nst>s.lim: raise Done()
    def labels(s):
        for it in reversed(s.cur.get('G0',[])):
            if it[0]=='M': return it[1]
        return ['']*6
    def nextev(s):
        r=s.w.random(); L=s.labels(); c=[i for i,t in enumerate(L) if isinstance(t,str) and t.strip()]
        for t in L:
            if isinstance(t,str) and t.strip(): s.soft.add(t)
        if r<.62 and c:
            c.sort(key=lambda i:s.pickn.get((L[i]),0)+s.w.random()*3); i=c[0]; s.pickn[L[i]]=s.pickn.get(L[i],0)+1
            e=('tap',int(i*53.3+26),230)
        elif r<.8: e=('key',s.w.choice([2,7,8,12,30,45,50,30]))
        elif r<.9: e=('tap',s.w.randint(5,314),s.w.randint(20,215))
        elif r<.95: e=('key',4)
        else: e=('key',s.w.choice([42,43,44,32,37,46,20,19,14,15,22,47,48]))
        s.snapw(e); return e
    pend=None; pol=0
    def poll(s,kind):
        s.ticks+=1; s.pol+=1
        if s.pol<8: return None
        if s.pend is None: s.pend=s.nextev(); s.pwait=0
        s.pwait+=1
        if (s.pend[0]=='key')==(kind=='key'): e=s.pend; s.pend=None; s.pol=0; return e
        if s.pwait>12: s.pend=None; s.pol=6
        return None
    def getkey(s):
        e=s.poll('key'); return e[1] if e else -1
    def mouse(s):
        e=s.poll('tap'); return [[e[1],e[2],e[1],e[2],0],[]] if e else [[],[]]
    def b_ISKEYDOWN(s,k): return 0
    def b_WAIT(s,n=0):
        if n in(-1,0):
            e=s.nextev(); return e[1] if e[0]=='key' else [3,e[1],e[2]]
        s.ticks+=n*1000; return 0
    def b_MSGBOX(s,t,*a): s.snapw(('msg',str(t)[:200])); return 1
    def d_choose(s,title,*it):
        it=it[0] if len(it)==1 and isinstance(it[0],list) else list(it)
        if len(title)>31 : s.overs.setdefault('menu title %d chars: %s'%(len(title),title),'')
        k=(title,)+tuple(map(str,it)); s.menus.add(k)
        if s.w.random()<.05: s.snapw(('pick',title,'cancel')); return 0
        c=sorted(range(len(it)),key=lambda i:s.pickn.get((title,i),0)+s.w.random()*2)
        i=c[0]; s.pickn[(title,i)]=s.pickn.get((title,i),0)+1
        s.snapw(('pick',title,it[i])); return i+1
    def d_input(s,vs,title,*r):
        cur=[v[1] for v in vs]; q=s.w.random()
        if q<.08: s.snapw(('form',title,'cancel')); return 0,cur
        new=list(cur); res=r[2] if len(r)>2 else None
        if isinstance(res,list) and len(res)==len(new) and s.w.random()<.5: new=list(res)
        if os.environ.get('LISTS') and s.w.random()<.35:
            for i in range(len(new)):
                if not vs[i][2] and not isinstance(new[i],str) and s.w.random()<.6: new[i]=[1,2]
        if q>.5:
            for i in range(len(new)):
                if s.w.random()<.6 and not isinstance(new[i],(str,list)) and not isinstance(cur[i],list): new[i]=s.w.choice([0,1,2,3,5,7,10,12,25,50,95,100,200,1000,0.05,0.5,0.95,0.01,-1,1.5,1e6,new[i] if not isinstance(new[i],str) else 1])
        s.snapw(('form',title,new)); return 1,new
    def go(s):
        s.cur={}; s.q=[]; s.err=None; s.ln=0; s.ends=0
        call=[u for u,f in s.p.funcs.items() if f[4] is True and not f[1]] or [u for u,f in s.p.funcs.items() if f[4] is True]; call=call[-1]
        import signal
        def al(*a): raise TimeoutError('stuck near line %d, statements %d, after %s'%(s.ln,s.nst,s.lastev))
        signal.signal(signal.SIGALRM,al); signal.alarm(s.tmax)
        try:
            while True: s.ret=s.ns['f_'+call](); s.ends+=1
        except Done: pass
        except PPLError as x:
            if os.environ.get('TB'): import traceback; traceback.print_exc()
            s.err=str(x)
        except RecursionError: s.err='recursion'
        except TimeoutError as x: s.err='TIME '+str(x)
        except Exception as x:
            if os.environ.get('TB'): import traceback; traceback.print_exc()
            s.err='RUNNER %s line %d: %s'%(type(x).__name__,s.ln,str(x)[:120])
        finally: signal.alarm(0)
        return s
def overs(scr):
    out=[]
    for it in visible(scr):
        _,t,x,y,f,c,wd,ln=it
        if not t.strip(): continue
        w=tw(t,f)
        if wd: w=min(w,wd) if False else w
        if (not wd and x+w>321) : out.append('line %d runs off the right edge'%ln)
        if y>232 or y<0 or x<-2: out.append('line %d off screen y=%s x=%s'%(ln,y,x))
        if wd and w>wd+2: out.append('line %d cut by its width limit'%ln)
    return out
if __name__=='__main__':
    import sys,time
    f=sys.argv[1]; t0=time.time(); allseen=set(); errs={}; ov={}; sl={}; soft=set(); ev=0
    for sd in range(1,1+int(sys.argv[2]) if len(sys.argv)>2 else 4):
        w=Walker(f,seed=sd).go(); allseen|=w.seen; ev+=w.cnt; soft|=w.soft; ov.update(w.overs)
        if w.err: errs.setdefault(w.err,(sd,str(w.trace[-6:])[:500]))
        for d,e in w.slow: sl[e]=max(d,sl.get(e,0))
        if time.time()-t0>float(sys.argv[3] if len(sys.argv)>3 else 50): break
    n=len(w.p.funcs); miss=[v[0] for u,v in w.p.funcs.items() if v[0] not in allseen]
    print(os.path.basename(f),'events',ev,'routines reached %d of %d'%(n-len(miss),n),'errors',len(errs),'overflow',len(ov),'%.0fs'%(time.time()-t0))
    for k,v in errs.items(): print('   ERR',k,v)
    for k,v in list(ov.items())[:12]: print('   LAY',k,v)
    for k,v in sorted(sl.items(),key=lambda z:-z[1])[:4]: print('   SLOW %.1fs after %s'%(v*.00017,k))
    if len(miss)<40: print('   not reached:',' '.join(miss))
