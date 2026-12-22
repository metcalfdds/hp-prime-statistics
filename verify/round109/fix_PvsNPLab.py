from fixkit import *
S = Src('PvsNPLab_Claude', 'e6c783d'); r = S.r; P = 'PN'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude\n', '''// Version 1.01, 22 Dec 2026, Roger D. Metcalf and Claude:
//   an opening page, a help page for every screen, and a sentence under the chart;
//   Watch the Search counts its answers (it said "No answer" at the end of a search that
//     had found some); Search says what a No means;
//   the search is five times as fast, says about how long it takes, and Esc stops it;
//   Time It repeats the short searches for 0.3 s and shows their average, so that the
//     fitted factor is right on a fast calculator too;
//   a list with something else than whole numbers in it is refused in words.
// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude
''')
r('//      Touch keys: New, Check, Search, All, Target, Exit.', '//      Soft keys: New, Check, Search, All, Help, Menu.')
r('EXPORT PN_Items:=', '// the names of the soft keys now on the screen\nLOCAL pnKeys:={"","","","","",""};\n\nEXPORT PN_Items:=')
S.cut('// PNSearch: tries the groups 0, 1, 2', '// PNGroup: the item numbers', '''// PNSearch: tries the groups 0, 1, 2, ... in order, one after another, and compares
// each sum with the target.  The sums of the 8 groups made of items 1 to 3 are added up
// once; the other items work like a binary counter, one step for every 8 groups.
// stopFirst = 1 stops at the first answer; 0 tries every group.  Esc stops it too.
// Returns {groups tried, answers found, first group number found or -1, 1 when Esc stopped it}.
PNSearch(itemsL, targetV, stopFirst)
BEGIN
  LOCAL nIt, inL, lowL, highS, blk, nBlk;
  LOCAL nAns, firstG, jj, kk;
  nIt:=SIZE(itemsL);
  inL:=MAKELIST(0,jj,1,nIt+1,1);
  lowL:=MAKELIST(0,jj,1,8,1);
  FOR kk FROM 1 TO 4 DO
    lowL(2*kk):=lowL(2*kk-1)+itemsL(1);
  END;
  FOR kk FROM 1 TO 8 DO
    IF POS({3,4,7,8},kk)>0 THEN lowL(kk):=lowL(kk)+itemsL(2); END;
    IF kk>4 THEN lowL(kk):=lowL(kk)+itemsL(3); END;
  END;
  highS:=0; nAns:=0; firstG:=-1;
  blk:=0; nBlk:=2^(nIt-3);
  WHILE blk<nBlk DO
    FOR kk FROM 1 TO 8 DO
      IF highS+lowL(kk)==targetV THEN
        nAns:=nAns+1;
        IF firstG<0 THEN firstG:=8*blk+kk-1; END;
        IF stopFirst==1 THEN RETURN {8*blk+kk,1,firstG,0}; END;
      END;
    END;
    blk:=blk+1;
    IF blk<nBlk THEN
      // add 1 to the binary counter of items 4, 5, 6, ...
      jj:=4;
      WHILE inL(jj)==1 DO
        inL(jj):=0;
        highS:=highS-itemsL(jj);
        jj:=jj+1;
      END;
      inL(jj):=1;
      highS:=highS+itemsL(jj);
      IF (blk MOD 64)==0 THEN IF GETKEY==4 THEN RETURN {8*blk,nAns,firstG,1}; END; END;
    END;
  END;
  RETURN {8*nBlk,nAns,firstG,0};
END;

// PNGood: 1 when ownL is a list of 3 to 15 whole numbers from 1 to 999, 0 when it is not.
PNGood(ownL)
BEGIN
  LOCAL kk;
  IF TYPE(ownL)<>6 THEN RETURN 0; END;
  IF SIZE(ownL)<3 OR SIZE(ownL)>15 THEN RETURN 0; END;
  FOR kk FROM 1 TO SIZE(ownL) DO
    IF TYPE(ownL(kk))<>0 THEN RETURN 0; END;
    IF ownL(kk)<>IP(ownL(kk)) OR ownL(kk)<1 OR ownL(kk)>999 THEN RETURN 0; END;
  END;
  RETURN 1;
END;

// PNSecs: about how many seconds a search of nGrp groups takes on a G1, as text.
PNSecs(nGrp)
BEGIN
  RETURN "About "+PNFmt(MAX(1,ROUND(nGrp*0.00063,0)))+" s on a G1, much less on a G2.  Esc stops.";
