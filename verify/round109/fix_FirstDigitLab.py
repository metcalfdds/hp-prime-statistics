from fixkit import *
S = Src('FirstDigitLab_Claude', 'e6c783d'); r = S.r; P = 'BL'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.02, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
//   Nigrini's words for the MAD (close, acceptable, ... nonconformity) stand only beside 1,000
//     numbers or more; with 110 honest numbers they said nonconformity 9 times in 10;
//   powers, Fibonacci numbers and factorials follow a rule and are no random sample, so the
//     page no longer calls their test valid;
//   an opening page, a help page, and a sentence under the chart that says whether it fits;
//   a list with something in it that is not a number is refused in words.
// Version 1.02, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say''')
r('EXPORT FDG_N:=0;', '// the names of the soft keys now on the screen\nLOCAL blKeys:={"","","","","",""};\n\nEXPORT FDG_N:=0;')
S.cut('// BLBar: draws six touch keys', '// BLBusy: a "Working"', WAIT % {'P': P, 'k': 'bl'} + hello(P, "FirstDigitLab: Benford's Law", [
 (30, 'k', 'Look at the first digit of many real numbers: prices,'), (44, 'k', 'populations, areas.  Is each digit 1 to 9 equally common?'),
 (66, 'b', "No.  1 comes first about 30% of the time, and 9 less than"), (80, 'b', "5%.  This is Benford's Law."),
 (102, 'k', 'People who make numbers up do not know this, so auditors'), (116, 'k', 'use the law to decide where to look closer.  A misfit is'), (130, 'k', 'a reason to look.  It is not proof of fraud.'),
 (156, 'r', 'What to do: tap Start, then pick Powers of a Number.'), (170, 'r', 'On the results, Help explains what you are looking at.'), (184, 'r', 'Menu brings you back to the list of screens.')], 'FirstDigitLab version 1.03') + guide(P, [
 ['The Results', 'Chart: blue bars show how often each digit came first. The', "red line shows Benford's Law. Bars near the line: a fit.", "Table: the same in numbers, and each digit's part of", 'chi-square.', '',
  "Test: H0 says that the digits follow Benford's Law. Chi-square", 'adds up the misfit; 9 digits give df = 8. The p-value is the', 'probability of a misfit this large or larger if H0 is true.', 'Below 0.05 we reject H0.',
  'MAD (mean absolute deviation): the average distance between', "bar and line. Nigrini's words for it need 1,000 numbers or", 'more: with fewer, honest numbers often miss his limits.'],
 ['Limits and Rules', 'Every expected count should be at least 5 for the test. Digit', '9 has the smallest, 4.6%, so use 110 numbers or more.',
  'Powers, Fibonacci numbers and factorials follow a rule. They', 'are no random sample, so read their p as a measure of how', 'close the fit is, and not as a test.', '',
  'Up to 2,000 terms, so that the wait stays short. Your own', 'list can hold up to 10,000 numbers. Zeros have no first', 'digit and are left out; a minus sign does not count.', '', 'Two or more powers of 10 between smallest and largest: the', 'law can fit. A narrow range, such as adult heights: it cannot.']]))
r('BLPTxt(pVal)\nBEGIN\n', 'BLPTxt(pVal)\nBEGIN\n  IF ROUND(pVal,4)==0.05 THEN RETURN "p = "+BLFmtD(pVal,6); END;   // to tell it from 0.05\n')
r('BLShow(countsL, titleTxt, noteTxt)', 'BLShow(countsL, titleTxt, noteTxt, ruleOn)'); r('// noteTxt is one short line about where the numbers came from.', '// noteTxt is one short line about where the numbers came from; ruleOn is 1 for\n// numbers made by a rule (powers, Fibonacci numbers, factorials), 0 for a sample.')
r('  LOCAL yb, xPrev, yPrev, madTxt, decTxt, rowY, smallE;', '  LOCAL yb, xPrev, yPrev, madTxt, decTxt, rowY, smallE, madD, sayTxt;')
r('  // the smallest expected count belongs to digit 9\n', '''  // a MAD that rounds to a limit gets two more decimals, so that it can be told from it
  madD:=IFTE(POS({0.006,0.012,0.015},ROUND(madV,4))>0,6,4);
  // the words are Nigrini's for large sets: honest small sets miss them by random variation alone
  IF nTot<1000 THEN madTxt:="too few numbers for the words"; END;
  // the smallest expected count belongs to digit 9
''')
r('  viewNo:=1;\n  act:=0;\n  WHILE act<>6 DO\n    BLTitle(titleTxt);\n    TEXTOUT_P(noteTxt', '''  // the sentence under the chart
  IF pVal<0.05 THEN
    sayTxt:=IFTE(ruleOn==1,"The bars do not follow the red line.","Farther from the red line than random variation explains.");
  ELSE
    sayTxt:=IFTE(ruleOn==1,"The bars follow the red line.","No farther from the red line than random variation explains.");
  END;
  IF smallE<5 THEN sayTxt:="Few numbers: random variation alone can be this large."; END;

  viewNo:=1;
  act:=0;
  WHILE act<>6 DO
    BLTitle(titleTxt);
    TEXTOUT_P(noteTxt''')
