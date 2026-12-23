"""ppl.py -- a small independent PPL runner for the Math Labs (trial of the improvement loop).
Translates the PPL subset the Labs use into Python, runs it with scripted keys, taps, menus and forms,
records every text with its place and width, counts statements, and paints the screen with PIL.
Not the calculator: it checks logic and layout only."""
import tempfile, re, math, json, random, sys, os, signal
if not hasattr(signal,'SIGALRM'):      # Windows has no alarm: a timer sends the main thread SIGINT instead, and the test's own handler runs (as in verify/round95/monkey_win.py)
    import _thread, threading
    signal.SIGALRM=signal.SIGINT; _timer=[None]
    def _alarm(seconds):
        if _timer[0] is not None: _timer[0].cancel(); _timer[0]=None
        if seconds: _timer[0]=threading.Timer(seconds,_thread.interrupt_main,args=(signal.SIGINT,)); _timer[0].daemon=True; _timer[0].start()
        return 0
    signal.alarm=_alarm
    import subprocess; _run=subprocess.run      # and Rscript.exe takes no -e expression of several lines: it goes through a file
    def _rrun(a,*b,**k):
        if isinstance(a,list) and a[:2]==['Rscript','-e'] and '\n' in a[2]:
            d=tempfile.mkdtemp(); g=os.path.join(d,'e.R'); open(g,'w',encoding='utf-8').write(a[2])
            try: return _run(['Rscript',g]+a[3:],*b,**k)
            finally: os.remove(g); os.rmdir(d)
        return _run(a,*b,**k)
    subprocess.run=_rrun
sys.setrecursionlimit(5000)
ROOT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')).replace('\\','/')+'/'
GW={int(k):v for k,v in json.load(open(ROOT+'verify/round11/glyph_widths_vc.json')).items()}
def tw(s,f):
    i={1:0,2:1,3:2}.get(f,2); k={4:1.15,5:1.35,6:1.6,7:1.85}.get(f,1.0)
    return sum(GW.get(ord(c),[6,8,10])[i] for c in s)*k
FIRST_RUN=False   # round 133: True shows the pages that a program's ...FrNote routine draws (verify/standard/tests/test_FirstRun.py)
class PPLError(Exception): pass
class Done(Exception): pass
TOK=re.compile(r'\s+|//[^\n]*|"(?:[^"\\]|\\.)*"|#[0-9A-Fa-f]+h?|\d+\.?\d*(?:E[-+]?\d+)?|\.\d+(?:E[-+]?\d+)?|[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z]\w*)?|:=|==|<=|>=|<>|.',re.S)
def lex(t):
    t=re.sub(r'(?m)^#pragma.*$','',t); out=[];ln=1
    for m in TOK.finditer(t):
        s=m.group(0)
        if not(s[0].isspace() or s.startswith('//')): out.append((s,ln))
        ln+=s.count('\n')
    return out
