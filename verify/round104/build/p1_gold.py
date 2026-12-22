from common import *
def clear(k0,k1):
    t=T(rd('Goldbach',k0)); K='RGB(0,0,0)'; B='RGB(26,61,110)'; R='RGB(190,0,0)'
    t.before('''// ---------------------------------------------------------------
// GLList: shows''',hello('GL','GoldbachLab: Sums of Two Primes','',[
     ('A prime is a whole number that only 1 and itself divide,',30,K),
     ('such as 2, 3, 5, 7, 11 and 13.',44,K),
     ('In 1742 Christian Goldbach guessed that every even',66,B),
     ('number above 2 is a sum of two primes: 10 = 3 + 7.',80,B),
     ('No one has found an even number that fails, and no one',102,K),
     ('has proved that there is none.  This Lab lets you look',116,K),
     ('for yourself.',130,K),
     ('What to do: tap Start, then pick One Even Number.',156,R),
     ('On every screen, Help explains what you are looking at.',170,R),
     ('Menu brings you back to the list of screens.',184,R)],'')+'\n\n'+helps('GL',[
     ('One Even Number',[
      'What you see: every way to write n as a sum of two primes.',
      'Each line runs from the smaller prime p (top) to the',
      'larger prime q (bottom), and p + q = n. The red line is the',
      'pair with the smallest p.',
      '',
      'What to do:',
      'New: type a different even number, from 4 to 20,000.',
      'n-2 and n+2: go to the even number before or after.',
      'Pairs: read the pairs as a list.',
      '',
      'The number expected comes from a formula made in 1923 by',
      'Hardy and Littlewood. It is a prediction, not a proof.']),
     ('Try Each Prime',[
      'What you see: the search for pairs, one prime at a time.',
      'The Lab takes a prime p, works out q = n - p, and asks:',
      'is q a prime too? If it is, p + q is a pair.',
      '',
      'What to do:',
      'Next: try the next prime.',
      'Run: let the Lab try them one after another. Stop: pause.',
      'Again: start over, once every prime has been tried.',
      '',
      'The strip: each prime tried gets a mark. Tall green means',
      'it gave a pair. Short gray means it did not. The red',
      'square shows where you are.']),
     ('The Goldbach Comet',[
      'What you see: one dot for each even number n. The higher',
      'the dot, the more pairs that number has. Red dots are',
      'multiples of 3, which have about twice as many pairs.',
      '',
      'The two gray curves are the pairs expected from a formula',
      'made in 1923: the lower one for numbers with no help from',
      'small primes, the upper one for multiples of 3.',
      '',
      'What to do: Ratio draws pairs found divided by pairs',
      'expected. Dots near the line 1.0 mean the formula works.',
      'Comet goes back. New: type a different range, from 4 to',
      '5,000.'])]))
    t.r('{"Back","Next","","","","Exit"}','{"Back","Next","","","","Menu"}')
    # one even number
    t.r('"n = "+GLFmt(evenN)+"     Prime pairs p + q (p <= q): "+GLFmt(nPairs)','GLFmt(evenN)+" is a sum of two primes in "+GLFmt(nPairs)+waysT')
    t.r('    TEXTOUT_P(GLFmt(evenN)+" is a sum','    IF nPairs==1 THEN waysT:=" way."; ELSE waysT:=" ways."; END;\n    TEXTOUT_P(GLFmt(evenN)+" is a sum')
    t.r('  LOCAL kk, xa, xb, segC, xMid;','  LOCAL kk, xa, xb, segC, xMid, waysT;')
    t.r('"Hardy-Littlewood estimate "+GLFmt1(estV)+"   Ratio "+GLFmt2(nPairs/estV)','"A 1923 formula expects about "+GLFmt1(estV)+".  Found / expected = "+GLFmt2(nPairs/estV)')
    t.r('"4 = 2 + 2 only. The estimate starts at n = 6."','"The only way is 2 + 2.  The formula starts at n = 6."')
    t.r('"Each line joins p to q = n - p. Red: smallest p."','"Each line joins a pair: p on top, q below.  Red: the smallest p."')
    t.r('GLBar({"New","n-2","n+2","Pairs","","Exit"});','GLBar({"New","n-2","n+2","Pairs","Help","Menu"});')
    t.r('    IF act==4 THEN GLList(pList,evenN); END;','    IF act==4 THEN GLList(pList,evenN); END;\n    IF act==5 THEN GLGuide(1); END;')
    t.r('"Prev","Next"','"Back","Next"'); t.r('GLBar({"Back","Next","","","","Back"});','GLBar({"Back","Next","","","","Done"});')
    # try each prime
    t.r('GLBar({"Again","","","","","Exit"});','GLBar({"Again","","","","Help","Menu"});')
    t.r('GLBar({"","Stop","","","","Exit"});','GLBar({"","Stop","","","","Menu"});')
    t.r('GLBar({"Next","Run","","","","Exit"});','GLBar({"Next","Run","","","Help","Menu"});')
    t.r('      IF act<>6 AND act<>2 THEN act:=1; END;','      IF act==5 THEN GLGuide(2); act:=0; END;\n      IF act<>0 AND act<>6 AND act<>2 THEN act:=1; END;')
    t.r('"Primes tried, 2 to n/2.  Tall green: a pair."','"Primes tried so far.  Tall green: gave a pair.  Short gray: did not."')
    t.r('"Done: every prime up to n/2 was tried."','"Done: every prime up to "+GLFmt(evenN/2)+" was tried."')
    t.r('"Primes past n/2 would only repeat the pairs."','"Past "+GLFmt(evenN/2)+", half of n, the same pairs would come up again."')
    t.r('IF evenN==0 THEN RETURN 0; END;\n  // the primes','IF evenN==0 THEN RETURN 0; END;\n  // the primes')
    # comet
    t.r('": "+GLFmt(cntN)+" even numbers, each has a pair"','": all "+GLFmt(cntN)+" even numbers have a pair."')
    t.r('"Most "+GLFmt(maxC)+" at n = "+GLFmt(maxAt)+"   Fewest "+GLFmt(minC)+", last at n = "+GLFmt(minAt)','"Most: "+GLFmt(maxC)+" pairs, at "+GLFmt(maxAt)+".  Fewest: "+GLFmt(minC)+", last at "+GLFmt(minAt)+"."')
    t.r('"Red: multiples of 3. Gray: estimate x1 and x2."','"Each dot: one even number.  Red: multiples of 3.  Gray: expected."')
    t.r('"Upper half: mean ratio "+GLFmt2(sumR/nR)+" ("+GLFmt2(rLo)+" to "+GLFmt2(rHi)+")"','"Found / expected, right half: mean "+GLFmt2(sumR/nR)+" ("+GLFmt2(rLo)+" to "+GLFmt2(rHi)+")"')
    t.r('"Ratio = pairs / Hardy-Littlewood estimate."','"Up: pairs found / pairs expected.  1.0 is a perfect match."')
    t.r('"The ratio starts at n = 6."','"The formula starts at n = 6."')
    t.r('GLBar({"Comet","Ratio","New","","","Exit"});','GLBar({"Comet","Ratio","New","","Help","Menu"});')
    t.r('    IF act==2 THEN useRat:=1; END;','    IF act==2 THEN useRat:=1; END;\n    IF act==5 THEN GLGuide(3); END;')
    t.r('"About the Conjecture","Exit");','"About the Conjecture","Quit");')
    t.within('EXPORT GoldbachLab_Claude()','RETURN GL_N;','  GLTitle("GoldbachLab_Claude");','  GLHello();\n  GLTitle("GoldbachLab_Claude");')
    wr('Goldbach',k1,t.t)
if __name__=='__main__': clear(0,1)
