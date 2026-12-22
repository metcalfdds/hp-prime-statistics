from fixkit import *
S = Src('CollatzLab_Claude', 'e6c783d'); r = S.r; P = 'CL'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude\n', '''// Version 1.01, 22 Dec 2026, Roger D. Metcalf and Claude:
//   an opening page, a help page for every screen, and a sentence under each picture;
//   A Range of Numbers no longer calls every range with mean > median "skewed right"
//     (6 to 15 is skewed left), marks every number that shares the most steps, and is
//     much faster for a range that starts at 1; Esc stops it;
//   One Number works a path out once, not again after every key;
//   Cancel in a form keeps the numbers and the picture that were there.
// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude
''')
r('EXPORT CL_N:=27;', '// the names of the soft keys now on the screen\nLOCAL clKeys:={"","","","","",""};\n\nEXPORT CL_N:=27;')
S.cut('// CLBar: draws six touch keys', '// CLAskN: asks for a starting', WAIT % {'P': P, 'k': 'cl'} + hello(P, 'CollatzLab: the 3n + 1 Problem', [
 (30, 'k', 'Pick any whole number.  If it is even, halve it.  If it is'), (44, 'k', 'odd, multiply it by 3 and add 1.  Then do it again.'),
 (66, 'b', '6, 3, 10, 5, 16, 8, 4, 2, 1.  Does every number get to 1?'), (80, 'b', 'That is the Collatz conjecture.  It is easy to say, and'), (94, 'b', 'no one has been able to prove it.'),
 (116, 'k', 'No one has found a number that fails, either.  This Lab lets'), (130, 'k', 'you follow the paths and look for a pattern.'),
 (156, 'r', 'What to do: tap Start, then pick One Number.'), (170, 'r', 'On every screen, Help explains what you are looking at.'), (184, 'r', 'Menu brings you back to the list of screens.')], 'CollatzLab version 1.01') + guide(P, [
 ['One Number', 'What you see: the path of the number n, from left to right,', 'until it reaches 1. Up means a larger number.', '',
  'Red: the number was odd, so it became 3n + 1 (a climb).', 'Blue: it was even, so it became n / 2 (a fall).', 'The gray line is the height of the start. The red square', 'stands above the peak, the largest number of the path.', '',
  'New: another start, up to 1,000,000: the numbers then stay', 'exact on this calculator. n+1, or the left and right arrows:', 'the numbers next to it. Log: small numbers are drawn', 'larger, so that you can see them. List: the whole path.'],
 ['The List', 'What you see: every number of the path, in order. Step 0 is', 'the start, and the last step is 1.', '', 'Red numbers are odd: 3n + 1 comes next, and it is larger.',
  'Blue numbers are even: n / 2 comes next, and it is smaller.', '', 'What to do:', 'Prev and Next: turn the page. The arrow keys do the same.', 'Back: go back to the picture.', '', 'Try this: is there ever a red number right after a red one?', 'Why not? (3 times an odd number, plus 1, is even.)'],
 ['Step by Step', 'What you see: the number now, in large type, and what the', 'rule does with it. The picture shows the path so far.', '', 'What to do:', 'Next (or Enter): one step of the rule.', 'Run: let the Lab go on by itself. Stop: pause.',
  'Again: start over, once the path has reached 1.', 'New: another number to start with.', '', 'Before you tap Next, say what the next number will be.', '', 'From 1 the rule goes 1, 4, 2, 1 for ever, so we stop there.'],
 ['A Range of Numbers', 'What you see: how many steps each starting number needs to', 'reach 1.', 'Dots: one dot for each starting number, from left to', 'right. The higher the dot, the more steps. Red: the most.',
  'Hist: how many numbers need about so many steps.', '', 'The mean is the average. The median is the middle one: half', 'the numbers need no more steps than it. SD (standard', 'deviation, divisor n-1) says how spread out they are.', '',
  'New: another range, up to 100,000 and at most 300', 'numbers, one dot for each point across the picture.']]))
S.cut('// CLAskN: asks for a starting', '// ---------------------------------------------------------------\n// CLList', '''// CLAskN: asks for a starting number; returns 0 if cancelled. The field takes a real
// number only, and a wrong number is explained and asked for again.
CLAskN(titleTxt, oldN)
BEGIN
  LOCAL tmpN, okIn;
  tmpN:=oldN;
  REPEAT
    okIn:=INPUT({{tmpN,[0]}},titleTxt,{"n = "},{"A whole number from 1 to 1,000,000"},{27});
    IF okIn==0 THEN RETURN 0; END;
    IF tmpN<>IP(tmpN) OR tmpN<1 OR tmpN>1000000 THEN
      okIn:=2;
      MSGBOX("Please enter a whole number from 1 to 1,000,000.");
    END;
  UNTIL okIn==1;
  RETURN tmpN;
