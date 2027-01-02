#!/usr/bin/env python3
"""make_outbreaklab.py -- writes candidates/OutbreakLab_beta_ver01.txt from outbreak_template.tmpl and the 75 records of OSWEGO.REC, a data
file of Epi Info 6 (Centers for Disease Control and Prevention), which is in the public domain.  No record is typed by hand.  The comma
routine is the fleet's (tools/comma_helper_reference_v1.txt)."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + os.sep; REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
NAMES=["Baked ham","Spinach","Mashed potatoes","Cabbage salad","Jello","Rolls","Brown bread","Milk","Coffee","Water","Cakes","Vanilla ice cream","Chocolate ice cream","Fruit salad"]
KEYS=["BAKEDHAM","SPINACH","MASHEDPOTA","CABBAGESAL","JELLO","ROLLS","BROWNBREAD","MILK","COFFEE","WATER","CAKES","VANILLA","CHOCOLATE","FRUITSALAD"]
def read_rec(path):
    raw=open(path,'rb').read().decode('cp437').replace('\r','')
    L=raw.split('\n'); nf=int(L[0].split()[0]); F=[]
    for l in L[1:1+nf]:
        p=l.split(); F.append((p[0].strip('_#*'),int(p[7])))
    body=''.join(L[1+nf:]); recs=[r for r in re.split(r'[!^]',body) if r.strip(' \x1a')]
    F=[f for f in F if f[1]>0]; W=sum(w for _,w in F); out=[]
    for r in recs:
        r=r.ljust(W); assert len(r)==W; d={}; i=0
        for n,w in F: d[n]=r[i:i+w]; i+=w
        out.append(d)
    return out
def hm(t):
    t=int(t); return 60*(t//100)+t%100
def comma_routine(tag):
    """the fleet's comma routine under a program's own prefix"""
    ref=io.open(os.path.join(REPO,'tools','comma_helper_reference_v1.txt'),encoding='utf-8').read().rstrip()
    assert ref.startswith('HELPER(cmS)') and ref.count('HELPER(')==1 and ref.endswith('END;')
    return ref.replace('HELPER(',tag+'Cm(')
def build():
    D=read_rec(HERE+'OSWEGO.REC'); assert len(D)==75
    S=[1 if d['ILL']=='Y' else 0 for d in D]; assert sum(S)==46
    ages=[int(d['AGE']) for d in D]; sex=''.join(d['SEX'] for d in D); assert set(sex)=={'F','M'}
    on=[]; at=[]
    for d in D:
        at.append(hm(d['TIMESUPPER']) if d['TIMESUPPER'].strip() else -1)
        if d['ILL']=='Y':
            day=int(d['ONSETDATE'][3:5])-18; assert day in(0,1)
            on.append(1440*day+hm(d['ONSETTIME']))
        else: on.append(0)
    order=sorted((i for i in range(75) if S[i]),key=lambda i:(on[i],i))
    lines=[]
    def num(name,vals,per=25):
        ch=[', '.join(map(str,vals[i:i+per])) for i in range(0,len(vals),per)]
        return '  %s := {%s};'%(name,',\n    '.join(ch))
    fs=[''.join({'Y':'Y','N':'N',' ':'?'}[d[k]] for d in D) for k in KEYS]
    for nm,part in (('ldA',fs[:7]),('ldB',fs[7:])):
        lines.append('  %s := %s;'%(nm,' +\n    '.join('"%s"'%s for s in part)))
    lines.append(num('obS',S)); lines.append(num('obAge',ages))
    lines.append('  obSex := "%s";'%sex)
    lines.append(num('obOn',on,15)); lines.append(num('obAt',at,15)); lines.append(num('obOrd',[i+1 for i in order],23))
    low=[n[0].lower()+n[1:] for n in NAMES]
    nm='  obNmC := {%s};\n  obNmL := {%s};'%(', '.join('"%s"'%n for n in NAMES),', '.join('"%s"'%n for n in low))
    comma=comma_routine('ob')
    t=io.open(HERE+'outbreak_template.tmpl',encoding='utf-8').read()
    t=t.replace('@@COMMA@@',comma).replace('@@DATA@@','\n'.join(lines)).replace('@@NAMES@@',nm)
    assert '@@' not in t
    return t,dict(S=S,ages=ages,sex=sex,on=on,at=at,order=order,fs=fs,names=NAMES)
if __name__=='__main__':
    t,d=build(); p=os.path.join(REPO,'candidates','OutbreakLab_beta_ver01.txt')
    io.open(p,'w',encoding='utf-8',newline='\n').write(t); print(p,len(t),'characters',t.count('\n'),'lines')
