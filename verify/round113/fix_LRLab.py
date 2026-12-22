"""fix_LRLab.py: builds LRLab beta ver05 from beta ver04 (round 113)"""
from pk import *
import re
S = Prg('LRLab', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 113: THE FOUR-POINT STANDARD.  Another example puts the clavicle's odds back to 1 to
//   100.  When the student types numbers of their own, the words of the old example go.  A value that lies more than 4
//   SDs from both means says that it fits neither curve.  An LR far below 1 is no longer called "too large to draw".
//   The refusal of a small SD names the smallest one that is taken.  A drag past the strip's scale draws the strip
//   alone, not the curves again, and the two evidence pages keep their pictures side by side.  log10 LR stands on the
//   page of every number, and help page 9 says what it and z are.  Help opens at the page of the screen, and has its
//   own key on two of them.  A key without a job draws nothing.
''')
r('LOCAL lrLMAG, lrLPUR, lrLGRY, lrPALE, lrG2;\n', '''LOCAL lrLMAG, lrLPUR, lrLGRY, lrPALE;

lrBusy();         // beta ver05: these two stand below, and are used above
lrStrip();
''')
r('// Holds a page until a key or a tap', '''// beta ver05: a word on the screen while a chart is worked out.
lrBusy()
BEGIN
  RECT_P(G0, 56, 78, 156, 104, lrORNG, lrLORN);
  TEXTOUT_P("Working ...", G0, 70, 84, 2, lrORNG, 84);
END;

// Holds a page until a key or a tap''')
# ---- the curves and the strip
a = S.t.index('  RECT_P(G2, lrPL, lrST, lrPR, lrSB, lrGRAY, lrWHT);'); a0 = S.t.rindex('  END;\n', 0, a) + 7
b = S.t.index('\nEND;\n', a) + 1; strip = S.t[a0:b]
S.t = S.t[:a0] + '  lrStrip();\n' + S.t[b:]
strip = strip.replace('  RECT_P(G2, lrPL, lrST,', '  RECT_P(G2, 0, lrST - 6, 319, lrSB + 7, lrWHT, lrWHT);\n  RECT_P(G2, lrPL, lrST,', 1).replace('bdI', 'stI').replace('bdX', 'stX').replace('bdY', 'stY')
i = S.t.index('lrDrawM()\nBEGIN'); i = S.t.rindex('\n\n', 0, i)
S.t = S.t[:i] + '''

// ---- the strip under the curves: the LR at every value.  A routine of
// its own since beta ver05: when a drag needs a longer scale, only the
// strip is drawn again ----
lrStrip()
BEGIN
  LOCAL stI, stX, stY;
''' + strip + 'END;' + S.t[i:]
r('  IF lrOK == 0 OR lrG2 <> 1 THEN lrBuild(); lrOK := 1; lrG2 := 1; END;\n', '  IF lrOK == 0 THEN lrBusy(); lrBuild(); lrOK := 1; END;\n  IF lrOK == 2 THEN lrStrip(); lrOK := 1; END;\n')
r('  IF sxR > lrR THEN lrR := sxR; lrOK := 0; END;', '  IF sxR > lrR THEN\n    lrR := sxR;\n    IF lrOK == 1 THEN lrOK := 2; END;\n  END;')
r('''  TEXTOUT_P("log" + CHAR(8321) + CHAR(8320) + " LR = " + lrLg(lrL10), G1, 206, 98, 1, lrGRAY, 110);
''', '')
S.cut('    TEXTOUT_P("Drag the red line, or press", G1, 6, 193', '  END;\n  BLIT_P(G0, 0, 0, G1);', '''    IF lrFit() == 0 THEN
      TEXTOUT_P("x is more than 4 SDs from both means:", G1, 6, 193, 1, lrORNG, 196);
      TEXTOUT_P("it fits neither account.", G1, 6, 205, 1, lrORNG, 196);
    ELSE
      TEXTOUT_P("Drag the red line, or press", G1, 6, 193, 1, lrGRAY, 196);
      TEXTOUT_P("the Left and Right keys.", G1, 6, 205, 1, lrGRAY, 196);
    END;
''')
i = S.t.index('lrStrip()\nBEGIN'); i = S.t.rindex('\n\n', 0, i)
S.t = S.t[:i] + '''

// beta ver05: 0 when x lies more than 4 SDs from both means.  The LR
// then says which account fits less badly, and neither fits.
lrFit()
BEGIN
  IF ABS(lrX - lrMuP) > 4 * lrSdP AND ABS(lrX - lrMuD) > 4 * lrSdD THEN RETURN 0; END;
  RETURN 1;
END;''' + S.t[i:]
r('''    lrLn("In words: " + lrWord1() + ".", 153, lrWC());
    shC''', '''    lrLn("In words: " + lrWord1() + IFTE(lrFit() == 0, "; x fits neither curve.", "."), 153, lrWC());
    shC''')
r('  lrSetX(ROUND(MAX(lrX0, MIN(lrX1, lrX + arD * lrStp)), MIN(12, MAX(6, 2 - FLOOR(LOG(lrStp))))));\n', '''  IF lrX + arD * lrStp > lrX1 + lrStp / 2 OR lrX + arD * lrStp < lrX0 - lrStp / 2 THEN
    lrNote := "The chart ends here."; lrNot2 := "Value takes any x.";
  END;
  lrSetX(ROUND(MAX(lrX0, MIN(lrX1, lrX + arD * lrStp)), MIN(12, MAX(6, 2 - FLOOR(LOG(lrStp))))));
''')
# ---- counted evidence, in G3
a = S.t.index('lrFrac(frK, frN'); b = S.t.index('lrDrawC()\nBEGIN', a); p = S.t[a:b].replace('G2', 'G3'); assert p.count('G3') > 30
q = '''  IF bcY <= 174 AND lrZero == 0 THEN
    TEXTOUT_P("log" + CHAR(8321) + CHAR(8320) + " LR = " + lrLg(lrL10), G3, 206, bcY, 1, lrGRAY, 110);
  END;
'''; assert p.count(q) == 1; p = p.replace(q, ''); S.t = S.t[:a] + p + S.t[b:]
r('  IF lrOKc == 0 OR lrG2 <> 2 THEN lrBuildC(); lrOKc := 1; lrG2 := 2; END;\n  BLIT_P(G1, 0, 0, G2);', '  IF lrOKc == 0 THEN lrBusy(); lrBuildC(); lrOKc := 1; END;\n  BLIT_P(G1, 0, 0, G3);')
r('DRAWMENU({"Hp", "Hd", "", "Odds", "Table", "Menu"});', 'DRAWMENU({"Hp", "Hd", "Help", "Odds", "Table", "Menu"});')
r('lrLadOK := 0; lrG2 := 0;', 'lrLadOK := 0;')
# ---- the odds
r('"This LR is too large to draw"', '"This LR is too far from 1 to draw"')
r('''    TEXTOUT_P("Drag the gray line", G1, 182, 182, 1, lrGRAY, 134);
    TEXTOUT_P("or press Up and Down", G1, 182, 194, 1, lrGRAY, 134);''', '''    IF lrHi - lrLo <= 30 THEN
      TEXTOUT_P("Drag the gray line", G1, 182, 182, 1, lrGRAY, 134);
      TEXTOUT_P("or press Up and Down", G1, 182, 194, 1, lrGRAY, 134);
    ELSE
      TEXTOUT_P("Press Up and Down", G1, 182, 194, 1, lrGRAY, 134);
    END;''')
r('DRAWMENU({"Prior", "", "", "Back", "Table", "Menu"});', 'DRAWMENU({"Prior", "", "Help", "Back", "Table", "Menu"});')
r('  LOCAL bdY, bdQ;\n', '  LOCAL bdQ;\n')
for w in ('Hp', 'Hd'):
    r('"P(%s) = " + lrPrL(' % w, '"P(%s)" + lrEq(' % w); S.t = S.t.replace('TEXTOUT_P("P(%s | E) = " + lrPrL(' % w, 'TEXTOUT_P("P(%s | E)" + lrEq(' % w)
i = S.t.index('lrPoS()\nBEGIN'); i = S.t.rindex('\n\n', 0, i)
S.t = S.t[:i] + '''

// beta ver05: " = 0.0191", or " > 0.9999" without an equals sign.
lrEq(eqL)
BEGIN
  LOCAL eqS;
  eqS := lrPrL(eqL);
  IF LEFT(eqS, 1) == ">" OR LEFT(eqS, 1) == "<" THEN RETURN " " + eqS; END;
  RETURN " = " + eqS;
END;''' + S.t[i:]
# ---- the forms
r('''    MSGBOX("That SD is too small beside a mean of " + lrT(fmM) + " for the calculator's 12 digits, so nothing was changed.");''', '''    MSGBOX("Beside a mean of " + lrT(fmM) + " the calculator's 12 digits need an SD of " + lrT(ABS(fmM) / 100000) + " or more.  Nothing was changed.");''')
r('  IF fmW == 1 THEN lrMuP := fmM; lrSdP := fmS; ELSE lrMuD := fmM; lrSdD := fmS; END;\n', '''  // beta ver05: the student's own numbers take the example's words away
  IF fmM <> IFTE(fmW == 1, lrMuP, lrMuD) OR fmS <> IFTE(fmW == 1, lrSdP, lrSdD) THEN
    lrHpM := "the prosecution's account, with your numbers";
    lrHdM := "the defense's account, with your numbers";
    lrUnit := "";
  END;
  IF fmW == 1 THEN lrMuP := fmM; lrSdP := fmS; ELSE lrMuD := fmM; lrSdD := fmS; END;
''')
r('  lrKp := fkK; lrNp := fkN;\n', '  IF fkK <> lrKp OR fkN <> lrNp THEN lrOwn(); END;\n  lrKp := fkK; lrNp := fkN;\n')
r('  lrK1 := fdK; lrN1 := fdN; lrK2 := fdK2; lrN2 := fdN2;\n', '  IF fdK <> lrK1 OR fdN <> lrN1 OR fdK2 <> lrK2 OR fdN2 <> lrN2 THEN lrOwn(); END;\n  lrK1 := fdK; lrN1 := fdN; lrK2 := fdK2; lrN2 := fdN2;\n')
i = S.t.index('lrFormKp()\nBEGIN'); i = S.t.rindex('\n\n', 0, i)
S.t = S.t[:i] + '''

// beta ver05: neutral words for counts of the student's own.
lrOwn()
BEGIN
  lrHpC := "the prosecution's account, with your counts";
  lrHdC := "the defense's account, with your counts";
  lrSeen := "the type that you counted";
  lrNoun := "others";
END;''' + S.t[i:]
r('lrEx(exN)\nBEGIN\n', '''lrEx(exN)
BEGIN
  // beta ver05: the clavicle's odds belong to the clavicle alone
  IF exN < 8 AND lrPoT == 1 AND lrPoA == 231 AND lrPoB == 113 THEN lrPo := 0.01; lrPoA := 1; lrPoB := 100; lrPoT := 0; END;
''')
# ---- help
a = S.t.index('lrHelp()\nBEGIN'); b = S.t.index('lrMenu()\nBEGIN', a); h = S.t[a:b]; tl = h[h.index('\nEND;\n') + 6:]; h = h[:h.index('\nEND;\n') + 6]
h = h.replace('lrHelp()\nBEGIN\n  LOCAL hpK;\n', 'lrHelp(hpS)\nBEGIN\n  LOCAL hpK;\n  // beta ver05: hpS is the page to open at\n')
h = re.sub(r'help (\d)/8:', r'help \1/9:', h); h = re.sub(r'lrPgEnd\("(\d)/8,', r'lrPgEnd("\1/9,', h)
h = h.replace('lrPgEnd("8/9, tap or key = back to the chart");\n  RETURN 0;\nEND;', 'hpK := lrPgEnd("8/9, tap or key = next page, Esc = back");\n  IF hpK == 4 THEN RETURN 0; END;\n@@')
for k in range(1, 9):
    m = re.search(r'( *//[^\n]*\n)*  lrPage\("LRLab help %d/9' % k, h); h = h[:m.start()] + ('  END;\n' if k > 1 else '') + '  IF hpS <= %d THEN\n' % k + h[m.start():]
W = [('BLK', 'P(E | Hp), P(E | Hd): the probability of the evidence E if Hp, or'), ('BLK', 'if Hd, is true. LR: the first divided by the second.'),
     ('BLUE', 'z: how many SDs x is above (or, with a minus, below) a mean.'), ('BLUE', 'SD, standard deviation: the usual distance from the mean. With'), ('BLUE', 'z beyond 4 for both curves x fits neither, whatever the LR says.'),
     ('MAG', 'log@1@0 LR: the power of ten that the LR is, 2 for an LR of 100. On'), ('MAG', 'the ladder of the Odds page it is the length of the step.'),
     ('ORNG', 'The heights of the curves are not probabilities. Their ratio'), ('ORNG', 'still is the LR (Lucy, Section 12.5).'),
     ('GRAY', 'Real measurements may not follow normal curves. LRLab says'), ('GRAY', 'how strong the evidence is, never how probable guilt is.'), ('GRAY', 'LRLab beta ver05, December 2026. Roger D. Metcalf.')]
o = '  END;\n  // ---- 9 (beta ver05) ----\n  lrPage("LRLab help 9/9: The words, and the limits", lrGRN, lrWHT);\n'; y = 30; last = 'BLK'
for k, s in W:
    if k != last: y += 4
    o += '  lrLn(%s, %d, lr%s);\n' % (('"' + s.replace('@1', '" + CHAR(8321) + "').replace('@0', '" + CHAR(8320) + "') + '"').replace(' + "" + ', ' + '), y, k); y += 13; last = k
o += '  lrPgEnd("9/9, tap or key = back to the chart");\n  RETURN 0;\nEND;'; h = h.replace('@@', o)
S.t = S.t[:a] + h + tl + S.t[b:]
r('  IF muI == 7 THEN lrHelp(); END;', '  IF muI == 7 THEN lrHelp(IFTE(lrPg == 2, 4, IFTE(lrMode == 1, 1, 3))); END;')
# ---- opening page
r('"beta ver04", G1, 244', '"beta ver05", G1, 244'); r('"Drag the red line along the two curves and watch the"', '"What to do: drag the red line along the two curves and"'); r('"LR change.  The Odds key shows what the LR does."', '"watch the LR change.  Odds shows what the LR does."')
r('and eight help pages.', 'and nine help pages.'); r('"Any key or tap to begin"', '"Any key or tap = start"')
# ---- main
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnDrw;\n'); r('  lrWelcome();\n  mnGo := 1;\n', '  lrWelcome();\n  mnGo := 1; mnDrw := 1;\n')
r('''    lrVals();
    IF lrPg == 2 THEN
      lrDrawO();
    ELSE
      IF lrMode == 1 THEN lrDrawM(); ELSE lrDrawC(); END;
    END;
    lrNote := ""; lrNot2 := "";        // a note lasts one frame
''', '''    // beta ver05: a key or a tap without a job draws nothing
    IF mnDrw == 1 THEN
      lrVals();
      IF lrPg == 2 THEN
        lrDrawO();
      ELSE
        IF lrMode == 1 THEN lrDrawM(); ELSE lrDrawC(); END;
      END;
      lrNote := ""; lrNot2 := "";      // a note lasts one frame
    END;
''')
r('    mnAct := 0;\n    IF SIZE(mnM1) > 0 THEN\n', '    mnAct := 0; mnDrw := 1;\n    IF SIZE(mnM1) > 0 THEN\n')
r('            lrDrain();\n            IF mnX >= 180 AND mnY >= 28 AND mnY <= 80 THEN lrFormPo(); END;', '            lrDrain(); mnDrw := 0;\n            IF mnX >= 180 AND mnY >= 28 AND mnY <= 80 THEN lrFormPo(); mnDrw := 1; END;')
m = re.search(r'              lrDrain\(\);\n(\s*//[^\n]*\n)?              IF mnX >= 204 AND mnY >= 24 AND mnY <= 112 THEN lrFormX\(\); END;', S.t); S.t = S.t[:m.start()] + '              lrDrain(); mnDrw := 0;\n              IF mnX >= 204 AND mnY >= 24 AND mnY <= 112 THEN lrFormX(); mnDrw := 1; END;' + S.t[m.end():]
m = re.search(r'            lrDrain\(\);\n(\s*//[^\n]*\n)?            IF mnX >= 204 AND mnY >= 38 AND mnY <= 82 THEN lrFormKp\(\); END;\n            IF mnX >= 204 AND mnY > 82 AND mnY <= 150 THEN lrFormKd\(\); END;', S.t)
S.t = S.t[:m.start()] + '            lrDrain(); mnDrw := 0;\n            IF mnX >= 204 AND mnY >= 38 AND mnY <= 82 THEN lrFormKp(); mnDrw := 1; END;\n            IF mnX >= 204 AND mnY > 82 AND mnY <= 150 THEN lrFormKd(); mnDrw := 1; END;' + S.t[m.end():]
r('      IF mnK == 4 THEN\n        IF lrPg == 2 THEN lrPg := 1;', '      mnDrw := mnK == 4 OR mnK == 30 OR ((mnK == 2 OR mnK == 7 OR mnK == 8 OR mnK == 12) AND (lrPg == 2 OR lrMode == 1));\n      IF mnK == 4 THEN\n        IF lrPg == 2 THEN lrPg := 1;')
r('      IF mnAct == 4 THEN lrPg := 1; END;\n', '      IF mnAct == 2 THEN mnDrw := 0; END;\n      IF mnAct == 3 THEN lrHelp(4); END;\n      IF mnAct == 4 THEN lrPg := 1; END;\n')
r('        IF mnAct == 2 THEN lrFormKd(); END;\n', '        IF mnAct == 2 THEN lrFormKd(); END;\n        IF mnAct == 3 THEN lrHelp(3); END;\n')
S.save()
META = dict(changed=[
 ('The clavicle\'s odds stay with the clavicle.', 'That example sets the odds before the evidence to 231 to 113, and no other example set them back. After it, the cashier\'s page gave P(Hp | E) = 0.7992 where a fresh start gives 0.0191. The other examples now start from 1 to 100 again; odds that the student typed stay.'),
 ('Your own numbers take the example\'s words away.', 'With 1 of 1,000 typed into the blood example the page still said "the blood on the glass is type O". Now it says "the prosecution\'s account, with your counts".'),
 ('"x is more than 4 SDs from both means: it fits neither account."', 'At a height of 120 cm the page said only "extremely strong support for Hd". The LR is right; it says which account fits less badly.'),
 ('"This LR is too far from 1 to draw"', 'where it said "too large" of an LR of 1E−241. The hint no longer speaks of a gray line that is not there.'),
 ('The refusal of a small SD names the smallest one,', 'for example 0.001816 beside a mean of 181.6. The form says 0.0001 to 1,000.'),
 ('Less waiting.', 'A drag past the strip\'s scale draws the strip alone, where the two curves were drawn again (1.5 s each time on a G1). The two evidence pages keep their pictures. "Working ..." shows when a chart is worked out.'),
 ('log₁₀ LR is on the page of every number,', 'and help page 9 says what it and z are. Until now it stood on both evidence pages and was explained on none.'),
 ('Help opens at the page of the screen,', 'and has its own key on the counted evidence and on the odds. A key without a job draws nothing.')],
 fixed=[('Another example kept the clavicle\'s odds, 231 to 113', 'One example set the odds and no other one set them back'),
  ('The words of the old example stood over the student\'s own numbers', 'The forms changed the numbers and left the words'),
  ('"Too large to draw" of an LR far below 1', 'One sentence was written for both ends'),
  ('A value far from both curves got the strongest words and no warning', 'The words were read off the LR alone')],
 steps=['The opening page: every line is whole. A key: LR = 1.947, and no line "log₁₀ LR" under it.', 'Menu, Load an example, Clavicle; Odds: 231 to 113. Then Load an example, Height seen by a cashier; Odds: 1 to 100, P(Hp | E) = 0.0191.', 'Value: 120: "x is more than 4 SDs from both means: it fits neither account."', 'Value: 400; Odds: "This LR is too far from 1 to draw". The Help key opens page 4 of 9.', 'Hp: 181.6 and 0.001: refused, "an SD of 0.001816 or more".', 'Load Blood type O; Hd: 1, 1,000, 1, 1: "Seen: the type that you counted".', 'Drag the red line to the left end of the first chart: the strip changes its scale without a long stop.', 'Menu, A measurement, then Counted evidence, and back: both pages come up at once.', 'Help 1 to 9: every line is whole.'],
 choices=[('The words follow Aitken and Taroni\'s form of the ENFSI scale, and DNAMixLR follows ENFSI\'s own table', 'help page 6 says so'), ('A count of 0 for Hd is refused', 'the refusal gives the reason: the LR would be infinite')],
 limits='Lucy\'s book, the ENFSI guideline and the Handbook were not opened again for this round. How long a chart takes was worked out from the number of steps, not measured.',
 book=['log₁₀ LR no longer stands on the two evidence pages. If the text reads it off there, it is on Every number now.', 'Help has nine pages, not eight.', 'A picture of an evidence page, the odds page or the help needs a new capture.'],
 same='No LR, height, probability or odds changed for the same numbers.')