END;

''')
# ---- the list
r('as a numbered list, 32 values per page.', 'as a numbered list, 30 values per page.'); r('pgMax:=IP((SIZE(pathL)-1)/32)+1;', 'pgMax:=IP((SIZE(pathL)-1)/30)+1;'); r('FOR slot FROM 1 TO 32 DO', 'FOR slot FROM 1 TO 30 DO'); r('kk:=(pgNo-1)*32+slot;', 'kk:=(pgNo-1)*30+slot;')
r('IP((slot-1)/16)*158', 'IP((slot-1)/15)*158'); r('((slot-1) MOD 16)*12', '((slot-1) MOD 15)*12')
r('    CLBar({"Prev","Next","","","","Back"});\n    act:=CLWait();\n    IF act==104 THEN act:=6; END;', '    TEXTOUT_P("Red: odd, 3n + 1 comes next.  Blue: even, n / 2 comes next.",4,204,1,RGB(60,60,60));\n    CLBar({"Prev","Next","","","Help","Back"});\n    act:=CLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN CLGuide(2); END;')
# ---- one number
r('  startN:=CL_N;\n  useLog:=0;\n  act:=0;\n  WHILE act<>6 DO\n    pathL:=CLPath(startN);\n    nSteps:=SIZE(pathL)-1;\n    pkVal:=startN; pkAt:=0; oddN:=0;\n    FOR kk FROM 1 TO SIZE(pathL) DO\n      IF pathL(kk)>pkVal THEN pkVal:=pathL(kk); pkAt:=kk-1; END;\n      IF kk<SIZE(pathL) AND (pathL(kk) MOD 2)==1 THEN oddN:=oddN+1; END;\n    END;\n    CL_N:=startN;',
  '''  startN:=CL_N;
  useLog:=0;
  act:=0; newN:=1;
  WHILE act<>6 DO
    IF newN>0 THEN
      // a new number: work its path out, once
      pathL:=CLPath(startN);
      nSteps:=SIZE(pathL)-1;
      pkVal:=MAX(pathL); pkAt:=POS(pathL,pkVal)-1; oddN:=0;
      FOR kk FROM 1 TO nSteps DO
        IF (pathL(kk) MOD 2)==1 THEN oddN:=oddN+1; END;
      END;
    END;
    newN:=0;
    CL_N:=startN;''')
r('RECT_P(4,44,316,200,RGB(160,160,160),RGB(248,248,248));\n    IF nSteps==0', 'RECT_P(4,44,316,190,RGB(160,160,160),RGB(248,248,248));\n    IF nSteps==0')
r('// plot frame: x from 6 to 314, y from 46 (top) to 198 (bottom)', '// plot frame: x from 6 to 314, y from 46 (top) to 188 (bottom)')
for a in ('yStart:=198-LOG(startN)/lnPk*140;', 'yStart:=198-(startN-1)/lnPk*140;', 'ya:=198-LOG(pathL(kk))/lnPk*140;', 'yb:=198-LOG(pathL(kk+1))/lnPk*140;', 'ya:=198-(pathL(kk)-1)/lnPk*140;', 'yb:=198-(pathL(kk+1)-1)/lnPk*140;'): r(a, a.replace('198', '188').replace('140', '130'))
r('TEXTOUT_P(CLFmt(pkVal),8,47,1,RGB(90,90,90));', 'TEXTOUT_P(CLFmt(pkVal),IFTE(xa<100,200,8),47,1,RGB(90,90,90));')
r('IF useLog==1 THEN lnTxt:="log scale"; ELSE lnTxt:="linear scale"; END;\n    TEXTOUT_P("Red: 3n+1 (odd)  Blue: n/2 (even)  "+lnTxt,4,204,1,RGB(60,60,60));\n    IF useLog==1 THEN\n      CLBar({"New","n-1","n+1","Linear","List","Exit"});\n    ELSE\n      CLBar({"New","n-1","n+1","Log","List","Exit"});\n    END;',
  '''IF useLog==1 THEN lnTxt:="  (log scale)"; ELSE lnTxt:=""; END;
    TEXTOUT_P("Red: odd, up to 3n + 1.  Blue: even, down to n / 2."+lnTxt,4,193,1,RGB(60,60,60));
    TEXTOUT_P("Gray line: the start.  Red square: above the peak.",4,205,1,RGB(60,60,60));
    CLBar({"New","n+1",IFTE(useLog==1,"Linear","Log"),"List","Help","Menu"});''')
S.cut('    IF act==2 OR act==145 OR act==107 THEN startN:=MAX(1,startN-1); END;', '  END;\nEND;', '''    IF act==145 OR act==107 THEN newN:=MAX(1,startN-1); END;
    IF act==2 OR act==150 OR act==108 THEN newN:=MIN(1000000,startN+1); END;
    IF act==112 THEN newN:=MAX(1,startN-10); END;
    IF act==102 THEN newN:=MIN(1000000,startN+10); END;
    IF newN==startN THEN newN:=0; END;
    IF newN>0 THEN startN:=newN; END;
    IF act==3 THEN useLog:=1-useLog; END;
    IF act==4 THEN CLList(pathL); END;
    IF act==5 THEN CLGuide(1); END;
