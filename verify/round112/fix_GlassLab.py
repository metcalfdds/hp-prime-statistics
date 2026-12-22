"""fix_GlassLab.py: builds GlassLab beta ver04 from beta ver03 (round 112)"""
from pk import *
import re
S = Prg('GlassLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 112: THE FOUR-POINT STANDARD.  When no window of the background lies within 4 bump
//   widths of the two values, the page of the LR says that the LR is not reliable; it said "extremely strong support
//   for Hp" of two values that no window in the data comes near.  A sentence under every chart says what it shows.
//   Refusals name the SD, or the mean, that the calculator's 12 digits allow.  A box says "Working ..." while a
//   chart is worked out, and the chart of the refractive index is kept while the page of errors is on the screen.
//   Lambert and Evett's values are called fragments, as they are.  Every number 2/2: the glass found has five digits,
//   and twelve elements fit.  A probability too small to show is "< 0.1%" or "< 1E-99", never 0, and one near 1 is
//   "> 99.9%", never 100%.  Help opens at the page of the screen, and has a tenth page: the words and the signs.  A
//   key without a job draws nothing.
''')
r('LOCAL glLw, glLd;\n', '''LOCAL glLw, glLd, glFar, glG3;
//  beta ver04: glFar 1 = no window lies within 4 bump widths of x_bar
//  or of y_bar, so the LR is not reliable; glG3 1 = G3 holds the page
//  of errors as it stands
''')
S.cut('LOCAL glPg, glRule, glKk, glMin, glNote, glNot2;', '\n', 'LOCAL glPg, glRule, glKk, glMin, glNote;')
r('//  the mean; glNote, glNot2 a note of two lines that lasts one frame', '//  the mean; glNote a note that lasts one frame')
S.t = S.t.replace('  glNote := ""; glNot2 := "";', '  glNote := "";')
# ---- helpers
S.cut('glPct(pcV)\nBEGIN\n', '  RETURN STRING(', '''glPct(pcV)
BEGIN
  // beta ver04: neither end is ever reached, however long the tail
  IF pcV >= 0.9995 THEN RETURN "> 99.9%"; END;
  IF pcV < 0.0005 THEN RETURN "< 0.1%"; END;
''')
r('''  IF prV <= 0 THEN RETURN "0"; END;
  IF prV < 1E-99 THEN''', '''  IF prV >= 0.9995 THEN RETURN "> 0.999"; END;
  IF prV < 1E-99 THEN''')
r('''// A message box, then the key buffer and the finger emptied.
''', '''// beta ver04: a word on the screen while something is worked out.
glBusy()
BEGIN
  RECT_P(G0, 56, 78, 156, 104, glORNG, glLORN);
  TEXTOUT_P("Working ...", G0, 70, 84, 2, glORNG, 84);
END;

// beta ver04: a label in front of a number, when both fit the panel.
glLab(lbW, lbS)
BEGIN
  IF glTW(lbW + " " + lbS) <= 108 THEN RETURN lbW + " " + lbS; END;
  RETURN lbS;
END;

// A message box, then the key buffer and the finger emptied.
''')
r('// The standing hint under a chart, or the note of the last action,\n// which lasts one frame.\n', '// The standing hint under a chart, or the note of the last action,\n// which lasts one frame; and under it, since beta ver04, what the\n// chart says, in one sentence.\n')
S.cut('glHint(hnA, hnB)\nBEGIN\n', '\nEND;\n', '''glHint(hnA, hnS, hnC)
BEGIN
  IF DIM(glNote) > 0 THEN
    TEXTOUT_P(glNote, G1, 6, 191, 1, glORNG, 312);
  ELSE
    TEXTOUT_P(hnA, G1, 6, 191, 1, glGRAY, 312);
  END;
  TEXTOUT_P(hnS, G1, 6, 204, 1, hnC, 312);''')
# ---- page 1
r('  glHint("Drag across the rows to change k,", "or press Left and Right.");\n', '''  IF glOut > 0 THEN
    glHint("Drag across the rows to change k, or press Left and Right.", "One element outside is enough for the rule to tell them apart.", glRED);
  ELSE
    glHint("Drag across the rows to change k, or press Left and Right.", "Not distinguishable does not mean that it is the same window.", glGRN);
  END;
''')
# ---- the refractive index
r('glBgT := "Lambert and Evett (1984): 2,269 windows"', 'glBgT := "Lambert and Evett (1984), 2,269 fragments"')
r('''  LOCAL crA, crW, crH, crV;
''', '''  LOCAL crA, crW, crH, crV;
  LOCAL crI, crX, crY;
''')
r('''  glLd := (-(glZst ^ 2) / 2''', '''  // beta ver04: is there a window near them at all?  Where there is none the
  // LR is the quotient of two tails of bumps, and says nothing about glass
  crX := 1E99; crY := 1E99;
  FOR crI FROM 1 TO SIZE(glZ) DO
    crX := MIN(crX, ABS(glXb - glZ(crI)));
    crY := MIN(crY, ABS(glYb - glZ(crI)));
  END;
  glFar := 0;
  IF crX > 4 * (crH + crV / glM) ^ 0.5 OR crY > 4 * (crH + crV / glN) ^ 0.5 THEN glFar := 1; END;
  glLd := (-(glZst ^ 2) / 2''')
r('  DIMGROB_P(G2, 320, 240, glWHT);\n  TEXTOUT_P("Hp: the glass', '  glBusy();\n  DIMGROB_P(G2, 320, 240, glWHT);\n  TEXTOUT_P("Hp: the glass')
r('  TEXTOUT_P("windows (bars) and the sum of bumps", G2,', '  TEXTOUT_P(IFTE(glBg == 1, "fragments", "windows") + " (bars) and the sum of bumps", G2,')
r('TEXTOUT_P(CHAR(57344) + " = " + glXbS(), G1, 206, 28,', 'TEXTOUT_P(glLab("window", CHAR(57344) + " = " + glXbS()), G1, 206, 28,')
r('TEXTOUT_P(CHAR(563) + " = " + glYbS(), G1, 206, 40,', 'TEXTOUT_P(glLab("found", CHAR(563) + " = " + glYbS()), G1, 206, 40,')
r('TEXTOUT_P(CHAR(963) + " = " + glSgS(), G1, 206, 64,', 'TEXTOUT_P(glLab("SD", CHAR(963) + " = " + glSgS()), G1, 206, 64,')
r('''  TEXTOUT_P(drW(1), G1, 206, 110, 1, drC, 110);
''', '''  IF glFar == 1 THEN drW := {"not reliable: no", "window is near"}; drC := glORNG; END;
  TEXTOUT_P(drW(1), G1, 206, 110, 1, drC, 110);
''')
r('TEXTOUT_P("coincidence:", G1, 206, 166', 'TEXTOUT_P("coincidence prob.:", G1, 206, 166')
r('  glHint("Drag the red line or the orange dot,", "or press the arrow keys.");\n', '  glHint("Drag the red line or the orange dot, or press the arrow keys.", glSayR(), drC);\n')
i = S.t.index('glDrawR()\nBEGIN')
S.t = S.t[:i] + '''// beta ver04: the LR in one sentence.  An LR below 1 is read the other
// way round, as 1/LR times as likely if Hd is true.
glSayR()
BEGIN
  LOCAL syA, syB, syS;
  IF glFar == 1 THEN RETURN "No window lies within 4 bump widths of them: do not use this LR."; END;
  syA := "Hp"; syB := "Hd"; syS := glLRs(ABS(glL10));
  IF glL10 < 0 THEN syA := "Hd"; syB := "Hp"; END;
  IF LEFT(syS, 1) == ">" THEN syS := "over 1E999"; END;
  RETURN "The data are " + syS + " times as likely if " + syA + " is true as if " + syB + " is.";
END;

''' + S.t[i:]
r('''    glNote := "That is the end of the slider; Width";
    glNot2 := "types any " + CHAR(955) + " from 0.001 to 10.";
''', '''    glNote := "That is the end of the slider. Width takes " + CHAR(955) + " from 0.001 to 10.";
''')
# ---- the page of errors, in G3
a = S.t.index('glBuildO()\nBEGIN'); b = S.t.index('// A new place for the red line', a); p = S.t[a:b]
p = p.replace('  DIMGROB_P(G2,', '  DIMGROB_P(G3,').replace(', G2,', ', G3,').replace('(G2,', '(G3,').replace('BLIT_P(G1, 0, 0, G2)', 'BLIT_P(G1, 0, 0, G3)')
p = p.replace('  IF glOK3 == 0 THEN glOCurve(); END;\n', '  IF glOK3 == 0 THEN glBusy(); glOCurve(); END;\n').replace('IF glOK3 == 0 OR glG2 <> 3 THEN glBuildO(); glG2 := 3; END;', 'IF glOK3 == 0 OR glG3 == 0 THEN glBuildO(); glG3 := 1; END;')
p = p.replace('  glHint("Drag the red line, or press Left and Right.", "Set changes measurements and spread.");\n', '''  doS := "Of pairs that differ by " + glT(glOd) + "%, the rule calls ";
  IF glOd == 0 THEN doS := "Of pairs from one window, the rule calls "; END;
  glHint("Drag the red line, or press Left and Right. Set: other numbers.", doS + glPct(glOm ^ glOp) + " the same.", glBLUE);
''').replace('{"Set", "Rule", "Back", "", "Every", "Menu"}', '{"Set", "Rule", "Back", "Help", "Every", "Menu"}')
if p.count('G3') < 12 or 'G2' in p: sys.exit('page of errors')
S.t = S.t[:a] + p + S.t[b:]
r('  glOm := glOne(LN(1 + glOd / 100));\n  glOK3 := 1;\n', '  glOm := glOne(LN(1 + glOd / 100));\n  glOK3 := 1; glG3 := 0;\n')
r('  IF glOK3 == 0 THEN glOCurve(); END;\n  glPage("Every', '  IF glOK3 == 0 THEN glBusy(); glOCurve(); END;\n  glPage("Every')
r('  IF glOK3 == 0 THEN glOCurve(); END;\n  glVals();', '  IF glOK3 == 0 THEN glBusy(); glOCurve(); END;\n  glVals();')
r('glOK3 := 0; glG2 := 0;', 'glOK3 := 0; glG2 := 0; glG3 := 0; glFar := 0;')
# ---- every number
r('glRt(glT(glRM(seJ)), 222, seY, glRED);', 'glRt(glSig(glRM(seJ), 5), 222, seY, glRED);')
r('''  glLn("SDs: how many SDs used the found mean lies from the", 193, glGRAY);
  glLn("window's mean.  Outside: more than k = " + glT(glKk) + ".", 205, glGRAY);
''', '''  glLn("SDs: how far the found mean is from the window's, in SDs used.", 205, glGRAY);
''')
r('glLn("The windows: " + glBgT + ",", 101, glBLUE);', 'glLn("The background: " + glBgT + ",", 101, glBLUE);')
r('''" LR = " + glLg(glL10) + ": " + glWord1(glL10), 185, glWC(glL10));''', '''" LR = " + glLg(glL10) + ": " + IFTE(glFar == 1, "not reliable, no window is near", glWord1(glL10)), 185, IFTE(glFar == 1, glORNG, glWC(glL10)));''')
# ---- refusals with the limit
r('''    glMsg("That SD is too small beside a mean of " + glT(fwX) + " for the calculator's 12 digits, so nothing was changed.");''',
  '''    glMsg("Beside a mean of " + glT(fwX) + " the calculator's 12 digits need an SD of " + glT(ABS(fwX) / 100000000) + " or more.  Nothing was changed.");''')
r('''    glMsg("The window's SD is too small beside a mean of " + glT(ffY) + " for the calculator's 12 digits, so nothing was changed.");''',
  '''    glMsg("With the window's SD of " + glT(glSg) + " the calculator's 12 digits allow a mean of at most " + glT(glSg * 100000000) + ".  Nothing was changed.");''')
r('''    glMsg("The values of D" + glF(fbI, 0) + " are too close together beside their size for the calculator's 12 digits, so nothing was changed.");''',
  '''    glMsg("The values of D" + glF(fbI, 0) + " are too close together: beside a mean of " + glSig(fbM, 6) + " their SD must be " + glSig(ABS(fbM) / 100000000, 3) + " or more.  Nothing was changed.");''')
r('''    glMsg("The measurements hardly vary at all, so their SD is too small for the calculator's 12 digits.  Nothing was changed.");''',
  '''    glMsg("The measurements hardly vary at all.  Their pooled SD must be " + glSig(MAX(0.0000001, MAX(ABS(f2P(1)), ABS(f2Q(1))) / 100000000), 3) + " or more.  Nothing was changed.");''')
# ---- help
a = S.t.index('glHelp()\nBEGIN'); b = S.t.index('// ---- the menu behind soft key 6', a); h = S.t[a:b]
h = h.replace('glHelp()\nBEGIN\n  LOCAL hpK;\n', 'glHelp(hpS)\nBEGIN\n  LOCAL hpK;\n  // beta ver04: hpS is the page to open at\n')
h = re.sub(r'(help \d)/9:', r'\1/10:', h); h = re.sub(r'glPgEnd\("(\d)/9,', r'glPgEnd("\1/10,', h)
h = h.replace('glPgEnd("9/10, tap or key = back to the chart");\n  RETURN 0;\nEND;', 'hpK := glPgEnd("9/10, tap or key = next page, Esc = back");\n  IF hpK == 4 THEN RETURN 0; END;\n@@')
for k in range(1, 10):
    m = '  // ---- %d ----\n' % k; assert h.count(m) == 1; h = h.replace(m, ('  END;\n' if k > 1 else '') + m + '  IF hpS <= %d THEN\n' % k)
W = [('K', 'Known: the glass of the broken window. Recovered, or found: the'), ('K', 'glass on the suspect. SD, standard deviation: the usual distance'), ('K', 'of a measurement from the mean.'),
     ('B', 'Hp and Hd: the two accounts that the LR compares.'), ('B', 'm, n: how many measurements, of the window and of the glass.'), ('B', '@bar, @ybar: their means. @sg: the SD of one measurement.'),
     ('N', 'Z: how far apart @bar and @ybar are, in SDs of their difference.'), ('N', 'Coincidence probability: glass from a window taken at random'), ('N', 'would be called similar too.'),
     ('O', 'Bump width: @la times s, the SD of all the windows. The LR needs'), ('O', 'windows near the two values. Where none lies within 4 widths,'), ('O', 'the page says "not reliable".'),
     ('M', '"One normal curve instead": the LR when all the windows are'), ('M', 'taken to follow one normal curve, not a sum of bumps.')]
C = {'K': 'glBLK', 'B': 'glBLUE', 'N': 'glGRN', 'O': 'glORNG', 'M': 'glMAG'}
def lit(s):
    for x, y in (('@bar', 'CHAR(57344)'), ('@ybar', 'CHAR(563)'), ('@sg', 'CHAR(963)'), ('@la', 'CHAR(955)')): s = s.replace(x, '" + %s + "' % y)
    s = '"' + re.sub(r'"(?! \+)(?<!\+ ")', '\x03', s) + '"'; return s
o = '  END;\n  // ---- 10 (beta ver04) ----\n  glPage("GlassLab help 10/10: The words and the signs", glGRN, glWHT);\n'; y = 30; last = 'K'
for k, s in W:
    if k != last: y += 2
    s = s.replace('"not reliable"', '@q@not reliable@q@').replace('"One normal curve instead"', '@q@One normal curve instead@q@')
    for x, z in (('@bar', 'CHAR(57344)'), ('@ybar', 'CHAR(563)'), ('@sg', 'CHAR(963)'), ('@la', 'CHAR(955)'), ('@q@', 'CHAR(34)')): s = s.replace(x, '" + %s + "' % z)
    o += '  glLn(%s, %d, %s);\n' % (('"' + s + '"').replace('"" + ', ''), y, C[k]); y += 13; last = k
o += '  glPgEnd("10/10, tap or key = back to the chart");\n  RETURN 0;\nEND;'
h = h.replace('@@', o)
r2 = '  glLn("clinical or legal use.  GlassLab was written new for the Prime.", 196, glRED);\n'; assert h.count(r2) == 1
h = h.replace(r2, '  glLn("clinical or legal use.", 194, glRED);\n  glLn("GlassLab beta ver04, December 2026. Roger D. Metcalf.", 207, glGRAY);\n').replace('forensic,", 183, glRED)', 'forensic,", 181, glRED)')
q = '  glLn("from every digit.  GlassLab keeps every digit.", 95, glBLK);'; assert q in h
S.t = S.t[:a] + h + S.t[b:]
r('  IF muI == 6 THEN glHelp(); END;', '  IF muI == 6 THEN glHelp(IFTE(glPg == 1, 1, IFTE(glPg == 2, 6, 5))); END;')
r('// HELP: eight drawn pages.', '// HELP: ten drawn pages.')
# ---- opening page
r('"beta ver03", G1, 244', '"beta ver04", G1, 244')
r('"Drag k and watch the yes or no change; drag the width"', '"What to do: drag across the rows and watch the yes or no"')
r('"of the bumps and watch the LR change."', '"change. Then Menu, Refractive index: drag the orange dot."')
r('"errs, seven examples, and nine help pages."', '"errs, seven examples, and ten help pages."')
r('"Any key or tap to begin"', '"Any key or tap = start"')
# ---- main
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnDrw;\n')
r('  glWelcome();\n  mnGo := 1;\n', '  glWelcome();\n  mnGo := 1; mnDrw := 1;\n')
r('''    glVals();
    IF glPg == 1 THEN glDrawE(); END;
    IF glPg == 2 THEN glDrawR(); END;
    IF glPg == 3 THEN glDrawO(); END;
    glNote := "";        // a note lasts one frame
''', '''    // beta ver04: a key or a tap without a job draws nothing
    IF mnDrw == 1 THEN
      glVals();
      IF glPg == 1 THEN glDrawE(); END;
      IF glPg == 2 THEN glDrawR(); END;
      IF glPg == 3 THEN glDrawO(); END;
      glNote := "";                    // a note lasts one frame
    END;
''')
r('    mnAct := 0;\n    IF SIZE(mnM1) > 0 THEN\n', '    mnAct := 0; mnDrw := 1;\n    IF SIZE(mnM1) > 0 THEN\n')
r('            glDrain();\n            IF mnX >= 204 AND mnY >= 24 AND mnY <= 46 THEN glFormK(); END;', '            glDrain(); mnDrw := 0;\n            IF mnX >= 204 AND mnY >= 24 AND mnY <= 46 THEN glFormK(); mnDrw := 1; END;')
r('''              glDrain();
              IF mnX >= 204 AND mnY >= 24 AND mnY <= 36 THEN glFormW(); END;
              IF mnX >= 204 AND mnY > 36 AND mnY <= 48 THEN glFormF(); END;
              IF mnX >= 204 AND mnY > 48 AND mnY <= 74 THEN glFormW(); END;''', '''              glDrain(); mnDrw := 0;
              IF mnX >= 204 AND mnY >= 24 AND mnY <= 74 THEN mnDrw := 1; END;
              IF mnX >= 204 AND mnY >= 24 AND mnY <= 36 THEN glFormW(); END;
              IF mnX >= 204 AND mnY > 36 AND mnY <= 48 THEN glFormF(); END;
              IF mnX >= 204 AND mnY > 48 AND mnY <= 74 THEN glFormW(); END;''')
r('              glDrain();\n              IF mnX >= 204 AND mnY >= 24 AND mnY <= 76 THEN glFormO(); END;', '              glDrain(); mnDrw := 0;\n              IF mnX >= 204 AND mnY >= 24 AND mnY <= 76 THEN glFormO(); mnDrw := 1; END;')
r('''      // the keys remain as shortcuts
''', '''      // the keys remain as shortcuts
      mnDrw := mnK == 4 OR mnK == 30 OR mnK == 7 OR mnK == 8 OR mnK == 2 OR mnK == 12;
''')
r('''        IF mnK == 7 THEN glSetK(glKk - 0.1); END;            // Left
        IF mnK == 8 THEN glSetK(glKk + 0.1); END;            // Right
        IF mnK == 12 THEN glSetK(glKk - 1); END;             // Down
        IF mnK == 2 THEN glSetK(glKk + 1); END;              // Up
''', '''        IF glKk <= 0.5 AND (mnK == 7 OR mnK == 12) THEN glNote := "k stops at 0.5 here."; END;
        IF glKk >= 10 AND (mnK == 8 OR mnK == 2) THEN glNote := "k stops at 10 here."; END;
        IF mnK == 7 THEN glSetK(glKk - 0.1); END;            // Left
        IF mnK == 8 THEN glSetK(glKk + 0.1); END;            // Right
        IF mnK == 12 THEN glSetK(glKk - 1); END;             // Down
        IF mnK == 2 THEN glSetK(glKk + 1); END;              // Up
''')
r('''        IF mnK == 7 THEN glSetO(glOd - glOMx / 100); END;
''', '''        IF glOd >= glOMx AND (mnK == 8 OR mnK == 2) THEN glNote := "The chart ends here."; END;
        IF glOd <= 0 AND (mnK == 7 OR mnK == 12) THEN glNote := "0% is no difference: the two samples come from one window."; END;
        IF mnK == 7 THEN glSetO(glOd - glOMx / 100); END;
''')
r('          IF mnAct == 3 THEN glPg := 1; END;\n', '          IF mnAct == 3 THEN glPg := 1; END;\n          IF mnAct == 4 THEN glHelp(5); END;\n')
r('  RETURN mnS + "; LR = " + glLRs(glL10) + "; see GL_VALS";', '  RETURN mnS + "; LR = " + glLRs(glL10) + IFTE(glFar == 1, " (not reliable)", "") + "; see GL_VALS";')
S.save()
META = dict(changed=[
 ('No "extremely strong support" where there are no windows.', 'For a window of 1.5400 and glass of 1.5401 the page showed LR = 6.698E878 and "extremely strong support for Hp", beside "not similar". The formula is right, but no window in the data has an index above 1.5343, so the LR is a quotient of two empty tails. When no window lies within 4 bump widths of a value, the page, Every number and Home now say "not reliable", and "do not use this LR".'),
 ('A sentence under every chart.', '"The data are 54.35 times as likely if Hp is true as if Hd is." "One element outside is enough for the rule to tell them apart." "Not distinguishable does not mean that it is the same window." "Of pairs that differ by 10%, the rule calls 28.4% the same."'),
 ('Refusals name the limit.', '"With the window\'s SD of 0.00004 the calculator\'s 12 digits allow a mean of at most 4,000." The form says −10,000 to 10,000, and the refusal did not say what would be taken.'),
 ('"Working ..." while a chart is worked out,', 'which takes up to 6 seconds on a G1. The chart of the refractive index is kept while the page of errors is on the screen, where it was worked out again.'),
 ('Lambert and Evett measured fragments,', 'so the page calls them fragments, not windows.'),
 ('Every number 2/2:', 'the glass found is written with five digits, like the columns beside it (ten digits ran over the next column), and twelve elements fit.'),
 ('A tiny probability is "< 1E−99" or "< 0.1%", never 0,', 'and one near 1 is "> 99.9%", never 100%. Neither end can be reached.'),
 ('Help opens at the page of the screen,', 'the page of errors has a Help key, and a tenth page explains the words and the signs. The two ends of k, of the chart and of the slider are said. A key without a job draws nothing.')],
 fixed=[('"Extremely strong support for Hp" for two values that no window comes near', 'The words were read off the LR alone; whether the data reach that far was never asked'),
  ('The found value ran over the next column, and the note over the twelfth element', 'Both were tried only with the ten elements of the example'),
  ('A mean inside the form\'s range was refused without the limit', 'The refusal named the reason but not the number'),
  ('2,269 fragments were called windows', 'One word was used for every background')],
 steps=['The opening page: every line is whole.', 'A key: "One element outside is enough for the rule to tell them apart." k: 6.7: "Not distinguishable does not mean that it is the same window."', 'Errors: "Working ..." shows, then "Of pairs that differ by 10%, the rule calls ... the same." Help opens page 5 of 10.', 'Esc, Menu, Refractive index: LR = 54.35 and "The data are 54.35 times as likely if Hp is true as if Hd is." in one line.', 'Window: 1.54, 10, 0.00004. Found: 1.5401, 5: LR = 6.698E878, "not reliable: no window is near" in orange, and "do not use this LR".', 'Found: 10,000: refused, "a mean of at most 4,000".', 'Menu, Load an example, Common glass. Down eight times: a box at each step, then "That is the end of the slider."', 'Menu, How often the rule errs, Menu, Refractive index: the chart comes back at once.', 'A 4 by 12 matrix in M1; Data, A matrix of yours; Every, a key: twelve rows, and the note under them is whole.', 'Help 1 to 10: every line is whole.'],
 choices=[('"Not reliable" starts at 4 bump widths from the nearest window', 'help page 10 says so; a bump is practically 0 there'), ('Three elements of Table 18.1 are outside where the Handbook says two', 'help page 8 gives the reason'), ('The coincidence probability differs from Aitken and Taroni\'s Table 10.6', 'help page 8 gives the reason')],
 limits='The sources\' own tables were compared in November 2026 and not opened again. How long a chart takes was worked out from the number of steps, not measured.',
 book=['Where the text says "extremely strong support" of values outside the data, or shows such a screen, it needs the new words.', '"2,269 windows" on the screen is now "2,269 fragments".', 'Help has ten pages, not nine.', 'A picture of any of the three pages needs a new capture.'],
 same='No LR, Z, coincidence probability, interval or proportion changed.')
