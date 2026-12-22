# the shared parts every Lab gets: header, soft keys by DRAWMENU, a wait that ignores left-over and dead keys, typed fields, sources page
from common import *
import re
HEAD='''#pragma mode( separator(.,;) integer(h32) )
'''
LIC='''//
// Author: Roger D. Metcalf, 2026.
// Written with AI assistance: the concept, direction and decisions are
// Roger D. Metcalf's; the code, drafting and source-checking were done with
// Claude (Anthropic), December 2026.
//
// FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with the file and
//   credit the author if you pass it on.  Not for sale or commercial
//   redistribution.  Provided as is, with no warranty: check any result you
//   intend to rely on.
// DISCLAIMER: a teaching and demonstration aid.  Not validated for forensic,
//   clinical or legal use; do not rely on its results for legal purposes.
//
'''
def setver(t,ver,news,oldline):
    "news: list of comment lines on what changed"
    L=['// Version %s, 21 Dec 2026, Roger D. Metcalf and Claude:'%ver]+['//   '+n for n in news]
    t.r(oldline,'\n'.join(L)+'\n'+oldline)
    i=t.t.index('//\n// Run it from Home'); t.t=HEAD+t.t[:i]+LIC.rstrip('\n')[:-2].rstrip('\n')+'\n'+t.t[i:]
def rename(s,a,b):
    names=sorted(set(re.findall(r'(?m)^(%s[A-Z]\w*)\('%a,s)),key=len,reverse=True)
    for n in names: s=re.sub(r'\b'+n+r'\b',b+n[len(a):],s)
    return s
def keys_lib(t,P):
    k=P.lower()+'Keys'
    t.t=re.sub(r'(?m)^EXPORT (\w+):=','LOCAL %s:={};\nEXPORT \\1:='%k,t.t,count=1)
    t.t=t.t.replace('LOCAL %s:={};\n'%k,'// the names of the soft keys now on the screen\nLOCAL %s:={"","","","","",""};\n\n'%k,1)
    i=t.t.index('// %sBar: '%P); j=re.compile(r'(?m)^END;\n').search(t.t,t.t.index(P+'Wait()\nBEGIN',i)).end()
    t.t=t.t[:i]+f'''// {P}Bar: the six soft keys.  keyNames is a list of six names; an empty
// name leaves a key blank.
{P}Bar(keyNames)
BEGIN
  {k}:=keyNames;
  DRAWMENU(keyNames);
END;

// {P}Wait: waits for a tap on a named soft key, or for a key that means
// something: Esc, Enter, the arrows, minus, or plus.  Any other key or tap is
// ignored, so a stray one changes nothing.  Returns 1 to 6 for the soft keys,
// or 100 + key number (Esc 104, Enter 130, Up 102, Left 107, Right 108,
// Down 112, minus 145, plus 150).
{P}Wait()
BEGIN
  LOCAL kc, mseL, tapPt, slotN, got, held, stopAt;
  // empty any key left over from a menu or a form (one second at most)
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
  // a finger already on the screen does not count until it has been lifted
  held:=1;
  got:=0;
  WHILE got==0 DO
    kc:=GETKEY;
    IF kc>=0 THEN
      IF POS({{2,4,7,8,12,30,45,50}},kc)>0 THEN got:=100+kc; END;
    END;
    mseL:=MOUSE;
    tapPt:=mseL(1);
    IF SIZE(tapPt)==0 THEN
      held:=0;
    ELSE
      IF held==0 AND SIZE(tapPt)>1 THEN
        held:=1;
        IF tapPt(2)>=218 THEN
          slotN:=MAX(1,MIN(6,IP(tapPt(1)/53.3)+1));
          IF {k}(slotN)<>"" THEN got:=slotN; END;
        END;
      END;
    END;
  END;
  RETURN got;
END;
'''+t.t[j:]
def about(t,P,src,nold):
    "Menu key, a Sources page, and a page count that cannot go wrong"
    s=t.t; i=s.index('\n%sAbout()\nBEGIN'%P); 
    j=s.index('\n  };\n',i)
    page='   {"Sources",\n    '+',\n    '.join(json_s(l) for l in src)+'}'
    assert len(src)<=11,len(src)
    s=s[:j]+',\n'+page+s[j:]; t.t=s
def base(t,P,main,ret):
    i=t.t.index('EXPORT '+main+'()\nBEGIN\n'); j=t.t.index(';\n',i)+2
    t.t=t.t[:j]+'  HSeparator:=0; HFormat:=0; HAngle:=0; Entry:=0;   // the four Home settings the book uses, left on\n'+t.t[j:]
def nonzero(P): return f'''// {P}NonZero: the part of a sorted list after its zeros ({{}} when all are 0).
{P}NonZero(sortL)
BEGIN
  LOCAL i1, i2, ixM;
  i2:=SIZE(sortL);
  IF i2==0 THEN RETURN {{}}; END;
  IF sortL(i2)==0 THEN RETURN {{}}; END;
  i1:=0;
  WHILE i2-i1>1 DO
    ixM:=IP((i1+i2)/2);
    IF sortL(ixM)>0 THEN i2:=ixM; ELSE i1:=ixM; END;
  END;
  RETURN SUB(sortL,i2,SIZE(sortL));
END;'''
def primelist(P): return nonzero(P)+f'''

// {P}Primes: every prime from 2 up to highV (7 or more), in order, by a sieve of the odd
// numbers in blocks of 4,725.  4,725 is a multiple of 3 x 5 x 7, so the
// multiples of 3, 5, and 7 fall in the same places in every block: they are
// crossed out once and the pattern is used again.
{P}Primes(highV)
BEGIN
  LOCAL baseL, outL, oddL, patL, flagL, lowO, nIn, kk;
  LOCAL pp, mm, ix, tmpL;
  // the primes from 11 up to the square root of highV, by trial division
  baseL:={{}};
  FOR pp FROM 11 TO IP(SQRT(highV)) STEP 2 DO
    mm:=1;
    FOR kk FROM 3 TO IP(SQRT(pp)) STEP 2 DO
      IF (pp MOD kk)==0 THEN mm:=0; BREAK; END;
    END;
    IF mm==1 THEN baseL(SIZE(baseL)+1):=pp; END;
  END;
  // item k of a block stands for the odd number lowO + oddL(k)
  oddL:=MAKELIST(2*kk-2,kk,1,4725,1);
  patL:=MAKELIST(1,kk,1,4725,1);
  FOR ix FROM 1 TO 4725 STEP 3 DO patL(ix):=0; END;
  FOR ix FROM 2 TO 4725 STEP 5 DO patL(ix):=0; END;
  FOR ix FROM 3 TO 4725 STEP 7 DO patL(ix):=0; END;
  outL:={{2,3,5,7}};
  lowO:=3;
  WHILE lowO<=highV DO
    nIn:=MIN(4725,IP((highV-lowO)/2)+1);
    flagL:=patL;
    FOR kk FROM 1 TO SIZE(baseL) DO
      pp:=baseL(kk);
      mm:=MAX(pp,CEILING(lowO/pp))*pp;
      IF (mm MOD 2)==0 THEN mm:=mm+pp; END;
      FOR ix FROM (mm-lowO)/2+1 TO nIn STEP pp DO flagL(ix):=0; END;
    END;
    // flag times number is the prime itself or 0; sorting puts the zeros first
    tmpL:={P}NonZero(SORT(SUB(flagL*(oddL+lowO),1,nIn)));
    IF SIZE(tmpL)>0 THEN outL:=CONCAT(outL,tmpL); END;
    lowO:=lowO+9450;
  END;
  RETURN outL;
END;'''
