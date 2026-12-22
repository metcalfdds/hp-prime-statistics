from fixkit import *
S = Src('PiDigitsLab_Claude', 'e6c783d'); r = S.r; P = 'PD'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say', '''// Version 1.02, 22 Dec 2026, Roger D. Metcalf and Claude:
//   Compare All Six marks each p-value that rests on too few digits, says "fails pairs" about
//     the poor generator only when the table shows it, is quicker, keeps its table, and can test new RANDINT digits;
//   the chi-square screens warn about too few digits on every view, not on Test alone;
//   Random Walk says whether the end is an unusual one for random digits, and is drawn once;
//   an opening page, and a help page for every screen.
// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say''')
r('EXPORT PD_Src:=1;', '// the names of the soft keys now on the screen\nLOCAL pdKeys:={"","","","","",""};\n// the table of Compare All Six, the smallest expected counts, and the digits used\nLOCAL pdTab:=0;\nLOCAL pdLow:=0;\nLOCAL pdTabN:=0;\n\nEXPORT PD_Src:=1;')
S.cut('// PDBar: draws six touch keys', '// PDBusy: a "Working"', WAIT % {'P': P, 'k': 'pd'} + hello(P, 'PiDigitsLab: Are the Digits of Pi Random?', [
 (30, 'k', 'Pi = 3.14159265...  Its digits never end and never repeat.'), (44, 'k', 'Do they look like digits picked at random?'),
 (66, 'b', 'Five tests look for a pattern: single digits, pairs, hands'), (80, 'b', 'of five, runs of high and low digits, and gaps.'),
 (102, 'k', 'Try them on pi, on e, on the square root of 2, and on digits'), (116, 'k', 'that only look random: 22/7 and a poor generator.'),
 (138, 'k', 'A test can find a pattern.  It cannot prove there is none.'),
 (160, 'r', 'What to do: tap Start, then pick Digit Frequency.'), (174, 'r', 'On each screen, Help explains what you are looking at.'), (188, 'r', 'Menu brings you back to the list of screens.')], 'PiDigitsLab version 1.02') + guide(P, [
 ['Digit Frequency', 'If the digits are random, each digit 0 to 9 should make up', 'about 10% of them.', '', 'Chart: a blue bar is how often a digit came up. A red mark', 'is the 10% expected. Bars near the marks: a fit.',
  "Table: the same in numbers, and each digit's part of", 'chi-square.', 'Test: the hypothesis test written out. Tap Terms there to', 'see what each word means.', '', 'Use at least 50 digits, so that 5 or more of each are expected.'],
 ['Pairs Test', 'The digits are cut into pairs: 14 15 92 65 ...  There are 100', 'pairs, 00 to 99, and each should make up about 1%.', '', 'Chart: the row is the first digit and the column the second.', 'Red: more of that pair than expected. Blue: fewer.', 'The darker the square, the farther off. SD here means the',
  'square root of the expected count.', 'Table: the ten pairs that add the most to chi-square.', '', 'Use at least 1,000 digits, so that 5 or more of each pair', 'are expected.'],
 ['Poker Test', 'The digits are cut into hands of five, like cards.', 'No pair: five different digits, such as 3 8 1 0 7.', 'One pair: two alike, such as 3 8 1 3 7.', '2pr, 3 same: two pairs, or three alike: 3 8 3 8 7, 3 3 3 8 7.', 'Full+: a full house, or four or five alike: 3 3 3 8 8, 3 3 3 3 8.', '',
  'If the digits are random, their probabilities are 30.24%,', '50.4%, 18%, and 1.36%.', '', 'Use at least 1,840 digits, so that 5 or more hands of the', 'last kind are expected.'],
 ['Gap Test', 'Pick one digit. The gap is how many other digits stand', 'between one copy of it and the next: in 7 3 5 7 it is 2.', '', 'For random digits a gap of g has probability 0.9^g x 0.1.', 'So short gaps are common, and long ones happen too.', '',
  'Chart and Table: the gaps in five groups, 0-1 to 20 or more.', 'The red marks show how often random digits give each group.', '', 'Use about 450 digits or more, so that 5 or more of the', 'longest gaps are expected.'],
 ['Runs Test', 'Call 5 to 9 high (H) and 0 to 4 low (L). A run is a stretch of', 'one kind: H H L H has three runs.', 'Too few runs: highs and lows clump together.', 'Too many runs: they swap too often.', '',
  'Walk: a line that goes up 1 for each high digit and down 1', 'for each low one. The gray dots are 2 x SQRT(steps) from', 'the middle; at any one step about 95% of random walks are', 'between them.',
  'Test: z says how many standard deviations (SD) the number', 'of runs is from the expected number.'],
 ['Random Walk', 'Each digit is one step of length 1. The digit sets the', 'direction: 0 is right, 1 is turned 36 degrees, 2 is turned', '72 degrees, and so on, all the way around.', 'The walk goes from the green square to the red one, and the', 'line turns from blue to red on the way. Above 2,500 digits', 'it joins every 2nd to 4th step, to save time.',
  'With random digits, the middle 95% of walks of n steps end', 'between 0.16 and 1.92 times SQRT(n) from the start.', 'Farther: some direction is too common. Closer: the digits', 'cancel out too well. Try 22/7 for the one and the poor', 'generator for the other.'],
 ['Compare All Six', 'Each row is a source of digits and each column a test. The', 'numbers are p-values.', 'Red: p is below 0.05, so the digits do not look random.', '* : too few digits for that test, so do not rely on that p.', 'none: nothing to count.', '',
  'RANDINT gets new digits each time: tap New to test another', 'set. Now and then a p below 0.05 turns up, about 1 time in', '20 for each test, though nothing is wrong.', '', 'At most 5,000 digits: no more are stored for e and sqrt(2).'],
 ['Find It in Pi', 'The Lab looks for your digits one after the other in the', 'first 10,000 decimals of pi. Place 1 is the first digit', 'after the point.', '', 'A string of 4 digits, like a month and day, is one of 10,000.', 'So in 10,000 places expect about 1 copy; the probability', 'of at least one is about 63%.',
  'With 6 digits expect 0.01 copies: most dates with a year', 'are not in this stretch. More digits of pi would be needed.', '', 'The gray digits stand before and after the find.'],
 ['Words on the Test View', 'H0, the null hypothesis: the digits behave like random ones.', 'Expected: the count that H0 leads us to expect.', 'Chi-square: adds up (count - expected)^2 / expected. It is 0', 'for a perfect fit and grows with the misfit.', 'df, degrees of freedom: the number of groups less 1.',
  'p-value: the probability that random digits give a', 'chi-square this large or larger.', 'Critical value: chi-square above it means p below 0.05.', 'Reject H0: the digits do not behave like random ones.', 'Not rejecting H0 does not prove that they are random.']]))
