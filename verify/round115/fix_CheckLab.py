"""fix_CheckLab.py: builds CheckLab beta ver02 from beta ver01 (round 115)"""
from pk import *
S = Prg('CheckLab', 1); r = S.r
r('// beta ver01 (5 Dec 2026): first version,', '''// beta ver02 (22 Dec 2026): Round 115: THE FOUR-POINT STANDARD.  A printed p = .05 counts as rejecting at the 0.05
//   level (the usual rule, p of 0.05 or less); it counted as not rejecting.  A p-value too small to print reads "below
//   0.0001", not 0.0000, and an upper tail too small to print "less than 0.0000001", not 0.0.  A statistic off the picture,
//   and a blue area too small to see, are named; the picture of a t with 1 or 2 df is wider, and that of an F with few
//   second df is no longer a spike.  When a t or a z would agree with one tail, the page says so.  The form for a
//   table's value starts with a right value of the chosen kind, a form comes back after a refusal, and its help lines
//   give the limits.  Help opens at the page about the screen and explains df, F's two numbers and the upper tail.  A
//   key or a tap without a job draws nothing.
// beta ver01 (5 Dec 2026): first version,''')
r('''//   not meet, and the printed p-value and the p-value worked out again
//   are on different sides of 0.05, the verdict of a test at 0.05
//   changes.''', '''//   not meet, and one of the two (the printed p-value, the p-value
//   worked out again) is 0.05 or less while the other is above 0.05,
//   the verdict of a test at 0.05 changes.  For a t and a z the page
//   also says when the printed p-value would agree with one tail.''')
r('version has run in the PC harness (ppl_run_v3e) and on the\n//   HP Prime Virtual Calculator; not yet on a G1 or a G2.', 'version has run in a simulation on a PC; the earlier one also\n//   ran on the HP Prime Virtual Calculator.  Not yet on a G1 or a G2.')
r('verify_CheckLab_beta_ver01.py checks every number against\n//   Python (SciPy).', 'verify/standard/tests/test_CheckLab.py checks it.')
r('LOCAL kzP, kzPLo, kzPHi, kzVer;', 'LOCAL kzP, kzPLo, kzPHi, kzVer, kzOne;')
# routines that nothing uses
S.cut('// The power of ten of a positive number:', '// The width in pixels', '')
S.cut("// A count's noun is singular", '// ------------------------------------------------------------\n// WAITING', '')
S.cut('// A box in the middle of the screen', '\n\n\n// ------------------------------------------------------------\n// PAGES OF TEXT', '')
S.cut('// One cell of a table, ending at', '// The footer, the blit', '')
S.cut('// The width in pixels of a text in font 1', '// ------------------------------------------------------------\n// WAITING', '')
# ---- the arithmetic
r('''    IF (kzPP < 0.05 AND kzP >= 0.05) OR (kzPP >= 0.05 AND kzP < 0.05) THEN kzVer := 3; END;
  END;
''', '''    // beta ver02: a p-value of 0.05 or less rejects
    IF (kzPP <= 0.05 AND kzP > 0.05) OR (kzPP > 0.05 AND kzP <= 0.05) THEN kzVer := 3; END;
  END;
  // beta ver02: kzOne = 1 when a t or a z would agree with one tail
  kzOne := 0;
  IF kzVer > 1 AND (kzK == 1 OR kzK == 4) THEN
    IF kzPLo / 2 < kzPP + ckG AND kzPHi / 2 >= kzPP - ckG THEN kzOne := 1; END;
  END;
''')
r('''// An area or a p-value as text: seven decimals''', '''// beta ver02: a p-value with four decimals; one too small, or too near
// 1, for four decimals says so.
kzP4(p4V)
BEGIN
  IF p4V < 0.00005 THEN RETURN "below 0.0001"; END;
  IF p4V >= 0.99995 AND p4V < 1 THEN RETURN "above 0.9999"; END;
  RETURN kzF(p4V, 4);
END;

// An area or a p-value as text: seven decimals''')
r('''  LOCAL aaT;
''', '''  LOCAL aaT;
  IF aaV < 0.00000005 THEN RETURN "less than 0.0000001"; END;
  IF aaV >= 0.99999995 THEN RETURN "more than 0.9999999"; END;
''')
# ---- the page of a result
r('  LOCAL dwY, dwO, dwC, dwS, dwQ;\n', '  LOCAL dwY, dwO, dwC, dwS, dwQ, dwG;\n  LOCAL dwN;\n')
r('''    dwB := MAX(4, MIN(ABS(kzV) + 1, 12)); dwA := 0 - dwB;
  ELSE
    dwA := 0; dwB := MAX(kzCrit(kzK, 0.001, kzD1, kzD2), 1.2 * kzV);
  END;
''', '''    // beta ver02: a t with 1 or 2 df has long tails, so up to 40
    dwB := MAX(4, MIN(ABS(kzV) + 1, IFTE(kzK == 1 AND kzD1 <= 2, 40, 12))); dwA := 0 - dwB;
  ELSE
    dwA := 0; dwB := kzCrit(kzK, 0.001, kzD1, kzD2);
    // beta ver02: with few second df the 0.001 point of F is far out
    // (999 for 2 and 2 df) and the curve would be a spike
    IF kzK == 2 THEN dwB := MIN(dwB, MAX(5 * kzV, 10)); END;
    dwB := MAX(dwB, 1.2 * kzV);
  END;
''')
r('  dwO := -1;\n', '  dwO := -1; dwG := 0; dwN := 0;\n')
r('''    IF dwC == 1 THEN
      LINE_P(''', '''    IF dwC == 1 THEN
      IF dwY < 120 THEN dwG := 1; END;
      LINE_P(''')
