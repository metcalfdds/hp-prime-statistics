"""fix_BiNorm3D.py: builds BiNorm3D beta ver04 from beta ver03 (round 112)"""
from pk import *
S = Prg('BiNorm3D', 3); r = S.r
S.r('// BINORM3D - beta ver03', '// BINORM3D - beta ver04')
S.head('''// beta ver04 (22 Dec 2026): Round 112: THE FOUR-POINT STANDARD.  At rho = 0 the screen no longer says that the
//   regression line is flatter than the ridge, or that the ellipse covers less area than the circle: at 0 it is the
//   circle.  Every view says in a sentence what it shows.  "The average y" stands beside E[Y | x].  A message shows
//   while a new rho is worked out.  Frame timing puts the surface back where it was.  Help opens at the page of the
//   view on the screen, and has two more pages: the words, and the limits and sources.  A key without a job draws
//   nothing.
''')
r('LOCAL bnX0S;\n', '''LOCAL bnX0S;

// ---- beta ver04: defined below, used above their place ----
bnBusy();
bnAvY();
''')
r('''    wm1 := wm(1);
  UNTIL wk > -1 OR SIZE(wm1) > 0;
  bnTX := -1;''', '''    wm1 := wm(1);
  UNTIL wk > -1 OR SIZE(wm1) > 0;
  bnTX := -1;''')