# ---- numbers
r('''PDPTxt(pVal)
BEGIN
''', '''PDPTxt(pVal)
BEGIN
  IF ROUND(pVal,4)==0.05 THEN RETURN "p = "+PDFmtD(pVal,6); END;   // to tell it from 0.05
''')
r('    PD_Digits:=PDLoad(1,1000);\n  END;\n', '    PD_Digits:=PDLoad(1,1000);\n  END;\n  PD_N:=SIZE(PD_Digits);\n')
# ---- unpacking and loading, one step per digit
S.cut('PDUnpack(chunkL, nDig)\nBEGIN', '// PDLoad:', '''PDUnpack(chunkL, nDig)
BEGIN
  LOCAL kk, tenP;
  // dividing by 10^9, 10^8, ... 1 brings each digit in turn to the ones place
  tenP:=MAKELIST(10^(10-kk),kk,1,10);
  RETURN MAKELIST(IP(chunkL(IP((kk-1)/10)+1)/tenP((kk-1) MOD 10+1)) MOD 10,kk,1,nDig);
END;

''')
r('    FOR kk FROM 1 TO nDig DO dl(kk):=RANDINT(0,9); END;', '    dl:=MAKELIST(RANDINT(0,9),kk,1,nDig);')
r('    FOR kk FROM 1 TO nDig DO\n      rr:=rr*10;\n      dl(kk):=IP(rr/7);\n      rr:=rr MOD 7;\n    END;', '    FOR kk FROM 1 TO 6 DO\n      rr:=rr*10;\n      dl(kk):=IP(rr/7);\n      rr:=rr MOD 7;\n    END;\n    // the remainder is 1 again, so the six digits repeat\n    dl:=MAKELIST(dl((kk-1) MOD 6+1),kk,1,nDig);')
r('    FOR kk FROM 1 TO nDig DO\n      xx:=(21*xx+1) MOD 100;\n      dl(kk):=IP(xx/10);\n    END;', '    FOR kk FROM 1 TO 100 DO\n      xx:=(21*xx+1) MOD 100;\n      dl(kk):=IP(xx/10);\n    END;\n    // x is 1 again, so the 100 digits repeat\n    dl:=MAKELIST(dl((kk-1) MOD 100+1),kk,1,nDig);')
S.cut('PDRunsStats(dl)\nBEGIN', '  n2:=nn-n1;', '''PDRunsStats(dl)
BEGIN
  LOCAL nn, n1, n2, rr, kk, hiNow, hiPrev, mu;
  LOCAL sd, zz, pp;
  nn:=SIZE(dl);
  n1:=(dl(1)>4);
  rr:=1;
  // a comparison is worth 1 when it is true and 0 when it is not
  FOR kk FROM 2 TO nn DO
    hiNow:=(dl(kk)>4);
    n1:=n1+hiNow;
    rr:=rr+(hiNow<>(dl(kk-1)>4));
  END;
''')
# ---- poker: one look per digit
S.cut('PDPokerObs(dl)\nBEGIN', '// PDGapObs:', '''PDPokerObs(dl)
BEGIN
  LOCAL obs, seenAt, hh, ii, dd, nDiff;
  obs:={0,0,0,0};
  seenAt:={0,0,0,0,0,0,0,0,0,0};   // the last hand in which each digit was seen
  FOR hh FROM 1 TO IP(SIZE(dl)/5) DO
    nDiff:=0;
    FOR ii FROM 5*hh-4 TO 5*hh DO
      dd:=dl(ii)+1;
      IF seenAt(dd)<hh THEN seenAt(dd):=hh; nDiff:=nDiff+1; END;
    END;
    ii:=MIN(4,6-nDiff);
    obs(ii):=obs(ii)+1;
  END;
  RETURN obs;
END;

''')
# ---- the chi-square screens
r('//   needTxt     how many digits make every expected count at least 5', '//   needTxt     how many digits make every expected count at least 5\n//   helpNo      the help page of this test')
r('PDChiShow(obs, probs, labL, titleTxt, h0Txt, needTxt)', 'PDChiShow(obs, probs, labL, titleTxt, h0Txt, needTxt, helpNo)')
r('  LOCAL cy, dfV;\n  nCat:=SIZE(obs);', '  LOCAL cy, dfV, sayTxt;\n  nCat:=SIZE(obs);')
r('  viewNo:=1;\n  act:=0;\n  WHILE act<>6 DO\n    PDTitle(titleTxt);\n    TEXTOUT_P(PDNote(),4,20,1,RGB(0,0,0));\n', '''  // the sentence under the chart
  IF pVal<0.05 THEN
    sayTxt:="Farther from the red marks than random digits usually are.";
  ELSE
    sayTxt:="No farther from the red marks than random digits often are.";
  END;
  IF pVal>0.999 THEN sayTxt:="Closer to the red marks than random digits usually get."; END;
  IF smallE<5 THEN sayTxt:="Too few digits to judge.  Test says how many to use."; END;

  viewNo:=1;
  act:=0;
  WHILE act<>6 DO
    PDTitle(titleTxt);
    TEXTOUT_P(PDNote(),4,20,1,RGB(0,0,0));
    IF smallE<5 THEN TEXTOUT_P("Too few digits for this test",176,20,1,RGB(190,0,0)); END;
''')
r('RECT_P(4,44,316,214,RGB(160,160,160),RGB(248,248,248));\n      FOR kk FROM 1 TO IP(topP/stepG', 'RECT_P(4,44,316,201,RGB(160,160,160),RGB(248,248,248));\n      FOR kk FROM 1 TO IP(topP/stepG')
r('// Chart: blue bars are observed proportions, red points expected ones.', '// Chart: blue bars are observed proportions, red marks expected ones.')
r('ya:=IP(196-(kk*stepG)/topP*140);', 'ya:=IP(185-(kk*stepG)/topP*125);'); r('LINE_P(30,196,312,196,RGB(120,120,120));', 'LINE_P(30,185,312,185,RGB(120,120,120));'); r('ya:=IP(196-obs(kk)/nTot/topP*140);', 'ya:=IP(185-obs(kk)/nTot/topP*125);'); r('RECT_P(xa+3,ya,xa+slotW-4,196,', 'RECT_P(xa+3,ya,xa+slotW-4,185,'); r('TEXTOUT_P(labL(kk),xa+3,199,1,RGB(0,0,0));', 'TEXTOUT_P(labL(kk),xa+3,188,1,RGB(0,0,0));')
S.cut('      xPrev:=0; yPrev:=0;\n      FOR kk FROM 1 TO nCat DO', '    END;\n\n    IF viewNo==1 AND nCat>10', '''      FOR kk FROM 1 TO nCat DO
        xa:=32+(kk-1)*slotW;
        yb:=IP(185-probs(kk)/topP*125);
        RECT_P(xa,yb-1,xa+slotW-1,yb+1,RGB(200,0,0),RGB(200,0,0));
      END;
      TEXTOUT_P("Blue: your digits   Red: expected",140,48,1,RGB(60,60,60));
      TEXTOUT_P(sayTxt,4,205,1,RGB(26,61,110));
''')
r('      TEXTOUT_P(PDFmtD(nTot/100,1),204,cy+105,1,RGB(60,60,60));', '''      TEXTOUT_P(PDFmtD(nTot/100,2),204,cy+105,1,RGB(60,60,60));
      IF smallE<5 THEN
        TEXTOUT_P("Use 1,000 digits",204,cy+125,1,RGB(190,0,0));
        TEXTOUT_P("or more.",204,cy+136,1,RGB(190,0,0));
      ELSE
        TEXTOUT_P(IFTE(pVal<0.05,"This does not look","This looks like"),204,cy+125,1,RGB(26,61,110));
        TEXTOUT_P(IFTE(pVal<0.05,"like random digits.","random digits."),204,cy+136,1,RGB(26,61,110));
      END;''')
