"""fix_CICatcher.py: builds CICatcher beta ver03 from beta ver02 (round 115)"""
from pk import *
S = Prg('CICatcher', 2); r = S.r
S.head('''
// beta ver03 (22 Dec 2026): Round 115: THE FOUR-POINT STANDARD.  Under the lines a sentence says what the level
//   promises ("in the long run about 95 of 100 lines are blue"), and it follows the level.  A picked line says "mean",
//   "SD" and "proportion" in words; the help says what x-bar, s, p-hat, SE and alpha are.  Help 5 uses the percentage
//   that was chosen (it always said 90 %).  A new help page names the sources, and the opening page the version.  A
//   percentage that is not 0 or 100 never reads as 0.0 or 100.0.  With more than 10 lines +1 draws 4 frames, not 9.
//   The form for n comes back after a refusal.  A key or a tap without a job draws nothing.
'''.strip('\n'))
r('''  IF pcB <= 0 THEN RETURN "--"; END;
''', '''  IF pcB <= 0 THEN RETURN "--"; END;
  // beta ver03: some but not all, never read as none or all
  IF pcA > 0 AND pcA / pcB < 0.0005 THEN RETURN "< 0.1"; END;
  IF pcA < pcB AND pcA / pcB >= 0.9995 THEN RETURN "> 99.9"; END;
''')
# ---- the live screen's sentence
r('''    TEXTOUT_P("tap line = its sample, drag edge = level", G1, 2, cqPY, 1, cqFOOT, 316);
    TEXTOUT_P(cqUD + " = level, " + cqLR + " = pick line, Ent = menu, Esc = quit", G1, 2, cqPY + 12, 1, cqFOOT, 316);
''', '''    // beta ver03: what the level promises, in words
    IF cqL MOD 10 == 0 THEN pnTxt := STRING(cqL / 10, 2, 0) + " of 100"; ELSE pnTxt := STRING(cqL, 2, 0) + " of 1,000"; END;
    IF cqTol == 1 THEN pnD := "hold " + STRING(100 * cqTP, 2, 0) + " %"; ELSE pnD := "catch " + IFTE(cqType <= 2, cqMuS, "p"); END;
    TEXTOUT_P("Promise: in the long run about " + pnTxt + " lines " + pnD + " (blue).", G1, 2, cqPY, 1, #000000h, 316);
    TEXTOUT_P("Tap a line: its sample.  Drag the right edge: the level.", G1, 2, cqPY + 12, 1, cqFOOT, 316);
''')
r('    dhS := "caught " + cqCm(STRING(dhH, 2, 0)) + " of " + cqCm(STRING(dhV, 2, 0)) + " ("', '    dhS := IFTE(cqTol == 1, "", "caught ") + cqCm(STRING(dhH, 2, 0)) + " of " + cqCm(STRING(dhV, 2, 0)) + IFTE(cqTol == 1, " hold it (", " (")')
r('TEXTOUT_P(cqDesc(), G1, 92, 14, 1, cqGRN, 204);', 'TEXTOUT_P(cqDesc(), G1, 92, 14, 1, cqGRN, 226);')
r('    pnTxt := pnTxt + ", holds " + cqCm(cqF(pnD, pnDD)) + " %";', '    pnTxt := pnTxt + ", holds " + IFTE(pnD >= 99.95, "> 99.9", cqCm(cqF(pnD, pnDD))) + " %";')
# ---- the picked line, in words
r('''    pnTxt := cqXb + " = " + cqCm(cqF(pnE, cqVDec));
    IF cqType == 2 THEN pnTxt := pnTxt + ", s = " + cqCm(cqF(cqSd(pnS), cqVDec)); END;
''', '''    pnTxt := "mean " + cqCm(cqF(pnE, cqVDec));
    IF cqType == 2 THEN pnTxt := pnTxt + ", SD " + cqCm(cqF(cqSd(pnS), cqVDec)); END;
''')
r('pnTxt := cqPh + " = " + cqCm(STRING(pnK, 2, 0))', 'pnTxt := "proportion " + cqCm(STRING(pnK, 2, 0))')
# ---- +1 with many lines
r('''  LOCAL anF;
  cqAdd1();
  cqSel := cqHead;                    // the panel shows the new sample
  FOR anF FROM 1 TO 3 DO
''', '''  LOCAL anF, anA;
  cqAdd1();
  cqSel := cqHead;                    // the panel shows the new sample
  // beta ver03: a frame with 50 lines takes about half a second, so with
  // more than 10 lines there are 3 frames before the verdict, not 8
  anA := IFTE(cqVis > 10, 1, 0);
  FOR anF FROM 1 + 2 * anA TO 3 DO
''')
r('  FOR anF FROM 1 TO 5 DO\n', '  FOR anF FROM 1 + 2 * anA TO 5 STEP 1 + anA DO\n')
# ---- the form for n
r('''  nkOK := INPUT({{nkN,[0]}}, "Sample size", {"n:"}, {nkH});
  IF nkOK == 1 THEN
    IF FP(nkN) <> 0 OR nkN < nkLo OR nkN > 100 THEN
      MSGBOX("n must be a whole number from " + cqCm(STRING(nkLo, 2, 0)) + " to 100.");
      RETURN;
    END;
    // beta 2e: a larger n narrows the window; refused where sigma/sqrt(n)
    // would get too small for 12 digits (cqBadMsg)
    IF cqType <= 2 THEN
      nkM := cqBadMsg(cqMu, cqSg, nkN);
      IF DIM(nkM) > 0 THEN MSGBOX(nkM + " n did not change."); RETURN; END;
    END;
''', '''  // beta ver03: after a refusal the form comes back
  nkM := "?";
  WHILE DIM(nkM) > 0 DO
    nkOK := INPUT({{nkN,[0]}}, "Sample size", {"n:"}, {nkH});
    IF nkOK == 0 THEN RETURN; END;
    nkM := "";
    IF FP(nkN) <> 0 OR nkN < nkLo OR nkN > 100 THEN
      nkM := "n must be a whole number from " + cqCm(STRING(nkLo, 2, 0)) + " to 100.";
    ELSE
      // beta 2e: a larger n narrows the window; refused where sigma/sqrt(n)
      // would get too small for 12 digits (cqBadMsg)
      IF cqType <= 2 THEN nkM := cqBadMsg(cqMu, cqSg, nkN); END;
    END;
    IF DIM(nkM) > 0 THEN MSGBOX(nkM + "  n did not change."); cqDrain(); END;
  END;
  IF nkOK == 1 THEN
''')
r('nkH := "Whole number, " + cqCm(STRING(nkLo, 2, 0)) + " to 100; starts a fresh run";', 'nkH := "Whole, " + cqCm(STRING(nkLo, 2, 0)) + " to 100; a fresh run starts";')
r('suH4 := "0.95 (or 95 for 95 %), from 0.50 to 0.999";', 'suH4 := "0.50 to 0.999 (or 95 for 95 %)";')
r('suH3 := "Sample size, a whole number 2 to 100";', 'suH3 := "Sample size, a whole number, 2 to 100";'); r('suH3 := "Sample size, a whole number 5 to 100";', 'suH3 := "Sample size, a whole number, 5 to 100";')
# ---- help
S.t = re.sub(r'"CICatcher help (\d)/7: ', r'"CICatcher help \1/8: ', S.t); assert S.t.count('/8: ') == 7
r('''    "give a less precise answer.",
    "",
    "z: "''', '''    "give a less precise answer.",
    (cqXb + ": the sample's mean.  s: its SD.  " + cqSgS + ": the population's SD."),
    "z: "''')
