from common import *
import re
def errors(k0,k1):
    s=rd('PerfectNumber',k0)
    # PvsNPLab owns PNFmt, PNTitle, PNBar, PNWait and PNAbout too: this Lab's routines become PNL...
    names=sorted(set(re.findall(r'(?m)^(PN[A-Z]\w*)\(',s)),key=len,reverse=True)
    for n in names: s=re.sub(r'\b'+n+r'\b','PNL'+n[2:],s)
    t=T(s); wait_fix(t,'PNL')
    t.func('PNLAskN',askw('PNL').split('\n',3)[3]+'''

// PNLAskN: asks for N for Classify and Amicable Pairs; 0 if cancelled.
PNLAskN(titleTxt, oldN)
BEGIN
  RETURN PNLAskW(titleTxt,"N = ",10,10000,oldN,10000);
END;''')
    t.r('// PNLAskN: asks for N for Classify and Amicable Pairs; 0 if cancelled.\nPNLAskW','\n'.join(askw('PNL').split('\n')[:3])+'\nPNLAskW')
    t.r('''      tmpN:=nVal;
      okIn:=INPUT(tmpN,"One Number","n = ","A whole number from 1 to 100,000,000",28);
      IF okIn==1 THEN
        IF tmpN<>IP(tmpN) OR tmpN<1 OR tmpN>100000000 THEN
          MSGBOX("Please enter a whole number from 1 to 100,000,000.");
        ELSE
          nVal:=tmpN; pgNo:=1;
        END;
      END;''','''      tmpN:=PNLAskW("One Number","n = ",1,100000000,nVal,28);
      IF tmpN>0 THEN nVal:=tmpN; pgNo:=1; END;''')
    t.r('''      tmpN:=startN;
      okIn:=INPUT(tmpN,"Aliquot Chain","Start = ","A whole number from 2 to 1,000,000",12496);
      IF okIn==1 THEN
        IF tmpN<>IP(tmpN) OR tmpN<2 OR tmpN>1000000 THEN
          MSGBOX("Please enter a whole number from 2 to 1,000,000.");
        ELSE
          startN:=tmpN;
        END;
      END;''','''      tmpN:=PNLAskW("Aliquot Chain","Start = ",2,1000000,startN,12496);
      IF tmpN>0 THEN startN:=tmpN; END;''')
    t.r('nVal, act, okIn, tmpN,','nVal, act, tmpN,'); t.r('startN, act, okIn, tmpN,','startN, act, tmpN,')
    wr('PerfectNumber',k1,t.t)
if __name__=='__main__': errors(0,1)