r('TEXTOUT_P(PDFmtD(expC,1),218,rowY', 'TEXTOUT_P(PDFmtD(expC,IFTE(expC<1,4,IFTE(expC<10,3,2))),218,rowY')
r('"The contributions add up to chi-square, "+PDFmtD(chiV,2)+"."', 'IFTE(nCat>10,"All 100 pairs together give ","Before rounding they add up to ")+"chi-square, "+PDFmtD(chiV,2)+"."')
r('TEXTOUT_P(PDPTxt(pVal)+"   critical value (0.05) = "', 'TEXTOUT_P(PDPTxt(pVal)+"   critical value for 0.05 = "')
r('IF pVal>0.999 THEN\n        TEXTOUT_P("p is near 1', 'IF pVal>0.999 AND smallE>=5 THEN\n        TEXTOUT_P("p is near 1')
r('TEXTOUT_P("A p-value is how often random digits give a",4,150', 'TEXTOUT_P("The p-value is the probability that random digits",4,150'); r('TEXTOUT_P("chi-square this big or bigger. Random digits",4,161', 'TEXTOUT_P("give a chi-square this large or larger. Random digits",4,161')
r('PDFmtD(smallE,1)+".",4,112', 'PDFmtD(smallE,2)+".",4,112')
r('    PDBar({"Chart","Table","Test","","","Exit"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;', '    PDBar({"Chart","Table","Test",IFTE(viewNo==3,"Terms",""),"Help","Menu"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;\n    IF act==4 THEN PDGuide(9); END;\n    IF act==5 THEN PDGuide(helpNo); END;')
for a, n in (('"at least 50 digits"', 1), ('"at least 1,000 digits"', 2), ('"at least 1,840 digits"', 3)): r(a + ');', a + ',%d);' % n)
r('"at least 420 digits");', '"about 450 digits or more",4);')
r('{"All diff.","One pair","2 pr/3 kind","FH or more"}', '{"No pair","One pair","2pr, 3 same","Full+"}')
r('"gaps are geometric: P(g) = 0.9^g * 0.1."', '"a gap of g has probability 0.9^g x 0.1."')
r('TEXTOUT_P("Every expected count is at least 5 (smallest",4,112', 'TEXTOUT_P("Every expected count is 5 or more (the smallest is "+PDFmtD(smallE,1)+"),",4,112'); r('TEXTOUT_P(PDFmtD(smallE,1)+"), so the chi-square test is valid.",4,123', 'TEXTOUT_P("so the chi-square test can be used.",4,123')
# ---- forms
def one(title, vs, labs, helps, defs, cond, msg, old, ind='  '):
    r(old, (ind + 'REPEAT\n' + ind + '  okIn:=INPUT({%s},"%s",{%s},{%s},{%s});\n' + ind + '  IF okIn==0 THEN RETURN 0; END;\n%s' + ind + 'UNTIL okIn==1;\n') % (','.join('{%s,[0]}' % v for v in vs), title, labs, helps, defs, ''.join(ind + '  IF okIn==1 AND (%s) THEN okIn:=2; MSGBOX(%s); END;\n' % cm for cm in zip(cond, msg))))
