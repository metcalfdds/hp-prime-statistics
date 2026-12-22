from fixkit import *
S = Src('LogicLab_Claude', 'e6c783d'); r = S.r; P = 'LL'
if not S.t.startswith('#pragma'): S.t = '#pragma mode( separator(.,;) integer(h32) )\n' + S.t
r('// Version 1.02, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say', '''// Version 1.03, 22 Dec 2026, Roger D. Metcalf and Claude:
//   Venn: Syllogisms checks an argument in under a second (it took 15 seconds, after every key);
//   with Import on, its picture shows the X that Import puts there;
//   Back on the keypad goes back one step and keeps what was built (Cancel lost it);
//   premises that contradict each other: the reason given no longer says "only because";
//   an opening page, and a help page for every screen.
// Version 1.02, 21 Dec 2026, Roger D. Metcalf and Claude: the screens say''')
r('EXPORT LL_Kind:="";', '// the names of the soft keys now on the screen\nLOCAL llKeys:={"","","","","",""};\n\nEXPORT LL_Kind:="";')
r('LLWait();\nLLTFs(valV);', 'LLWait(okL, tileOn);\nLLHello();\nLLGuide(pgNo);\nLLBusy(titleTxt, msgTxt);\nLLTFs(valV);')
r('LLSyHolds(stmt, patNo);\nLLSyCheck(stL, importOn);\n', 'LLHits(regL);\nLLSyCheck(stL, importOn);\n')
W = '''// LLBar: the six soft keys.  keyNames is a list of six names; an empty
// name leaves a key blank.
LLBar(keyNames)
BEGIN
  llKeys:=keyNames;
  DRAWMENU(keyNames);
END;

// LLWait: waits for a tap on a named soft key, or for a key that means
// something here: Esc, Enter, or one of the key numbers in okL.  Any other
// key or tap is ignored, so a stray one changes nothing.  Returns 1 to 6
// for the soft keys, 201 to 218 for the 18 tiles of the statement keypad
// (when tileOn is 1), or 100 + key number (Esc 104, Enter 130, Backspace
// 119, Up 102, Left 107, Right 108, Down 112).
LLWait(okL, tileOn)
BEGIN
  LOCAL kc, mseL, tapPt, slotN, got, held, stopAt;
  // empty any key left over from a menu, a form or a long job (one second at most)
  stopAt:=TICKS+1000;
  REPEAT kc:=GETKEY; UNTIL kc<0 OR TICKS>stopAt;
  // a finger already on the screen does not count until it has been lifted
  held:=1;
  got:=0;
  WHILE got==0 DO
    kc:=GETKEY;
    IF kc==4 OR kc==30 THEN got:=100+kc; END;
    IF kc>=0 AND got==0 THEN
      IF POS(okL,kc)>0 THEN got:=100+kc; END;
    END;
    mseL:=MOUSE;
    tapPt:=mseL(1);
    IF SIZE(tapPt)==0 THEN
      held:=0;
    ELSE
      IF held==0 AND SIZE(tapPt)>1 THEN
        held:=1;
        slotN:=MAX(1,MIN(6,IP(tapPt(1)/53.3)+1));
        IF tapPt(2)>=218 THEN
          IF llKeys(slotN)<>"" THEN got:=slotN; END;
        END;
        IF tileOn==1 AND tapPt(2)>=100 AND tapPt(2)<=215 THEN
          got:=200+MIN(2,IP((tapPt(2)-100)/39))*6+slotN;
        END;
      END;
    END;
  END;
  // wait for the finger to lift, so a lift cannot fall on the next screen
  // (a CHOOSE box, say) and cancel it
  REPEAT mseL:=MOUSE; UNTIL SIZE(mseL(1))==0;
  RETURN got;
END;

// LLBusy: a "Working" screen while a table is worked out.
LLBusy(titleTxt, msgTxt)
BEGIN
  LLTitle(titleTxt);
  TEXTOUT_P(msgTxt,8,110,2,RGB(0,0,0));
END;

'''
H = hello(P, 'LogicLab: What Follows from What?', [
 (30, 'k', 'Build a statement from the letters P to T with not, and, or,'), (44, 'k', 'and if-then. The Lab shows its truth table: whether it is'), (58, 'k', 'true or false in every possible case.'),
 (80, 'b', 'With that you can check whether two statements say the'), (94, 'b', 'same thing, and whether a conclusion really follows from'), (108, 'b', 'its premises.  Venn diagrams do the same with circles.'),
 (134, 'r', 'What to do: tap Start, pick Truth Table, then tap Done to'), (148, 'r', 'see the table for P -> Q: if P, then Q.'), (166, 'r', 'On each screen, Help explains what you are looking at.'), (180, 'r', 'Menu brings you back to the list of screens.')], 'LogicLab version 1.03').replace('LLWait()', 'LLWait({},0)')
