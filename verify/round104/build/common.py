import re
S='/home/user/loop/stage/'
def rd(n,k): return open(f'{S}{k}/{n}Lab_Claude.txt',encoding='utf-8').read()
def wr(n,k,t): open(f'{S}{k}/{n}Lab_Claude.txt','w',encoding='utf-8').write(t)
class T:
    def __init__(s,t): s.t=t
    def r(s,a,b,n=1):
        c=s.t.count(a)
        if c!=n: raise SystemExit('expected %d, found %d: %s'%(n,c,a[:160]))
        s.t=s.t.replace(a,b); return s
    def within(s,start,end,a,b,n=1):
        i=s.t.index(start); j=s.t.index(end,i); seg=s.t[i:j]; c=seg.count(a)
        if c!=n: raise SystemExit('in %s expected %d, found %d: %s'%(start,n,c,a[:160]))
        s.t=s.t[:i]+seg.replace(a,b)+s.t[j:]; return s
    def func(s,name,new):
        "replace a whole routine, from its head line to its END; at the margin"
        m=re.search(r'(?m)^(EXPORT )?'+re.escape(name)+r'\([^)]*\)\s*\nBEGIN\n.*?^END;\n',s.t,re.S)
        if not m: raise SystemExit('no routine '+name)
        s.t=s.t[:m.start()]+new.strip('\n')+'\n'+s.t[m.end():]; return s
    def before(s,mark,new):
        return s.r(mark,new.strip('\n')+'\n\n'+mark)
def hello(P,name,ver,lines,what=''):
    L=''.join('  TEXTOUT_P(%s,10,%d,1,%s);\n'%(json_s(t),y,c) for t,y,c in lines)
    return f'''// {P}Hello: the opening page. It says what the Lab is for and what to do first.
{P}Hello()
BEGIN
  LOCAL act;
  {P}Title("{name}");
{L}  {P}Bar({{"","","","","","Start"}});
  REPEAT act:={P}Wait(); UNTIL act==6 OR act==104 OR act==130;
END;'''
def json_s(t):
    assert '"' not in t,t
    return '"'+t+'"'
def helps(P,pages):
    out=[]
    for title,ls in pages:
        assert len(ls)<=12,(title,len(ls))
        out.append('   {'+',\n    '.join([json_s(title)]+[json_s(l) for l in ls])+'}')
    return f'''// {P}Guide: the help page of one screen, one tap away from it (the Help key).
{P}Guide(pgNo)
BEGIN
  LOCAL pagesL, oneP, kk, act;
  pagesL:={{
'''+',\n'.join(out)+f'''
  }};
  oneP:=pagesL(pgNo);
  {P}Title("Help: "+oneP(1));
  FOR kk FROM 2 TO SIZE(oneP) DO
    TEXTOUT_P(oneP(kk),6,24+(kk-2)*16,1,RGB(0,0,0));
  END;
  {P}Bar({{"","","","","","Back"}});
  REPEAT act:={P}Wait(); UNTIL act==6 OR act==104 OR act==130;
END;'''

def askw(P):
    return f'''// {P}AskW: asks for one whole number from lowV to highV; returns 0 if cancelled.
// The field takes a real number only, and a number out of range is explained
// and asked for again.
{P}AskW(titleTxt, labT, lowV, highV, oldN, resetN)
BEGIN
  LOCAL tmpN, okIn, askT, goodN;
  askT:="whole number from "+{P}Fmt(lowV)+" to "+{P}Fmt(highV);
  tmpN:=oldN;
  REPEAT
    goodN:=1;
    okIn:=INPUT({{{{tmpN,[0]}}}},titleTxt,{{labT}},{{"A "+askT}},{{resetN}});
    IF okIn==0 THEN RETURN 0; END;
    IF tmpN<>IP(tmpN) OR tmpN<lowV OR tmpN>highV THEN
      goodN:=0;
      MSGBOX("Please enter a "+askT+".");
      tmpN:=oldN;
    END;
  UNTIL goodN==1;
  RETURN tmpN;
END;'''
def wait_fix(t,P):
    "a key left over from a menu or a form can no longer answer the next screen"
    t.within(P+'Wait()','RETURN got;','''  got:=0;
  // first wait until any finger still on the screen is lifted
  REPEAT
    mseL:=MOUSE;
  UNTIL SIZE(mseL(1))==0;
''','''  got:=0;
  // first empty any key left over from a menu or a form, and wait until a
  // finger still on the screen is lifted (one second at most)
  stopAt:=TICKS+1000;
  REPEAT
    kc:=GETKEY;
    mseL:=MOUSE;
  UNTIL (kc<0 AND SIZE(mseL(1))==0) OR TICKS>stopAt;
''')
    t.within(P+'Wait()','RETURN got;','tapX, tapY, got;','tapX, tapY, got, stopAt;')