END;

// PNTime: a time in milliseconds as text, in ms or in s.
PNTime(msV)
BEGIN
  IF msV<1000 THEN RETURN PNFmt2(msV)+" ms"; END;
  RETURN PNFmt2(msV/1000)+" s";
END;

''')
S.cut('// PNBar: draws six touch keys', '// PNBoxes: draws the items', WAIT % {'P': P, 'k': 'pn'} + hello(P, 'PvsNPLab: Easy to Check, Hard to Find', [
 (30, 'k', 'The puzzle: you have some whole numbers and a target.'), (44, 'k', 'Is there a group of them that adds up to exactly that?'),
 (66, 'b', 'To check an answer is easy: add it up. To find one can be'), (80, 'b', 'hard: each extra number doubles the groups to try.'),
 (102, 'k', 'P versus NP asks if that must be so: can every answer that'), (116, 'k', 'is quick to check also be found quickly?  No one knows,'), (130, 'k', 'and a proof is worth a prize of $1,000,000.'),
 (156, 'r', 'What to do: tap Start, then pick The Puzzle.'), (170, 'r', 'On every screen, Help explains what you are looking at.'), (184, 'r', 'Menu brings you back to the list of screens.')], 'PvsNPLab version 1.01') + guide(P, [
 ['The Puzzle', 'What you see: your numbers, called items, in numbered boxes,', 'and a target. A group is any choice of the items.', '',
  'What to do:', 'Check: type a group yourself, by the item numbers: {1,3,4}.', 'Search: the calculator tries one group after another and', 'stops at the first that adds up to the target.', 'All: it tries every group and counts the answers.',
  'New: other items, or only a new target.', '', '3 to 15 items: 15 make 32,768 groups, and one more would', 'double the wait. Items are whole numbers from 1 to 999.'],
 ['Watch the Search', 'What you see: the search, one group at a time. Yellow boxes', 'are the items in the group now being tried.', '',
  'The groups are numbered 0, 1, 2, ... The number written in', 'binary (only 0s and 1s) says which items are in: 1 means', 'in, 0 means left out. The last digit is item 1, the one', 'before it is item 2, and so on.', '', 'Next: try the next group. Run: let the Lab go on by itself.',
  'Go on: search for another answer. Again: start over.', 'New items: The Puzzle, then New.'],
 ['How Fast It Grows', 'Chart: how many steps n items need. Blue: to check a group.', 'Red: to try every group. Each line on the picture is 1,000', 'times the one below it (a log scale), so the straight red', 'line grows very fast: 2^n doubles with every item.', '',
  'Table: how long the search would take on a computer that', 'tries 1 billion groups a second.', '', 'Time It, then Run: real searches on this calculator. Short', 'ones are repeated for 0.3 s, and you see their average.',
  'A line is fitted to the logs of the times: its slope gives', 'the factor for each extra item. Doubling would be 2.00.']]))
# ---- new puzzle
S.cut('  LOCAL pick, nIt, okIn, ownL, kk, bad, tgt;', '  IF pick==3 THEN\n    PN_Items', '''  LOCAL pick, nIt, okIn, ownL, tgt;
  pick:=0;
  CHOOSE(pick,"New Puzzle","Random items","Type my own items","The 10-item example","Only a new target");
  IF pick==0 THEN RETURN 0; END;
  IF pick==1 THEN
    nIt:=SIZE(PN_Items);
    REPEAT
      okIn:=INPUT({{nIt,[0]}},"Random Items",{"n = "},{"How many items, a whole number from 3 to 15"},{10});
      IF okIn==0 THEN RETURN 0; END;
      IF nIt<>IP(nIt) OR nIt<3 OR nIt>15 THEN okIn:=2; MSGBOX("Please enter a whole number of items from 3 to 15."); END;
    UNTIL okIn==1;
    PNRandom(nIt);
  END;
  IF pick==2 THEN
    ownL:=PN_Items;
    okIn:=INPUT(ownL,"Your Own Items","Items: ","3 to 15 whole numbers, 1 to 999, as {3,34,4,12}");
    IF okIn==0 THEN RETURN 0; END;
    IF PNGood(ownL)==0 THEN
      MSGBOX("Use a list of 3 to 15 whole numbers, each from 1 to 999, in braces, such as {3,34,4,12}. The old puzzle is still there.");
      RETURN 0;
    END;
  END;
  IF pick==2 OR pick==4 THEN
    tgt:=PN_Target;
    REPEAT
      okIn:=INPUT({{tgt,[0]}},"Target",{"Target: "},{"A whole number from 1 to 15,000"},{9});
      IF okIn==0 THEN RETURN 0; END;
      IF tgt<>IP(tgt) OR tgt<1 OR tgt>15000 THEN okIn:=2; MSGBOX("Please enter a whole number from 1 to 15,000 for the target."); END;
    UNTIL okIn==1;
    IF pick==2 THEN PN_Items:=ownL; END;
    PN_Target:=tgt;
  END;