one('How Many Digits?', ['nDig'], '"Digits: "', '"A whole number, 100 to "+PDFmt(maxN)', '1000', ['nDig<>IP(nDig) OR nDig<100 OR nDig>maxN'], ['"Use a whole number of digits from 100 to "+PDFmt(maxN)+"."'],
 '''  okIn:=INPUT(nDig,"How Many Digits?","Digits: ","100 to "+PDFmt(maxN)+" decimals",1000);
  IF okIn==0 THEN RETURN 0; END;
  IF nDig<>IP(nDig) OR nDig<100 OR nDig>maxN THEN
    MSGBOX("Use a whole number of digits from 100 to "+PDFmt(maxN)+".");
    RETURN 0;
  END;
''')
one('Gap Test', ['theDig'], '"Digit: "', '"Which digit to follow, 0 to 9"', '7', ['theDig<>IP(theDig) OR theDig<0 OR theDig>9'], ['"Use a digit from 0 to 9."'],
 '''  okIn:=INPUT(theDig,"Gap Test","Digit: ","Which digit's gaps, 0 to 9",7);
  IF okIn==0 THEN RETURN 0; END;
  IF theDig<>IP(theDig) OR theDig<0 OR theDig>9 THEN
    MSGBOX("Use a digit from 0 to 9.");
    RETURN 0;
  END;
''')
one('Any Whole Number', ['numV'], '"Number: "', '"0 to 99,999,999 (no leading zeros)"', '1729', ['numV<>IP(numV) OR numV<0 OR numV>99999999'], ['"Use a whole number from 0 to 99,999,999."'],
 '''    okIn:=INPUT(numV,"Any Whole Number","Number: ","0 to 99,999,999 (no leading zeros)",1729);
    IF okIn==0 THEN RETURN 0; END;
    IF numV<>IP(numV) OR numV<0 OR numV>99999999 THEN
      MSGBOX("Use a whole number from 0 to 99,999,999.");
      RETURN 0;
    END;
''', '    ')
S.cut('    IF pickF==2 THEN\n      okIn:=INPUT(', '    IF pickF==1 THEN pat:=', '''    dimL:={31,29,31,30,31,30,31,31,30,31,30,31};
    REPEAT
      IF pickF==2 THEN
        okIn:=INPUT({{mo,[0]},{dy,[0]},{yr,[0]}},"Your Birthday",{"Month: ","Day: ","Year: "},{"1 to 12","1 to 31","Last two digits, 0 to 99"},{7,4,76});
      ELSE
        okIn:=INPUT({{mo,[0]},{dy,[0]}},"Your Birthday",{"Month: ","Day: "},{"1 to 12","1 to 31"},{7,4});
      END;
      IF okIn==0 THEN RETURN 0; END;
      IF mo<>IP(mo) OR dy<>IP(dy) OR mo<1 OR mo>12 OR dy<1 OR dy>31 THEN
        okIn:=2;
        MSGBOX("Use a month from 1 to 12 and a day from 1 to 31.");
      END;
      IF okIn==1 AND pickF==2 AND (yr<>IP(yr) OR yr<0 OR yr>99) THEN
        okIn:=2;
        MSGBOX("Use the last two digits of the year, 0 to 99.");
      END;
      IF okIn==1 THEN
        IF dy>dimL(mo) THEN
          okIn:=2;
          MSGBOX("That month has at most "+PDFmt(dimL(mo))+" days.");
        END;
      END;
    UNTIL okIn==1;
''')
r('" shows up fewer than 2 times, so there are no gaps to test."', '" shows up fewer than 2 times in these digits, so there are no gaps to test. Try another digit."')
# ---- runs: only the points that are drawn are kept
S.cut('  // the walk, kept as a list for drawing', '  viewNo:=1;', '''  // the walk; only the points that are drawn are kept
  stp:=MAX(1,CEILING(nn/308));
  ww:={};
  wEnd:=0; wMax:=2*(nn^0.5);
  FOR kk FROM 1 TO nn DO
    wEnd:=wEnd+IFTE(PD_Digits(kk)>4,1,-1);
    IF kk MOD stp==0 THEN ww(kk/stp):=wEnd; wMax:=MAX(wMax,ABS(wEnd)); END;
  END;
''')
r('  LOCAL rs, viewNo, act, nn, kk, ww, wMax, yS;', '  LOCAL rs, viewNo, act, nn, kk, ww, wMax, yS, wEnd;')
r('      stp:=MAX(1,CEILING(nn/308));\n', ''); r('      FOR kk FROM stp TO nn STEP stp DO\n        xa:=6+IP(kk/nn*308);\n        ya:=IP(129-ww(kk)*yS);', '      FOR kk FROM 1 TO SIZE(ww) DO\n        xa:=6+IP(kk*stp/nn*308);\n        ya:=IP(129-ww(kk)*yS);')
r('stay at step k.', 'are at step k.') if 'stay at step k.' in S.t else None
r('RECT_P(4,44,316,214,RGB(160,160,160),RGB(248,248,248));\n      yS:=', 'RECT_P(4,44,316,214,RGB(160,160,160),RGB(248,248,248));\n      yS:=')
r('"End: "+PDFmt(ww(nn))+"   gray: +/- 2 SQRT(steps)"', '"It ends at "+PDFmt(wEnd)+".  Gray dots: 2 x SQRT(steps) from the middle"')
r('"H0: high and low digits come in random order."', '"H0: high (5-9) and low (0-4) digits come in random order."')
r('"Runs R = "+PDFmt(rs(3))+" (a run is a stretch of one kind)"', '"Runs R = "+PDFmt(rs(3))+"  (a run is a stretch of one kind)"')
r('" Too few runs: clumped."', '" Too few runs."')
r('    PDBar({"Walk","Test","","","","Exit"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;', '    PDBar({"Walk","Test","","","Help","Menu"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN PDGuide(5); END;')
# ---- walk
r('// For random digits the distance from the start is typically near\n// SQRT(n): the root-mean-square distance after n unit steps.', '// For random digits, distance^2 / n is close to an exponential variable with\n// mean 1, so the middle 95% of walks end between SQRT(n*0.025318) and\n// SQRT(n*3.688879) from the start (0.16 and 1.92 times SQRT(n)).')
r('  LOCAL ang, fr, dist, act, cosL, sinL;', '  LOCAL fr, dist, act, cosL, sinL, loD, hiD, sayTxt;')
S.cut('  act:=0;\n  WHILE act<>6 DO\n    PDTitle("PiDigitsLab_Claude: Random Walk");', '// ---------------------------------------------------------------\n// Screen 8', '''  loD:=(nn*0.025318)^0.5;
  hiD:=(nn*3.688879)^0.5;
  sayTxt:="This one is typical.";
  IF dist<loD THEN sayTxt:="This one is oddly close."; END;
  IF dist>hiD THEN sayTxt:="This one is oddly far."; END;
  // the picture is drawn once and kept in G1, so that a key does not draw it again
  RECT_P(0,0,319,239,RGB(255,255,255),RGB(255,255,255));
  px:=ox; py:=oy;
  FOR kk FROM 1 TO SIZE(xs) DO
    qx:=ox+xs(kk)*sc;
    qy:=oy-ys(kk)*sc;
    fr:=kk/SIZE(xs);
    LINE_P(IP(px),IP(py),IP(qx),IP(qy),RGB(IP(30+200*fr),60,IP(220-200*fr)));
    px:=qx; py:=qy;
  END;
  RECT_P(IP(ox)-3,IP(oy)-3,IP(ox)+3,IP(oy)+3,RGB(0,140,0),RGB(0,170,0));
  RECT_P(IP(px)-3,IP(py)-3,IP(px)+3,IP(py)+3,RGB(150,0,0),RGB(220,0,0));
  DIMGROB_P(G1,320,240);
  BLIT_P(G1,0,0,G0);
  act:=0;
  WHILE act<>6 DO
    BLIT_P(G0,0,0,G1);
    RECT_P(0,0,319,17,RGB(26,61,110),RGB(26,61,110));
    TEXTOUT_P("PiDigitsLab_Claude: Random Walk",4,2,2,RGB(255,255,255));
    TEXTOUT_P(PDNote()+".  It ends "+PDFmtD(dist,1)+" steps from the start.",4,20,1,RGB(0,0,0));
    TEXTOUT_P("95% of random walks end "+PDFmtD(loD,1)+" to "+PDFmtD(hiD,1)+" away.  "+sayTxt,4,32,1,RGB(26,61,110));
    TEXTOUT_P("Digit d steps at d x 36 degrees.  Green: start.  Red: end.",4,206,1,RGB(60,60,60));
    PDBar({"","","","","Help","Menu"});
    act:=PDWait();
    IF act==104 THEN act:=6; END;
    IF act==5 THEN PDGuide(6); END;
  END;
  RETURN dist;
END;

''')
S.cut('  // a first pass finds', '  dist:=(px^2', '''  // a first pass finds the size of the picture and keeps the points to be joined:
  // every step up to 2,500 digits, every 2nd to 4th step above that
  stp:=CEILING(nn/2500);
  xs:={}; ys:={};
  px:=0; py:=0; xMin:=0; xMax:=0; yMin:=0; yMax:=0;
  FOR kk FROM 1 TO nn DO
    px:=px+cosL(PD_Digits(kk)+1);
    py:=py+sinL(PD_Digits(kk)+1);
    IF kk MOD stp==0 THEN
      xs(kk/stp):=px; ys(kk/stp):=py;
      xMin:=MIN(xMin,px); xMax:=MAX(xMax,px);
      yMin:=MIN(yMin,py); yMax:=MAX(yMax,py);
    END;
  END;
''')
r('  LOCAL nn, xs, ys, kk, xMin, xMax, yMin, yMax;', '  LOCAL nn, xs, ys, kk, xMin, xMax, yMin, yMax, stp;')
r('  sc:=MIN(300/MAX(1,xMax-xMin),156/MAX(1,yMax-yMin));', '  sc:=MIN(300/MAX(1,xMax-xMin),150/MAX(1,yMax-yMin));'); r('  oy:=48+(156-(yMax-yMin)*sc)/2+yMax*sc;', '  oy:=50+(150-(yMax-yMin)*sc)/2+yMax*sc;')
r('  // a first pass finds', '  // a first pass finds')
# ---- compare
S.cut('// ---------------------------------------------------------------\n// Screen 8', '// ---------------------------------------------------------------\n// Screen 9', '''// ---------------------------------------------------------------
// Screen 8: Compare All Six.  Runs the five tests on every source with
// the same number of digits (at most 5,000, the most stored for e and
// sqrt(2)). The gap test uses the digit 7.

// PDSmall: the smallest expected count of a test, to tell too few digits.
PDSmall(obs, probs)
BEGIN
  RETURN PDSum(obs)*MIN(probs);
END;

// PDRow: the five p-values of one source, into row srcNo of the table.
PDRow(srcNo, nn)
BEGIN
  LOCAL dl, obs, kk, pr;
  PDBusy("PiDigitsLab_Claude: Compare","Testing "+PDSrcName(srcNo)+" ("+PDFmt(srcNo)+" of 6).  Esc stops.");
  dl:=PDLoad(srcNo,nn);
  obs:=PDFreqObs(dl);  pr:=MAKELIST(0.1,kk,1,10);
  pdTab(srcNo,1):=PDChiP(obs,pr);  pdLow(srcNo,1):=PDSmall(obs,pr);
  obs:=PDPairObs(dl);  pr:=MAKELIST(0.01,kk,1,100);
  pdTab(srcNo,2):=PDChiP(obs,pr);  pdLow(srcNo,2):=PDSmall(obs,pr);
  obs:=PDPokerObs(dl);  pr:=PDPokerProbs();
  pdTab(srcNo,3):=PDChiP(obs,pr);  pdLow(srcNo,3):=PDSmall(obs,pr);
  obs:=PDRunsStats(dl);
  pdTab(srcNo,4):=obs(7);  pdLow(srcNo,4):=5;
  obs:=PDGapObs(dl,7);  pr:=PDGapProbs();
  pdTab(srcNo,5):=PDChiP(obs,pr);  pdLow(srcNo,5):=PDSmall(obs,pr);
  RETURN 0;
END;

// PDTable: the whole table with nn digits of each source; Esc stops it.
PDTable(nn)
BEGIN
  LOCAL srcNo;
  pdTabN:=0;
  pdTab:=MAKEMAT(0,6,5);
  pdLow:=MAKEMAT(0,6,5);
  FOR srcNo FROM 1 TO 6 DO
    IF GETKEY==4 THEN RETURN 0; END;
    PDRow(srcNo,nn);
  END;
  pdTabN:=nn;
  RETURN 1;
END;

PDCompare()
BEGIN
  LOCAL nn, srcNo, jj, pv, colX, act;
  LOCAL txt, nStar;
  nn:=MIN(MAX(PD_N,100),5000);
  colX:={84,128,172,216,260};
  // the table is kept: only another number of digits makes a new one
  IF pdTabN<>nn THEN
    IF PDTable(nn)==0 THEN RETURN 0; END;
  END;
  act:=0;
  WHILE act<>6 DO
    PDTitle("PiDigitsLab_Claude: Compare All Six");
    TEXTOUT_P("p-values with "+PDFmt(nn)+" digits each.  Red: p < 0.05.",4,20,1,RGB(0,0,0));
    TEXTOUT_P("Digits",4,40,1,RGB(26,61,110));
    txt:={"Freq.","Pairs","Poker","Runs","Gaps 7"};
    FOR jj FROM 1 TO 5 DO TEXTOUT_P(txt(jj),colX(jj),40,1,RGB(26,61,110)); END;
    nStar:=0;
    FOR srcNo FROM 1 TO 6 DO
      TEXTOUT_P(PDSrcName(srcNo),4,56+(srcNo-1)*16,1,RGB(0,0,0));
      FOR jj FROM 1 TO 5 DO
        pv:=pdTab(srcNo,jj);
        IF pv<0 THEN
          TEXTOUT_P("none",colX(jj),56+(srcNo-1)*16,1,RGB(110,110,110));
        ELSE
          txt:=PDFmtD(pv,IFTE(ROUND(pv,3)==0.05,5,3));
          IF pv<0.001 THEN txt:="<.001"; END;
          IF pv>0.999 THEN txt:=">.999"; END;
          IF pdLow(srcNo,jj)<5 THEN txt:=txt+"*"; nStar:=nStar+1; END;
          TEXTOUT_P(txt,colX(jj),56+(srcNo-1)*16,1,IFTE(pv<0.05,RGB(200,0,0),RGB(0,0,0)));
        END;
      END;
    END;
    IF nStar>0 THEN TEXTOUT_P("* too few digits for this test: do not rely on this p.",4,153,1,RGB(190,0,0)); END;
    TEXTOUT_P("pi, e and sqrt(2) usually pass.  22/7 repeats 142857, and fails.",4,167,1,RGB(60,60,60));
    TEXTOUT_P("The poor generator starts over after every 100 digits:",4,180,1,RGB(60,60,60));
    IF pdLow(6,2)>=5 AND pdTab(6,2)<0.05 THEN
      TEXTOUT_P("single digits come out even, but Pairs finds the pattern.",4,191,1,RGB(60,60,60));
    ELSE
      TEXTOUT_P("Pairs finds that out with 1,000 digits or more.",4,191,1,RGB(60,60,60));
    END;
    TEXTOUT_P("Even truly random digits fail 1 test in 20.",4,205,1,RGB(60,60,60));
    PDBar({"New","","","","Help","Menu"});
    act:=PDWait();
    IF act==104 THEN act:=6; END;
    IF act==1 THEN PDRow(5,nn); END;
    IF act==5 THEN PDGuide(7); END;
  END;
  RETURN pdTab;
END;

''')
# ---- search
r('" digits turns up about once per"', '" digits turns up about once in every"'); r('" places if pi\'s digits act random."', '" places, if pi\'s digits act like random digits."')
i = S.t.index('// Screen 9: Find Your'); j = S.t.index('// Screen 10: About'); a, m, z = S.t[:i], S.t[i:j], S.t[j:]
q = '    PDBar({"","","","","","Exit"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;'; assert m.count(q) == 1
S.t = a + m.replace(q, '    PDBar({"","","","","Help","Menu"});\n    act:=PDWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN PDGuide(8); END;') + z
# ---- about, menu
r('PDBar({"Back","Next","","","","Exit"});', 'PDBar({"Back","Next","","","","Menu"});')
r('"for pi: same start, but it fails every test."', '"for pi: same start, but it fails every test."')
r('  LOCAL pickNo;\n  PDReady();', '  LOCAL pickNo;\n' + SET + '  PDHello();\n  PDReady();')
r('"About Normal Numbers","Exit");', '"About Normal Numbers","Quit");')
finish(S)