G = guide(P, [
 ['Truth Table', 'Each row is one possible case: T is true, F is false. The', 'column = gives the whole statement in that case.', '',
  'Tautology: true in every row. Contradiction: false in every', 'row. Contingent: true in some rows and false in others.', '',
  'Parts: one column for each operator, in the order in which you', 'would work them out by hand. The last one is the statement.', 'Facts: the true and false rows, and the statement written', 'as an OR of its true rows.',
  'Fair coin: if a coin decides each letter, every row has the', 'same probability, so the answer is true rows / all rows.'],
 ['Equivalent?', 'Two statements are equivalent when they have the same value', 'in every row. Then one can stand in for the other.', 'Red: a row in which they differ. One is enough to say no.', '',
  'A entails B: in every row where A is true, B is true too.', 'If only one entails the other, that one says more: it is', 'the stronger statement.', '', 'Try P -> Q against ~Q -> ~P (equivalent) and against', 'Q -> P (not equivalent). Argument Forms has both ready.'],
 ['Valid Argument?', 'The premises are what you are given. The conclusion is what', 'is said to follow. Valid: the conclusion is true in every', 'row where all the premises are true.', '',
  'Yellow: all the premises are true. Red: all the premises are', 'true but the conclusion is false. That is a counterexample,', 'and one is enough: the argument is not valid.', '',
  'Valid is about the form. It does not say that the premises', 'are true. If they contradict each other, no row can be red,', 'so any conclusion follows from them.'],
 ['Venn: Sets', 'Each circle is a set. The shaded part is where your', 'expression holds.', 'A n B: in both. A u B: in either one or both. A - B: in A but', 'not in B. ~A: not in A. xor: in exactly one of the two.', '',
  'The regions have numbers. Region 1 is inside every circle and', 'the last one is outside them all. Each region is one row of', 'the truth table: in the set is true, not in it is false.', '', 'Table lists the regions: 1 is in, 0 is not in. The rows with', 'a 1 are the shaded ones.'],
 ['Venn: Syllogisms', 'S, P and M stand for three kinds of things. Two premises', 'link S and P to M; the conclusion links S to P.', 'Gray: a premise says that nothing is there. X: something is', 'there. x?: something is in one of the two, we cannot say which.',
  'Valid: every way to fill the circles that fits the premises', 'fits the conclusion too.', 'Import: do All and No say that such things exist? Off, they', 'do not (modern logic). On, S, P and M each have members (the', 'classic reading); a blue X shows where that puts one.', 'AAA-1: A all, E no, I some, O some-not, for the premises and', 'the conclusion; the number tells where M stands.'],
 ['Building a Statement', 'Tap the tiles. ~ not, & and, | or (one or both), xor exactly', 'one, -> if-then, <-> if and only if.', 'Done first: ~, then &, then | and xor, then ->, then <->.', 'Use ( ) whenever in doubt.', '',
  'Type opens a line for typing. Words work there too: NOT, AND,', 'OR, XOR, IMP (if-then), IFF. Example: NOT P AND Q IMP R.', 'Letters: P, Q, R, S, T.  0 is false, 1 is true.', '', 'Limits: 5 letters (32 rows) and 40 pieces. Del or the', 'Backspace key takes the last piece away. Enter is Done.'],
 ['Building a Set Expression', 'Tap the tiles. A, B and C are sets.  n: in both.  u: in either', 'one or both.  -: in the first but not in the second.', '~: not in it.  xor: in exactly one of the two.', '{}: the empty set.  U: everything.', 'Done first: ~, then n and -, then u and xor. Use ( ) when in', 'doubt.', '',
  'Type opens a line for typing, such as (A u B) - C or', "A' n B, where A' is the same as ~A.", '', 'Limits: 3 sets and 40 pieces. Del or the Backspace key', 'takes the last piece away. Enter is Done.']]).replace('LLWait()', 'LLWait({},0)')
