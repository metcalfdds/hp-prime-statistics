"""fix_StudRange.py: StudRange beta ver02 -> beta ver03 (round 105, 22 Dec 2026), by exact, counted replacements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B
b = B('programs/StudRange_beta_ver02.txt', 'programs/StudRange_beta_ver03.txt')
b.r('// STUDRANGE - beta ver02\n', '// STUDRANGE - beta ver03\n')
b.r('// beta ver02 (13 Dec 2026): Round 81:', '''// beta ver03 (22 Dec 2026): Round 105: SEVEN FAULTS FOUND BY READING.  No formula changed, and no p, q crit or HSD.
//   - THE PLOT takes q obs from 0 to 60, not 100: its window ends at 60, so a typed 100 became 60.000 without a
//     word, with the p of 60.  (P-value from q still takes 0 to 100.)
//   - CRITICAL VALUE: "(matches Harter 1959 tables)" stood under every answer, also under "q crit may be off by a
//     few %" and for k, df and alpha that no table has.  It says "(method checked: Harter 1959 tables)", and is
//     left out where the page warns.
//   - THE PPL ENGINE'S WARNING also comes for more than 40 means and alpha below 0.05, on this page and on Tukey
//     HSD: at k = 100, df = 3, alpha = 0.01 the page gave 26.1014 for a true 25.9860 with no word.  A sweep on a
//     PC found at most 0.7 % there, and at most 0.2 % for k = 20 to 40.
//   - TUKEY HSD refuses a negative df (it was taken as "auto").
//   - THE YARDSTICK for more than six groups: its form is titled "First 6 of 8 group means".
//   - THE PLOT'S PPL ENGINE takes a minute or more: Esc stops it now, and the plot goes back to the k and df it had
//     (or to the menu, when it had none).
//   - HOME'S K is no longer a counter (three MAKELISTs wrote it), as Home's X was cured in beta 15d.
// beta ver02 (13 Dec 2026): Round 81:''')
# ---- 1. the plot's q obs
b.r('''      "Observed q, 0 to 100 (0 = none)"})==0''', '''      "Observed q, 0 to 60 (0 = none)"})==0''')
b.r('''  IF qo<0 OR qo>100 THEN MSGBOX("q obs must be from 0 to 100 (0 = none)."); RETURN 0; END;
''', '''  // beta ver03: at most 60, where the plot's window ends (sr_Cache); a
  // typed 100 was changed to 60.000 without a word
  IF qo<0 OR qo>60 THEN MSGBOX("q obs must be from 0 to 60 (0 = none): the plot ends at 60."); RETURN 0; END;
''')
# ---- 2. and 3. the critical value page and the HSD page
b.r('''  IF srEng==2 AND ta<0.005 THEN
    crL:={crH,
     "",
     "q crit = "+sr_Cm(sr_FmtF(qc,4)),
     "PPL fallback at α < 0.005:",
     "q crit may be off by a few %",
     "Reject H0 for a pair if q ≥ q crit",
     "(matches Harter 1959 tables)",
     "Stored in EP_QCRIT"};
  ELSE''', '''  // beta ver03: also for more than 40 means below alpha = 0.05 (at most
  // 0.7 % off in a sweep on a PC: k 87, df 3, alpha 0.01)
  crW:="PPL fallback at α < 0.005:";
  crP:="q crit may be off by a few %";
  IF ta>=0.005 THEN crW:="PPL fallback at k > 40:"; crP:="q crit may be off by up to 1 %"; END;
  IF srEng==2 AND (ta<0.005 OR (tk>40 AND ta<0.05)) THEN
    crL:={crH,
     "",
     "q crit = "+sr_Cm(sr_FmtF(qc,4)),
     crW,
     crP,
     "Reject H0 for a pair if q ≥ q crit",
     "",
     "Stored in EP_QCRIT"};
  ELSE''')
b.r('''     "(matches Harter 1959 tables)",
     "",
''', '''     "(method checked: Harter 1959 tables)",
     "",
''')
b.r('  LOCAL ta,tk,tv,qc,crH,crL;', '  LOCAL ta,tk,tv,qc,crH,crL;\n  LOCAL crW,crP;')
b.r('  LOCAL qc,hsd,xb,hk,hdH,hdL;', '  LOCAL qc,hsd,xb,hk,hdH,hdL;\n  LOCAL hdW,hdP;')
b.r('''  IF srEng==2 AND ta<0.005 THEN
    hdL:={hdH,''', '''  // beta ver03: also for more than 40 means below alpha = 0.05
  hdW:="PPL fallback at α < 0.005:";
  hdP:="q crit, HSD may be off a few %";
  IF ta>=0.005 THEN hdW:="PPL fallback at k > 40:"; hdP:="q crit, HSD may be off by up to 1 %"; END;
  IF srEng==2 AND (ta<0.005 OR (tk>40 AND ta<0.05)) THEN
    hdL:={hdH,''')
b.r('''     "PPL fallback at α < 0.005:",
     "q crit, HSD may be off a few %",
''', '''     hdW,
     hdP,
''')
# ---- 4. a negative df on the HSD form
b.r('''  IF tvo>1000 THEN MSGBOX("df must be from 1 to 1,000, or 0 for auto: k(m-1).")''', '''  // beta ver03: a negative df is refused too (it was taken as auto)
  IF tvo<0 OR (tvo>0 AND tvo<1) OR tvo>1000 THEN MSGBOX("df must be from 1 to 1,000, or 0 for auto: k(m-1).")''')
# ---- 5. the yardstick's form
b.r('''{ymE,[0]},{ymF,[0]}},"Group means",''', '''{ymE,[0]},{ymF,[0]}},IFTE(ydK>6,"First 6 of "+STRING(ydK,2,0)+" group means","Group means"),''')
# ---- 6. Esc stops the PPL engine's plot
b.r('''  nn:=64; qmax:=6;
''', '''  // beta ver03: Esc stops this (a minute or more); -1 tells sr_PlotMode
  sr_Drain();
  TEXTOUT_P("a minute or more; Esc = stop",G0,50,140,2,RGB(30,144,255));
  nn:=64; qmax:=6;
''')
b.r('''  WHILE sr_SRCDF(qmax,cbK,cbV,nsp)<0.998 AND qmax<40 DO
''', '''  WHILE sr_SRCDF(qmax,cbK,cbV,nsp)<0.998 AND qmax<40 DO
    IF GETKEY==4 THEN RETURN -1; END;
''')
b.r('''  FOR pmJ FROM 1 TO nn DO
    cdf(pmJ+1):=sr_SRCDF''', '''  FOR pmJ FROM 1 TO nn DO
    IF GETKEY==4 THEN RETURN -1; END;
    cdf(pmJ+1):=sr_SRCDF''')
b.r('''  LOCAL pmWT;              // beta 15b: how long the last WAIT(-1) took (ms)
''', '''  LOCAL pmWT;              // beta 15b: how long the last WAIT(-1) took (ms)
  LOCAL pmBk,pmEn;         // beta ver03: {k, df, engine} of the curve on the screen; the engine before the plot
  pmBk:={}; pmEn:=srEng;
''')
b.r('''      tv:=sr_Cache(tk,tv,qo);
      cdf:=EP_SRCDF; pdf:=EP_SRPDF;
''', '''      pmOK:=sr_Cache(tk,tv,qo);
      IF pmOK<0 THEN
        // beta ver03: Esc stopped it: back to the curve that was there, or
        // to the menu when there was none
        IF SIZE(pmBk)==0 THEN
          srEng:=pmEn; SR_ENGINE:=IFTE(pmEn==1,"Python",IFTE(pmEn==2,"PPL","none"));
          sr_Drain(); RETURN 0;
        END;
        tk:=pmBk(1); pmOK:=pmBk(2);
        srEng:=pmBk(3); SR_ENGINE:=IFTE(srEng==1,"Python","PPL");
        EP_SRCDF:=cdf; EP_SRPDF:=pdf; srQmax:=qmax; pmSGo:=0;
      END;
      tv:=pmOK; pmBk:={tk,tv,srEng};
      cdf:=EP_SRCDF; pdf:=EP_SRPDF;
''')
# ---- 7. Home's K
b.r('''  EP_SRCDF:=MAKELIST(-1,K,1,65,1);
  EP_SRPDF:=MAKELIST(-1,K,1,65,1);
''', '''  // beta ver03: LOCAL counters here and below, not Home's K (see sr_BuildZ)
  EP_SRCDF:=MAKELIST(-1,cbI,1,65,1);
  EP_SRPDF:=MAKELIST(-1,cbI,1,65,1);
''')
b.r('  LOCAL c2C;\n  EP_SRCD2:=MAKELIST(-1,K,1,65,1);', '  LOCAL c2C,c2I;\n  EP_SRCD2:=MAKELIST(-1,c2I,1,65,1);')
b.r('  EP_SRSIM:=MAKELIST(-1,K,1,45,1);', '  EP_SRSIM:=MAKELIST(-1,smI,1,45,1);')
b.r('  LOCAL smN,smV,smOK,smTc,smP1,smP2;\n', '  LOCAL smN,smV,smOK,smTc,smP1,smP2;\n  LOCAL smI;\n')
b.write()