KW={'IF','THEN','ELSE','END','FOR','FROM','TO','DOWNTO','STEP','DO','WHILE','REPEAT','UNTIL','RETURN','LOCAL','EXPORT','BEGIN','BREAK','IFERR'}
class Parser:
    def __init__(s,src): s.t=lex(src); s.i=0; s.funcs={}; s.glob=[]; s.out=[]; s.lnmax=[]
    def pk(s,k=0): return s.t[s.i+k][0] if s.i+k<len(s.t) else None
    def nx(s): s.i+=1; return s.t[s.i-1][0]
    def ex(s,x):
        if s.pk()!=x: raise PPLError('Syntax: line %d expected %s got %s'%(s.t[min(s.i,len(s.t)-1)][1],x,s.pk()))
        s.i+=1
    def program(s):
        while s.pk() is not None:
            ln=s.t[s.i][1]; exp=False
            if s.pk()=='EXPORT': s.nx(); exp=True
            if s.pk()=='LOCAL':
                s.nx(); exp='L'
            nm=s.nx()
            if s.pk()=='(' :
                s.nx(); ps=[]
                while s.pk()!=')':
                    ps.append(s.nx())
                    if s.pk()==',': s.nx()
                s.nx()
                if s.pk()==';': s.nx(); continue
                s.ex('BEGIN'); lo=set(ps); s.scope=lo; body=s.block({'END'}); s.ex('END'); s.ex(';')
                if nm.upper() in s.funcs: raise PPLError('two routines '+nm)
                s.funcs[nm.upper()]=(nm,ps,body,lo,exp)
            else:
                while True:
                    v=None
                    if s.pk()==':=': s.nx(); s.scope=set(); v=s.expr()
                    s.glob.append((nm,v))
                    if s.pk()==',': s.nx(); nm=s.nx(); continue
                    break
                s.ex(';')
    def block(s,ends):
        b=[]
        while s.pk() not in ends:
            if s.pk() is None: raise PPLError('unbalanced block')
            r=s.stmt()
            if r: b.append(r)
        return b
    def stmt(s):
        ln=s.t[s.i][1]; k=s.pk()
        if k==';': s.nx(); return None
        if k=='LOCAL':
            s.nx(); names=[]
            while s.pk()!=';':
                n=s.nx(); v=None
                if s.pk()==':=': s.nx(); v=s.expr()
                names.append((n,v)); s.scope.add(n)
                if s.pk()==',': s.nx()
            s.nx()
            if len(names)>8: raise PPLError('line %d: more than 8 names on LOCAL'%ln)
            return ('local',ln,names)
        if k=='IF':
            s.nx(); c=s.expr(); s.ex('THEN'); a=s.block({'ELSE','END'}); e=[]
            if s.pk()=='ELSE': s.nx(); e=s.block({'END'})
            s.ex('END'); s.ex(';'); return ('if',ln,c,a,e)
        if k=='IFERR':
            s.nx(); a=s.block({'THEN'}); s.nx(); b=s.block({'ELSE','END'}); e=[]
            if s.pk()=='ELSE': s.nx(); e=s.block({'END'})
            s.ex('END'); s.ex(';'); return ('iferr',ln,a,b,e)
        if k=='WHILE':
            s.nx(); c=s.expr(); s.ex('DO'); b=s.block({'END'}); s.ex('END'); s.ex(';'); return ('while',ln,c,b)
        if k=='REPEAT':
            s.nx(); b=s.block({'UNTIL'}); s.nx(); c=s.expr(); s.ex(';'); return ('repeat',ln,c,b)
        if k=='FOR':
            s.nx(); v=s.nx(); s.ex('FROM'); a=s.expr(); d=1
            if s.pk()=='DOWNTO': d=-1; s.nx()
            else: s.ex('TO')
            b=s.expr(); st=('num','1')
            if s.pk()=='STEP': s.nx(); st=s.expr()
            s.ex('DO'); bd=s.block({'END'}); s.ex('END'); s.ex(';'); return ('for',ln,v,a,b,st,d,bd)
        if k=='RETURN':
            s.nx(); v=None
            if s.pk()!=';': v=s.expr()
            s.ex(';'); return ('ret',ln,v)
        if k=='BREAK': s.nx(); s.ex(';'); return ('break',ln)
        e=s.expr()
        if s.pk()==':=':
            s.nx(); v=s.expr(); s.ex(';'); return ('set',ln,e,v)
        s.ex(';'); return ('exp',ln,e)
    def expr(s): return s.p_or()
    def _l(s,sub,ops):
        a=sub()
        while s.pk() in ops: o=s.nx(); a=('bin',o,a,sub())
        return a
    def p_or(s): return s._l(s.p_and,{'OR','XOR'})
    def p_and(s): return s._l(s.p_not,{'AND'})
    def p_not(s):
        if s.pk()=='NOT': s.nx(); return ('not',s.p_not())
        return s._l(s.p_add,{'==','<>','<','>','<=','>=','='})
    def p_add(s): return s._l(s.p_mul,{'+','-'})
    def p_mul(s): return s._l(s.p_un,{'*','/','MOD'})
    def p_un(s):
        if s.pk()=='-': s.nx(); return ('neg',s.p_un())
        return s.p_pow()
    def p_pow(s):
        a=s.p_post()
        while s.pk()=='^': s.nx(); a=('bin','^',a,s.p_post() if s.pk()!='-' else s.p_un())
        return a
    def p_post(s):
        k=s.nx(); ln=s.t[s.i-1][1]
        if k=='(':
            e=s.expr(); s.ex(')'); return ('par',e)
        if k in '{[':
            c='}' if k=='{' else ']'; r=[]
            while s.pk()!=c:
                r.append(s.expr())
                if s.pk()==',': s.nx()
            s.nx(); return ('list',r)
        if k[0]=='"': return ('str',k[1:-1])
        if k[0]=='#': return ('num',str(int(k[1:].rstrip('h'),16)))
        if k[0].isdigit() or k[0]=='.': return ('num',k)
        if k in KW or not(k[0].isalpha() or k[0]=='_'): raise PPLError('Syntax line %d at %r'%(ln,k))
        e=('name',k)
        while s.pk()=='(':
            s.nx(); a=[]
            while s.pk()!=')':
                a.append(s.expr())
                if s.pk()==',': s.nx()
            s.nx(); e=('call',e,a,ln)
        return e