r('RECT_P(4,44,316,214,RGB(160,160,160),RGB(248,248,248));', 'RECT_P(4,44,316,201,RGB(160,160,160),RGB(248,248,248));')
r('// gridlines every 10%: y = 196 at 0, y = 56 at topP', '// gridlines every 10%: y = 185 at 0, y = 60 at topP')
r('ya:=IP(196-(kk/10)/topP*140);', 'ya:=IP(185-(kk/10)/topP*125);'); r('LINE_P(26,196,312,196,RGB(120,120,120));', 'LINE_P(26,185,312,185,RGB(120,120,120));'); r('ya:=IP(196-obsP/topP*140);', 'ya:=IP(185-obsP/topP*125);')
r('RECT_P(xa,ya,xa+22,196,', 'RECT_P(xa,ya,xa+22,185,'); r('TEXTOUT_P(CHAR(48+kk),xa+8,199,1,RGB(0,0,0));', 'TEXTOUT_P(CHAR(48+kk),xa+8,188,1,RGB(0,0,0));'); r('yb:=IP(196-BLBenf(kk)/topP*140);', 'yb:=IP(185-BLBenf(kk)/topP*125);')
r('TEXTOUT_P("Blue: observed   Red: Benford",150,48,1,RGB(60,60,60));', 'TEXTOUT_P("Blue: your numbers   Red: Benford",130,48,1,RGB(60,60,60));\n      TEXTOUT_P(sayTxt,4,205,1,RGB(26,61,110));')
r('TEXTOUT_P(BLFmtD(expC,1),200,rowY', 'TEXTOUT_P(BLFmtD(expC,IFTE(expC<1,4,IFTE(expC<10,3,2))),200,rowY')
r('TEXTOUT_P("Contrib. = (Count - Exp)^2 / Exp. These add up to",4,196', 'TEXTOUT_P("Contrib. = (Count - Exp)^2 / Exp.  Before rounding they",4,196'); r('TEXTOUT_P("the chi-square statistic, "+BLFmtD(chiV,2)+".",4,207', 'TEXTOUT_P("add up to the chi-square statistic, "+BLFmtD(chiV,2)+".",4,207')
r('"H0: the leading digits follow Benford\'s Law."', '"H0: the first digits follow Benford\'s Law.  Ha: they do not."')
r('"p < 0.05: reject H0. The digits do not fit."', '"p < 0.05: reject H0. They do not fit the law."'); r('"p >= 0.05: do not reject H0. No clear misfit."', '"p >= 0.05: do not reject H0. No clear misfit."')
r('"MAD = "+BLFmtD(madV,4)+": "+madTxt', '"MAD = "+BLFmtD(madV,madD)+": "+madTxt')
r('"(Nigrini: up to 0.006 close, 0.012 acceptable,"', '"(Nigrini, 1,000 numbers or more: to 0.006 close, to 0.012"'); r('" 0.015 marginal, above 0.015 nonconformity)"', '"acceptable, to 0.015 marginal, above it nonconformity)"')
r('''        TEXTOUT_P("Every expected count is at least 5 (smallest",4,154,1,RGB(60,60,60));
        TEXTOUT_P(BLFmtD(smallE,1)+", for 9), so the test is valid.",4,165,1,RGB(60,60,60));
      END;''', '''        TEXTOUT_P("Every expected count is at least 5 (the smallest is "+BLFmtD(smallE,1)+").",4,154,1,RGB(60,60,60));
        IF ruleOn==1 THEN
          TEXTOUT_P("But these numbers follow a rule and are no random",4,167,1,RGB(190,0,0));
          TEXTOUT_P("sample: p only says how close the fit is.",4,178,1,RGB(190,0,0));
        ELSE
          TEXTOUT_P("The test also needs a random sample of numbers.",4,167,1,RGB(60,60,60));
        END;
      END;''')