''')
r('      newN:=CLAskN("One Number",startN);\n      IF newN>0 THEN startN:=newN; END;\n', '      newN:=CLAskN("One Number",startN);\n')
# ---- step by step
r('CLBar({"Again","","","","","Exit"});', 'CLBar({"Again","New","","","Help","Menu"});'); r('CLBar({"","Stop","","","","Exit"});', 'CLBar({"","Stop","","","",""});'); r('CLBar({"Next","Run","","","","Exit"});', 'CLBar({"Next","Run","New","","Help","Menu"});')
r('''      IF act<>6 AND act<>2 THEN act:=1; END;
      IF act==2 AND curV<>1 THEN autoOn:=1; act:=1; REPEAT mseL:=MOUSE; UNTIL SIZE(mseL(1))==0; END;
''', '''      IF act==5 THEN CLGuide(3); END;
      IF act==130 OR act==108 THEN act:=1; END;
      IF (act==3 AND curV<>1) OR (act==2 AND curV==1) THEN
        // New: the old number stays when the form is cancelled
        kk:=CLAskN("Step by Step",startN);
        IF kk>0 THEN startN:=kk; curV:=kk; stepNo:=0; pathL:={kk}; pkVal:=kk; END;
        act:=0;
      END;
      IF act==2 THEN autoOn:=1; act:=1; REPEAT mseL:=MOUSE; UNTIL SIZE(mseL(1))==0; END;
      IF act<>1 AND act<>6 THEN act:=0; END;
''')
r('"Reached 1 after "+CLFmt(stepNo)+" steps."', '"Reached 1 after "+CLFmt(stepNo)+IFTE(stepNo==1," step."," steps.")')
# ---- a range
S.cut('// Screen 3: A Range of Numbers.', '  CL_Times:=timesL;', '''// CLCount: the steps to 1 for every number from lowN to highN, as a list; an empty list
// when Esc stops it.  An odd number and the halving after it are done as one turn.  When
// the range starts at 1, a path that falls below its start goes on as one already counted.
CLCount(lowN, highN)
BEGIN
  LOCAL kk, curV, nStep, stopV, outL;
  outL:={};
  FOR kk FROM lowN TO highN DO
    curV:=kk; nStep:=0;
    IF lowN==1 AND kk>1 THEN stopV:=kk-1; ELSE stopV:=1; END;
    WHILE curV>stopV DO
      IF (curV MOD 2)==0 THEN curV:=curV/2; nStep:=nStep+1; ELSE curV:=(3*curV+1)/2; nStep:=nStep+2; END;
    END;
    IF curV>1 THEN nStep:=nStep+outL(curV); END;
    outL(kk-lowN+1):=nStep;
    IF (kk MOD 10)==0 THEN IF GETKEY==4 THEN RETURN {}; END; END;
  END;
  RETURN outL;
END;

