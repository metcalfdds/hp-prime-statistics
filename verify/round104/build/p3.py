from lib import *
def gold(k0,k1):
    t=T(rd('Goldbach',k0))
    t.r('"In 1742 Christian Goldbach guessed that every even",','"In 1742 Goldbach and Euler came to believe that every",'); t.r('"number above 2 is a sum of two primes: 10 = 3 + 7."','"even number above 2 is a sum of two primes: 10 = 3 + 7."')
    t.r('''    "made in 1923: the lower one for numbers with no help from",
    "small primes, the upper one for multiples of 3.",
    "",
    "What to do: Ratio draws pairs found divided by pairs",
    "expected. Dots near the line 1.0 mean the formula works.",
    "Comet goes back. New: type a different range, from 4 to",
    "5,000."''','''    "made in 1923: the lower one for numbers that no odd prime",
    "divides, such as 1,024, the upper one for multiples of 3.",
    "What to do: Ratio draws pairs found divided by pairs",
    "expected. Dots near the line 1.0 mean the formula works.",
    "Its mean is for the right half of the picture; the",
    "smallest and largest ratios there are in brackets.",
    "Comet: go back. New: type a range, from 4 to 5,000."''')
    t.r('''      // dots: across = n, up = number of pairs
''','''      TEXTOUT_P("Working: drawing...",4,204,1,RGB(60,60,60));
      // dots: across = n, up = number of pairs
''')
    t.r('''      TEXTOUT_P("Each dot: one even number.''','''      RECT_P(0,202,319,217,RGB(255,255,255),RGB(255,255,255));
      TEXTOUT_P("Each dot: one even number.''')
    t.r('''      // the line where the count equals the estimate (ratio 1)
''','''      TEXTOUT_P("Working: drawing...",4,204,1,RGB(60,60,60));
      // the line where the count equals the estimate (ratio 1)
''')
    t.r('''      TEXTOUT_P("Up: pairs found''','''      RECT_P(0,202,319,217,RGB(255,255,255),RGB(255,255,255));
      TEXTOUT_P("Up: pairs found''')
    # Menu works while Run plays
    t.r('''        IF kc==4 THEN act:=6; END;
''','''        IF kc==4 THEN act:=6; END;
        // a tap on Menu leaves; a tap anywhere else stops
        mseL:=mseL(1);
        IF SIZE(mseL)>1 THEN
          IF mseL(2)>=218 AND mseL(1)>=266 THEN act:=6; END;
        END;
''')
    wr('Goldbach',k1,t.t)
def perf(k0,k1):
    t=T(rd('PerfectNumber',k0))
    t.r('" divisors, n too,"','" divisors, with n,"')
    t.r('''    IF nd==2 THEN
      TEXTOUT_P(PNLFmt(nVal)+" is prime.",4,20,1,RGB(0,0,0));''','''    IF nd<3 THEN
      IF nd==1 THEN facT:="1 is not a prime, and no prime divides it."; ELSE facT:=PNLFmt(nVal)+" is prime."; END;
      TEXTOUT_P(facT,4,20,1,RGB(0,0,0));''')
    t.r('IF (act==3 OR act==107 OR act==145) AND pgNo>1 THEN pgNo:=pgNo-1; viewNo:=2; END;','// from the plot, the arrows open the list where it was left\n    IF viewNo==1 AND (act==107 OR act==108 OR act==145 OR act==150) THEN viewNo:=2; act:=0; END;\n    IF (act==3 OR act==107 OR act==145) AND pgNo>1 AND viewNo==2 THEN pgNo:=pgNo-1; END;')
    t.r('IF (act==4 OR act==108 OR act==150) AND pgNo<pgMax THEN pgNo:=pgNo+1; viewNo:=2; END;','IF (act==4 OR act==108 OR act==150) AND pgNo<pgMax AND viewNo==2 THEN pgNo:=pgNo+1; END;')
    wr('PerfectNumber',k1,t.t)
def race(k0,k1):
    import re
    t=T(rd('PrimeRace',k0))
    t.r('"What to do: tap Start, then pick The Race Mod 4."','"What to do: tap Start, then pick the first race."')
    t.r('''    "Chi-square, df and p work as in the Last-Digit Test. A",
    "tiny p means the pattern is not an accident."''','''    "Chi-square adds up the misses from 16 equal boxes; df is",
    "16 - 1. p is the probability of misses this big if the",
    "digits did not matter. Tiny: it is no accident."''')
    t.r('''    "would be four equal parts, 25% each. Repeats are rarer.",
    "",
    "Percent: each row in percent. Counts: go back.",
    "New: change N.",''','''    "would be four equal parts, 25% each. Repeats are rarer.",
    "Percent: each row in percent. Counts: go back.",
    "New: change N.",''')
    t.r('"+"+PRFmtD(topV,1),8,47','PRFmtD(topV,1)+" primes above a quarter",8,47'); t.r('"-"+PRFmtD(topV,1),8,186','PRFmtD(topV,1)+" below",8,186')
    t.r('"Across: x to "+PRFmt(PR_N)+scTxt,120,186','"Across: x to "+PRFmt(PR_N)+scTxt,150,186')
    t.r('''    "has more than a quarter of the primes so far. Below it,",
    "fewer.",
    "",''','''    "has more than a quarter of the primes so far, by as many",
    "primes as the scale says. Below it, fewer.",
    "",''')
    i=t.t.index('PRAbout()\nBEGIN'); j=t.t.index('EXPORT PrimeRaceLab_Claude()')
    t.t=t.t[:i]+t.t[i:j].replace('each class','each team').replace('The classes','The teams').replace('the classes','the teams').replace('no",\n    "class wins','no",\n    "team wins').replace('"class up to x','"team up to x')+t.t[j:]
    wr('PrimeRace',k1,t.t); print([l for l in t.t.split('\n') if 'class' in l and '"' in l])