META = dict(ver='1.02', new=[
 "It opens with a page that says what the Lab is for and what to do first. Every screen has a Help key and a Menu key, and the Test view has Terms, which explains H0, chi-square, df, the p-value and the critical value.",
 "Compare All Six marks with * each p-value that rests on too few digits, and says that the Pairs test finds the poor generator only when the table shows it. With 100 digits it said so under a p of 1.000.",
 "Compare All Six takes about 18 seconds on a G1 at 1,000 digits (28 before; estimates from the simulation), keeps its table until the number of digits changes, stops at Esc, and has New, which tests new RANDINT digits.",
 "The chi-square screens say \"Too few digits for this test\" on every view. The poker test needs 1,840 digits, so it says so with the 1,000 digits that the Lab starts with. A sentence under the chart says how the bars compare with the red marks, which are now separate marks: a line joined groups that have nothing between them.",
 "Random Walk says between which distances 95% of random walks end, and whether this one is typical, oddly close or oddly far. It is drawn once, not again after every key.",
 "The poker groups are named No pair; One pair; 2pr, 3 same; Full+, with an example of each on the Help page.",
 "A number that is not allowed is explained and asked for again; it went back to the menu. A list typed in a number field no longer stops the program."],
 fixed=[('Compare All Six said that the poor generator "fails pairs" under a p-value of 1.000', 'A fixed sentence, written for 1,000 digits, was shown for any number'),
  ('Compare All Six showed p-values that rest on too few digits (poker at 1,000 digits, pairs at 100) with no warning', 'The warning was on the Test view of the single tests only'),
  ('A list typed in a number field stopped the program', 'The form did not say that only a number is allowed')],
 steps=['Digit Frequency: Chart, Table, Test, Terms, Help. Chi-square 4.74, p = 0.8564.', 'Poker Test: "Too few digits for this test" stands at the top of all three views; no label touches the next one.', 'Random Walk: it is drawn once; Help and Back bring the same picture back without drawing it again.', 'Compare All Six: note the seconds. Tap New: only the RANDINT row changes. Menu, then Compare All Six again: the table is there at once.', 'Choose Digits, pi, 100, then Compare All Six: the last lines say "Pairs finds that out with 1,000 digits or more."'],
 choices=[], limits='The times are estimates from the simulation. About says that more than 300 trillion digits of pi were known by 2025; that was not looked up again.')
