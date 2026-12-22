from lib import *
K='RGB(0,0,0)'; B='RGB(26,61,110)'; R='RGB(190,0,0)'
def go2(k0,k1):
    s=rd('PrimeRace',k0); import re
    s=re.sub(r'\byA\b','yTopA',s); s=re.sub(r'\byB\b','yBotB',s)
    t=T(s); P='PR'
    setver(t,'1.02',['an opening page, a help page for every screen, plain wording; the first race is','  ready in about a tenth of the time (N starts at 30,000 now, not 100,000); number','  fields that take only a number; sources and version shown on the screens.'],'// Version 1.01, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say "probability"')
    keys_lib(t,P); base(t,P,'PrimeRaceLab_Claude','')
    t.r('on the Prime hold at most 10,000 items. The sieve works in blocks of\n//   10,000 numbers and runs','on the Prime hold at most 10,000 items. The sieve works in blocks of\n//   4,725 odd numbers and runs')
    t.func('PRAskN',askw(P).split('\n',3)[3]+'''

// PRAskN: asks for N; returns 0 if cancelled.
PRAskN(titleTxt, oldN)
BEGIN
  RETURN PRAskW(titleTxt,"N = ",100,100000,oldN,30000);
END;''')
    t.r('// PRAskN: asks for N; returns 0 if cancelled or invalid.\nPRAskW','\n'.join(askw(P).split('\n')[:3])+'\nPRAskW')
    t.before('''// ---------------------------------------------------------------
// Screen 1: The Race Mod 4.''',hello(P,'PrimeRaceLab: Prime Races','',[
     ('A prime is a whole number above 1 that only 1 and',30,K),
     ('itself divide: 2, 3, 5, 7, 11, 13, and so on.',44,K),
     ('Put the primes on teams, by their last digit for example,',66,B),
     ('and count up: which team is ahead?',80,B),
     ('In the long run every team gets an equal proportion of',102,K),
     ('the primes.  Yet some teams are in front nearly all the',116,K),
     ('time.  This Lab lets you watch the races.',130,K),
     ('What to do: tap Start, then pick The Race Mod 4.',156,R),
     ('On every screen, Help explains what you are looking at.',170,R),
     ('Menu brings you back to the list of screens.',184,R)]).replace('  PRBar({"","","","","","Start"});','  TEXTOUT_P("PrimeRaceLab version 1.02, December 2026",10,205,1,RGB(120,120,120));\n  PRBar({"","","","","","Start"});')+'\n\n'+helps(P,[
     ('The Race Mod 4',[
      'Divide an odd prime by 4 and the remainder is 1 or 3.',
      '(Mod 4 means: the remainder after dividing by 4.) So there',
      'are two teams: the 1s (5, 13, 17) and the 3s (3, 7, 11).',
      '',
      'What you see: how far the 3s are ahead as you count up to',
      'x. Red above the gray line: the 3s lead. Blue below it:',
      'the 1s lead.',
      '',
      'New: type how far to count, N.',
      'Log: give the small numbers more room. Linear: go back.',
      'Zoom: the first time the 1s ever lead, at 26,861. If N is',
      'smaller than 27,000, Zoom raises it to 27,000.']),
     ('The Race Mod 10',[
      'Every prime above 5 ends in 1, 3, 7 or 9. (Mod 10 means:',
      'the remainder after dividing by 10, the last digit.) So',
      'there are four teams.',
      '',
      'What you see: one line for each last digit, in the color',
      'of its number at the top right. A line above the gray line',
      'has more than a quarter of the primes so far. Below it,',
      'fewer.',
      '',
      'New: type how far to count, N.',
      'Log: give the small numbers more room. Linear: go back.',
      'Look for: 3 and 7 on top, 1 and 9 below.']),
     ('Last-Digit Test',[
      'The question: could the teams all be the same size, apart',
      'from ups and downs that mean nothing?',
      'Observed: how many primes the team has. Expected: how',
      'many it would have if all were equal.',
      'Chi-square adds up the misses: 0 is a perfect match.',
      'df (degrees of freedom) is the number of teams less 1.',
      'p is the probability of a chi-square at least this big if',
      'the teams really were equal. Below 0.05 counts as',
      'evidence that they are not.',
      '',
      'Mod 4 and Mod 10: change teams. New: change N.',
      'The test cannot see who led along the way.']),
     ('Neighbor Pairs',[
      'What you see: the last digit of each prime (rows) against',
      'the last digit of the next prime (columns). The box in row',
      '1, column 3 counts primes ending in 1 whose next prime',
      'ends in 3. Pink boxes are repeats: the same digit twice.',
      '',
      'If the next digit did not care about the last, each row',
      'would be four equal parts, 25% each. Repeats are rarer.',
      '',
      'Percent: each row in percent. Counts: go back.',
      'New: change N.',
      'Chi-square, df and p work as in the Last-Digit Test. A',
      'tiny p means the pattern is not an accident.'])]))
    # race 4
    t.r('"4k+1: "+PRFmt(PR_Mod4(1))+"   4k+3: "+PRFmt(PR_Mod4(2))+"   up to "+PRFmt(PR_N)','"Up to "+PRFmt(PR_N)+": "+PRFmt(PR_Mod4(2))+" primes on team 3, "+PRFmt(PR_Mod4(1))+" on team 1."')
    t.r('"Ahead: 3s "+PRPct(PR_Lead4(1))+"% of x, 1s "+PRPct(PR_Lead4(2))+"%, tied "+PRPct(PR_Lead4(3))+"%"','"The 3s lead "+PRPct(PR_Lead4(1))+"% of the way, the 1s "+PRPct(PR_Lead4(2))+"%.  Tied: "+PRPct(PR_Lead4(3))+"%."')
    t.r('firstTxt:="1s first lead at "+PRFmt(PR_First1);','firstTxt:="The 1s first lead at "+PRFmt(PR_First1)+".";'); t.r('firstTxt:="1s never lead up to N";','firstTxt:="The 1s never lead here.";')
    t.r('scTxt:="x to "+PRFmt(PR_N)+", log.  ";','scTxt:="Across: x to "+PRFmt(PR_N)+", log scale.  ";'); t.r('scTxt:="x to "+PRFmt(PR_N)+", linear.  ";','scTxt:="Across: x to "+PRFmt(PR_N)+".  ";')
    t.r('scTxt:="x from 26,800 to 26,950.  ";','scTxt:="Across: x from 26,800 to 26,950.  ";')
    t.r('"+"+PRFmt(topV),8,47','"3s ahead by "+PRFmt(topV),8,47'); t.r('"-"+PRFmt(topV),8,186','"1s ahead by "+PRFmt(topV),8,186')
    t.r('PRBar({"New","","Full","","","Exit"});','PRBar({"New","","Full","","Help","Menu"});'); t.r('PRBar({"New","Linear","Zoom","","","Exit"});','PRBar({"New","Linear","Zoom","","Help","Menu"});'); t.r('PRBar({"New","Log","Zoom","","","Exit"});','PRBar({"New","Log","Zoom","","Help","Menu"});')
    t.r('    IF act==3 THEN zoomOn:=1-zoomOn; END;','    IF act==3 THEN zoomOn:=1-zoomOn; END;\n    IF act==5 THEN PRGuide(1); END;')
    # race 10
    t.r('"Ending in 1: "+PRFmt(PR_Mod10(1))+"  3: "','"Primes that end in 1: "+PRFmt(PR_Mod10(1))+"  3: "')
    t.r('"% of x in front: 1 "+PRPct(PR_Lead10(1))+"  3 "+PRPct(PR_Lead10(2))+"  7 "+PRPct(PR_Lead10(3))+"  9 "+PRPct(PR_Lead10(4))','"Alone in front, % of the way: 1: "+PRPct(PR_Lead10(1))+"  3: "+PRPct(PR_Lead10(2))+"  7: "+PRPct(PR_Lead10(3))+"  9: "+PRPct(PR_Lead10(4))')
    t.r('"Count minus 1/4 of the total",120,186','"Across: x to "+PRFmt(PR_N)+scTxt,120,186')
    t.r('    IF useLog==1 THEN scTxt:="log"; ELSE scTxt:="linear"; END;\n',''); t.r('    TEXTOUT_P("Across: x to "+PRFmt(PR_N)+scTxt','    IF useLog==1 THEN scTxt:=", log scale"; ELSE scTxt:=""; END;\n    TEXTOUT_P("Across: x to "+PRFmt(PR_N)+scTxt')
    t.r('"Tied for first: "+PRPct(PR_Lead10(5))+"% of x.  x to "+PRFmt(PR_N)+", "+scTxt','"A line above gray has more than a quarter.  Tied: "+PRPct(PR_Lead10(5))+"%."')
    t.r('PRBar({"New","Linear","","","","Exit"});','PRBar({"New","Linear","","","Help","Menu"});'); t.r('PRBar({"New","Log","","","","Exit"});','PRBar({"New","Log","","","Help","Menu"});')
    t.within('PRRace10()\nBEGIN','PRTest()','    IF act==2 THEN useLog:=1-useLog; END;','    IF act==2 THEN useLog:=1-useLog; END;\n    IF act==5 THEN PRGuide(2); END;')
    # keep the columns of every view already drawn for this N
    i=t.t.index('PRRace4()\nBEGIN'); 
    t.within('PRRace4()\nBEGIN','PRRace10()\nBEGIN','    IF doneK<>PR_N+useLog/4+zoomOn/2 THEN\n','''    IF keptN<>PR_N THEN keptL:={{},{},{}}; keptN:=PR_N; END;
    vw:=1+useLog;
    IF zoomOn==1 THEN vw:=3; END;
    IF SIZE(keptL(vw))==0 THEN
''')
    t.within('PRRace4()\nBEGIN','PRRace10()\nBEGIN','      doneK:=PR_N+useLog/4+zoomOn/2;\n    END;\n','''      keptL(vw):={mnL,mxL,topV};
    ELSE
      tmpL:=keptL(vw);
      mnL:=tmpL(1); mxL:=tmpL(2); topV:=tmpL(3);
    END;
''')
    t.within('PRRace4()\nBEGIN','PRRace10()\nBEGIN','  doneK:=-1;\n','  keptN:=-1;      // the columns of the three views, for the N they belong to\n'); t.r('xp, scTxt, firstTxt, doneK;','xp, scTxt, firstTxt, vw;\n  LOCAL keptN, keptL, tmpL;')
    t.within('PRRace10()\nBEGIN','PRTest()','    IF doneK<>PR_N+useLog/4 THEN\n','''    IF keptN<>PR_N THEN keptL:={{},{}}; keptN:=PR_N; END;
    vw:=1+useLog;
    IF SIZE(keptL(vw))==0 THEN
''')
    t.within('PRRace10()\nBEGIN','PRTest()','      doneK:=PR_N+useLog/4;\n    END;\n','''      keptL(vw):={v1,v3,v7,v9,topV};
    ELSE
      tmpL:=keptL(vw);
      v1:=tmpL(1); v3:=tmpL(2); v7:=tmpL(3); v9:=tmpL(4); topV:=tmpL(5);
    END;
''')
    t.within('PRRace10()\nBEGIN','PRTest()','  doneK:=-1;\n','  keptN:=-1;      // the columns of the two views, for the N they belong to\n'); t.r('devL, scTxt, doneK;','devL, scTxt, vw;\n  LOCAL keptN, keptL, tmpL;')
    t.r('// the columns are counted again only when N or the view has changed','// the columns are counted once for each N and view, then kept',2)
    # test
    t.r('"Class",8,122','"Team",8,122'); t.r('"Red line: expected "+PRFmtD(expV,1)','"Red line: expected if all were equal, "+PRFmtD(expV,1)')
    t.r('"p >= 0.05: no evidence against equal proportions."','"p is 0.05 or more: no evidence against equal proportions."'); t.r('"p < 0.05: evidence against equal proportions."','"p is below 0.05: evidence against equal proportions."')
    t.r('"Even so, one class is nearly always ahead."','"The test compares final counts, not who led along the way."')
    t.r('PRBar({"Mod 10","New","","","","Exit"});','PRBar({"Mod 10","New","","","Help","Menu"});'); t.r('PRBar({"Mod 4","New","","","","Exit"});','PRBar({"Mod 4","New","","","Help","Menu"});')
    t.r('    IF act==1 THEN useMod4:=1-useMod4; END;','    IF act==1 THEN useMod4:=1-useMod4; END;\n    IF act==5 THEN PRGuide(3); END;')
    t.r('labL:={"4k+1","4k+3"};','labL:={"1s","3s"};')
    # pairs
    t.r('" neighbor pairs up to "+PRFmt(PR_N)+"."','" pairs of neighbors up to "+PRFmt(PR_N)+": a prime and the next one."')
    t.r('"p ends in",8,64','"A prime ends in",4,64')
    t.r('PRBar({"Counts","New","","","","Exit"});','PRBar({"Counts","New","","","Help","Menu"});'); t.r('PRBar({"Percent","New","","","","Exit"});','PRBar({"Percent","New","","","Help","Menu"});')
    t.r('    IF act==1 THEN usePct:=1-usePct; END;','    IF act==1 THEN usePct:=1-usePct; END;\n    IF act==5 THEN PRGuide(4); END;')
    # about
    t.r('{"Back","Next","","","","Exit"}','{"Back","Next","","","","Menu"}'); t.r('"About the Races","Exit");','"About the Races","Quit");')
    t.r('"Race Mod 4: press Zoom to see x from"','"Race Mod 4: tap Zoom to see x from"')
    t.r('"References are in the PrimeRaceLab notes."','"The next page lists the sources."')
    about(t,P,['Leech (1957), J. London Mathematical Society 32','Littlewood (1914), Comptes Rendus 158','Rubinstein & Sarnak (1994), Experimental Mathematics 3','Granville & Martin (2006), American Mathematical','  Monthly 113 (a friendly introduction)','Lemke Oliver & Soundararajan (2016), Proceedings of the','  National Academy of Sciences 113','The full references are in the PrimeRaceLab notes.'],8)
    t.within('EXPORT PrimeRaceLab_Claude()','WHILE pickNo','  pickNo:=1;\n','  PRHello();\n  pickNo:=1;\n')
    wr('PrimeRace',k1,t.t)
if __name__=='__main__': go2(1,2)