r('    {hpM, hpM, hpM, hpM, hpB, hpB,', '    {hpM, hpM, hpM, hpM, hpN, hpB,')
r('hpK := cqPage("CICatcher help 3/8: Wald and Wilson", {"Wald: "', 'hpK := cqPage("CICatcher help 3/8: Wald and Wilson", {(cqPh + ": the sample\'s proportion of yes.  SE: the standard error."),\n    "Wald: "')
r('    {hpN, hpN, hpR, hpR, hpR, hpR, hpB, hpB, hpB, hpN, hpN, hpG, hpG}, hpF);', '    {hpM, hpN, hpN, hpR, hpR, hpR, hpR, hpB, hpB, hpB, hpN, hpN, hpG, hpG}, hpF);')
r('''    "Binomial(n, p).",
''', '''    ("Binomial(n, p).  " + CHAR(945) + " = 1 - the level: 0.05 at 95 %."),
''')
i = S.t.index('hpK := cqPage("CICatcher help 5/8'); j = S.t.index('  IF hpK == 4', i); g = S.t[i:j]
for a, b in (('"The green band is the middle 90 % of the population.  A blue"', '("The green band is the middle " + hpP + " of the population.  A blue")'), ('"line holds at least 90 % of the population; a red line holds less."', '("line holds at least " + hpP + " of the population; a red line holds less.")'), ('"90 %: the \'all\' rate at the top settles near it."', '(hpP + ": the \'all\' rate at the top settles near it.")'), ('"k is larger than z = 1.645 because "', '"For 90 %, k is above z = 1.645, because "')): assert g.count(a) == 1, a; g = g.replace(a, b)
S.t = S.t[:i] + 'hpP := "90 %";\n  IF cqTol == 1 THEN hpP := STRING(100 * cqTP, 2, 0) + " %"; END;\n  ' + g + S.t[j:]
r('  LOCAL hpR, hpY;\n', '  LOCAL hpR, hpY, hpP;\n')
r('''    "any key or tap = back");
END;
''', '''    hpF);
  IF hpK == 4 THEN RETURN; END;

  // beta ver03: where the methods come from
  hpK := cqPage("CICatcher help 8/8: Where the methods come from", {
    "t: Student (1908), The probable error of a mean,",
    "Biometrika 6.",
    "Wilson (1927), Probable inference, the law of succession, and",
    "statistical inference, J. American Statistical Association 22.",
    "Exact: Clopper and Pearson (1934), Biometrika 26.",
    "Tolerance: Wald and Wolfowitz (1946), Annals of Mathematical",
    "Statistics 17; first guess for k from Howe (1969), J. American",
    "Statistical Association 64.",
    "Wald: the usual textbook interval, named for Abraham Wald.",
    "",
    "Written new for the HP Prime by Roger D. Metcalf, 2026,",
    "with Claude (Anthropic).",
    "A teaching aid; not validated for forensic use."},
    {hpB, hpB, hpB, hpB, hpB, hpB, hpB, hpB, hpB, hpN, hpN, hpN, hpR},
    "any key or tap = back");
END;
''')
S.t = S.t.replace('// Seven pages (beta 2l; six in beta 2, five in beta 1); any key or', '// Eight pages (beta ver03; seven in beta 2l); any key or')
# ---- the start and the loop
r('''  TEXTOUT_P("CICatcher", G1, 14, 10, 4, cqBLUE);
''', '''  TEXTOUT_P("CICatcher", G1, 14, 10, 4, cqBLUE, 220);
  TEXTOUT_P("beta ver03", G1, 246, 14, 1, cqGRAY, 64);
''')
r('"Drag the right edge to change the level;", G1, 14, 176', '"First tap +50.  Drag the right edge to change the level;", G1, 14, 176')
r('  LOCAL lpA;\n  lpGo := 1;\n', '  LOCAL lpA, lpNew, lpL, lpS;\n  lpGo := 1; lpNew := 1;\n')
r('''    cqCasPanel();          // beta 2: the CAS, on events only (see there)
    cqDraw();
''', '''    // beta ver03: drawn only when something changed
    IF lpNew == 1 THEN
      cqCasPanel();        // beta 2: the CAS, on events only (see there)
      cqDraw();
    END;
    lpNew := 1; lpL := cqL; lpS := cqSel;
''')
r('''            IF lpY >= cqPY - 1 THEN cqSel := 0; END;   // a tap on the panel closes it
            cqDrain();
''', '''            IF lpY >= cqPY - 1 THEN cqSel := 0; END;   // a tap on the panel closes it
            cqDrain();
            lpNew := IFTE(cqSel <> lpS, 1, 0);
''')
r('      IF lpK == 8 THEN cqStepSel(1); END;              // Right = older line\n', '      IF lpK == 8 THEN cqStepSel(1); END;              // Right = older line\n      IF lpA == 0 AND cqL == lpL AND cqSel == lpS THEN lpNew := 0; END;\n')
S.save()
META = dict(changed=[
 ('The live screen says in a sentence what the level promises,', '"Promise: in the long run about 95 of 100 lines catch μ (blue)."; it follows the level. The two lines there held key hints with equals signs.'),
 ('A picked line is in words:', '"mean 101.2, SD 14.2: 91.1 to 111.4, caught" and "proportion 1/20 = 0.05". It used x-bar, s and p-hat, which no page explained.'),
 ('The help says what x-bar, s, p-hat, SE and α are', 'on the page that uses them first.'),
 ('Help 5 uses the percentage that was chosen.', 'It said "the middle 90 %" also for a run with 95 % or 99 %.'),
 ('A new help page names where the methods come from,', 'and the opening page shows the version and says what to do first.'),
 ('A percentage that is not 0 or 100 never reads as 0.0 or 100.0.', '"holds > 99.9 %" where it said 100.0 %.'),
 ('With more than 10 lines, +1 draws 4 frames instead of 9.', 'With 50 lines it took 3.5 to 4.8 s on a G1 by the count of steps.'),
 ('A tolerance run counts lines that "hold it",', 'not lines that "caught".'),
 ('The form for n comes back after a refusal.', 'A key or a tap without a job draws nothing.')],
 fixed=[('Help 5 spoke of 90 % in a run for 95 % or 99 % of the population', 'The page was written for the first choice and not built from the setting'),
  ('A line that holds a little less than the whole population was said to hold 100.0 %', 'Rounding to one decimal')],
 steps=['The opening page: "beta ver03" at the top right is whole.', 'Mean, σ unknown, the form as it stands: "Promise: in the long run about 95 of 100 lines catch μ (blue)." is whole, and so is the line under it.', '+50, then Up five times: the promise follows, 96 of 100 to 999 of 1,000.', '+1 with 50 lines on the screen: the new line grows in two steps, then turns blue or red.', 'Tap a line: "mean ..., SD ...: ... to ..., caught" is whole.', 'Menu, New, Proportion: Exact, 0.1, 20, 0.95, +50, tap a line at 0: the closed form and "exact (CAS)", and under it "proportion 0/20 = 0.00: 0.00 to 0.17, caught".', 'Menu, New, Tolerance, 99 %, -9999.12, 999.123, 7, 0.999, +50, tap a line: the panel\'s line is whole and ends in "%".', 'Help, all eight pages: every line is whole, x-bar and p-hat are drawn.'],
 choices=[('The green line is the truth, which a real study never knows', 'help page 1 says so'), ('A proportion\'s interval can catch more or less often than its level promises', 'help pages 3 and 4 give the exact numbers')],
 limits='Dragging the level with 50 lines redraws about twice a second on a G1 by the count of steps. The articles on the new help page are named from general knowledge and were not opened.',
 book=['If the text quotes a picked line with x-bar, s or p-hat, it now has the words mean, SD and proportion.', 'The help has 8 pages, not 7.', 'A picture of the live screen, the opening page or a picked line needs a new capture. `docs/cicatcher-guide.md` is brought up to date.'],
 same='No interval, critical value, tolerance factor or count changed for the same samples.')