S.cut('// LLBar: draws six touch keys', '// LLTFs: "T" for 1', W + H + G)
r('"Piece "+LLFmt(kk)+" needs a letter, 0, 1, ~ or ( before it"', '"Piece "+LLFmt(kk)+" needs a letter, 0, 1 or ) before it"')
# ---- the keypad
r('// LLEdit: the statement keypad. Returns the pieces, or {} if cancelled.', '// LLEdit: the statement keypad. Returns the pieces, or {} for Back.')
r('  LOCAL xT, yT, helpS;', '  LOCAL xT, yT;')
S.cut('    helpS:="A n B', '  ELSE\n', ''); S.cut('    helpS:="~ not,', '  END;\n  tokL:=startT;', '')
r('LLBar({"Done","Type","Help","","","Cancel"});\n    act:=LLWait();', 'LLBar({"Done","Type","","","Help","Back"});\n    act:=LLWait({19},1);')
r('IF act==3 THEN MSGBOX(helpS); END;', 'IF act==5 THEN LLGuide(6+setMode); END;')
r('''          msgS:="Could not read the text at character "+LLFmt(tryL(2));
''', '''          msgS:="Cannot read character "+LLFmt(tryL(2))+".  Letters: "+IFTE(setMode==1,"A, B, C.","P, Q, R, S, T.")+"  Words: see Help.";
''')
r('// Words: NOT AND', '// (for a word that is its last letter). Words: NOT AND')
# ---- truth table
r('  tokL:={1,24,2};\n  WHILE 1 DO\n    tokL:=LLEdit("Truth Table","Build a statement (up to 5 letters, P to T)",tokL,0);\n    IF SIZE(tokL)==0 THEN RETURN 0; END;\n', '''  tokL:={1,24,2};
  act:=0;
  WHILE 1 DO
    oneL:=LLEdit("Truth Table","Build a statement (up to 5 letters, P to T)",tokL,0);
    IF SIZE(oneL)==0 AND act==0 THEN RETURN 0; END;
    IF SIZE(oneL)>0 THEN tokL:=oneL; END;   // Back after Edit keeps the old statement
''')
r('    evL:={}; finL:={}; trueL:={}; falseL:={};', '    LLBusy("Truth Table","Working out "+LLFmt(nR)+IFTE(nR==1," row..."," rows..."));\n    evL:={}; finL:={}; trueL:={}; falseL:={};')
r('    WHILE act<>5 AND act<>6 DO\n      LLTitle("Truth Table");', '    WHILE act<>4 AND act<>6 DO\n      LLTitle("Truth Table");')
r('LLDrawTable(varL,{"S"},colV', 'LLDrawTable(varL,{"="},colV'); r('TEXTOUT_P("S = the statement",xEnd,32', 'TEXTOUT_P("Column = : the statement",xEnd,32')
S.t = S.t.replace('LLFmtD(nT/nR,4)', 'LLFmtD(nT/nR,IFTE(nR==32,5,4))')
r('IF nPg>1 THEN TEXTOUT_P("Rows page "+LLFmt(pgNo)+" of "+LLFmt(nPg),xEnd,142,1,RGB(90,90,90)); END;\n        TEXTOUT_P("Parts: a column for",xEnd,166,1,RGB(90,90,90));\n        TEXTOUT_P("every operator.",xEnd,177,1,RGB(90,90,90));', '''TEXTOUT_P("Parts: a column for",xEnd,142,1,RGB(90,90,90));
        TEXTOUT_P("every operator.",xEnd,153,1,RGB(90,90,90));
        IF nPg>1 THEN
          TEXTOUT_P("Rows "+LLFmt(16*pgNo-15)+" to "+LLFmt(16*pgNo)+" of "+LLFmt(nR)+".",xEnd,177,1,RGB(200,0,0));
          TEXTOUT_P("Tap Table for the others.",xEnd,188,1,RGB(200,0,0));
        END;''')