// ---------------------------------------------------------------
// Screen 3: A Range of Numbers.  Counts the steps to reach 1 for every
// starting number in a range, then shows them as dots or a histogram.
CLRange()
BEGIN
  LOCAL lowN, highN, okIn, cntN, timesL, kk;
  LOCAL sumS, sumSq, meanS, sdS, newLow, newHigh, nMost;
  LOCAL medS, sortL, maxS, maxAt, minS, act;
  LOCAL nBins, binW, binCnt, bigCnt, xa, ya;
  LOCAL barW, useHist, tailTxt;
  lowN:=0; highN:=0; newLow:=1; newHigh:=300;
  useHist:=0;
  act:=3;
  WHILE act==3 DO
  REPEAT
    okIn:=INPUT({{newLow,[0]},{newHigh,[0]}},"A Range of Numbers",{"From: ","To: "},{"Smallest starting number, 1 to 100,000","Largest, up to 100,000; at most 300 numbers in all"},{1,300});
    IF okIn==0 AND lowN==0 THEN RETURN 0; END;
    IF okIn<>0 THEN
      IF newLow<>IP(newLow) OR newHigh<>IP(newHigh) OR newLow<1 OR newHigh>100000 OR newHigh<newLow OR newHigh-newLow+1>300 THEN
        okIn:=2;
        MSGBOX("Use whole numbers from 1 to 100,000, at most 300 numbers in all, with From no larger than To.");
      END;
    END;
  UNTIL okIn<2;
  IF okIn==0 THEN newLow:=lowN; newHigh:=highN; END;   // cancelled: the range that was there
  IF newLow<>lowN OR newHigh<>highN THEN
  lowN:=newLow; highN:=newHigh;
  cntN:=highN-lowN+1;

  CLTitle("CollatzLab_Claude: A Range of Numbers");
  TEXTOUT_P("Working: following "+CLFmt(cntN)+IFTE(cntN==1," path"," paths")+" down to 1 ...",8,100,2,RGB(0,0,0));
  TEXTOUT_P("About "+CLFmt(MAX(1,ROUND(IFTE(lowN==1,cntN*0.007,cntN*0.0105*LOG(highN)),0)))+" s on a G1, less on a G2.  Esc stops.",8,122,1,RGB(110,110,110));
  timesL:=CLCount(lowN,highN);
  IF SIZE(timesL)==0 THEN RETURN 0; END;
  sumS:=0; sumSq:=0; maxS:=MAX(timesL); minS:=MIN(timesL);
  maxAt:=lowN+POS(timesL,maxS)-1; nMost:=0;
  FOR kk FROM 1 TO cntN DO
    sumS:=sumS+timesL(kk);
    sumSq:=sumSq+timesL(kk)*timesL(kk);
    IF timesL(kk)==maxS THEN nMost:=nMost+1; END;
  END;