r('''  REPEAT UNTIL GETKEY == -1;
  RETURN wk;
END;
''', '''  REPEAT UNTIL GETKEY == -1;
  RETURN wk;
END;

// beta ver04: let go of keys and finger before a form or a message
bnQuiet()
BEGIN
  bnDrain();
  REPEAT UNTIL GETKEY == -1;
END;

// beta ver04: a word on the screen while something is worked out
bnBusy(bsS)
BEGIN
  RECT_P(G0, 50, 96, 270, 124, bnORNG, bnLORN);
  TEXTOUT_P(bsS, G0, 60, 103, 2, bnORNG, 204);
END;

// beta ver04: the average y at x0, rho times x0, as text.  Three
// decimals next to the mean, where two would make it look like x0.
bnAvY(eyV)
BEGIN
  LOCAL eyD;
  eyD := IFTE(ABS(bnX0) < 0.1, 3, 2);
  eyV := ROUND(eyV, eyD);
  IF ABS(eyV) < 0.0001 THEN RETURN "0"; END;
  RETURN bnCm(bnF(eyV, eyD));
END;
''')
# ---- the 3-D view: a sentence under the surface, and the two angles in words
r('''  TEXTOUT_P(bnTS + " = " + bnCm(bnDeg(bnTh)), G1, 262, 4, 1, bnGRAY, 56);
  TEXTOUT_P(bnFS + " = " + bnCm(bnDeg(bnPh)), G1, 262, 17, 1, bnGRAY, 56);
  IF DIM(bnMsg) > 0 THEN
    TEXTOUT_P(bnMsg, G1, 4, 34, 1, bnRED, 120);
  ELSE
    IF bnDrag == 1 AND bnCrs == 1 THEN
      TEXTOUT_P("11" + CHAR(215) + "11 while dragging", G1, 4, 34, 1, bnGRAY, 120);
    END;
  END;
  IF bnSlc == 1 THEN
    TEXTOUT_P("cut at " + bnX0S + " = " + bnCm(bnF(bnX0, 2)), G1, 4, 190, 1, bnRED, 100);
    TEXTOUT_P("top at y = " + bnCm(bnF(bnRho * bnX0, 2)), G1, 4, 203, 1, bnMAG, 100);
  END;
''', '''  TEXTOUT_P("turned " + bnCm(bnDeg(bnTh)), G1, 236, 4, 1, bnGRAY, 82);
  TEXTOUT_P("seen from " + bnCm(bnDeg(bnPh)) + " up", G1, 208, 17, 1, bnGRAY, 110);
  IF bnDrag == 1 AND bnCrs == 1 THEN
    TEXTOUT_P("11" + CHAR(215) + "11 while dragging", G1, 4, 34, 1, bnGRAY, 120);
  END;
  IF bnSlc == 1 THEN
    TEXTOUT_P("cut at " + bnX0S + " = " + bnCm(bnF(bnX0, 2)), G1, 4, 176, 1, bnRED, 100);
    TEXTOUT_P("top at y = " + bnAvY(bnRho * bnX0), G1, 4, 189, 1, bnMAG, 100);
  END;
  // beta ver04: what the picture says
  CASE
    IF DIM(bnMsg) > 0 THEN TEXTOUT_P(bnMsg, G1, 4, 204, 1, bnRED, 312); END;
    IF bnSlc == 1 THEN TEXTOUT_P(bnReg(), G1, 4, 204, 1, bnMAG, 312); END;
    IF bnRho > 0.001 THEN
      TEXTOUT_P("High where pairs (x, y) are common: high x goes with high y.", G1, 4, 204, 1, #000000h, 312);
    END;
    IF bnRho < -0.001 THEN
      TEXTOUT_P("High where pairs (x, y) are common: high x goes with low y.", G1, 4, 204, 1, #000000h, 312);
    END;
    DEFAULT
      TEXTOUT_P("High where pairs (x, y) are common. Here x tells nothing about y.", G1, 4, 204, 1, #000000h, 312);
  END;
''')
i = S.t.index('// THE 3-D VIEW: floor, wireframe'); i = S.t.rindex('// ----', 0, i)
S.t = S.t[:i] + '''// beta ver04: the slice in one sentence, for the 3-D view and for
// the view from above.
bnReg()
BEGIN
  IF ABS(bnRho) < 0.001 THEN RETURN bnRS + " = 0: x tells nothing about y. The average y is 0 at every x."; END;
  IF ABS(bnX0) < 0.001 THEN RETURN bnX0S + " = 0 is the mean of x. The average y there is the mean of y."; END;
  RETURN "REGRESSION TO THE MEAN: x is " + bnCm(bnF(ABS(bnX0), 2)) + " SD out, average y only " + bnAvY(ABS(bnRho * bnX0));
END;

''' + S.t[i:]
r('bnS := 22; bnK := 24; bnCX3 := 160;', 'bnS := 22; bnK := 22; bnCX3 := 160;')
r('bnBT := 3; bnBB := 215;', 'bnBT := 3; bnBB := 203;')
# ---- the view from above
S.cut('    CASE\n      IF DIM(bnMsg) > 0 THEN TEXTOUT_P(bnMsg, G1, 4, 206, 1, bnRED, 312); END;', '    END;\n  ELSE\n', '''    IF DIM(bnMsg) > 0 THEN
      TEXTOUT_P(bnMsg, G1, 4, 206, 1, bnRED, 312);
    ELSE
      TEXTOUT_P(bnReg(), G1, 4, 206, 1, bnMAG, 312);
''')
r('''bnCm(bnF(bnX0, 2)) + ":  E[Y | " + bnX0S + "] = " + bnRS + bnX0S + " = " + bnCm(bnF(bnRho * bnX0, 2)) + ",  SD " + bnCm(bnF(bnSigC, 2))''',
  '''bnCm(bnF(bnX0, 2)) + ": the average y is " + bnRS + bnX0S + " = " + bnAvY(bnRho * bnX0) + ", its SD " + bnCm(bnF(bnSigC, 2))''')
r('''    TEXTOUT_P("Magenta: the", G1, 198, 76, 1, bnMAG, 118);
    TEXTOUT_P("regression line", G1, 198, 88, 1, bnMAG, 118);''', '''    TEXTOUT_P("Magenta: the", G1, 198, 76, 1, bnMAG, 118);
    TEXTOUT_P("average y at each x,", G1, 198, 88, 1, bnMAG, 118);''')