def spiral(k0,k1):
    t=T(rd('PrimeSpiral',k0))
    t.r('    IF act==5 THEN PSGuide(1); redraw:=1; END;','    // after Help the same dots come back, also when they were random\n    IF act==5 THEN PSGuide(1); redraw:=3; END;')
    t.r('//   redraw  1: a new spiral, 2: the same one with the diagonal switched','//   redraw  1: a new spiral, 2: the same one with the diagonal switched,\n//           3: the same one drawn again')
    t.r('    IF redraw==1 THEN\n      RECT_P(x0-1','    IF redraw<>2 THEN\n      RECT_P(x0-1')
    t.r('    PSTitle("PrimeSpiralLab_Claude: Ulam Spiral");\n  END;\n','  END;\n  IF redraw<>2 THEN PSTitle("PrimeSpiralLab_Claude: Ulam Spiral"); END;\n')
    t.r('''    TEXTOUT_P("Do you see lines?",panX,178,1,RGB(190,0,0));
    TEXTOUT_P("Tap Random to",panX,190,1,RGB(190,0,0));
    TEXTOUT_P("compare.",panX,202,1,RGB(190,0,0));''','''    TEXTOUT_P("Do you see lines?",panX,178,1,RGB(190,0,0));
    IF modeR==0 THEN
      TEXTOUT_P("Tap Random to",panX,190,1,RGB(190,0,0));
      TEXTOUT_P("compare.",panX,202,1,RGB(190,0,0));
    ELSE
      TEXTOUT_P("Fewer than the",panX,190,1,RGB(190,0,0));
      TEXTOUT_P("primes make?",panX,202,1,RGB(190,0,0));
    END;''')
    t.r('''    "Random: scatter as many dots by accident. Tap again to",''','''    "Random: scatter about as many dots by accident. Again:",'''); t.r('"use odd numbers only, and once more for the primes."','"on odd numbers only. Once more: back to the primes."')
    t.r('IF modeR==0 THEN gridT:=" are prime."; ELSE gridT:=" were lit by accident."; END;','IF modeR==0 THEN gridT:="Primes"; ELSE gridT:="Lit by accident"; END;')
    t.r('".  Of the "+PSFmt(side)+" red ones, "+PSFmt(dLit)+gridT','".  "+gridT+" among the "+PSFmt(side)+" red ones: "+PSFmt(dLit)')
    t.r('".  The "+PSFmt(nLit)+" blue ones"+gridT','".  "+gridT+" (blue): "+PSFmt(nLit)+" of "+PSFmt(nTot)')
    t.r('''the black squares of a checkerboard.  So even dots"''','''the black squares of a checkerboard.  So dots put on odd"'''); t.r('"scattered by accident seem to line up."','"squares by accident seem to line up too."')
    t.r('"Bars: random spirals.  Red line far right: the pattern is real."','"Bars: random.  Red line far right: strong evidence of a pattern."')
    t.r('''    "line is the real one. Far to the right means the pattern",
    "is real. p is the probability that a random spiral is at",
    "least that uneven. SD: how spread out the bars are.",''','''    "line is the real one. p is (random spirals at least that",
    "uneven + 1) / (all of them + 1). A small p is strong",
    "evidence of a pattern. SD: how spread out the bars are.",''')
    t.r('''    "z: how many standard deviations the primes found are",
    "above random numbers. Past 3 is far more than luck."''','''    "z: how far above random numbers the count is. Luck alone",
    "seldom gives more than 2, and almost never more than 3."''')
    t.r('''          MSGBOX("That many values would pass 100,000,000. Try fewer.");''','''          REPEAT tk:=tk-1; UNTIL MAX(ABS(cc),ABS(aa*(tk-1)^2+bb*(tk-1)+cc))<100000000 OR tk<11;
          MSGBOX("The answers must stay below 100,000,000. For this formula use at most "+PSFmt(tk)+" values.");''')
    t.r('''"Formulas: n^2 + 1 is prime about 1.4",
    "times as often as random numbers. Why"''','''"Formulas: n^2 + 1 should be prime about 1.4",
    "times as often as random numbers. Why"''')
    wr('PrimeSpiral',k1,t.t)
def twin(k0,k1):
    t=T(rd('TwinPrime',k0))
    t.r('''    "Last: go to the last page. First: go back to page 1.",''','''    "Last and First: jump to the last page or to page 1. The",
    "down and up arrow keys do the same.",''')
    t.r('''    "as many numbers do not give ten times as many pairs."''','''    "as many numbers do not give ten times as many pairs."''')
    t.r('newS:=TPAskW("Number Grid","Show number ",1,99901,gridS,1);\n      IF newS>0 THEN gridS:=10*IP((newS-1)/10)+1; END;','newS:=TPAskW("Number Grid","Show number ",1,100000,gridS,1);\n      IF newS>0 THEN gridS:=MIN(99901,10*IP((newS-1)/10)+1); END;')
    t.r('"median. The mean gap is close to LN(N), the natural",\n    "logarithm of N, which stands under the bars."','"median. The mean gap grows about as fast as LN(N), the",\n    "natural logarithm of N, which stands under the bars."')
    wr('TwinPrime',k1,t.t)
if __name__=='__main__':
    for f in (gold,perf,race,spiral,twin): f(2,3)