''')
# ---- the puzzle
r('  LOCAL grpL, tgtNew;\n', '  LOCAL grpL;\n')
r('PNBar({"New","Check","Search","All","Target","Exit"});\n    act:=PNWait();\n    IF act==104 THEN act:=6; END;', 'PNBar({"New","Check","Search","All","Help","Menu"});\n    act:=PNWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN PNGuide(1); END;')
S.cut('    IF act==5 THEN\n      tgtNew:=tgt;', '    IF act==2 THEN\n      // Check', '')
r('              IF pickL(kk)<>IP(pickL(kk)) OR pickL(kk)<1 OR pickL(kk)>nIt THEN bad:=1; END;', '              IF TYPE(pickL(kk))<>0 THEN\n                bad:=1;\n              ELSE\n                IF pickL(kk)<>IP(pickL(kk)) OR pickL(kk)<1 OR pickL(kk)>nIt THEN bad:=1; END;\n              END;')
r('"Use item numbers from 1 to "+PNFmt(nIt)+", each once, in braces."', '"Use item numbers from 1 to "+PNFmt(nIt)+", each once, in braces, such as {1,3}. They are the small numbers above the boxes."')
S.cut('          line1:="You chose items "+PNNames(pickL)+".";', '        END;\n      END;\n    END;\n\n    IF act==3', '''          line1:="Your items: "+PNNames(pickL)+".";
          IF sumV==tgt THEN
            line2:="They add up to "+PNFmt(sumV)+": that IS an answer.";
            markC:=RGB(140,220,140);
          ELSE
            line2:="They add up to "+PNFmt(sumV)+", not "+PNFmt(tgt)+": not an answer.";
            markC:=RGB(255,170,160);
          END;
          line3:="The check: "+PNFmt(SIZE(pickL))+IFTE(SIZE(pickL)==1," number"," numbers")+" to add, and 1 comparison.";
          line4:="A check never needs more than "+PNFmt(nIt)+" additions.";
          line5:="To find an answer may take all "+PNFmt(nGroups)+" groups."; line6:="";
''')
r('TEXTOUT_P("Searching up to "+PNFmt(nGroups)+" groups...",8,110,2,RGB(0,0,0));', 'TEXTOUT_P("Searching up to "+PNFmt(nGroups)+" groups ...",8,100,2,RGB(0,0,0));\n      TEXTOUT_P(PNSecs(nGroups),8,122,1,RGB(90,90,90));')
S.cut('      IF act==3 THEN\n        line1:="Search: tried', '    END;\n  END;\n  RETURN 0;', '''      IF res(4)==1 THEN
        line1:="Stopped after "+PNFmt(res(1))+" of "+PNFmt(nGroups)+" groups.";
      ELSE
        IF act==3 THEN
          line1:="Search: tried "+PNFmt(res(1))+" of "+PNFmt(nGroups)+" groups.";
        ELSE
          line1:="All: tried every one of the "+PNFmt(nGroups)+" groups.";
        END;
      END;
      line4:=""; line6:="";
      IF res(3)>=0 THEN
        line2:="First answer: group "+PNFmt(res(3))+", items";
        line3:=PNNames(grpL)+".";
        IF act==4 THEN line4:="Groups that add up to "+PNFmt(tgt)+": "+PNFmt(res(2))+IFTE(res(4)==1," so far.","."); ELSE line4:="Tap All to try every group and count the answers."; END;
        line5:="To check this answer took "+PNFmt(SIZE(grpL))+IFTE(SIZE(grpL)==1," number"," numbers")+" to add.";
      ELSE
        IF res(4)==1 THEN
          line2:="No answer among those.  The rest were not tried."; line3:=""; line5:="";
        ELSE
          line2:="No group adds up to "+PNFmt(tgt)+".  The answer is No.";
          line3:="To be sure of a No, it had to try every group.";
          line5:="A Yes is quick to check. For a No, no quick way is known.";
          line4:="";
        END;
      END;
      line6:="Time on this calculator: "+PNTime(msV)+".";
