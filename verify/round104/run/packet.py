# python3 packet.py PASS OLD NEW : a folder per program with the two versions as A and B in random order
import sys,os,random,json,shutil,subprocess
from look import *
R='/home/user/loop/review/'
NAMES=['Twin','Goldbach','PerfectNumber','PrimeRace','PrimeSpiral']
FN=lambda k,n:f"/home/user/loop/stage/{k}/{'TwinPrime' if n=='Twin' else n}Lab_Claude.txt"
def evs(n,src):
    h='Guide(pgNo)' in src or 'Guide(' in src; H=[T(5),K(4)] if h else []; S=[K(30)] if h else []
    big={'Twin':[P(1),*H,T(3),T(1),F(100000),K(22),K(4),P(2),*H,T(2),K(22),K(4),P(3),*H,T(2),K(4),P(4),*H,T(3),K(4),P(5),T(2),K(4),P(6)],
     'Goldbach':[P(1),*H,T(3),T(1),F(20000),K(22),K(4),P(2),F(100),*H,T(1),K(4),P(3),F(4,2000),*H,T(2),K(22),K(4),P(4),K(4),P(5)],
     'PerfectNumber':[P(1),*H,T(3),T(1),F(99999999),K(22),T(5 if not h else 4),K(4),P(2),*H,T(2),T(3),K(22),K(4),P(3),*H,T(2),K(4),P(4),*H,K(4),P(5),*H,T(3),K(4),P(6),K(4),P(7)],
     'PrimeRace':[P(1),*H,K(22),T(2),T(3),K(4),P(2),*H,K(22),T(2),K(4),P(3),*H,T(1),K(4),P(4),*H,T(1),K(4),P(5),K(4),P(6)],
     'PrimeSpiral':[P(1),*H,K(22),T(3),T(2),T(2),T(2),K(4),P(2),*H,T(3),K(4),P(3),*H,T(1),*H,K(4),P(4),K(4),P(5)]}[n]
    return S+big
D={('key',22):'a key that does nothing here (22)',('key',4):'Esc',('key',30):'Enter'}
def lab(e): return (D.get(e) if e[0]=='key' else None) or (('menu item %s'%e[1]) if e[0]=='pick' else ('tap on key %d'%(e[1]//53+1)) if e[0]=='tap' else 'typed '+str(e[1]))
def one(f,n,out,tag):
    src=open(f,encoding='utf-8').read(); ev=evs(n,src); p=go(f,ev)
    L=['Run of version %s in a PPL interpreter on a computer (not a calculator). Seconds are statements x 0.00017, an estimate for a G1.'%tag,'Stopped with an error: %s'%(p.err or 'no'),'']
    i=0; prev='start'
    for j,(w,s,c) in enumerate(p.screens):
        m=[t[1] for t in s if t[0]=='T' and 'orking' in t[1]]
        L.append('%5.1f s after [%s] -> %s'%(c*.00017,prev,w.replace('before ','screen shown, waiting; next event ') if w.startswith('before') else w[:150]))
        if not w.startswith('before'):
            pass
        prev=lab(ev[i]) if i<len(ev) and not w.startswith('MSGBOX') else 'message box'
        if not w.startswith('MSGBOX'): i+=1
    b=check(p,n); L+=['','Texts that run off the screen or lie on each other: %s'%(len(b) or 'none')]+b
    # typed list in the first plain number field
    open(out+f'/{tag}_run.txt','w').write('\n'.join(L)+'\n'); sheet(p,out+f'/{tag}_screens.png',4)
if __name__=='__main__':
    ps,a,b=sys.argv[1:4]; os.makedirs(R+ps,exist_ok=True); key={}
    names=sys.argv[4:] or NAMES
    for n in names:
        o=R+ps+'/'+n; os.makedirs(o,exist_ok=True); fl=random.SystemRandom().random()<.5; key[n]={'A':b if fl else a,'B':a if fl else b}
        for tag,k in key[n].items(): 
            shutil.copy(FN(k,n),o+f'/{tag}.txt'); one(FN(k,n),n,o,tag)
            others=[q for q in subprocess.run("ls /home/claude/hp-prime-statistics/{math-theory-claude/*Lab_Claude,programs/*,cipherlab/*_Claude}.txt",shell=True,capture_output=True,text=True,executable='/bin/bash').stdout.split() if ('TwinPrime' if n=='Twin' else n)+'Lab' not in q]
            r=subprocess.run(['python3','tools/fleet_names_v2.py',o+f'/{tag}.txt',*others],cwd='/home/claude/hp-prime-statistics',capture_output=True,text=True).stdout
            open(o+f'/{tag}_run.txt','a').write('\nRoutine names shared with other programs (tools/fleet_names_v2.py):\n'+('\n'.join(l for l in r.splitlines() if 'COLLISION' in l and tag+'.txt' in l) or 'none')+'\n')
    os.makedirs('/home/user/loop/keys',exist_ok=True); json.dump(key,open(f'/home/user/loop/keys/{ps}.json','w'))