r('TEXTOUT_P("Parts "+LLFmt(firstP)+"-"+LLFmt(lastP)+" of "+LLFmt(nP),xEnd,186,1,RGB(90,90,90));\n          IF nGrp>1 THEN TEXTOUT_P("Tap Parts for more",xEnd,197,1,RGB(90,90,90)); END;', '''IF nGrp*nPg>1 THEN
            TEXTOUT_P(IFTE(firstP==lastP,"Part "+LLFmt(firstP),"Parts "+LLFmt(firstP)+" to "+LLFmt(lastP))+" of "+LLFmt(nP)+".",xEnd,183,1,RGB(200,0,0));
            IF nPg>1 THEN TEXTOUT_P("Rows "+LLFmt(16*pgNo-15)+" to "+LLFmt(16*pgNo)+" of "+LLFmt(nR)+".",xEnd,194,1,RGB(200,0,0)); END;
            TEXTOUT_P("Tap Parts for more.",xEnd,205,1,RGB(200,0,0));
          END;''')
S.cut('      LLBar({"Table","Parts","Facts","Page","Edit","Exit"});', '    END;\n    IF act==6 THEN RETURN nT; END;', '''      LLBar({"Table","Parts","Facts","Edit","Help","Menu"});
      act:=LLWait(IFTE(viewNo==2,{2,12,7,8},IFTE(nPg>1,{2,12},{99})),0);
      IF act==104 THEN act:=6; END;
      IF act==5 THEN LLGuide(1); END;
      // Table and Parts, tapped again, go on to the next rows or parts
      IF act==1 THEN
        IF viewNo==1 THEN pgNo:=1+(pgNo MOD nPg); END;
        viewNo:=1;
      END;
      IF act==2 THEN
        IF viewNo==2 THEN
          grpNo:=grpNo+1;
          IF grpNo>nGrp THEN grpNo:=1; pgNo:=1+(pgNo MOD nPg); END;
        END;
        viewNo:=2;
      END;
      IF act==3 THEN viewNo:=3; END;
      IF act==112 THEN pgNo:=1+(pgNo MOD nPg); END;
      IF act==102 AND pgNo>1 THEN pgNo:=pgNo-1; END;
      IF act==108 AND grpNo<nGrp THEN grpNo:=grpNo+1; END;
      IF act==107 AND grpNo>1 THEN grpNo:=grpNo-1; END;
''')
r('yPos:=LLText(LLStmtTxt(partT(jj),0,23,3),xEnd', '// four parts have room for two lines each\n            yPos:=LLText(LLStmtTxt(partT(jj),0,23,IFTE(lastP-firstP==3,2,3)),xEnd')
# ---- equivalent
r('    varL:=LLVars({tokA,tokB});\n    nV:=SIZE(varL);\n    nR:=2^nV;\n', '    varL:=LLVars({tokA,tokB});\n    nV:=SIZE(varL);\n    nR:=2^nV;\n    LLBusy(titleTxt,"Working out "+LLFmt(nR)+IFTE(nR==1," row..."," rows..."));\n')
r('    WHILE act<>5 AND act<>6 DO\n      LLTitle(titleTxt);\n      IF viewNo==1 THEN\n        TEXTOUT_P(LLCut("A: "', '    WHILE act<>4 AND act<>6 DO\n      LLTitle(titleTxt);\n      IF viewNo==1 THEN\n        TEXTOUT_P(LLCut("A: "')
r('    WHILE act<>5 AND act<>6 DO\n      LLTitle(titleTxt);\n      IF viewNo==1 THEN\n        TEXTOUT_P("Columns 1-"', '    WHILE act<>4 AND act<>6 DO\n      LLTitle(titleTxt);\n      IF viewNo==1 THEN\n        TEXTOUT_P(IFTE(nPr==1,"Column 1: the premise","Columns 1-"')
r('+LLFmt(nPr)+": premises.  C: conclusion."', '+LLFmt(nPr)+": the premises")+".  C: the conclusion."')
i = S.t.index('LLShowEq(tokA, tokB, titleTxt)\nBEGIN'); j = S.t.index('// Screen 4: Argument Forms'); a, m, z = S.t[:i], S.t[i:j], S.t[j:]
q = 'LLBar({"Table","Facts","Page","","Edit","Exit"});\n      act:=LLWait();\n      IF act==104 THEN act:=6; END;'; assert m.count(q) == 2
k = m.index(q); m = m[:k] + 'LLBar({"Table","Facts",IFTE(nPg>1,"Page",""),"Edit","Help","Menu"});\n      act:=LLWait(IFTE(nPg>1,{2,12},{99}),0);\n      IF act==104 THEN act:=6; END;\n      IF act==5 THEN LLGuide(2); END;' + m[k + len(q):]
m = m.replace(q, 'LLBar({"Table","Facts",IFTE(nPg>1,"Page",""),"Edit","Help","Menu"});\n      act:=LLWait(IFTE(nPg>1,{2,12},{99}),0);\n      IF act==104 THEN act:=6; END;\n      IF act==5 THEN LLGuide(3); END;')
S.t = a + m + z
r('''    newT:=LLEdit(titleTxt,"Statement A",tokA,0);
    IF SIZE(newT)==0 THEN RETURN 6; END;
    tokA:=newT;
    newT:=LLEdit(titleTxt,"Statement B",tokB,0);
    IF SIZE(newT)==0 THEN RETURN 6; END;
    tokB:=newT;
''', '''    // Back on the first keypad keeps both statements as they were
    newT:=LLAskAll(titleTxt,{"Statement A","Statement B"},{tokA,tokB});
    IF SIZE(newT)>0 THEN tokA:=newT(1); tokB:=newT(2); END;
''')
r('''  LOCAL tokA, tokB;
  tokA:=LLEdit("Equivalent?","Statement A",{20,30,1,21,2,31},0);
  IF SIZE(tokA)==0 THEN RETURN 0; END;
  tokB:=LLEdit("Equivalent?","Statement B",{20,1,22,20,2},0);
  IF SIZE(tokB)==0 THEN RETURN 0; END;
  LLShowEq(tokA,tokB,"Equivalent?");
''', '''  LOCAL bothL;
  bothL:=LLAskAll("Equivalent?",{"Statement A","Statement B"},{{20,30,1,21,2,31},{20,1,22,20,2}});
  IF SIZE(bothL)==0 THEN RETURN 0; END;
  LLShowEq(bothL(1),bothL(2),"Equivalent?");
''')
r('// LLStmtTxt: a statement for a narrow panel', '''// LLAskAll: asks for several statements, one keypad after the other.
// Back goes to the one before with everything kept; Back on the first one
// returns {}.
LLAskAll(titleTxt, promptL, startL)
BEGIN
  LOCAL kk, newT;
  kk:=1;
  WHILE kk<=SIZE(promptL) DO
    newT:=LLEdit(titleTxt,promptL(kk),startL(kk),0);
    IF SIZE(newT)==0 THEN
      kk:=kk-1;
      IF kk==0 THEN RETURN {}; END;
    ELSE
      startL(kk):=newT;
      kk:=kk+1;
    END;
  END;
  RETURN startL;
END;

// LLStmtTxt: a statement for a narrow panel''')
r('LLStmtTxt(tokL, setMode, maxCh, maxL);', 'LLAskAll(titleTxt, promptL, startL);\nLLStmtTxt(tokL, setMode, maxCh, maxL);')
# ---- argument
r('    colL:={};\n    FOR jj FROM 1 TO nPr+1 DO colL(jj)', '    LLBusy(titleTxt,"Working out "+LLFmt(nR)+IFTE(nR==1," row..."," rows..."));\n    colL:={};\n    FOR jj FROM 1 TO nPr+1 DO colL(jj)')
r('{"The premises can never all be true at once,","so no counterexample can exist. The argument","is valid, but only because the premises","contradict each other."}', '{"The premises can never all be true at once,","so no counterexample can exist. Any conclusion","follows from premises like these. Such an","argument is valid, but it proves nothing."}')
r('''    FOR jj FROM 1 TO nPr DO
      newT:=LLEdit(titleTxt,"Premise "+LLFmt(jj)+" of "+LLFmt(nPr),premL(jj),0);
      IF SIZE(newT)==0 THEN RETURN LL_Valid; END;
      premL(jj):=newT;
    END;
    newT:=LLEdit(titleTxt,"Conclusion",conT,0);
    IF SIZE(newT)==0 THEN RETURN LL_Valid; END;
    conT:=newT;
''', '''    // Back on the first keypad keeps the whole argument as it was
    newT:=LLAskAll(titleTxt,LLNames(nPr),allL);
    IF SIZE(newT)>0 THEN
      conT:=newT(nPr+1);
      premL:=LLDrop(newT);
    END;
''')
r('''  LOCAL nPr, premL, conT, jj, newT, startL;
''', '''  LOCAL nPr, allL, kk;
''')
S.cut('  // starting suggestions: modus ponens, then blanks', '// ---------------------------------------------------------------\n// Screen 4', '''  // starting suggestions: modus ponens, then blanks
  allL:={{1,24,2},{1},{},{}};
  allL:=MAKELIST(allL(kk),kk,1,nPr);
  allL(nPr+1):={2};
  allL:=LLAskAll("Valid Argument?",LLNames(nPr),allL);
  IF SIZE(allL)==0 THEN RETURN 0; END;
  RETURN LLShowArg(LLDrop(allL),allL(nPr+1),"Valid Argument?");
END;

''')
r('// LLShowArg: checks an argument.', '''// LLNames: the prompts for nPr premises and a conclusion.
LLNames(nPr)
BEGIN
  LOCAL kk, outL;
  outL:={};
  FOR kk FROM 1 TO nPr DO outL(kk):="Premise "+LLFmt(kk)+" of "+LLFmt(nPr); END;
  outL(nPr+1):="Conclusion";
  RETURN outL;
END;

// LLShowArg: checks an argument.''')
r('LLShowArg(premL, conT, titleTxt);\n', 'LLNames(nPr);\nLLShowArg(premL, conT, titleTxt);\n')
# ---- Venn
r('// LLVennDraw: draws a 2- or 3-circle Venn diagram in the box x 6-194,\n// y 28-214', '// LLVennDraw: draws a 2- or 3-circle Venn diagram in the box x 6-194,\n// y 31-214')
r('RECT_P(6,28,194,214,', 'RECT_P(6,31,194,214,'); r('FOR yy FROM 29 TO 213 DO', 'FOR yy FROM 32 TO 213 DO')
r('  LOCAL viewNo, act, kk, yPos, kindS, nameL, colr;\n  tokL:={1,21,2};', '  LOCAL viewNo, act, kk, yPos, kindS, nameL, colr, newT;\n  tokL:={1,21,2};\n  act:=0;')
r('''    tokL:=LLEdit("Venn: Sets","Build a set expression in A, B and C",tokL,1);
    IF SIZE(tokL)==0 THEN RETURN 0; END;
''', '''    newT:=LLEdit("Venn: Sets","Build a set expression in A, B and C",tokL,1);
    IF SIZE(newT)==0 AND act==0 THEN RETURN 0; END;
    IF SIZE(newT)>0 THEN tokL:=newT; END;   // Back after Edit keeps the old expression
''')
r('    WHILE act<>5 AND act<>6 DO\n      LLTitle("Venn: Sets");', '    WHILE act<>4 AND act<>6 DO\n      LLTitle("Venn: Sets");')
r('LLBar({"Venn","Table","","","Edit","Exit"});\n      act:=LLWait();\n      IF act==104 THEN act:=6; END;', 'LLBar({"Venn","Table","","Edit","Help","Menu"});\n      act:=LLWait({99},0);\n      IF act==104 THEN act:=6; END;\n      IF act==5 THEN LLGuide(4); END;')
# ---- syllogisms
S.cut('// LLSyHolds: 1 if a statement', '// LLSyChoose:', '''// LLHits: for each of the 256 patterns 0 to 255, 1 if at least one of the
// regions in regL has members.  The list is built by doubling: patterns with
// region k repeat those without it, and are all hits when k is in regL.
LLHits(regL)
BEGIN
  LOCAL outL, kk, jj;
  outL:={0};
  FOR kk FROM 1 TO 8 DO
    IF POS(regL,kk)>0 THEN
      outL:=CONCAT(outL,MAKELIST(1,jj,1,SIZE(outL)));
    ELSE
      outL:=CONCAT(outL,outL);
    END;
  END;
  RETURN outL;
END;

// LLSyCheck: tries all 256 ways of making each of the 8 regions empty or
// not. The form is valid when no way makes both premises true and the
// conclusion false. With importOn = 1, S, P and M must each have members.
// Returns {valid, counterexample pattern (fewest nonempty regions),
// number of patterns where both premises are true}.
LLSyCheck(stL, importOn)
BEGIN
  LOCAL patNo, okP, kk, nCons, bestP, bestN;
  LOCAL nBits, hitA, hitB, hitC, wantL, oneSt;
  LOCAL hitS, hitP, hitM;
  nCons:=0; bestP:=-1; bestN:=99;
  hitA:=LLHits(LLSyRegs(stL(1)));
  hitB:=LLHits(LLSyRegs(stL(2)));
  hitC:=LLHits(LLSyRegs(stL(3)));
  // a statement is true with a hit (the two Some forms) or without one (All, No)
  wantL:={};
  FOR kk FROM 1 TO 3 DO
    oneSt:=stL(kk);
    wantL(kk):=(oneSt(1)>=3);
  END;
  // the regions inside S, inside P and inside M
  hitS:=LLHits({1,2,3,4}); hitP:=LLHits({1,2,5,6}); hitM:=LLHits({1,3,5,7});
  FOR patNo FROM 0 TO 255 DO
    okP:=(hitA(patNo+1)==wantL(1) AND hitB(patNo+1)==wantL(2));
    IF okP AND importOn==1 THEN okP:=hitS(patNo+1)*hitP(patNo+1)*hitM(patNo+1); END;
    IF okP THEN
      nCons:=nCons+1;
      IF hitC(patNo+1)<>wantL(3) THEN
        nBits:=0;
        FOR kk FROM 1 TO 8 DO nBits:=nBits+(IP(patNo/2^(kk-1)) MOD 2); END;
        IF nBits<bestN THEN bestN:=nBits; bestP:=patNo; END;
      END;
    END;
  END;
  IF bestP<0 THEN RETURN {1,-1,nCons}; END;
  RETURN {0,bestP,nCons};
END;

''')
r('  LOCAL stA, stB, stC, oneSt;', '  LOCAL stA, stB, stC, oneSt, doneI, xL, termL;')
r('"Darapti (AAI-3)","Build Your Own");', '"Darapti (AAI-3)","Build Your Own");\n    stL:={};')
S.cut('      stA:=LLSyChoose("Premise 1', '    importOn:=0;', '''      stA:=LLSyChoose("Premise 1 (M and P)",3,2);
      stB:={}; stC:={};
      IF SIZE(stA)>0 THEN stB:=LLSyChoose("Premise 2 (S and M)",1,3); END;
      IF SIZE(stB)>0 THEN stC:=LLSyChoose("Conclusion (S and P)",1,2); END;
      IF SIZE(stC)>0 THEN stL:={stA,stB,stC}; END;
    END;
    // Esc while building your own goes back to the list of syllogisms
    act:=0;
    IF SIZE(stL)==0 THEN act:=4; END;
''')
r('    importOn:=0;\n    act:=0; viewNo:=1;\n    WHILE act<>5 AND act<>6 DO\n      resL:=LLSyCheck(stL,importOn);\n', '''    importOn:=0; doneI:=-1; viewNo:=1;
    WHILE act<>4 AND act<>6 DO
      // the check is done once for each setting of Import
      IF doneI<>importOn THEN
        LLBusy("Venn: Syllogisms","Trying all 256 ways...");
        resL:=LLSyCheck(stL,importOn);
        doneI:=importOn;
      END;
''')
r('"Gray: empty.  X: has members.  x?: one of these.",4,19,1', 'IFTE(importOn==1,"Gray: empty.  X: has members (blue: by Import).  x?: one of these.","Gray: empty.  X: has members.  x?: one of these."),4,18,1')
r('        // an X for each Some premise\n', '        // an X for each Some premise\n        xL:={0,0,0,0,0,0,0,0};\n')
r('                TEXTOUT_P("X",labX(candL(kk))-4,labY(candL(kk))+5,2,RGB(0,0,0));\n', '                TEXTOUT_P("X",labX(candL(kk))-4,labY(candL(kk))+5,2,RGB(0,0,0));\n                xL(candL(kk)):=1;\n')
r('        TEXTOUT_P("1. "+LLSText(stL(1)),200,32', '''        // Import: a circle with one region left that is not empty has its members there
        IF importOn==1 THEN
          termL:={{1,2,3,4},{1,2,5,6},{1,3,5,7}};
          FOR jj FROM 1 TO 3 DO
            candL:={};
            regL:=termL(jj);
            FOR kk FROM 1 TO 4 DO
              IF emptyL(regL(kk))==0 THEN candL(SIZE(candL)+1):=regL(kk); END;
            END;
            IF SIZE(candL)==1 THEN
              IF xL(candL(1))==0 THEN
                xL(candL(1)):=1;
                TEXTOUT_P("X",labX(candL(1))-4,labY(candL(1))+5,2,RGB(0,50,200));
              END;
            END;
          END;
        END;
        TEXTOUT_P("1. "+LLSText(stL(1)),200,32''')