r('    BLBar({"Chart","Table","Test","","","Exit"});\n    act:=BLWait();\n    IF act==104 THEN act:=6; END;', '    BLBar({"Chart","Table","Test",IFTE(viewNo==3,"Limits",""),"Help","Menu"});\n    act:=BLWait();\n    IF act==104 THEN act:=6; END;\n    IF act==4 THEN BLGuide(2); END;\n    IF act==5 THEN BLGuide(1); END;')
# ---- forms
def one(title, names, helps, defs, vs, cond, msg, old, back='RETURN 0;'):
    r(old, '  REPEAT\n    okIn:=INPUT({%s},"%s",{%s},{%s},{%s});\n    IF okIn==0 THEN RETURN 0; END;\n    IF %s THEN okIn:=2; MSGBOX("%s"); END;\n  UNTIL okIn==1;\n' % (','.join('{%s,[0]}' % v for v in vs), title, ','.join('"%s"' % n for n in names), ','.join('"%s"' % h for h in helps), ','.join(map(str, defs)), cond, msg))
one('Powers of a Number', ['Base: ', 'Terms: '], ['A whole number from 2 to 1,000', 'How many powers, 1 to 2,000'], [2, 1000], ['baseB', 'nTerms'], 'baseB<>IP(baseB) OR nTerms<>IP(nTerms) OR baseB<2 OR baseB>1000 OR nTerms<1 OR nTerms>2000', 'Use a whole-number base from 2 to 1,000, and a whole number of terms from 1 to 2,000.',
 '  okIn:=INPUT({baseB,nTerms},"Powers of a Number",{"Base: ","Terms: "},{"A whole number from 2 to 1,000","How many powers, 1 to 2,000"},{2,1000});\n  IF okIn==0 THEN RETURN 0; END;\n  IF baseB<>IP(baseB) OR nTerms<>IP(nTerms) OR baseB<2 OR baseB>1000 OR nTerms<1 OR nTerms>2000 THEN\n    MSGBOX("Use a whole-number base from 2 to 1,000 and 1 to 2,000 terms.");\n    RETURN 0;\n  END;\n')
for t, w in (('Fibonacci Numbers', 'Fibonacci numbers'), ('Factorials', 'factorials')):
    one(t, ['Terms: '], ['How many %s, 1 to 2,000' % w], [1000], ['nTerms'], 'nTerms<>IP(nTerms) OR nTerms<1 OR nTerms>2000', 'Use a whole number of terms from 1 to 2,000.', '  okIn:=INPUT(nTerms,"%s","Terms: ","How many %s, 1 to 2,000",1000);\n  IF okIn==0 THEN RETURN 0; END;\n  IF nTerms<>IP(nTerms) OR nTerms<1 OR nTerms>2000 THEN\n    MSGBOX("Use a whole number of terms from 1 to 2,000.");\n    RETURN 0;\n  END;\n' % (t, w))