r('''            LINE_P(G1, dwI, dwY, dwI, dwY + 3, kzMAG);
          END;
''', '''            LINE_P(G1, dwI, dwY, dwI, dwY + 3, kzMAG);
          END;
          dwN := 1;
''')
S.cut('  TEXTOUT_P("Blue: the area beyond the statistic, which is the p-value.", G1, 6, 126', '  BLIT_P(G0, 0, 0, G1);', '''  // beta ver02: a statistic off the picture, and an area too small to
  // see, are named
  dwQ := "Blue: the area beyond the statistic, which is the p-value.";
  IF dwG == 0 THEN dwQ := "The area beyond the statistic (the p-value) is too small to see."; END;
  IF (kzK == 1 OR kzK == 4) AND ABS(kzV) > dwB THEN dwQ := "The statistic is off the picture, so no blue area shows."; END;
  TEXTOUT_P(dwQ, G1, 6, 126, 1, kzBLUE, 310);
  IF kzP < 0.00005 THEN dwS := "p is "; ELSE dwS := "p = "; END;
  TEXTOUT_P("Worked out again: " + dwS + kzP4(kzP) + ".", G1, 6, 139, 1, kzBLK, 310);
  dwS := "With the statistic's rounding: ";
  IF kzPHi < 0.00005 THEN dwS := dwS + "below 0.0001 too."; ELSE dwS := dwS + "from " + kzP4(kzPLo) + " to " + kzP4(kzPHi) + "."; END;
  TEXTOUT_P(dwS, G1, 6, 152, 1, kzGRAY, 310);
  IF kzVer == 1 THEN
    TEXTOUT_P("The printed p-value agrees.", G1, 6, 167, 2, kzGRN, 310);
    IF DIM(kzNote) > 0 THEN dwS := kzNote; ELSE dwS := "Type = your own result.  Cases = five made-up results."; END;
    TEXTOUT_P(dwS, G1, 6, 187, 1, kzGRAY, 310);
  ELSE
    IF kzVer == 2 THEN
      TEXTOUT_P("The printed p-value does not agree.", G1, 6, 164, 2, kzRED, 310);
    ELSE
      TEXTOUT_P("It does not agree, and the verdict changes.", G1, 6, 164, 2, kzRED, 310);
    END;
    dwS := "Magenta: where the statistic would be for p = " + kzF(kzPP, kzDP) + ".";
    IF dwN == 0 THEN dwS := "The statistic for p = " + kzF(kzPP, kzDP) + " would be off the picture."; END;
    TEXTOUT_P(dwS, G1, 6, 182, 1, kzMAG, 310);
    IF kzVer == 3 THEN
      TEXTOUT_P("At the 0.05 level one p-value rejects, and the other does not.", G1, 6, 194, 1, kzRED, 310);
    ELSE
      TEXTOUT_P("At the 0.05 level both give the same verdict.", G1, 6, 194, 1, kzBLK, 310);
    END;
    IF kzOne == 1 THEN dwS := "A one-tailed p-value (half of it) would agree: see help 2."; ELSE dwS := kzNote; END;
    TEXTOUT_P(dwS, G1, 6, 206, 1, kzBLUE, 310);
  END;
''')
# ---- the page of a table's value
r('''  IF DIM(kzNote) > 0 THEN
    TEXTOUT_P(kzNote, G1, 6, 201, 1, kzBLUE, 310);
  ELSE
    TEXTOUT_P("Type = a value of your own table.  Cases = three misprints.", G1, 6, 201, 1, kzGRAY, 310);
  END;
''', '''  TEXTOUT_P("Upper tail: the area under the curve beyond the value.", G1, 6, 188, 1, kzBLK, 310);
  IF DIM(kzNote) > 0 THEN
    TEXTOUT_P(kzNote, G1, 6, 201, 1, kzBLUE, 310);
  ELSE
    TEXTOUT_P("Type = a value of your own table.  Cases = three misprints.", G1, 6, 201, 1, kzGRAY, 310);
  END;
''')
r('RETURN "Student\'s t, " + kzF(kzTD1, 0) + " df, upper tail "', 'RETURN "Student\'s t, df (degrees of freedom) = " + kzF(kzTD1, 0) + ", upper tail "')
r('RETURN "F, " + kzF(kzTD1, 0) + " and " + kzF(kzTD2, 0) + " df, upper tail "', 'RETURN "F, df (degrees of freedom) = " + kzF(kzTD1, 0) + " and " + kzF(kzTD2, 0) + ", upper tail "')
r('RETURN "Chi-square, " + kzF(kzTD1, 0) + " df, upper tail "', 'RETURN "Chi-square, df (degrees of freedom) = " + kzF(kzTD1, 0) + ", upper tail "')
# ---- the forms: limits in the help lines, and back after a refusal
S.t = S.t.replace('"The statistic as printed, such as 2.20"', 'IFTE(tyK == 1, "As printed, from -9,999 to 9,999", "As printed, from 0 to 9,999")')
r('"The statistic as printed, such as 3.10"', '"As printed, from 0 to 9,999"')
r('"The statistic as printed, such as 1.90"', '"As printed, from -9,999 to 9,999"')
S.t = S.t.replace('"The p-value as printed, from 0.0001 to 1"', '"As printed, from 0.0001 to 1"').replace('"The upper tail\'s area, such as 0.05"', '"Its area, 0.0000001 to 0.9999999"').replace('"The value as the table prints it"', 'IFTE(ttK == 1 OR ttK == 4, "As printed, from -9,999 to 9,999", "As printed, from 0 to 9,999")')
def loop(fn, ok, last):
    i = S.t.index(fn + '()\nBEGIN'); j = S.t.index('\nEND;\n', i); b = S.t[i:j]
    a = b.index('  IF ' + ok[:2] + 'K == 1 OR'); z = b.index(last)
    m = b[a:z]
    n1 = m.count('    RETURN 0;\n  END;\n')
    m = m.replace('  IF ' + ok + ' == 0 THEN RETURN 0; END;\n', '@@\n')
    h, t = m.split('@@\n')
    # each refusal: a text in place of a box and a return
    t = re.sub(r'\n    RETURN 0;\n  END;', '\n  END;', t).replace('kzMsg(', ok[:2] + 'S0(')
    parts = re.findall(r'  IF .*? THEN\n    ..S0\(.*?\);\n  END;\n', t, re.S)
    assert len(parts) == n1, (len(parts), n1, t)
    rest = t
    for p in parts: rest = rest.replace(p, '', 1)
    e = ok[:2] + 'E'
    chain = ''
    for p in parts:       # the first rule broken is the one named
        chain += p.replace('  IF ', '  IF DIM(%s) == 0 AND (' % e, 1).replace(' THEN\n', ') THEN\n', 1).replace(ok[:2] + 'S0(', e + ' := ', 1).replace('");\n', '";\n')
    body = h + '  IF ' + ok + ' == 0 THEN RETURN 0; END;\n  ' + e + ' := "";\n' + rest + chain + '  IF DIM(' + e + ') > 0 THEN kzMsg(' + e + '); ELSE ' + ok[:2] + 'GO := 1; END;\n'
    b = b[:a] + '  ' + ok[:2] + 'GO := 0;\n  // beta ver02: after a refusal the form comes back with what was typed\n  WHILE ' + ok[:2] + 'GO == 0 DO\n' + ''.join('  ' + l + '\n' for l in body.rstrip('\n').split('\n')) + '  END;\n' + b[z:]
    S.t = S.t[:i] + b + S.t[j:]