r('LLBar({"Venn","Facts","Import","","New","Exit"});\n      act:=LLWait();\n      IF act==104 THEN act:=6; END;', 'LLBar({"Venn","Facts","Import","New","Help","Menu"});\n      act:=LLWait({99},0);\n      IF act==104 THEN act:=6; END;\n      IF act==5 THEN LLGuide(5); END;')
r('"All "+LLFmt(resL(3))+" ways of filling the regions that fit the premises also fit the conclusion."', 'IFTE(resL(3)==0,"The premises cannot both be true, so there is no counterexample.",IFTE(resL(3)==1,"The one way","All "+LLFmt(resL(3))+" ways")+" of filling the regions that "+IFTE(resL(3)==1,"fits the premises also fits","fit the premises also fit")+" the conclusion.")')
# ---- about, menu
r('LLBar({"Back","Next","","","","Exit"});\n    act:=LLWait();', 'LLBar({"Back","Next","","","","Menu"});\n    act:=LLWait({7,8},0);')
r('  LOCAL pickNo;\n  pickNo:=1;\n  WHILE pickNo>0 DO\n    pickNo:=0;\n    CHOOSE(pickNo,"LogicLab_Claude"', '  LOCAL pickNo;\n' + SET + '  LLHello();\n  pickNo:=1;\n  WHILE pickNo>0 DO\n    pickNo:=0;\n    CHOOSE(pickNo,"LogicLab_Claude"')
r('"About Logic","Exit");', '"About Logic","Quit");')
r('// or Done finishes. Type opens', '// or Done finishes. Type opens') if '// or Done finishes. Type opens' in S.t else None
finish(S)