''')
r('  IF meanS>medS THEN\n    tailTxt:="Mean > median: skewed right.";\n  ELSE\n    tailTxt:="Mean <= median here.";\n  END;', '  IF meanS>medS THEN tailTxt:="The mean is above the median."; END;\n  IF meanS<medS THEN tailTxt:="The mean is below the median."; END;\n  IF meanS==medS THEN tailTxt:="The mean equals the median."; END;')
r('  useHist:=0;\n  act:=0;\n  WHILE act<>6 DO\n    CLTitle("CollatzLab_Claude: A Range', '  END;\n  act:=0;\n  WHILE act<>6 AND act<>3 DO\n    CLTitle("CollatzLab_Claude: A Range')
r('+"  SD "+CLFmt1(sdS),4,20,1', '+IFTE(cntN>1,"  SD "+CLFmt1(sdS),""),4,20,1')
r('"Most steps: "+CLFmt(maxS)+" at n = "+CLFmt(maxAt)+"   Fewest: "+CLFmt(minS)', '"Most steps: "+CLFmt(maxS)+IFTE(nMost==1," at n = "," first at n = ")+CLFmt(maxAt)+"   Fewest: "+CLFmt(minS)')
r('IF lowN+kk-1==maxAt THEN', 'IF timesL(kk)==maxS THEN')
r('RECT_P(4,44,316,200,RGB(160,160,160),RGB(248,248,248));\n    IF useHist==0', 'RECT_P(4,44,316,190,RGB(160,160,160),RGB(248,248,248));\n    IF useHist==0')
r('ya:=IP(196-timesL(kk)/MAX(maxS,1)*146);', 'ya:=IP(186-timesL(kk)/MAX(maxS,1)*126);'); r('ya:=IP(196-binCnt(kk)/bigCnt*140);', 'ya:=IP(186-binCnt(kk)/bigCnt*126);'); r('RECT_P(xa,ya,xa+barW-2,196,', 'RECT_P(xa,ya,xa+barW-2,186,')
r('+".  Up: steps.",4,204,1,RGB(60,60,60));', '+".  Up: steps.",4,193,1,RGB(60,60,60));\n      TEXTOUT_P("Each dot is one number.  Neighbors can need very different steps.",4,205,1,RGB(26,61,110));')
r('+" per bar).  Up: count.",4,204,1,RGB(60,60,60));', '+" per bar).  Up: count.",4,193,1,RGB(60,60,60));\n      TEXTOUT_P("A tall bar: many of the numbers need about that many steps.",4,205,1,RGB(26,61,110));')
r('"Tallest bar: "+CLFmt(bigCnt)+" numbers.  "+tailTxt', '"Tallest bar: "+CLFmt(bigCnt)+IFTE(bigCnt==1," number.  "," numbers.  ")+tailTxt')
r('    CLBar({"Dots","Hist","New","","","Exit"});\n    act:=CLWait();\n    IF act==104 THEN act:=6; END;', '    CLBar({"Dots","Hist","New","","Help","Menu"});\n    act:=CLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN CLGuide(4); END;')
r('    IF act==3 THEN\n      CLRange();\n      act:=6;\n    END;\n  END;\n', '  END;\n  END;\n')
i = S.t.index('  WHILE act==3 DO\n  REPEAT\n') + 17; j = S.t.index('  END;\n  RETURN 0;\nEND;\n\n// ---------------------------------------------------------------\n// Screen 4: About')
ls = S.t[i:j].split('\n'); out = []; deep = 2
k1 = next(n for n, l in enumerate(ls) if l.startswith('  IF newLow<>lowN')); k2 = next(n for n, l in enumerate(ls) if l == '  END;' and ls[n + 1] == '  act:=0;')
S.t = S.t[:i] + '\n'.join(('  ' + ('  ' if k1 < n < k2 else '') + l) if l.strip() else l for n, l in enumerate(ls)) + S.t[j:]
# ---- about
r('"The histogram is skewed to the right, and",', '"The histogram has a long right tail, and",')
r('CLBar({"Back","Next","","","","Exit"});', 'CLBar({"Back","Next","","","","Menu"});')
r('  LOCAL pickNo;\n  pickNo:=1;', '  LOCAL pickNo;\n' + SET + '  // a start changed from Home to something the Lab cannot follow gives way to 27\n  IF TYPE(CL_N)<>0 THEN CL_N:=27; END;\n  IF CL_N<1 OR CL_N>1000000 OR CL_N<>IP(CL_N) THEN CL_N:=27; END;\n  CLHello();\n  pickNo:=1;')
r('"About the Conjecture","Exit");', '"About the Conjecture","Quit");')
finish(S)
META = dict(ver='1.01', new=[
 'It opens with a page that says what the Lab is for and what to do first. Every screen has a Help key and a Menu key, and two lines under each picture say what it shows.',
 'A Range of Numbers said "Mean > median: skewed right" for every range whose mean is above its median. For 6 to 15 the counts are skewed left. It now says only which of the two is larger. When several numbers share the most steps, all of them are red and the page says "first at n =".',
 'A Range of Numbers starting at 1 uses the paths already counted: 1 to 300 takes about 2 s on a G1 (11 s before). Any other range says about how long it takes, and Esc stops it.',
 'One Number works a path out once. It did so again after every key, 1.6 s each time for 837,799. Its keys are New, n+1, Log, List, Help, Menu; the number before is on the minus and Left keys.',
 'Step by Step: only Next, Enter and Right take a step; New asks for another number. The list has 30 values a page and says what its two colors mean.',
 'Cancel in a form keeps the numbers and the picture that were there.'],
 fixed=[('Every range with a mean above its median was called skewed right; 6 to 15 is skewed left', 'A rule of thumb was written as a rule'),
  ('When several numbers share the most steps, only the first was marked and nothing said so', 'The search kept the first one'),
  ('New and then Cancel lost the results of an 11-second count', 'Cancel went back to the menu')],
 steps=['One Number: New, 837799. Then Log, List (Next to the last page), Back. Each picture comes at once after the first.', 'One Number: 27, then the left and right arrow keys.', 'Step by Step: 27, Run, Stop, New, Cancel: the path is still there.',
  'A Range of Numbers: 1 to 300; write down the seconds (about 2 expected on a G1). Hist. New, Cancel: the picture stays. New, 6 to 15: "The mean is above the median."', 'New, 99701 to 100000: write down the seconds, then again with Esc.'], choices=[], limits='')