r('''  IF kzCrit(ttK, ttR, ttA, ttB) >= 10000 THEN
''', '''  IF ABS(kzCrit(ttK, MAX(0.0000001, MIN(0.9999999, ttR)), MAX(1, MIN(200, IP(ttA))), MAX(1, MIN(200, IP(ttB))))) >= 10000 THEN
''')
r('  IF ttK == 4 THEN ttA := 1; ttB := 1; END;\n  IF ttK <> 2 THEN ttB := 1; END;\n', '')
loop('kzType', 'tyOK', '  kzK := tyK;')
loop('kzTType', 'ttOK', '  kzTK := ttK;')
r('  kzTK := ttK; kzTD1 := ttA;', '  IF ttK <> 2 THEN ttB := 1; END;\n  kzTK := ttK; kzTD1 := ttA;')
r('  LOCAL tyQ, tyOK;\n', '  LOCAL tyQ, tyOK, tyE, tyGO;\n')
r('  LOCAL ttOK;\n', '  LOCAL ttOK, ttE, ttGO;\n')
S.t = S.t.replace('tyGO', 'tyGo').replace('ttGO', 'ttGo')
r('  ttA := 20; ttB := 20; ttR := 0.05; ttV := 1.725; ttC := 3;\n', '''  // beta ver02: the form starts with a right value of the chosen kind
  ttA := 20; ttB := 20; ttR := 0.05; ttC := 3;
  IF ttK == 1 THEN ttV := 1.725; END;
  IF ttK == 2 THEN ttV := 2.124; END;
  IF ttK == 3 THEN ttV := 31.41; END;
  IF ttK == 4 THEN ttV := 1.645; END;
''')
r('exI from 1 to 5).', 'exI from 1 to 5).')
A_ = '"As printed, from -9,999 to 9,999"'; B_ = '"As printed, from 0 to 9,999"'
for v in ('ttK == 1 OR ttK == 4',):
    i = S.t.index('kzTType()\nBEGIN'); a, b = S.t[:i], S.t[i:]; X = 'IFTE(%s, %s, %s)' % (v, A_, B_); assert b.count(X) == 3
    b = b.replace(X, 'IFTE(ttK == 1, %s, %s)' % (A_, B_), 1).replace(X, B_, 1).replace(X, A_, 1); S.t = a + b