CMP={'==':'==','=':'==','<>':'!=','<':'<','>':'>','<=':'<=','>=':'>='}
class Prog:
    def __init__(s,path,prec=False,seed=1,extra=None):
        s.path=path; s.src=open(path,encoding='utf-8').read()+('\n'+extra if extra else '')
        p=s.p=Parser(s.src); p.program(); s.prec=prec
        s.G={}; s.rng=random.Random(seed); s.gn={n.upper():n for n,_ in p.glob}
        s.nst=0; s.fst=0; s.q=[]; s.log=[]; s.screens=[]; s.texts=[]; s.shapes=[]; s.ticks=0; s.down=False; s.polled=0
        s.menu=None; s.H={}; s.msgs=[]; s.forms=[]; s.waits=0; s.err=None; s.stale=[]; s.g1=[]; s.maxst=None
        s.code={}
        src=s.compile(); s.pysrc=src
        ns={'R':s,'PPLError':PPLError}; exec(compile(src,path,'exec'),ns); s.ns=ns
        if not FIRST_RUN:                # round 133: the first-run pages (the routines ...FrNote) answer at once, as a tap would
            for k in [k for k in ns if k.startswith('f_') and k.endswith('FRNOTE')]: ns[k]=lambda *a:-1
        for n,v in p.glob: s.G[n.upper()]=eval(s.e(v,set()),ns) if v else 0
    # ---- compile
    def e(s,x,sc):
        k=x[0]
        if k=='num': return repr(float(x[1])) if ('.' in x[1] or 'E' in x[1]) else x[1]
        if k=='str': return repr(x[1])
        if k=='par': return '('+s.e(x[1],sc)+')'
        if k=='list': return 'R.mk(['+','.join(s.e(a,sc) for a in x[1])+'])'
        if k=='neg': return 'R.neg('+s.e(x[1],sc)+')'
        if k=='not': return '(0 if R.tr('+s.e(x[1],sc)+') else 1)'
        if k=='bin':
            o=x[1]; a=s.e(x[2],sc); b=s.e(x[3],sc)
            if o=='AND': return '(1 if (R.tr(%s) and R.tr(%s)) else 0)'%(a,b)
            if o=='OR': return '(1 if (R.tr(%s) or R.tr(%s)) else 0)'%(a,b)
            if o in CMP: return "R.cmp('%s',%s,%s)"%(o,a,b)
            return {'+':'R.add','-':'R.sub','*':'R.mul','/':'R.div','^':'R.pw','MOD':'R.mod'}[o]+'(%s,%s)'%(a,b)
        if k=='name':
            n=x[1]; u=n.upper()
            if n in sc: return 'v_'+n
            if u in s.gn: return 'R.G[%r]'%u
            if u in s.p.funcs: return 'f_%s()'%u
            return 'R.builtin0(%r)'%u
        if k=='call':
            f=x[1]
            if f[0]=='name':
                n=f[1]; u=n.upper()
                if n in sc or u in s.gn:
                    return 'R.ix(%s,%s)'%(s.e(f,sc),','.join(s.e(a,sc) for a in x[2]))
                if u in s.p.funcs:
                    if len(x[2])!=len(s.p.funcs[u][1]): raise PPLError('line %d: %s given %d arguments, takes %d'%(x[3],n,len(x[2]),len(s.p.funcs[u][1])))
                    return 'f_%s(%s)'%(u,','.join('R.cp(%s)'%s.e(a,sc) for a in x[2]))
                if u=='MAKELIST':
                    v=x[2][1][1]; a=x[2]
                    return "R.mkl(lambda v_%s:%s,%s,%s,%s)"%(v,s.e(a[0],sc|{v}),s.e(a[2],sc),s.e(a[3],sc),s.e(a[4],sc) if len(a)>4 else '1')
                if u=='INPUT':
                    a=x[2]; t=a[0]; its=t[1] if t[0]=='list' else [t]; names=[]
                    for it in its:
                        ty=None
                        if it[0]=='list': ty=it[1][1]; it=it[1][0]
                        names.append((it[1],0 if ty is None else 2 if re.findall(r"[\d.]+",str(ty))==['2'] else 1))        # 1 a number field [0], 2 a text field [2]
                    return ('INPUT',names,[s.e(q,sc) for q in a[1:]],sc)
                if u=='CHOOSE': return ('CHOOSE',x[2][0][1],[s.e(q,sc) for q in x[2][1:]],sc)
                if not hasattr(s,'b_'+u): raise PPLError('line %d: unknown %s'%(x[3],n))
                return 'R.b_%s(%s)'%(u,','.join(s.e(a,sc) for a in x[2]))
            return 'R.ix(%s,%s)'%(s.e(f,sc),','.join(s.e(a,sc) for a in x[2]))
        raise PPLError(str(k))
    def lv(s,n,sc): return ('v_'+n) if n in sc else 'R.G[%r]'%n.upper()
    def st(s,b,sc,ind,fn,o):
        P='    '*ind
        for x in b:
            k=x[0]; o.append(P+'R.nst+=1; R.ln=%d'%x[1])
            if k=='local':
                for n,v in x[2]: o.append(P+'v_%s=%s'%(n,'R.cp(%s)'%s.e(v,sc) if v else '0'))
            elif k=='if':
                o.append(P+'if R.tr(%s):'%s.e(x[2],sc)); s.st(x[3],sc,ind+1,fn,o); 
                if not x[3]: o.append(P+'    pass')
                if x[4]: o.append(P+'else:'); s.st(x[4],sc,ind+1,fn,o)
            elif k=='iferr':
                o.append(P+'try:'); s.st(x[2],sc,ind+1,fn,o); o.append(P+'    pass'); o.append(P+'except PPLError:'); s.st(x[3],sc,ind+1,fn,o); o.append(P+'    pass')
                if x[4]: o.append(P+'else:'); s.st(x[4],sc,ind+1,fn,o)
            elif k=='while': o.append(P+'while R.tr(%s):'%s.e(x[2],sc)); s.st(x[3],sc,ind+1,fn,o); o.append(P+'    R.nst+=1')
            elif k=='repeat': o.append(P+'while True:'); s.st(x[3],sc,ind+1,fn,o); o.append(P+'    R.nst+=1'); o.append(P+'    if R.tr(%s): break'%s.e(x[2],sc))
            elif k=='for':
                v=s.lv(x[2],sc); o.append(P+'for %s in R.rg(%s,%s,%s,%d):'%('v__i',s.e(x[3],sc),s.e(x[4],sc),s.e(x[5],sc),x[6])); o.append(P+'    %s=v__i; R.nst+=1'%v); s.st(x[7],sc,ind+1,fn,o)
            elif k=='ret': o.append(P+'return '+(s.e(x[2],sc) if x[2] else '0'))
            elif k=='break': o.append(P+'break')
            elif k=='set':
                t=x[2]; v=s.e(x[3],sc)
                if isinstance(v,tuple): v=s.dlg(v,P,sc,o)
                if t[0]=='name': o.append(P+'%s=R.cp(%s)'%(s.lv(t[1],sc) if (t[1] in sc or t[1].upper() in s.gn) else s.hv(t[1],x[1]),v))
                else: 
                    if t[1][0]!='name' or len(t[2])>2: raise PPLError('line %d assign'%x[1])
                    o.append(P+'%s=R.si(%s,%s,%s)'%(s.lv(t[1][1],sc),s.lv(t[1][1],sc),'(%s,)'%','.join(s.e(a,sc) for a in t[2]),v))
            elif k=='exp':
                v=s.e(x[2],sc)
                if isinstance(v,tuple): s.dlg(v,P,sc,o)
                else: o.append(P+v)
    def hv(s,n,ln):
        if n.upper() in('HANGLE','HFORMAT','HSEPARATOR','ENTRY') or re.fullmatch('[A-Z]',n): return 'R.H[%r]'%n.upper()
        raise PPLError('line %d: assignment to undeclared %s'%(ln,n))
    def dlg(s,v,P,sc,o):
        if v[0]=='INPUT':
            nm=v[1]; o.append(P+'v__r=R.d_input([%s],*R.fchk(%s))'%(','.join('(%r,%s,%d)'%(n,s.lv(n,sc),ty) for n,ty in nm),','.join(v[2])))
            for i,(n,_) in enumerate(nm): o.append(P+'%s=v__r[1][%d]'%(s.lv(n,sc),i))
            return 'v__r[0]'
        o.append(P+'v__r=R.d_choose(%s)'%','.join(v[2])); o.append(P+'%s=v__r'%s.lv(v[1],sc)); return '1'
    def compile(s):
        o=[]
        for u,(n,ps,b,sc,ex) in s.p.funcs.items():
            o.append('def f_%s(%s):'%(u,','.join('v_'+p for p in ps))); o.append('    R.enter(%r)'%n); s.st(b,sc,1,n,o); o.append('    return 0')
        return '\n'.join(o)
    # ---- values
    def enter(s,n): pass
    def r12(s,v):
        if not s.prec or isinstance(v,int): return v
        return float('%.11e'%v)
    def num(s,a):
        if isinstance(a,bool) or isinstance(a,(int,float)): return a
        raise PPLError('line %d: Bad argument type (%s)'%(s.ln,type(a).__name__))
    def nrm(s,v):
        if isinstance(v,float):
            if math.isnan(v) or math.isinf(v): raise PPLError('line %d: overflow'%s.ln)
            if v==int(v) and abs(v)<1e15: return int(v)
            return s.r12(v)
        if isinstance(v,int) and abs(v)>=10**12: 
            v=int(float('%.11e'%v)) if s.prec else v
        return v
    def tr(s,a): return bool(s.num(a))
    def cp(s,a): return [s.cp(z) for z in a] if isinstance(a,list) else a
    def mk(s,l): return [s.cp(z) for z in l]
    def _z(s,f,a,b):
        if isinstance(a,list) or isinstance(b,list):
            n=len(a) if isinstance(a,list) else len(b); g=lambda q,i:q[i] if isinstance(q,list) else q
            if isinstance(a,list) and isinstance(b,list) and len(a)!=len(b): raise PPLError('Invalid dimension')
            return [s._z(f,g(a,i),g(b,i)) for i in range(n)]
        return s.nrm(f(s.num(a),s.num(b)))
    def tx(s,a): return a if isinstance(a,str) else ('%.12g'%a)
    def add(s,a,b):
        if isinstance(a,(int,float)) and isinstance(b,(int,float)): return s.nrm(a+b)
        if isinstance(a,str) or isinstance(b,str): return s.tx(a)+s.tx(b)
        return s._z(lambda x,y:x+y,a,b)
    def sub(s,a,b):
        if isinstance(a,int) and isinstance(b,int): return a-b
        return s._z(lambda x,y:x-y,a,b)
    def mul(s,a,b):
        if isinstance(a,int) and isinstance(b,int): return s.nrm(a*b)
        return s._z(lambda x,y:x*y,a,b)
    def div(s,a,b):
        def f(x,y):
            if y==0: raise PPLError('line %d: Division by zero'%s.ln)
            return x//y if isinstance(x,int) and isinstance(y,int) and x%y==0 else x/y
        return s._z(f,a,b)
    def pw(s,a,b): return s._z(lambda x,y: x**y if not(isinstance(y,int) and y<0) else float(x)**y,a,b)
    def mod(s,a,b): return s._z(lambda x,y:x-y*math.floor(x/y) if not(isinstance(x,int) and isinstance(y,int)) else x%y,a,b)
    def neg(s,a): return [s.neg(z) for z in a] if isinstance(a,list) else -s.num(a)
    def cmp(s,o,a,b):
        if isinstance(a,list) or isinstance(b,list):
            if isinstance(a,list)!=isinstance(b,list) or o not in('==','<>'):
                raise PPLError('line %d: Bad argument type (list compared)'%s.ln)
        if isinstance(a,str)!=isinstance(b,str): raise PPLError('line %d: Bad argument type (text compared)'%s.ln)
        return 1 if {'==':a==b,'=':a==b,'<>':a!=b}.get(o) or (o=='<' and a<b) or (o=='>' and a>b) or (o=='<=' and a<=b) or (o=='>=' and a>=b) else 0
    def ix(s,l,*i):
        for k in i:
            k=s.num(k)
            if isinstance(l,str): l=l[int(k)-1:int(k)]; continue
            if not isinstance(l,list): raise PPLError('line %d: index of a number'%s.ln)
            if k!=int(k) or k<0 or k>len(l): raise PPLError('line %d: Invalid index %s of %d'%(s.ln,k,len(l)))
            l=l[int(k)-1] if k>0 else l[-1]
        return l
    def si(s,l,i,v):
        if not isinstance(l,list): l=[]
        t=l
        for k in i[:-1]: t=t[int(k)-1]
        k=s.num(i[-1])
        if k!=int(k) or k<1 or k>len(t)+1 or k>10000: raise PPLError('line %d: Invalid index %s of %d in assignment'%(s.ln,k,len(t)))
        if k==len(t)+1: t.append(s.cp(v))
        else: t[int(k)-1]=s.cp(v)
        return l
    def rg(s,a,b,st,d):
        a=s.num(a); b=s.num(b); st=s.num(st)
        while (a<=b if d>0 else a>=b): yield a; a=s.nrm(a+d*st)
    def mkl(s,f,a,b,st=1):
        r=[]; x=a
        while x<=b: r.append(s.cp(f(x))); x=s.nrm(x+st)
        if len(r)>10000: raise PPLError('list too long')
        s.nst+=len(r)//8
        return r
    # ---- built-ins
    def builtin0(s,u):
        if u=='GETKEY': return s.getkey()
        if u=='MOUSE': return s.mouse()
        if u=='TICKS': s.ticks+=1; return s.ticks+s.nst*0.17//1
        if u=='RANDOM': return s.rng.random()
        if u in('L0','L1','L2','L3','L4','L5','L6','L7','L8','L9'): return s.H.get(u,[])
        if u in s.H: return s.H[u]
        if u in('HANGLE','HFORMAT','HSEPARATOR','ENTRY') or re.fullmatch('[A-Z]',u): return 0
        if re.fullmatch(r'G\d',u): return u
        raise PPLError('line %d: unknown name %s'%(getattr(s,'ln',0),u))
    def b_ABS(s,a): return abs(s.num(a))
    def b_ROUND(s,a,n):
        a=s.num(a); q=10**n; v=math.floor(abs(a)*q+0.5+1e-9*0); v=v/q if n>0 else v//q if isinstance(q,int) else v
        return s.nrm(math.copysign(v,a))
    def b_IP(s,a): return int(s.num(a))
    def b_FLOOR(s,a): return math.floor(s.num(a))
    def b_CEILING(s,a): return math.ceil(s.num(a))
    def _p(s,a,f):
        if s.num(a)<=0: raise PPLError('line %d: Invalid input LOG'%s.ln)
        return s.nrm(f(a))
    def b_LOG(s,a): return s._p(a,math.log10)
    def b_LN(s,a): return s._p(a,math.log)
    def b_EXP(s,a): return s.nrm(math.exp(a))
    def b_SIGN(s,a): a=s.num(a); return (a>0)-(a<0)
    def b_SQRT(s,a):
        if s.num(a)<0: raise PPLError('line %d: SQRT of negative'%s.ln)
        return s.nrm(math.sqrt(a))
    def b_MIN(s,*a): a=a[0] if len(a)==1 else a; return min(s.num(z) for z in a)
    def b_MAX(s,*a): a=a[0] if len(a)==1 else a; return max(s.num(z) for z in a)
    def b_SIZE(s,a): return len(a) if isinstance(a,(list,str)) else 1
    def b_DIM(s,a): return len(a)
    def b_SUB(s,a,i,j): return a[int(i)-1:int(j)]
    def b_LEFT(s,a,n): return a[:int(n)] if n>0 else a
    def b_MID(s,a,i,n=None): return a[int(i)-1:][:int(n) if n is not None else None]
    def b_INSTRING(s,a,b):
        if a=='': raise PPLError('line %d: Invalid input (INSTRING with an empty first text)'%s.ln)     # as on the calculator; round 126: it stopped ResampLab
        return a.find(b)+1
    def b_CHAR(s,a): return chr(int(a))
    def b_CONCAT(s,a,b): return list(a)+list(b)
    def b_REVERSE(s,a): return a[::-1]
    def b_SORT(s,a): return sorted(a)
    def b_POS(s,a,b): return a.index(b)+1 if b in a else 0
    def b_TYPE(s,a): return 6 if isinstance(a,list) else 2 if isinstance(a,str) else 0
    def b_RANDINT(s,a,b): return s.rng.randint(int(a),int(b))
    def b_RGB(s,r,g,b,*a): return int(r)<<16|int(g)<<8|int(b)
    def b_IFTE(s,c,a,b): return a if s.tr(c) else b
    def b_CHISQUARE_CDF(s,k,x):
        a=k/2; x=x/2
        if x<=0: return 0
        if x<a+1:
            t=1/a; su=t; n=a
            for _ in range(5000):
                n+=1; t*=x/n; su+=t
                if t<su*1e-16: break
            return s.nrm(su*math.exp(-x+a*math.log(x)-math.lgamma(a)))
        b=x+1-a; c=1e300; d=1/b; h=d
        for i in range(1,5000):
            an=-i*(i-a); b+=2; d=an*d+b; d=d if abs(d)>1e-300 else 1e-300; c=b+an/c; c=c if abs(c)>1e-300 else 1e-300; d=1/d; de=d*c; h*=de
            if abs(de-1)<1e-15: break
        return s.nrm(1-math.exp(-x+a*math.log(x)-math.lgamma(a))*h)
    def b_NORMALD_CDF(s,*a): 
        m,sd,x=(0,1,a[0]) if len(a)==1 else a[:3]; return s.nrm(0.5*math.erfc(-(x-m)/sd/math.sqrt(2)))
    def b_CHISQUARE_ICDF(s,k,p):
        lo,hi=0,1000
        for _ in range(200):
            m=(lo+hi)/2
            if s.b_CHISQUARE_CDF(k,m)<p: lo=m
            else: hi=m
        return s.nrm(lo)
    def b_COS(s,a): return s.nrm(math.cos(s.num(a)))
    def b_SIN(s,a): return s.nrm(math.sin(s.num(a)))
    def b_ATAN(s,a): return s.nrm(math.atan(s.num(a)))
    def b_MAKEMAT(s,v,r,c): return [[v]*int(c) for _ in range(int(r))]
    # ---- drawing
    def _g(s,a,n):
        a=list(a); g='G0'
        if a and isinstance(a[0],str) and re.fullmatch(r'G\d',a[0]): g=a.pop(0)
        return g,a
    def put(s,g,it): (s.cur.setdefault(g,[])).append(it)
    cur=None
    def b_DIMGROB_P(s,g,w,h,c=0xffffff): s.cur[g]=[('R',0,0,w-1,h-1,c,c)]
    def b_BLIT_P(s,*a): 
        g=a[-1]; s.cur['G0']=list(s.cur.get(g,[]))
    def b_RECT_P(s,*a):
        g,a=s._g(a,6)
        for z in a: s.num(z)
        if len(a)==5: a.append(a[4])
        s.put(g,('R',*a)); 
        if a[0]<=0 and a[1]<=0 and a[2]>=319 and a[3]>=239: s.cur[g]=[('R',*a)]
    def b_LINE_P(s,*a): 
        g,a=s._g(a,5); [s.num(z) for z in a]; s.put(g,('L',*a))
    def b_PIXON_P(s,*a): 
        g,a=s._g(a,3); s.put(g,('P',*a))
    def b_TEXTOUT_P(s,t,*a):
        g,a=s._g(a,4)
        if not isinstance(t,str): raise PPLError('line %d: TEXTOUT_P of %r'%(s.ln,t))
        x,y,f,c=a[:4]; w=a[4] if len(a)>4 else None
        s.put(g,('T',t,x,y,f,c,w,s.ln)); return x+tw(t,f)
    def b_DRAWMENU(s,*a):
        l=a[0] if len(a)==1 and isinstance(a[0],list) else list(a); s.put('G0',('M',l+['']*(6-len(l))))
    def b_WAIT(s,n=0): s.ticks+=n*1000
    # ---- events
    def snap(s,why):
        s.screens.append((why,list(s.cur.get('G0',[])),s.nst-s.fst)); s.fst=s.nst
    def getkey(s):
        s.ticks+=1
        if s.stale: return s.stale.pop(0)
        s.polled+=1
        if s.polled<3: return -1
        if not s.q:
            s.snap('end'); raise Done()
        if s.q[0][0]=='key': 
            s.snap('before '+str(s.q[0])); s.polled=0; return s.q.pop(0)[1]
        return -1
    def mouse(s):
        s.ticks+=1
        if s.down:
            s.down=False; return [[],[]]
        if s.polled>=3 and s.q and s.q[0][0]=='tap':
            s.snap('before '+str(s.q[0])); _,x,y=s.q.pop(0); s.polled=0; s.down=False; return [[x,y,x,y,0],[]]
        return [[],[]]
    def b_MOUSE(s,i): 
        m=s.mouse()[int(i)-1]; return m if m else -1
    def b_MSGBOX(s,t,*a): s.msgs.append(t); s.screens.append(('MSGBOX '+t,list(s.cur.get('G0',[])),s.nst-s.fst)); s.fst=s.nst; s.dl(); return 1
    def dl(s):
        s.polled=0
        if s.withstale: s.stale=[30]
    withstale=False
    def d_choose(s,title,*it):
        it=it[0] if len(it)==1 and isinstance(it[0],list) else list(it)
        s.screens.append(('CHOOSE %s: %s'%(title,' | '.join(it)),list(s.cur.get('G0',[])),s.nst-s.fst)); s.fst=s.nst; s.dl()
        if not s.q: raise Done()
        k=s.q.pop(0)
        if k[0]!='pick': raise PPLError('script: menu %s shown, next event %s'%(title,k))
        if isinstance(k[1],str): return [i for i,z in enumerate(it) if k[1] in z][0]+1
        return k[1]
    def fchk(s,*a):
        # the help line under a form: "0.05 is usua" (Virtual Calculator, 22 Dec 2026); 262 is safe in this font table
        if s.path.startswith(('/tmp/',tempfile.gettempdir())): return a        # an old version, taken from git to be compared
        for t in (a[2] if len(a)>2 and isinstance(a[2],list) else []):
            if isinstance(t,str) and tw(t,2)>262: raise PPLError('line %s: a form help line runs off the screen: %s'%(s.ln,t))
        return a
    def d_input(s,vs,title,*r):
        s.forms.append((title,r)); s.screens.append(('INPUT %s %s'%(title,r),list(s.cur.get('G0',[])),s.nst-s.fst)); s.fst=s.nst; s.dl()
        cur=[v[1] for v in vs]
        if not s.q: raise Done()
        k=s.q.pop(0)
        if k[0]!='form': raise PPLError('script: form %s shown, next event %s'%(title,k))
        if k[1] is None: return 0,cur
        for i,v in enumerate(k[1]):
            if v is None: continue
            if (vs[i][2]==1 and isinstance(v,(list,str))) or (vs[i][2]==2 and not isinstance(v,str)): s.msgs.append('(field refused a list)'); continue
            cur[i]=v
        return 1,cur
    def run(s,ev,call=None):
        s.cur={}; s.q=list(ev); s.err=None; s.ln=0
        call=call or [u for u,f in s.p.funcs.items() if f[4] is True][-1]
        try: r=s.ns['f_'+call](); s.ret=r; s.ended=True
        except Done: s.ended=False
        except PPLError as x: s.err=str(x); s.ended=False
        return s