r('''      TEXTOUT_P("The magenta line is flatter than the ridge", G1, 4, 206, 1, bnGRAY, 312);
''', '''      CASE
        IF bnRho > 0.001 THEN
          TEXTOUT_P("The average y (magenta) rises only " + bnCm(bnF(bnRho, 2)) + " when x rises 1", G1, 4, 206, 1, bnMAG, 312);
        END;
        IF bnRho < -0.001 THEN
          TEXTOUT_P("The average y (magenta) falls only " + bnCm(bnF(-bnRho, 2)) + " when x rises 1", G1, 4, 206, 1, bnMAG, 312);
        END;
        DEFAULT
          TEXTOUT_P("The average y (magenta) is 0 at every x", G1, 4, 206, 1, bnMAG, 312);
      END;
''')
# ---- the target
r('''  TEXTOUT_P("Blue ellipse: half", G1, 198, 94, 1, bnBLUE, 118);
  TEXTOUT_P("too, in less area.", G1, 198, 106, 1, bnBLUE, 118);
''', '''  IF ABS(bnRho) < 0.001 THEN
    TEXTOUT_P("Blue ellipse: here it", G1, 198, 94, 1, bnBLUE, 118);
    TEXTOUT_P("is that same circle.", G1, 198, 106, 1, bnBLUE, 118);
  ELSE
    TEXTOUT_P("Blue ellipse: half", G1, 198, 94, 1, bnBLUE, 118);
    TEXTOUT_P("too, in less area.", G1, 198, 106, 1, bnBLUE, 118);
  END;
''')
r('" = 0: a round pattern; the circle is the ellipse"', '" = 0: a round pattern, as wide as it is long"')
r('''    IF bnCpD == 1 THEN bnCepC(); END;
    bnShots(50);
  END;
  bnDrain();
  RETURN 0;
END;''', '''    IF bnCpD == 1 THEN bnCepC(); END;
    bnShots(50);
    bnDrain();
    RETURN 1;
  END;
  bnDrain();
  RETURN 0;
END;''')
# ---- rho, x0
r('''  IF srN <> bnRho THEN
    bnRho := srN;
''', '''  IF srN <> bnRho THEN
    bnRho := srN;
    bnBusy("Working out " + bnRS + " = " + bnCm(bnF(srN, 2)) + " ...");
    IF bnView == 3 AND bnShN > 0 AND DIM(bnMsg) == 0 THEN bnMsg := "A new " + bnRS + ": the shots are cleared"; END;
''')
r('''  sxN := ROUND(MAX(-2.9, MIN(2.9, sxV)) * 20, 0) / 20;
''', '''  sxN := ROUND(MAX(-2.9, MIN(2.9, sxV)) * 20, 0) / 20;
  IF sxV > 2.95 THEN bnMsg := bnX0S + " stops at 2.9 here"; END;
  IF sxV < -2.95 THEN bnMsg := bnX0S + " stops at " + bnMin + "2.9 here"; END;
''')
r('  arL := bnRS + " =";\n', '  arL := bnRS + " =";\n  bnQuiet();\n')
r('    IF arV < -0.9 OR arV > 0.9 THEN\n', '    IF arV < -0.9 OR arV > 0.9 THEN\n      bnQuiet();\n')
# ---- timing
r('  LOCAL tmS, tmP, tmL;\n  tmV := bnView; tmK := bnCrs; tmL := bnSlc;\n', '  LOCAL tmS, tmP, tmL, tmH;\n  tmV := bnView; tmK := bnCrs; tmL := bnSlc; tmH := bnTh;\n  bnBusy("Timing fifteen pictures ...");\n  WAIT(1);\n')
r('  bnCrs := tmK; bnView := tmV; bnSlc := tmL;\n  bnNormTh();\n', '  bnCrs := tmK; bnView := tmV; bnSlc := tmL; bnTh := tmH;\n  bnQuiet();\n')
r('IF muI == 7 THEN bnHelp(); END;', 'IF muI == 7 THEN bnHelp(IFTE(bnView == 3, 5, IFTE(bnView == 1, 1, IFTE(bnSlc == 1, 3, 2)))); END;')
# ---- help
hp = [x.rstrip('\n') for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bn_help.txt'), encoding='utf-8')]
pages = []; 
for x in hp:
    if x.startswith('## '): pages.append((x[3:].split('|'), []))
    elif x.strip(): pages[-1][1].append(x)
def lit(s):
    o = ''; 
    for ch, nm in (('ρ', 'bnRS'), ('²', 'bnSq'), ('−', 'bnMin'), ('₀', None), ('°', 'bnDg'), ('√', 'CHAR(8730)'), ('χ', 'CHAR(967)'), ('×', 'CHAR(215)')):
        if nm: s = s.replace(ch, '\x01%s\x02' % nm)
    s = s.replace('x₀', '\x01bnX0S\x02'); s = '"' + s.replace('\x01', '" + ').replace('\x02', ' + "') + '"'
    return s.replace('"" + ', '').replace(' + ""', '')
H = 'bnHelp(hpS)\nBEGIN\n  LOCAL hpK;\n  // beta ver04: hpS is the page to open at\n'; N = len(pages)
COL = {'K': '#000000h', 'B': 'bnBLUE', 'M': 'bnMAG', 'R': 'bnRED', 'N': 'bnGRN', 'G': 'bnGRAY'}
for i, ((ti, c, f), ls) in enumerate(pages, 1):
    H += '  IF hpS <= %d THEN\n    bnPage(%s, %s, %s);\n' % (i, lit('BiNorm3D help %d/%d: %s' % (i, N, ti)), c, f)
    y = 32; last = None
    for x in ls:
        k, s = x[0], x[2:]
        if last and k != last: y += 4
        H += '    bnLn(%s, %d, %s);\n' % (lit(s), y, COL[k]); y += 13; last = k
    if y - 13 > 206: sys.exit('page %d too long: %d' % (i, y - 13))
    H += '    hpK := bnPgEnd("%d/%d, tap or key = %s");\n    IF hpK == 4 THEN RETURN; END;\n  END;\n' % (i, N, 'next page, Esc = back' if i < N else 'back to the picture')
S.cut('bnHelp()\nBEGIN\n', '\nEND;\n', H.rstrip('\n'))
# ---- opening page
w = '''  TEXTOUT_P("Bivariate normal", G1, 14, 10, 3, bnBLUE, 292);
  TEXTOUT_P("Two variables, X and Y, that go together: height and weight,", G1, 14, 40, 1, #000000h, 292);
  TEXTOUT_P("or a test and its retest. " + bnRS + ", the correlation, says how closely.", G1, 14, 53, 1, #000000h, 292);
  TEXTOUT_P("The surface is high where pairs (x, y) are common.", G1, 14, 66, 1, #000000h, 292);
  TEXTOUT_P("What to do: press " + bnRS + "+ and " + bnRS + bnMin + " and watch the bell change shape.", G1, 14, 86, 1, bnGRN, 292);
  TEXTOUT_P("Drag a finger to turn it. The arrows work too.", G1, 14, 99, 1, bnGRN, 292);
  TEXTOUT_P("Then press Cont, the view from above, and Slice: cut the bell", G1, 14, 119, 1, bnMAG, 292);
  TEXTOUT_P("at one x and watch REGRESSION TO THE MEAN.", G1, 14, 132, 1, bnMAG, 292);
  TEXTOUT_P("CEP: the pattern as a target, with the circle", G1, 14, 152, 1, bnBLUE, 292);
  TEXTOUT_P("that holds half of the shots.", G1, 14, 165, 1, bnBLUE, 292);
  TEXTOUT_P("Enter: the menu. Help there has %d pages.", G1, 14, 184, 1, bnGRAY, 292);
  TEXTOUT_P("Any key or tap = start", G1, 14, 202, 2, bnFOOT, 292);
  TEXTOUT_P("BiNorm3D beta ver04", G1, 14, 221, 1, bnGRAY, 292);
''' % N
S.cut('  TEXTOUT_P("Bivariate normal", G1,', '  BLIT_P(G0', w)
# ---- main
r('  LOCAL mnY;\n  HSep', '  LOCAL mnY, mnDrw;\n  HSep')
r('  bnInit();\n  bnWelcome();\n  mnGo := 1;\n', '''  RECT_P(G0, 0, 0, 320, 240, #FFFFFFh);
  TEXTOUT_P("BiNorm3D: one moment ...", G0, 70, 110, 2, #003CC8h);
  bnInit();
  bnWelcome();
  mnGo := 1; mnDrw := 1;
''')
r('''    bnShow();
    bnMsg := "";                       // a message lasts one frame
''', '''    // beta ver04: a key or a tap without a job draws nothing
    IF mnDrw == 1 THEN
      bnShow();
      bnMsg := "";                     // a message lasts one frame
    END;
''')
r('    mnAct := 0;\n    IF SIZE(mnM1) > 0 THEN', '    mnAct := 0; mnDrw := 0;\n    IF SIZE(mnM1) > 0 THEN')
for a, b in ((1, 'bnDrag3D'), (2, 'bnDragC'), (3, 'bnTgTap')): r('IF bnView == %d THEN %s(mnX, mnY); END;' % (a, b), 'IF bnView == %d THEN mnDrw := %s(mnX, mnY); END;' % (a, b))
r('      IF bnView == 1 THEN\n        // arrows', '      IF bnView == 1 THEN\n        mnDrw := mnK == 2 OR mnK == 7 OR mnK == 8 OR mnK == 12;\n        // arrows')
r('      IF bnView == 2 THEN\n        // from above', '      IF bnView == 2 THEN\n        mnDrw := mnK == 7 OR mnK == 8;\n        // from above')
r('    IF mnAct == 1 THEN bnSetRho(bnRho - 0.1); END;', '    IF mnAct > 0 THEN mnDrw := 1; END;\n    IF mnAct == 1 THEN bnSetRho(bnRho - 0.1); END;')
S.save()
META = dict(changed=[
 ('Nothing false at zero correlation.', 'At ρ = 0 the page from above said "The magenta line is flatter than the ridge", and the target said that the ellipse holds half of the pairs "in less area". A round bell has no ridge, and there the ellipse is the circle. Both pages now say what holds for the ρ on the screen.'),
 ('A sentence under the surface', 'says what it shows: "High where pairs (x, y) are common: high x goes with high y." With the slice on: "REGRESSION TO THE MEAN: x is 1.50 SD out, average y only 0.90".'),
 ('"The average y" stands beside E[Y | x],', 'which a first-year student has not met.'),
 ('Turned and seen from', 'where two Greek letters stood without a word.'),
 ('A message while a new ρ is worked out', '(about 1.4 s on a G1), while the pictures are timed, and at the start. Frame timing puts the surface back where it was; it left it turned by 20 degrees.'),
 ('Help opens at the page of the view on the screen,', 'and has two more pages: the words, and the limits and the sources. Regression to the mean is said "on average", and the ridge along y = x is no longer claimed for every ρ.'),
 ('The slice says where it stops (2.9),', 'and a new ρ says that it cleared the shots. A key without a job draws nothing.'),
 ('The surface is drawn 8% lower,', 'to make room for the sentence. The scale is still the same for every ρ.')],
 fixed=[('Two false sentences at ρ = 0', 'They were written for ρ above 0 and stood there for every ρ'),
  ('Frame timing left the surface turned, without a word', 'It turned the surface to time it and did not turn it back'),
  ('"will score closer to the average", of single offenders', '"on average" was missing')],
 steps=['The opening page: every line is whole. A key: the surface, with a sentence under it that no part of the surface touches.', 'ρ− six times: ρ = 0.00, "Here x tells nothing about y." A box "Working out ρ = ..." shows at each press.', 'Cont: "The average y (magenta) is 0 at every x". CEP: "Blue ellipse: here it is that same circle."', '3-D, Reset, Slice: the red sentence fits in one line.', 'Cont, then Right six times: "x₀ stops at 2.9 here".', 'ρ+ to 0.90 and Down twice: the peak stays below the top edge.', 'Menu, Frame timing: the box, then the surface as it was.', 'CEP, Shots, ρ+: "A new ρ: the shots are cleared". Menu, Help: page 5 of 8.', 'Help 1 to 8: every line is whole.'],
 choices=[('ρ stops at 0.9 and −0.9', 'at 1 the bell collapses onto a line; the refusal and help page 8 say so')],
 limits='The touch was tested with a finger that the runner moves, not on a real screen. How long a frame takes was not measured on a G1.',
 book=['A picture of the surface, the target or the help needs a new capture.', 'Help has eight pages, not six.'],
 same='No density, ellipse, CEP or slice changed.')