# ---- help: opens at the page about the screen, and goes round
i = S.t.index('// Four help pages; Esc'); j = S.t.index('// ------------------------------------------------------------\n// THE MENU AND THE START'); h = S.t[i:j]
P = re.findall(r'  // ---- (\d) ----\n(.*?)  hpK := kzPgEnd\(', h, re.S); assert len(P) == 4
pg = {int(k): v for k, v in P}
def sub(k, a, b):
    assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
sub(2, '''  kzLn("When they do not meet, and one p-value is below 0.05 while", 123, kzRED);
  kzLn("the other is not, a test at the 0.05 level gives a", 136, kzRED);
  kzLn("different verdict: the page says that the verdict changes.", 149, kzRED);
''', '''  kzLn("When they do not meet, and one p-value is 0.05 or less", 118, kzRED);
  kzLn("(the test rejects) while the other is above 0.05, the page", 131, kzRED);
  kzLn("says that the verdict changes.  So p = .05 rejects.", 144, kzRED);
''')
S2 = pg[2]
i2 = S2.index('  kzLn("For a t and a z the p-value has two'); pg[2] = S2[:i2] + '''  kzLn("A t and a z have two tails here; F and chi-square have the", 160, kzGRAY);
  kzLn("upper one.  A paper may have used one tail: its p is half", 173, kzGRAY);
  kzLn("as large, and the page says when that would agree.  A", 186, kzGRAY);
  kzLn("result printed only as p < .05 cannot be typed.", 199, kzGRAY);
'''
pg[5] = pg[4]
pg[4] = '''  kzPage("CheckLab help 4/5: What the words mean", kzBLUE, kzLBLU);
  kzLn("df: the degrees of freedom.  They pick the right curve,", 30, kzBLK);
  kzLn("because each df has a curve of its own.  A t from one", 43, kzBLK);
  kzLn("sample of 29 has 29 - 1 = 28 df.", 56, kzBLK);
  kzLn("F(2, 57): an F has two of them.  In an analysis of variance", 74, kzGRN);
  kzLn("the first is the number of groups less 1 (3 groups), the", 87, kzGRN);
  kzLn("second the number of people less the groups (60 - 3).", 100, kzGRN);
  kzLn("Upper tail: the area under the curve beyond a value, to its", 118, kzMAG);
  kzLn("right.  It is the probability of a value that large or", 131, kzMAG);
  kzLn("larger when the null hypothesis is true.", 144, kzMAG);
  kzLn("Reject at the 0.05 level: call a result significant when", 162, kzBLK);
  kzLn("its p-value is 0.05 or less.", 175, kzBLK);
'''
for k in pg: pg[k] = pg[k].replace('help %d/4:' % (k if k < 5 else 4), 'help %d/5:' % k)
S.t = S.t[:i] + '// Help page hgI; returns the key that ended it.\nkzHlpPg(hgI)\nBEGIN\n' + ''.join('  IF hgI == %d THEN\n%s  END;\n' % (k, ''.join('  ' + l + '\n' for l in pg[k].rstrip('\n').split('\n'))) for k in sorted(pg)) + '''  RETURN kzPgEnd(kzF(hgI, 0) + "/5, right or tap = next page, left = the one before, Esc = back");
END;

// beta ver02: help opens at page hpP, the one about the screen.
kzHelp(hpP)
BEGIN
  LOCAL hpK;
  WHILE hpP >= 1 AND hpP <= 5 DO
    hpK := kzHlpPg(hpP);
    IF hpK == 4 THEN RETURN 0; END;
    IF hpK == 7 THEN hpP := MAX(1, hpP - 1); ELSE hpP := hpP + 1; END;
  END;
  RETURN 0;
END;


''' + S.t[j:]
r('  IF muI == 3 THEN kzHelp(); END;', '  IF muI == 3 THEN kzHelp(IFTE(kzPg == 1, 1, 3)); END;')
r('    IF mnAct == 5 THEN kzHelp(); END;', '    IF mnAct == 5 THEN kzHelp(IFTE(kzPg == 1, 1, 3)); END;')
# ---- the start
r('"beta ver01", G1, 244', '"beta ver02", G1, 244')
r('''  TEXTOUT_P("Any key or tap to begin", G1, 14, 205''', '''  TEXTOUT_P("Start with Cases: five results and three misprints to try.", G1, 14, 155, 1, kzBLUE, 292);
  TEXTOUT_P("Then Type a result from a paper of your own field.", G1, 14, 168, 1, kzBLUE, 292);
  TEXTOUT_P("Any key or tap to begin", G1, 14, 205''')
