from common import *
def clear(k0,k1):
    t=T(rd('TwinPrime',k0)); K='RGB(0,0,0)'; B='RGB(26,61,110)'
    t.before('''// ---------------------------------------------------------------
// TPSieve: finds every prime''',hello('TP','TwinPrimeLab: Twin Primes','',[
     ('A prime is a whole number that only 1 and itself divide,',30,K),
     ('such as 2, 3, 5, 7, 11 and 13.',44,K),
     ('Twin primes are two primes that are 2 apart, such as',66,B),
     ('11 and 13, or 41 and 43.',80,B),
     ('Do the twin pairs ever run out?  Nobody knows.  This Lab',102,K),
     ('lets you find them, count them, and see how close a',116,K),
     ('100-year-old prediction comes.',130,K),
     ('What to do: tap Start, then pick Twin Primes up to N.',156,'RGB(190,0,0)'),
     ('On every screen, Help explains what you are looking at.',170,'RGB(190,0,0)'),
     ('Menu brings you back to the list of screens.',184,'RGB(190,0,0)')],'')+'\n\n'+helps('TP',[
     ('Twin Primes up to N',[
      'What you see: every pair of primes that are 2 apart, up to',
      'the number N. The first line counts them.',
      '',
      'What to do:',
      'New: type a different N, from 10 to 100,000.',
      'Back and Next: turn the page. The left and right arrow',
      'keys do the same.',
      'Last: go to the last page. There it changes to First.',
      '',
      'Try this: compare N = 1,000 with N = 10,000. Ten times',
      'as many numbers do not give ten times as many pairs.']),
     ('Count vs Prediction',[
      'What you see: the blue steps count the twin pairs up to x.',
      'The red curve is a prediction made in 1923 by the',
      'mathematicians Hardy and Littlewood. It is not proven.',
      '',
      'What to do:',
      'New: type a different N, from 10 to 100,000.',
      'Log: give the small numbers more room. Linear: go back.',
      'Ratio: draw pairs found divided by pairs predicted.',
      'The gray line is 1, a perfect match. Count: go back.',
      '',
      'What it means: the closer blue is to red, or the ratio is',
      'to 1, the better the prediction.']),
     ('Gaps Between Primes',[
      'What you see: a gap is how far it is from one prime to the',
      'next. Each bar counts the gaps of one size.',
      'A gap of 2 (red) is a twin pair.',
      '',
      'What to do: Hist shows the bars, Table shows the counts,',
      'and New changes N.',
      '',
      'Words used: the mean is the average gap. The median is the',
      'middle gap. SD (standard deviation) says how spread out',
      'the gaps are. A few long gaps pull the mean above the',
      'median. The mean gap is close to LN(N), the natural',
      'logarithm of N: about 9.2 for N = 10,000.']),
     ('Number Grid',[
      'What you see: 100 numbers in a row, ten to a line.',
      'Blue is a prime. Red is a twin prime. Gray is not a prime.',
      '',
      'What to do:',
      '-100 and +100: move one block down or up.',
      '+1000: jump ahead. The up and down arrow keys move',
      'by 1,000 either way.',
      'New: type where the block starts.',
      '',
      'What it means: twin primes thin out as the numbers grow,',
      'but they keep turning up. A red prime near an edge can',
      'have its twin in the next block.'])]))
    # one word for one thing: Menu goes back to the menu, Quit ends
    t.r('{"Back","Next","","","","Exit"}','{"Back","Next","","","","Menu"}')
    t.r('"","","Exit"});','"","Help","Menu"});',5)            # count (4 bars), gaps
    # list
    t.within('TPListScreen()','// Screen 2:','TEXTOUT_P("Page "+TPFmt(pgNo)+" of "+TPFmt(pgMax)+".  Each pair is p and p + 2.",4,32,1,RGB(90,90,90));',
       'TEXTOUT_P("Each pair is two primes that are 2 apart.  Page "+TPFmt(pgNo)+" of "+TPFmt(pgMax)+".",4,32,1,RGB(90,90,90));')
    t.r('    TPBar({"New","Back","Next","First","Last","Exit"});','''    IF pgNo==pgMax AND pgMax>1 THEN
      TPBar({"New","Back","Next","First","Help","Menu"});
    ELSE
      TPBar({"New","Back","Next","Last","Help","Menu"});
    END;''')
    t.r('''    IF act==4 THEN pgNo:=1; END;
    IF act==5 THEN pgNo:=pgMax; END;''','''    IF act==4 THEN
      IF pgNo==pgMax THEN pgNo:=1; ELSE pgNo:=pgMax; END;
    END;
    IF act==5 THEN TPGuide(1); END;''')
    # count
    t.r('TEXTOUT_P("Up to "+TPFmt(nMax)+": "+TPFmt(TP_Count)+" pairs.  Predicted "+TPFmtD(hlN,1)+".",4,20,1,RGB(0,0,0));',
        'TEXTOUT_P("Up to "+TPFmt(nMax)+": "+TPFmt(TP_Count)+" pairs found, about "+TPFmtD(hlN,1)+" predicted.",4,20,1,RGB(0,0,0));')
    t.r('TEXTOUT_P("Actual / predicted = "+TPFmtD(TP_Count/hlN,3),4,32,1,RGB(0,0,0));',
        'TEXTOUT_P("Found / predicted = "+TPFmtD(TP_Count/hlN,3)+".  A ratio of 1 is a perfect match.",4,32,1,RGB(0,0,0));')
    t.r('TEXTOUT_P(TPFmt(topV)+" pairs",8,47,1,RGB(90,90,90));','TEXTOUT_P("Top: "+TPFmtD(topV,1),8,47,1,RGB(90,90,90));')
    t.r('"Blue: actual count   Red: predicted"','"Blue: pairs found   Red: predicted"')
    t.r('"Actual count / predicted count"','"Pairs found / pairs predicted"')
    t.r('    IF act==3 THEN useRatio:=1-useRatio; END;','    IF act==3 THEN useRatio:=1-useRatio; END;\n    IF act==5 THEN TPGuide(2); END;')
    # gaps
    t.r('TEXTOUT_P(TPFmt(totG)+" gaps.  Mean "+','TEXTOUT_P(TPFmt(totG)+" gaps up to "+TPFmt(nMax)+".  Mean "+')
    t.r('TEXTOUT_P("N = "+TPFmt(nMax)+"  Largest "+TPFmt(TP_MaxGap)+" after "+TPFmt(TP_MaxAt)+"  ln N = "+TPFmtD(LN(nMax),1),4,32,1,RGB(0,0,0));',
        'TEXTOUT_P("A gap of 2 (red) is a twin pair.  Longest gap: "+TPFmt(TP_MaxGap)+", after "+TPFmt(TP_MaxAt)+".",4,32,1,RGB(0,0,0));')
    t.r('TEXTOUT_P("Red: gap 2, "+TPFmt(TP_Gaps(1))+" twin pairs.  Most','TEXTOUT_P(TPFmt(TP_Gaps(1))+" twin pairs.  Most')
    t.within('TPGapScreen()','// Screen 4:','''    IF act==3 THEN
      newN''','''    IF act==5 THEN TPGuide(3); END;
    IF act==3 THEN
      newN''')
    # grid: the prediction is now the formula's own difference over the block, not one midpoint (wrong near 1: 8.5 for 13.5)
    t.r('''    midV:=MAX(gridS+50,3);
    expTw:=2*0.6601618158*100/(LN(midV)^2);''','''    // the predicted count up to the block's end, less the count before it
    expTw:=TPHL(gridS+99)-TPHL(gridS-1);''')
    t.r('nPr, nTw, isTw, txC, midV, expTw;','nPr, nTw, isTw, txC, expTw;')
    t.r('TEXTOUT_P("Hardy-Littlewood expects about "+TPFmtD(expTw,1)+" pairs here.",4,32,1,RGB(90,90,90));',
        'TEXTOUT_P("A prediction made in 1923 gives about "+TPFmtD(expTw,1)+" pairs here.",4,32,1,RGB(90,90,90));')
    t.r('TPBar({"New","-100","+100","-1000","+1000","Exit"});','TPBar({"New","-100","+100","+1000","Help","Menu"});')
    t.r('"First number of the block, 1 to 99,901"','"1 to 99,901 (the block starts at 1, 11, 21...)"')
    t.r('''    IF act==4 OR act==112 THEN gridS:=MAX(1,gridS-1000); END;
    IF act==5 OR act==102 THEN gridS:=MIN(99901,gridS+1000); END;''','''    IF act==112 THEN gridS:=MAX(1,gridS-1000); END;
    IF act==4 OR act==102 THEN gridS:=MIN(99901,gridS+1000); END;
    IF act==5 THEN TPGuide(4); END;''')
    t.r('''"About the Conjecture","Exit");''','''"About the Conjecture","Quit");''')
    t.within('EXPORT TwinPrimeLab_Claude()','RETURN TP_Count','  pickNo:=1;\n','  TPHello();\n  pickNo:=1;\n')
    wr('TwinPrime',k1,t.t)
if __name__=='__main__': clear(0,1)