one('Honest vs. Made-Up Amounts', ['Amounts: '], ['How many invoice amounts, 1 to 2,000'], [500], ['nAmt'], 'nAmt<>IP(nAmt) OR nAmt<1 OR nAmt>2000', 'Use a whole number of amounts from 1 to 2,000.', '  okIn:=INPUT(nAmt,"Honest vs. Made-Up Amounts","Amounts: ","How many invoice amounts, 1 to 2,000",500);\n  IF okIn==0 THEN RETURN 0; END;\n  IF nAmt<>IP(nAmt) OR nAmt<1 OR nAmt>2000 THEN\n    MSGBOX("Use a whole number of amounts from 1 to 2,000.");\n    RETURN 0;\n  END;\n')
r('"^"+BLFmt(nTerms));', '"^"+BLFmt(nTerms),1);'); r('"Fibonacci numbers F1 to F"+BLFmt(nTerms));', '"Fibonacci numbers F1 to F"+BLFmt(nTerms),1);'); r('"Factorials 1! to "+BLFmt(nTerms)+"!");', '"Factorials 1! to "+BLFmt(nTerms)+"!",1);')
r('Data",spanTxt);', 'Data",spanTxt,0);'); r('Simulation",noteTxt);', 'Simulation",noteTxt,0);')
# ---- own data
r('  BLBusy("FirstDigitLab_Claude: Your Own Data",SIZE(dataL));', '''  IF SIZE(dataL)>10000 THEN
    MSGBOX(srcTxt+" holds more than 10,000 values. Use a shorter list.");
    RETURN 0;
  END;
  FOR kk FROM 1 TO SIZE(dataL) DO
    IF TYPE(dataL(kk))<>0 THEN
      MSGBOX("Item "+BLFmt(kk)+" of "+srcTxt+" is not an ordinary number. The Lab needs a list of numbers only.");
      RETURN 0;
    END;
  END;
  BLBusy("FirstDigitLab_Claude: Your Own Data",SIZE(dataL));''')
r('BLFmt(nUsed)+" values span "+BLFmtD(LOG(bigV/smallV),1)', 'BLFmt(nUsed)+IFTE(nUsed==1," value spans "," values span ")+BLFmtD(LOG(bigV)-LOG(smallV),1)')
# ---- about
r('"misfit; above 0.015 is nonconformity."', '"misfit in large sets of numbers."')
r('BLBar({"Back","Next","","","","Exit"});', 'BLBar({"Back","Next","","","","Menu"});')
r('  LOCAL pickNo;\n  pickNo:=1;', '  LOCAL pickNo;\n' + SET + '  BLHello();\n  pickNo:=1;')
r('"About Benford\'s Law","Exit");', '"About Benford\'s Law","Quit");')
finish(S)

META = dict(ver='1.03', new=[
 "It opens with a page that says what the Lab is for and what to do first. The results have a Help key, a Menu key and, on Test, a page Limits. A sentence under the chart says whether the bars fit the red line.",
 "Nigrini's words for the MAD (close, acceptable, marginally acceptable, nonconformity) stand only beside 1,000 numbers or more. They are meant for large sets: of honest sets that follow the law, 90% of those with 110 numbers and 33% of those with 300 were called nonconformity. BenfordLab, the Statisticle, has the same rule since beta ver03.",
 "For powers, Fibonacci numbers and factorials the page no longer says that the test is valid. They follow a rule and are no random sample, so p only says how close the fit is.",
 "The expected counts in the table have two to four decimals, so that each contribution can be checked by hand. A p or a MAD that would round to its limit has two more decimals.",
 "Your Own Data refuses a list that holds something other than numbers, and says which item it is. The program stopped before.",
 "A number that is not allowed is explained and asked for again; it went back to the menu."],
 fixed=[('Honest numbers in small sets were called nonconformity: 9 of 10 sets of 110 numbers', 'Limits meant for large sets were used at any size'),
  ('The test was called valid for powers, Fibonacci numbers and factorials, which are no random sample', 'Only the expected counts were looked at'),
  ('A list with a word or a list in it stopped the program', 'Nothing asked whether each item is a number')],
 steps=['Powers of a Number: 2 and 1,000: Chart, Table, Test, Limits, Help. Every line is whole.', 'Honest vs. Made-Up Amounts, Real-world style, 500: Test says "too few numbers for the words". Then Made-up, 2,000: the words are there.', 'Your Own Data, L1 with {12,250,3100,47,5}: it opens. Then put "abc" in L1: refused in words.', 'Your Own Data, D1 in Statistics 1Var with some numbers in it: this was never tried on a calculator.'],
 choices=[dict(what="Nigrini's words for the MAD stand only beside 1,000 numbers or more", reason='the limits are for large sets, as in BenfordLab', state='kept as in BenfordLab')], limits='Reading the list D1 of the Statistics app was not tried; the lists L0 to L9 were.')