''')
r('    TEXTOUT_P(line2,10,110,1,RGB(0,0,0));\n    TEXTOUT_P(line3,10,130,1,RGB(0,0,0));\n    TEXTOUT_P(line4,10,144,1,RGB(0,0,0));\n    TEXTOUT_P(line5,10,164,1,RGB(0,0,0));\n    TEXTOUT_P(line6,10,178,1,RGB(0,0,0));',
  '    TEXTOUT_P(line2,10,112,1,RGB(0,0,0));\n    TEXTOUT_P(line3,10,126,1,RGB(0,0,0));\n    TEXTOUT_P(line4,10,146,1,RGB(0,0,0));\n    TEXTOUT_P(line5,10,166,1,RGB(0,70,200));\n    TEXTOUT_P(line6,10,190,1,RGB(90,90,90));')
# ---- watch
r('  LOCAL boxC, msgTxt, msgC, atEnd;', '  LOCAL boxC, msgTxt, msgC, atEnd, nAns;')
r('  grpNo:=0; runSum:=0; found:=0;\n  inL', '  grpNo:=0; runSum:=0; found:=0; nAns:=0;\n  inL')
r('"Read binary right to left: the last digit is item 1.",8,108', '"1 = in the group, 0 = left out.  The last digit is item 1.",8,108')
r('msgTxt:="Match!  Found after "+PNFmt(grpNo+1)+" tries."; msgC', 'msgTxt:="Match!  Answer "+PNFmt(nAns)+", after "+PNFmt(grpNo+1)+" tries."; msgC')
r('msgTxt:="Too small: keep looking."; ELSE msgTxt:="Too big: keep looking."; END;', 'msgTxt:="Too small: not an answer."; ELSE msgTxt:="Too big: not an answer."; END;')
r('IF grpNo==lastG THEN msgTxt:="Tried all "+PNFmt(lastG+1)+" groups.  No answer."; END;', 'IF grpNo==lastG THEN msgTxt:="Tried all "+PNFmt(lastG+1)+" groups: "+IFTE(nAns==0,"no answer.",PNFmt(nAns)+IFTE(nAns==1," answer."," answers.")); END;')
r('PNBar({"Again","Go on","","","","Exit"});', 'PNBar({"Again","Go on","","","Help","Menu"});'); r('PNBar({"Again","","","","","Exit"});', 'PNBar({"Again","","","","Help","Menu"});')
r('PNBar({"","Stop","","","","Exit"});', 'PNBar({"","Stop","","","",""});'); r('PNBar({"Next","Run","","","","Exit"});', 'PNBar({"Next","Run","","","Help","Menu"});')
r('''      IF act==104 THEN act:=6; END;
      IF act<>6 THEN
        IF found==1''', '''      IF act==104 THEN act:=6; END;
      IF act==130 OR act==108 THEN act:=1; END;
      IF act==5 THEN PNGuide(2); END;
      IF act<>1 AND act<>2 AND act<>6 THEN act:=0; END;
      IF act==1 OR act==2 THEN
        IF found==1''')
r('              grpNo:=0; runSum:=0; found:=0;\n', '              grpNo:=0; runSum:=0; found:=0; nAns:=0;\n')
r('IF runSum==tgt THEN found:=1; autoOn:=0; END;', 'IF runSum==tgt THEN found:=1; autoOn:=0; nAns:=nAns+1; END;')
# ---- grow
r('      TEXTOUT_P("Steps for n items, on a log scale.",4,20,1,RGB(0,0,0));', '      TEXTOUT_P("Steps for n items.  Each gray line is 1,000 times the last.",4,20,1,RGB(0,0,0));')
r('RECT_P(30,34,316,200,RGB(160,160,160),RGB(248,248,248));\n      FOR kk FROM 0 TO 12', 'RECT_P(30,34,316,190,RGB(160,160,160),RGB(248,248,248));\n      FOR kk FROM 0 TO 12')
for a in ('ya:=IP(198-kk/13*160);', 'IP(198-40*LOG(2)/13*160)', 'ya:=IP(198-LOG(kk)/13*160); yb:=IP(198-LOG(kk+1)/13*160);'): r(a, a.replace('198', '188').replace('160', '150'))
r('LINE_P(32,198,314,', 'LINE_P(32,188,314,'); r('TEXTOUT_P(PNFmt(kk),xa-4,202,1', 'TEXTOUT_P(PNFmt(kk),xa-IFTE(kk==40,11,4),192,1')
r('TEXTOUT_P("Check: at most n additions",150,160,1', 'TEXTOUT_P("Check: at most n additions",150,146,1')
r('TEXTOUT_P("Across: n items",230,20,1,RGB(90,90,90));', 'TEXTOUT_P("n items",130,192,1,RGB(90,90,90));\n      TEXTOUT_P("Checking stays easy.  Searching doubles with every item.",4,206,1,RGB(74,29,79));')
S.cut('        TEXTOUT_P("Each tries every group (the target is",8,96', '      ELSE\n        bigMs:=1;', '''        TEXTOUT_P("Each one tries every group: the target is impossible.",8,96,1,RGB(0,0,0));
        TEXTOUT_P("So n items mean 2^n groups.",8,112,1,RGB(0,0,0));
        TEXTOUT_P("All six take about 15 s on a G1.  Esc stops them.",8,132,1,RGB(90,90,90));