def texts(scr): return [i for i in scr if i[0]=='T']
def visible(scr):
    "texts still on the screen: not painted over by a later rectangle"
    out=[]
    for i,it in enumerate(scr):
        if it[0]!='T': continue
        x,y=it[2],it[3]
        if any(z[0]=='R' and z[1]<=x and z[2]<=y and z[3]>=x+tw(it[1],it[4])-2 and z[4]>=y+8 for z in scr[i+1:]): continue
        out.append(it)
    return out
def paint(scr,fn,k=2):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(320*k,240*k),'white'); d=ImageDraw.Draw(im)
    hx=lambda c:((c>>16)&255,(c>>8)&255,c&255)
    F={}
    def font(f): 
        z={1:9.6,2:11.5,3:13.5,4:15,5:17,6:20,7:23}.get(f,11)
        if f not in F: F[f]=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',int(z*k))
        return F[f]
    def T(t,x,y,f,c):
        for ch in t:
            w=tw(ch,f); d.text((x*k,(y-0.5)*k),ch,font=font(f),fill=hx(c)); x+=w
    for it in scr:
        if it[0]=='R':
            x1,y1,x2,y2=[int(z) for z in it[1:5]]
            if x2<x1 or y2<y1: continue
            d.rectangle([x1*k,y1*k,(x2+1)*k-1,(y2+1)*k-1],fill=hx(it[6]),outline=hx(it[5]),width=k)
        elif it[0]=='L': d.line([it[1]*k,it[2]*k,it[3]*k,it[4]*k],fill=hx(it[5]),width=k)
        elif it[0]=='P': d.rectangle([it[1]*k,it[2]*k,it[1]*k+k-1,it[2]*k+k-1],fill=hx(it[3]))
        elif it[0]=='T': T(it[1],it[2],it[3],it[4],it[5])
        elif it[0]=='M':
            d.rectangle([0,220*k,320*k,240*k],fill=(40,40,40))
            for i,t in enumerate(it[1]):
                if t: d.rectangle([(i*53.3+1)*k,221*k,(i*53.3+52)*k,239*k],fill=(90,90,90)); T(t,i*53.3+26-tw(t,1)/2,225,1,0xffffff)
    im.save(fn)