r('  LOCAL mnK, mnGo, mnAct, mnS, mnW, mnT;\n', '  LOCAL mnK, mnGo, mnAct, mnS, mnW, mnT;\n  LOCAL mnNew;\n')
r('  mnGo := 1;\n  WHILE mnGo == 1 DO\n', '  mnGo := 1; mnNew := 1;\n  WHILE mnGo == 1 DO\n')
r('''    IF kzPg == 1 THEN kzDraw(); ELSE kzTDraw(); END;
    kzNote := "";                      // a note lasts one frame
''', '''    // beta ver02: mnNew = 1 when the page has to be drawn again
    IF mnNew == 1 THEN
      IF kzPg == 1 THEN kzDraw(); ELSE kzTDraw(); END;
      kzNote := "";                    // a note goes with the next change
      mnNew := 0;
    END;
''')
r('        IF kzPg == 2 THEN kzPg := 1; ELSE mnGo := 0; END;\n', '        IF kzPg == 2 THEN kzPg := 1; mnNew := 1; ELSE mnGo := 0; END;\n')
r('    IF mnAct == 1 THEN\n      IF kzPg', '    IF mnAct > 0 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN\n      IF kzPg')
S.save()
META = dict(changed=[
 ('A printed p = .05 counts as rejecting at the 0.05 level.', 'The usual rule rejects at p of 0.05 or less. t(20) = 2.20 with p = .05 printed gave, in red, "It does not agree, and the verdict changes"; both p-values reject, so the page now says that both give the same verdict.'),
 ('When a t or a z would agree with one tail, the page says so.', 'z = 1.70, p = .05: "A one-tailed p-value (half of it) would agree: see help 2." The program had no word for a paper that used one tail.'),
 ('A p-value too small to print reads "below 0.0001",', 'and an upper tail too small to print "less than 0.0000001". They read 0.0000 and 0.0.'),
 ('A statistic off the picture, and an area too small to see, are named.', 'For t(1) = 12.71 the page said "Blue: the area beyond the statistic" over a curve with nothing blue. The picture of a t with 1 or 2 df now reaches to 40.'),
 ('An F with few second degrees of freedom is no longer a spike.', 'The axis ran to the 0.001 point, which is 999 for F(2, 2). It now ends at 5 times the statistic or at 10.'),
 ('The form for a table\'s value starts with a right value of the chosen kind:', '1.725 for t, 2.124 for F, 31.410 for chi-square, 1.645 for z. It started with 1.725 for every kind.'),
 ('The forms give their limits and come back after a refusal,', 'with what was typed.'),
 ('A new help page explains df, the two numbers of an F, and the upper tail.', 'Help opens at the page about the screen, and Left goes back a page.'),
 ('The opening page says what to do first.', 'A key or a tap without a job draws nothing, so a note stays until something changes.')],
 fixed=[('A printed p = .05 was judged as not significant, so the page could say "the verdict changes" where it does not', 'The rule asked for a p-value below 0.05, not 0.05 or less'),
  ('A small p-value was shown as 0.0000', 'Only the first of three lines looked for a value too small for four decimals'),
  ('The page spoke of a blue area where none was drawn', 'The picture stops at 12, and the sentence did not know it')],
 steps=['The opening page: every line is whole.', 'Cases, number 2: the four lines under "It does not agree, and the verdict changes." touch neither each other nor the soft keys.', 'Type, t, 2.2, 20, .05, 2, 2: "The printed p-value does not agree." and "At the 0.05 level both give the same verdict."', 'Type, z, 1.7, .05, 2, 2: the last line speaks of a one-tailed p-value.', 'Type, t, 12.71, 1, .05, 2, 2: the curve is a narrow hill in the middle, and the line under it says that the area is too small to see.', 'Type, z, 20, .05, 0, 2: "The statistic is off the picture, so no blue area shows."', 'Type, F, 3, 2, 2, .25, 2, 2: the curve falls from the left and the blue part starts at about a third of the way.', 'Table, Type, F: the form shows 20, 20, .05, 2.124, 3; OK gives "The printed value is right."', 'Table, Type, z, .05, 9, 3: "less than 0.0000001" is whole.', 'Help from the first page opens at 1/5, from the table at 3/5. Pages 2 and 4: every line is whole.'],
 choices=[('A t and a z are judged with two tails', 'help page 2 says so, and the page says when one tail would agree'), ('A printed p-value is taken to be rounded, as the statcheck program of Nuijten and others (2016) does', 'help page 2 explains it')],
 limits='Degrees of freedom stop at 200. A result printed only as p < .05 cannot be typed. The three misprints and the count of 2,834 wrong values rest on the project\'s own check of 15 and 16 November 2026 and were not checked again. The title of the article of Nuijten and others is from memory.',
 book=['If the text says that p = .05 does not reject, or that the verdict changes for it, the program now says the opposite.', 'The help has 5 pages, not 4; the sources are on page 5.', 'A picture of the result page needs a new capture: its lines moved.'],
 same='No p-value and no table value changed for the same entries.')