''')
r('  LOCAL ly;\n  LOCAL oneR;', '  LOCAL ly, yMin;\n  LOCAL oneR;')
r('        yMax:=LOG(MAX(bigMs,10));\n', '        yMin:=LOG(timeMs(1));\n        FOR kk FROM 2 TO SIZE(timeMs) DO yMin:=MIN(yMin,LOG(timeMs(kk))); END;\n        yMax:=MAX(LOG(bigMs),yMin+0.1)-yMin;\n')
r('TEXTOUT_P(PNFmt2(timeMs(kk)/1000)+" s",96,ya', 'TEXTOUT_P(PNTime(timeMs(kk)),84,ya'); r('TEXTOUT_P("Time",96,36', 'TEXTOUT_P("Time",84,36')
r('ly:=LOG(MAX(timeMs(kk),1));', 'ly:=LOG(timeMs(kk));', 2); r('ya:=IP(136-ly/yMax*98);', 'ya:=IP(134-(ly-yMin)/yMax*84);')
r('ya:=IP(136-(mFit+slopeV*4)/yMax*98);', 'ya:=IP(134-(mFit+slopeV*4-yMin)/yMax*84);'); r('yb:=IP(136-(mFit+slopeV*14)/yMax*98);', 'yb:=IP(134-(mFit+slopeV*14-yMin)/yMax*84);')
r('TEXTOUT_P("Doubling would be 2.00.",4,178,1,RGB(0,70,200));', 'TEXTOUT_P("Doubling would be 2.00.",4,178,1,RGB(0,70,200));\n        TEXTOUT_P("Across: n.  Up: the time, on a log scale.",4,198,1,RGB(90,90,90));')
r('    PNBar({"Chart","Table","Time It","Run","","Exit"});\n    act:=PNWait();\n    IF act==104 THEN act:=6; END;', '    PNBar({"Chart","Table","Time It","Run","Help","Menu"});\n    act:=PNWait();\n    IF act==104 THEN act:=6; END;\n    IF act==5 THEN PNGuide(3); END;')
S.cut('      timeMs:={};\n      FOR kk FROM 1 TO SIZE(timeN) DO', '    END;\n  END;\n  RETURN 0;', '''      timeMs:=PNTimes(timeN);
      IF SIZE(timeMs)>0 THEN PN_Times:=timeMs; END;
''')
r('// Screen 3: How Fast It Grows.  Chart,', '''// PNTimes: the average time in milliseconds of a full search of random items, for each
// number of items in timeN.  Returns an empty list when Esc stops it.
PNTimes(timeN)
BEGIN
  LOCAL kk, jj, itemsL, res, nRep, t0;
  LOCAL outL;
  outL:={};
  FOR kk FROM 1 TO SIZE(timeN) DO
    PNTitle("PvsNPLab_Claude: How Fast It Grows");
    TEXTOUT_P("Timing "+PNFmt(timeN(kk))+" items: "+PNFmt(2^timeN(kk))+" groups ...",8,100,2,RGB(0,0,0));
    TEXTOUT_P("All six take about 15 s on a G1.  Esc stops them.",8,122,1,RGB(90,90,90));
    itemsL:=MAKELIST(0,jj,1,timeN(kk),1);
    FOR jj FROM 1 TO timeN(kk) DO itemsL(jj):=RANDINT(1,99); END;
    // one search may be too short to time: repeat it until 0.3 s have passed
    nRep:=0;
    t0:=TICKS;
    REPEAT
      res:=PNSearch(itemsL,-1,1);
      nRep:=nRep+1;
    UNTIL TICKS-t0>=300 OR res(4)==1;
    IF res(4)==1 THEN RETURN {}; END;
    outL(kk):=(TICKS-t0)/nRep;
  END;
  RETURN outL;