META = dict(ver='1.03', new=[
 "It opens with a page that says what the Lab is for and what to do first. Every screen has a Help key and a Menu key; the keypad has Help with the words that Type understands.",
 "Venn: Syllogisms is ready in about 3 seconds on a G1 (about 16 before, and again after every key; estimates from the simulation). The 256 ways are now looked up in lists, and only when the syllogism or Import changes.",
 "With Import on, a blue X stands in a circle that has only one region left, which is where Import puts its members. The picture was the same with Import on and off, though the verdict on Darapti changed.",
 "Back on the keypad goes back one step and keeps everything that was built. Cancel went to the menu and lost it.",
 "When the premises contradict each other, Facts says that any conclusion follows from them. It said that the argument was valid \"only because\" of that, which is not so when the conclusion follows anyway.",
 "The column of the whole statement is headed =. It was headed S, which is also one of the letters.",
 "In Truth Table, tapping Table or Parts again shows the other rows or parts; the Page key made room for Help. Rows and parts are numbered in red when there are more.",
 "A letter or sign that Type cannot read is answered with the letters that are allowed. A misplaced operator is said to need a letter, 0, 1 or ) before it.",
 "Probabilities with 5 letters have five decimals, so 1/32 is 0.03125 and not 0.0313."],
 fixed=[('An argument was called valid "only because the premises contradict each other", also when its conclusion follows without that', 'The sentence looked only at whether the premises can all be true'),
  ('With Import on, the Venn picture did not show the members that make Darapti valid', 'Import was used in the check and not in the drawing'),
  ('The message for a misplaced operator named signs that cannot stand before it', 'The list of signs that may come next was used for the sign before')],
 steps=['Truth Table: Done, Table, Parts, Facts, Help. Then Edit, Type: (P & Q) | (R -> S) & (T | ~P): Table twice shows rows 17 to 32.', 'On the keypad: tap tiles fast, five in a row; every tap counts once. Backspace takes the last one away.', 'Venn: Syllogisms, Darapti: note the seconds. Tap Import: Valid, with a blue X under region 1.', 'Venn: Syllogisms, Build Your Own: Esc in the second list goes back to the list of syllogisms.', 'Valid Argument?, 2 premises: Back on the conclusion shows premise 2 with its statement.'],
 choices=[], limits='The times are estimates from the simulation.')