END;

// ---------------------------------------------------------------
// Screen 3: How Fast It Grows.  Chart,''')
# ---- about
r('"14 items and reports 10^slope, the factor",\n    "each extra item multiplies the time by.",\n    "Expect a value near 2. Small searches are",\n    "left out because timer overhead blurs them."', '"14 items and reports 10^slope, the factor",\n    "each extra item multiplies the time by.",\n    "Expect a value near 2. 4 and 6 items are left",\n    "out: getting ready takes much of their time."')
r('"Tap Target and enter 3: no group works, and",', '"New, Only a new target, 3: no group works, and",')
r('PNBar({"Back","Next","","","","Exit"});', 'PNBar({"Back","Next","","","","Menu"});')
r('  LOCAL pickNo;\n  pickNo:=1;', '  LOCAL pickNo;\n' + SET + '  // a list or a target changed from Home to something that is no puzzle gives way to the example\n  IF PNGood(PN_Items)==0 THEN PN_Items:={12,7,31,18,25,9,40,14,22,5}; PN_Target:=100; END;\n  IF TYPE(PN_Target)<>0 THEN PN_Target:=100; END;\n  IF PN_Target<1 OR PN_Target>15000 OR PN_Target<>IP(PN_Target) THEN PN_Target:=100; END;\n  PNHello();\n  pickNo:=1;')
r('"About P vs NP","Exit");', '"About P vs NP","Quit");')
finish(S)

META = dict(ver='1.01', new=[
 'It opens with a page that says what the Lab is for and what to do first. Every screen has a Help key and a Menu key.',
 'Watch the Search counts its answers. After one or more matches it said "Tried all 8 groups. No answer." at the end; now it says "Tried all 8 groups: 2 answers."',
 'After a search with no answer the page no longer says that checking the answer took at most n additions. It says that a No had to try every group.',
 'The search is still one group after another, in the same order, but takes about 4 steps a group, not 14: 15 items take about 21 s on a G1 (78 s before). It says about how long it takes, and Esc stops it.',
 'Time It repeats a short search until 0.3 s have passed and shows the average, so that the fitted factor is also right on the Virtual Calculator, where 4 to 10 items took less than a millisecond. All six take about 15 s on a G1 (52 s before; the page said "several seconds").',
 'The first answer of a long puzzle has a line of its own: with 12 items or more it ran off the screen. The number 40 under the chart is whole.',
 'New has a fourth choice, Only a new target, in place of the Target key. A list with anything but whole numbers in it is refused in words. A puzzle changed from Home to something that is no puzzle gives way to the 10-item example.',
 'In Watch the Search only Next, Enter and Right go on; any other key or tap changes nothing.'],
 fixed=[('Watch the Search said "No answer" at the end of a search that had found answers', 'The last sentence did not ask how many matches there had been'),
  ('After a search without an answer the page still spoke of checking the answer', 'One text for both outcomes'),
  ('The timed searches were said to take several seconds; they took about 52 s on the older calculator', 'The time had been guessed, not worked out'),
  ('The items of a long answer ran off the screen', 'The line was made for short ones'), ('A list inside the list of items stopped the program', 'Nothing asked whether each item is a number')],
 steps=['The Puzzle: Check {1,3,4,5,8}: "that IS an answer". Search: 158 of 1,024 groups. All: 12 groups. Write down the times.', 'New, Only a new target, 3, then Search: the answer is No, and every line is whole.', 'New, Random items, 15, then All: write down the seconds (about 21 s expected on a G1). Again, and press Esc after a second: it stops.',
  'New, Type my own items: {1,2,3}, target 3. Menu, Watch the Search: Next to the first match, Go on to the second, Go on, then Next to the end: "Tried all 8 groups: 2 answers."', 'How Fast It Grows: Time It, Run: the times grow and the factor is near 2.00.'], choices=[], limits='')
