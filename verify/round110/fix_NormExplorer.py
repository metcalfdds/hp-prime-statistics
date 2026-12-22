"""fix_NormExplorer.py -- NormExplorer beta ver01 -> ver02 (round 110: the four-point standard)"""
import re
from pk import Prg
P = Prg('NormExplorer', 1)
P.t = P.t.replace('// NORM EXPLORER - beta ver01\n', '// NORM EXPLORER - beta ver02\n', 1)
a = '\n// beta ver01 (28 Nov 2026)'
assert P.t.count(a) == 1
P.t = P.t.replace(a, '''
// beta ver02 (22 Dec 2026): Round 110: the four-point standard.  An area just below 1 prints "> 0.9999", never
//   1.0000 (ne_Pr), and a percent just below 100 the same way; a small sigma gets the decimals it needs and a
//   typed value prints as typed (ne_V, ne_Sh), so sigma = 0.125 is no longer 0.13; the worked line of the
//   z-solver shows the numbers typed, not their first two decimals; the line left in Home gives the area for the
//   last z, not an older one; the power picture asks for mu2 with alpha; every result panel says its number in a
//   sentence; the standardize animation shows the curve at every step (for N(100, 15) it was a flat line, then a
//   spike), says so when the curve is already N(0,1), and ends at a key or a tap; the note that the N(0,1)
//   reference does not fit shows only when Ref was just switched on; mu and sigma stop at their typed limits in
//   the Explorer too; an opening page; seven help pages with the words, the limits and the sources, also from the
//   Explorer's third row of soft keys; a "Working" message before a long job.''' + a, 1)

# ---- numbers as text
P.r('ne_PStr();\nne_Eq();\n', 'ne_PStr();\nne_Pr();\nne_V();\nne_Sh();\nne_Eq();\nne_Say();\nne_SdS();\nne_Rest();\nne_Busy();\nne_Hello();\n')
P.r('LOCAL neAnTot, neAnMs;', 'LOCAL neAnTot, neAnMs;\nLOCAL neSay, neSay2, neRefN;       // ver02: a panel\'s sentences; 1 = Ref was just switched on')
P.r('''    IF LEFT(eqS, 1) == "<" THEN RETURN " " + eqS; END;
  END;
  RETURN " = " + eqS;
END;
''', '''    IF LEFT(eqS, 1) == "<" OR LEFT(eqS, 1) == ">" THEN RETURN " " + eqS; END;
  END;
  RETURN " = " + eqS;
END;

// ver02: an area (a probability) with four decimals.  A normal area
// is never 0 and never 1, so "0.0000" and "1.0000" are not printed.
ne_Pr(prV)
BEGIN
  IF ROUND(prV, 4) == 0 THEN RETURN "< 0.0001"; END;
  IF ROUND(prV, 4) >= 1 THEN RETURN "> 0.9999"; END;
  RETURN ne_Fx(prV, 4);
END;

// ver02: a value on the x-axis beside a curve of width vlS: two
// decimals, more when sigma is below 0.1, and up to two more when
// they give the value exactly (sigma = 0.125, not 0.13)
ne_V(vlV, vlS)
BEGIN
  LOCAL vlD, vlK;
  vlD := MIN(10, MAX(2, 1 - FLOOR(LOG(vlS))));
  FOR vlK FROM vlD TO vlD + 2 DO
    IF ABS(ROUND(vlV, vlK) - vlV) <= vlS*0.000000001 THEN RETURN ne_Cm(ne_Fx(vlV, vlK)); END;
  END;
  RETURN ne_Cm(ne_Fx(vlV, vlD));
END;

// ver02: a typed number as it was typed: the fewest decimals that
// give it exactly, up to 8; four decimals when none does
ne_Sh(shV)
BEGIN
  LOCAL shK;
  FOR shK FROM 0 TO 8 DO
    IF ABS(ROUND(shV, shK) - shV) <= 0.00000000001*MAX(1, ABS(shV)) THEN RETURN ne_Cm(ne_Fx(shV, shK)); END;
  END;
  RETURN ne_Cm(ne_Fx(shV, 4));
END;

// ver02: an area in words, "about 16 of 100"
ne_Say(syP)
BEGIN
  IF syP >= 0.995 THEN RETURN "more than 99 of 100"; END;
  IF syP >= 0.01 THEN RETURN "about " + ne_Fx(100*syP, 0) + " of 100"; END;
  IF syP >= 0.0001 THEN RETURN "about 1 in " + ne_Cm(ne_Fx(1/syP, 0)); END;
  RETURN "fewer than 1 in 10,000";
END;

// ver02: a z-score in words
ne_SdS(sdZ)
BEGIN
  LOCAL sdA, sdT;
  IF sdZ == 0 THEN RETURN "x is exactly at the mean."; END;
  sdA := ROUND(ABS(sdZ), 2);
  sdT := ne_Sh(sdA) + " SDs";
  IF sdA == 1 THEN sdT := "1 SD"; END;
  IF sdA == 0 THEN sdT := "less than 0.01 SD"; END;
  IF sdZ > 0 THEN RETURN "x is " + sdT + " above the mean."; END;
  RETURN "x is " + sdT + " below the mean.";
END;

// ver02: wait rsMs milliseconds; 1 as soon as a key or a tap comes
ne_Rest(rsMs)
BEGIN
  LOCAL rsT, rsK, rsM;
  rsT := TICKS;
  REPEAT
    rsK := GETKEY;
    rsM := MOUSE(1);
    IF rsK > -1 OR rsM <> -1 THEN RETURN 1; END;
  UNTIL TICKS - rsT > rsMs;
  RETURN 0;
END;

// ver02: a message on the screen while a long job runs
ne_Busy(byS)
BEGIN
  RECT_P(40, 96, 279, 136, NBLUE, NPANL);
  TEXTOUT_P(byS, 50, 109, 2, NBLACK, 222);
END;
''')
for v in ['NE_P', 'NORMALD_CDF(NE_MU, NE_SG, 2*NE_MU - pcA)', 'NORMALD_CDF(NE_MU, NE_SG, pcA)', 'NORMALD_CDF(NE_CFG(3), NE_SG, c2X)', 'c2Pw', 'ndPV', 'ndQ', 'pcO', 'pcP', 'tgP']:
    s = 'ne_PStr(%s, 4)' % v; assert P.t.count(s) > 0, v; P.t = P.t.replace(s, 'ne_Pr(%s)' % v)
for v in ['icP', 'icP/2', 'c2A']:
    s = 'ne_PStr(%s, 4)' % v; assert P.t.count(s) > 0, v; P.t = P.t.replace(s, 'ne_Sh(%s)' % v)

# ---- the panel, with a sentence
P.r('''  TEXTOUT_P(zpD, 30, 150, 1, NGRAY);
  IF zpSh == 1 THEN
    TEXTOUT_P("Any key or tap: see it on the curve", 30, 180, 1, NGRAY);
  ELSE
    TEXTOUT_P("Any key or tap: back to the menu", 30, 180, 1, NGRAY);
  END;
''', '''  // ver02: the result in a sentence, and what else has changed
  TEXTOUT_P(neSay, 30, 141, 1, NBLACK, 272);
  TEXTOUT_P(zpD, 30, 155, 1, NGRAY, 272);
  TEXTOUT_P(neSay2, 30, 169, 1, NBLUE, 272);
  neSay := ""; neSay2 := "";
  IF zpSh == 1 THEN
    TEXTOUT_P("Any key or tap: see it on the curve", 30, 185, 1, neFOOT);
  ELSE
    TEXTOUT_P("Any key or tap: back to the menu", 30, 185, 1, neFOOT);
  END;
''')
P.r('  neHint := ""; neSweep := 0;\n', '  neHint := ""; neSweep := 0;\n  neSay := ""; neSay2 := ""; neRefN := 0;\n')

# ---- probability from x
P.r('    IF pcT == 1 THEN\n      NE_P := NORMALD_CDF(NE_MU, NE_SG, pcA);\n', '    IF pcT == 1 THEN\n      NE_P := NORMALD_CDF(NE_MU, NE_SG, pcA);\n      neSay := "That is " + ne_Say(NE_P) + " values below x.";\n')
P.r('      NE_P := NORMALD_CDF(NE_MU, NE_SG, 2*NE_MU - pcA);   // = P(X > x)\n', '      NE_P := NORMALD_CDF(NE_MU, NE_SG, 2*NE_MU - pcA);   // = P(X > x)\n      neSay := "That is " + ne_Say(NE_P) + " values above x.";\n')
P.r('      NE_P := pcP;\n', '      NE_P := pcP;\n      neSay := "That is " + ne_Say(pcP) + " values between a and b.";\n')
P.r('      NE_P := pcO;\n', '      NE_P := pcO;\n      neSay := "That is " + ne_Say(pcO) + " values outside a and b.";\n')
P.r('{"Lower bound", "Upper bound"}', '{"Lower boundary, -10,000 to 10,000", "Upper boundary, -10,000 to 10,000"}')
P.r('    IF pcB < pcA THEN pcTmp', '''    IF pcA == pcB THEN                   // ver02: no area between them
      MSGBOX("a and b are the same number. Type two different boundaries.");
      RETURN;
    END;
    IF pcB < pcA THEN pcTmp''')

# ---- x from probability
P.r('''      ne_PStr(100*icP, 1) + "% of the distribution falls below x", 1);''', '''      ne_Sh(100*icP) + "% of the distribution falls below x", 1);''')
P.r('''    NE_X := icX; NE_Z := icZ; NE_P := icP;
    ne_ZPanel("Right-tail''', '''    NE_X := icX; NE_Z := icZ; NE_P := icP;
    neSay := "If H₀ is true, " + ne_Say(icP) + " results fall above x*.";
    ne_ZPanel("Right-tail''')
P.r('''    NE_X := icX; NE_Z := icZ; NE_P := icP;
    ne_ZPanel("Left-tail''', '''    NE_X := icX; NE_Z := icZ; NE_P := icP;
    neSay := "If H₀ is true, " + ne_Say(icP) + " results fall below x*.";
    ne_ZPanel("Left-tail''')
P.r('''    ne_ZPanel("Two-tailed critical values",''', '''    neSay := "If H₀ is true, " + ne_Say(icP) + " results fall outside these.";
    ne_ZPanel("Two-tailed critical values",''')
P.r('"One-tailed reject region is x > x*"', '"Reject H₀ when x is above x*"')
P.r('"One-tailed reject region is x < x*"', '"Reject H₀ when x is below x*"')
P.r('"Reject region: x < lower or x > upper"', '"Reject H₀ when x is below the lower or above the upper"')
P.r('{"Central proportion: .95 or 95 both work"}', '{"Central proportion: 0.95 or 95 (percent)"}')
P.r('ne_ZPanel("Central " + ne_PStr(100*icC, 1) + "% interval",', 'neSay := "That is " + ne_Say(icC) + " values inside the interval.";\n    ne_ZPanel("Central " + ne_Sh(100*icC) + "% interval",')
P.r('''      "Middle " + ne_PStr(100*icC, 1) + "% of the distribution; each tail "
        + ne_PStr(100*(1-icC)/2, 2) + "%", 1);''', '''      "Each tail holds " + ne_Sh(100*(1-icC)/2) + "%", 1);''')
P.r('MSGBOX("Central proportion must be between 0 and 1.");', 'MSGBOX("Type a proportion above 0 and below 1, or a percent from 1 to below 100.");')

# ---- the z-solver
P.r('  NE_Z := stZ; NE_X := stX;\n', '''  NE_Z := stZ; NE_X := stX;
  NE_P := NORMALD_CDF(0, 1, stZ);          // ver02: the area left of this z
  neSay := ne_SdS(stZ);
''')
P.r('''  IF stChg == 1 AND stS > 0 THEN
''', '''  IF stChg == 1 AND stS > 0 THEN
    neSay2 := "The curve in every menu item now has this μ and σ.";
''')
P.r('''      "z = (x − μ)/σ = (" + ne_Cm(ne_Fx(zsX, 2)) + " − " + ne_Cm(ne_Fx(zsM, 2))
        + ")/" + ne_PStr(zsS, 2), 0);''', '''      "z = (x − μ)/σ = (" + ne_Sh(zsX) + " − " + ne_Sh(zsM)
        + ")/" + ne_Sh(zsS), 0);''')
P.r('''      "x = μ + zσ = " + ne_Cm(ne_Fx(zsM, 2)) + " + (" + ne_Cm(ne_Fx(zsZ, 2))
        + ")(" + ne_PStr(zsS, 2) + ")", 0);''', '''      "x = μ + zσ = " + ne_Sh(zsM) + " + (" + ne_Sh(zsZ)
        + ")(" + ne_Sh(zsS) + ")", 0);''')
P.r('''      "μ = x − zσ = " + ne_Cm(ne_Fx(zsX, 2)) + " − (" + ne_Cm(ne_Fx(zsZ, 2))
        + ")(" + ne_PStr(zsS, 2) + ")", 0);''', '''      "μ = x − zσ = " + ne_Sh(zsX) + " − (" + ne_Sh(zsZ)
        + ")(" + ne_Sh(zsS) + ")", 0);''')
P.r('''      "σ = (x − μ)/z = (" + ne_Cm(ne_Fx(zsX, 2)) + " − " + ne_Cm(ne_Fx(zsM, 2))
        + ")/" + ne_Cm(ne_Fx(zsZ, 2)), 0);''', '''      "σ = (x − μ)/z = (" + ne_Sh(zsX) + " − " + ne_Sh(zsM)
        + ")/" + ne_Sh(zsZ), 0);''')
P.r('"σ" + ne_Eq(ne_PStr(zsS, 4))', '"σ = " + ne_V(zsS, zsS)', 4)
P.r('"Standard score", ', '"Standard score, -10,000 to 10,000", ', 2)
P.r('"Standard score (not 0)"', '"Standard score, not 0, -10,000 to 10,000"')
P.r('{"μ₂, -10,000 to 10,000; d = (μ₂−μ)/σ"}', '{"Second mean, -10,000 to 10,000"}')

# ---- comparing curves and power
P.r('  IF c2T == 2 THEN NE_CFG(4) := 0; ne_AutoWin(); END;', '  IF c2T == 2 THEN NE_CFG(4) := 0; ne_AutoWin(); ne_ShowCurve(); END;')
P.r('''    c2A := 0.05;
    IF INPUT({{c2A,[0]}}, "Power Picture", {"α:"},
      {"Right-tail area under curve 1: 0.001 to 0.2"}) == 0 THEN RETURN; END;
''', '''    // ver02: mu2 is asked for here too; through ver01 the picture used
    // whatever mu2 was left over, and nothing on the form said so
    c2A := 0.05; c2M2 := NE_CFG(3);
    IF c2M2 <= NE_MU THEN c2M2 := NE_MU + NE_SG; END;
    IF INPUT({{c2M2,[0]}, {c2A,[0]}}, "Power Picture", {"μ₂:", "α:"},
      {"Mean if H₁ is true, above μ, at most 10,000",
       "Area in the RIGHT tail: 0.001 to 0.2"}) == 0 THEN RETURN; END;
    IF DIM(ne_BigMsg(c2M2)) > 0 THEN MSGBOX(ne_BigMsg(c2M2)); RETURN; END;
    IF c2M2 <= NE_MU THEN
      MSGBOX("This picture uses the right tail, so μ₂ must be above μ = " + ne_V(NE_MU, NE_SG) + ".");
      RETURN;
    END;
''')
P.r('    c2X := NE_MU - NORMALD_ICDF(0, 1, c2A) * NE_SG;          // the cut x*\n', '    NE_CFG(3) := c2M2;\n    c2X := NE_MU - NORMALD_ICDF(0, 1, c2A) * NE_SG;          // the cut x*\n')
P.r('    ne_ZPanel("Power picture",', '    neSay := "If H₁ is true, " + ne_Say(c2Pw) + " results fall above x*.";\n    ne_ZPanel("Power picture",')
P.r('": curve 2 left of x*"', '": area of curve 2 left of x*"')

# ---- samples and data
P.r('    NE_HREAL := 0;                         // this one is simulated\n', '    NE_HREAL := 0;                         // this one is simulated\n    IF hsN >= 1000 THEN ne_Busy("Working: drawing " + ne_Cm(ne_Fx(hsN, 0)) + " values"); END;\n')
P.r('''  IF hsT == 7 THEN
    NE_HN := 0;''', '''  IF hsT == 7 THEN
    IF NE_HN > 0 THEN MSGBOX("The histogram is cleared."); ELSE MSGBOX("There is no histogram to clear."); END;
    NE_HN := 0;''')
P.r('  bdN := SIZE(bdL);\n  IF bdN < 2 THEN RETURN 0; END;\n', '  bdN := SIZE(bdL);\n  IF bdN < 2 THEN RETURN 0; END;\n  IF bdN > 500 THEN ne_Busy("Working: reading " + ne_Cm(ne_Fx(bdN, 0)) + " values"); END;\n')
P.r('"your own data, read from D1"', '"your own data, read from the lists"')
P.r('app first — at least two values."', 'app first: at least two values."')
P.r('app — at least two values each."', 'app: at least two values each."')
P.r('app — at least three pairs."', 'app: at least three pairs."')
P.r('Showing the residuals anyway — treat them with caution.', 'The residuals are shown anyway: treat them with caution.')
P.r('"The residuals have no spread — the points lie exactly on a line."', '"The residuals have no spread: the points lie exactly on a line."')
P.r('Custom window cleared — it was fitted', 'Custom window cleared: it was fitted')
P.r('Custom window cleared — μ or σ changed in the Explorer, so it no longer fits.', 'Custom window cleared: μ or σ changed in the Explorer, so it no longer fits.')
P.r('''    NE_MU := sdMU; NE_SG := sdSG;
    // Shading''', '''    IF NE_HN > 0 AND (sdMU <> NE_MU OR sdSG <> NE_SG) THEN
      MSGBOX("The histogram is cleared: it belonged to the old μ and σ.");
    END;
    NE_MU := sdMU; NE_SG := sdSG;
    // Shading''')

# ---- the reference note only when it was asked for
P.r('      IF DIM(neHint) == 0 THEN\n        TEXTOUT_P("N(0,1) reference', '      IF DIM(neHint) == 0 AND neRefN == 1 THEN      // ver02: only just after Ref\n        TEXTOUT_P("N(0,1) reference')
P.r('  BLIT_P(G0, 0, 0, G1);\nEND;', '  BLIT_P(G0, 0, 0, G1);\n  neRefN := 0;\nEND;')
P.r('''      IF NE_CFG(2) > 2 THEN NE_CFG(2) := 0; END;
''', '''      IF NE_CFG(2) > 2 THEN NE_CFG(2) := 0; END;
      IF NE_CFG(2) == 1 THEN neRefN := 1; END;
''')
P.r('IF NE_CFG(2) == 1 THEN NE_CFG(2) := 0; ELSE NE_CFG(2) := 1; END;', 'IF NE_CFG(2) == 1 THEN NE_CFG(2) := 0; ELSE NE_CFG(2) := 1; neRefN := 1; END;')

# ---- readouts of the picture
P.r('"μ = " + ne_Cm(ne_Fx(ndMU, 2))', '"μ = " + ne_V(ndMU, ndSG)')
P.r('"σ" + ne_Eq(ne_PStr(ndSG, 2))', '"σ = " + ne_V(ndSG, ndSG)')
P.r('ne_Cm(ne_Fx(ndMU2, 2))', 'ne_V(ndMU2, ndSG)')
P.r('ne_Cm(ne_Fx(NE_HXB, 2))', 'ne_V(NE_HXB, ndSG)')
P.r('"s" + ne_Eq(ne_PStr(NE_HS, 2))', '"s = " + ne_V(NE_HS, ndSG)')
for k, y in (('', 44), ('2*', 57), ('3*', 70)):
    lab = {'': '68.27', '2*': '95.45', '3*': '99.73'}[k]
    P.r('''    TEXTOUT_P("%s%%: " + ne_Cm(ne_Fx(ndMU-%sndSG, 2)) + "…"
      + ne_Cm(ne_Fx(ndMU+%sndSG, 2)), G1, 186, %d, 1, NBLUE);''' % (lab, k, k, y), '''    ne_RTxt("%s%%: " + ne_V(ndMU-%sndSG, ndSG) + "…"
      + ne_V(ndMU+%sndSG, ndSG), %d, NBLUE);''' % (lab, k, k, y))
P.r('"x₀ = " + ne_Cm(ne_Fx(ndLoB, 2))', '"x₀ = " + ne_V(ndLoB, ndSG)')
P.r('"a = " + ne_Cm(ne_Fx(ndLoB, 2)) + "  b = " + ne_Cm(ne_Fx(ndHiB, 2))', '"a = " + ne_V(ndLoB, ndSG) + "  b = " + ne_V(ndHiB, ndSG)')
P.r('ne_Cm(ne_Fx(ndXV, 2)) + " to "\n        + ne_Cm(ne_Fx(ndXV + NE_HW, 2))', 'ne_V(ndXV, NE_HW) + " to "\n        + ne_V(ndXV + NE_HW, NE_HW)')
P.r('"  N(" + ne_Cm(ne_Fx(NE_MU, 2)) + ", " + ne_PStr(NE_SG, 2) + ")"', '"  N(" + ne_V(NE_MU, NE_SG) + ", " + ne_V(NE_SG, NE_SG) + ")"')
P.r('"NormExp — N(" + ne_Cm(ne_Fx(NE_MU, 2)) + ", " + ne_PStr(NE_SG, 2) + ")"', '"NormExp: N(" + ne_V(NE_MU, NE_SG) + ", " + ne_V(NE_SG, NE_SG) + ")"')

# ---- the animation
P.cut('  // One knob for the whole animation.', '  asTS := TICKS;', '''  // beta 42b: asWt is the length of a whole frame, drawing included.
  // ver02: N(0,1) has nothing to standardize, and says so.  A key or
  // a tap goes straight to the last picture (ne_Rest).  The height
  // fits the curve that moves: through ver01 it fitted N(0,1), so
  // N(100, 15) ran as a flat line and ended as a spike.
  IF asMU == 0 AND asSG == 1 THEN
    MSGBOX("This curve is already N(0,1). Set μ and σ first, for example 100 and 15.");
    RETURN;
  END;
  asWt := 0.3; asGo := 1;
  IF asRef == 1 THEN asRef := 0; END;      // N(0,1) is where it ends
''')
P.r('  LOCAL asTS;\n', '  LOCAL asTS, asGo, asFar;\n')
P.r('''  NE_WLO := MIN(asMU - 4*asSG, -4);
  NE_WHI := MAX(asMU + 4*asSG,  4);
  NE_YMX := NORMALD(0, MIN(asSG, 1), 0) * 1.15;
  NE_WA := 0;
''', '''  // ver02: with the mean more than 12 SDs from 0 the curve would be a
  // sliver, so then the window goes along and the axis numbers move
  asFar := 0;
  IF ABS(asMU) > 12*asSG THEN asFar := 1; END;
  NE_WLO := MIN(asMU, 0) - 4*asSG;
  NE_WHI := MAX(asMU, 0) + 4*asSG;
  NE_YMX := NORMALD(0, asSG, 0) * 1.15;
  NE_WA := 0;
''')
P.r('''  FOR asF FROM 1 TO 10 DO
    asT0 := TICKS;
    asM := asMU * (1 - asF/10);
''', '''  asF := 1;
  WHILE asF <= 10 AND asGo == 1 DO
    asT0 := TICKS;
    asM := asMU * (1 - asF/10);
    IF asFar == 1 THEN NE_WLO := asM - 4*asSG; NE_WHI := asM + 4*asSG; END;
''')
P.r('''    // wait only for the rest of the frame; skip a wait under 5 ms
    IF asWt*1000 - asRm > 5 THEN WAIT(asWt - asRm/1000); END;
  END;
''', '''    // wait only for the rest of the frame, and listen while waiting
    IF ne_Rest(MAX(0, asWt*1000 - asRm)) == 1 THEN asGo := 0; END;
    asF := asF + 1;
  END;
''')
P.r('''  ne_NormDraw(0, asSG, asBand, asRef, 0, 0, 0, 0, 0, asZero, 0,
    {"Standardizing: shift  x − μ", 80, 24, 2,
     "μ is now 0 — the spread has not changed", 44, 172, 1});
  WAIT(1.8);
''', '''  IF asGo == 1 THEN
    ne_NormDraw(0, asSG, asBand, asRef, 0, 0, 0, 0, 0, asZero, 0,
      {"Standardizing: shift  x − μ", 80, 24, 2,
       "μ is now 0. The spread has not changed.", 50, 222, 1});
    IF ne_Rest(1800) == 1 THEN asGo := 0; END;
  END;
''')
P.r('''  FOR asF FROM 1 TO 10 DO
    asT0 := TICKS;
    asS := asSG + (1 - asSG) * asF/10;
''', '''  // ver02: the window and the height shrink or grow with sigma, so the
  // curve keeps its shape and the numbers on the axis become z-scores
  asF := 1;
  WHILE asF <= 10 AND asGo == 1 DO
    asT0 := TICKS;
    asS := asSG + (1 - asSG) * asF/10;
    NE_WLO := -4*asS; NE_WHI := 4*asS;
    NE_YMX := NORMALD(0, asS, 0) * 1.15;
''')
P.r('''    IF asWt*1000 - asRm > 5 THEN WAIT(asWt - asRm/1000); END;
  END;
''', '''    IF ne_Rest(MAX(0, asWt*1000 - asRm)) == 1 THEN asGo := 0; END;
    asF := asF + 1;
  END;
''')
P.r('''  ne_NormDraw(0, 1, asBand, asRef, 0, 0, 0, 0, 0, asZero, 0,
    {"Standardizing: rescale  (x − μ)/σ", 60, 24, 2,
     "z = (x − μ)/σ  →  N(0,1)", 84, 110, 2});
  WAIT(3);
  // beta 42b: the whole run's length, seconds, for the Diagnostics
  // page (the two holds, 1.8 s and 3 s, included)
  neAnTot := ((TICKS - asTS) + 0.0) / 1000;
''', '''  // beta 42b: the whole run's length, seconds, for the Diagnostics
  // page (up to the last picture)
  neAnTot := ((TICKS - asTS) + 0.0) / 1000;
  NE_WLO := -4; NE_WHI := 4;
  NE_YMX := NORMALD(0, 1, 0) * 1.15;
  ne_NormDraw(0, 1, asBand, asRef, 0, 0, 0, 0, 0, asZero, 0,
    {"z = (x − μ)/σ  gives  N(0,1)", 76, 24, 2,
     "Same shape. The axis now counts SDs. Any key or tap = menu", 14, 222, 1});
  asF := ne_WaitAny();                     // ver02: until a key or a tap
''')

# ---- the Explorer: limits, a third row of soft keys with Help
P.r('           {"Bnd A", "Bnd B", "μ", "σ", "Menu", "More"}};', '           {"Bnd A", "Bnd B", "μ", "σ", "Menu", "More"},\n           {"Help", "", "", "", "Menu", "More"}};')
P.r('  LOCAL exPage, exSK, exArw;\n', '  LOCAL exPage, exSK, exArw, exCM, exCS;\n')
P.r('  exMU0 := NE_MU; exSG0 := NE_SG;\n', '''  exMU0 := NE_MU; exSG0 := NE_SG;
  // ver02: mu and sigma stop at the limits of the form (or where the
  // data put them, when that is further out)
  exCM := MAX(10000, ABS(NE_MU)); exCS := MAX(1000, NE_SG);
''')
P.r('              IF exCmd == 5 THEN exCmd := 6; ELSE exCmd := exCmd + 6; END;\n            END;\n', '''              IF exCmd == 5 THEN exCmd := 6; ELSE exCmd := exCmd + 6; END;
            END;
            IF exPage == 3 THEN                  // ver02: Help, Menu
              IF exCmd == 5 THEN exCmd := 6; ELSE
                IF exCmd == 1 THEN exCmd := 12; ELSE exCmd := 0; END;
              END;
            END;
''')
P.r('          exNew := MAX(-NE_SG*100000000, MIN(NE_SG*100000000, exNew));\n', '          exNew := MAX(-NE_SG*100000000, MIN(NE_SG*100000000, exNew));\n          exNew := MAX(-exCM, MIN(exCM, exNew));\n')
P.r('MAX(MIN(exNew, MAX(exSGp, 10000000000)), MIN(exSGp, ne_SgMin(NE_MU)))', 'MAX(MIN(exNew, exCS), MIN(exSGp, ne_SgMin(NE_MU)))')
P.r('          NE_MU := ne_Snap(ROUND(NE_MU / exStep, 0) * exStep, exStep);\n', '          NE_MU := MAX(-exCM, MIN(exCM, ne_Snap(ROUND(NE_MU / exStep, 0) * exStep, exStep)));\n')
P.r('          NE_SG := MAX(exNew, MIN(NE_SG, ne_SgMin(NE_MU)));\n          NE_YMX', '          NE_SG := MIN(exCS, MAX(exNew, MIN(NE_SG, ne_SgMin(NE_MU))));\n          NE_YMX')
P.r('''      NE_MU := MAX(-NE_SG*100000000, MIN(NE_SG*100000000, NE_MU));
      exRedo := 1;
''', '''      NE_MU := MAX(-NE_SG*100000000, MIN(NE_SG*100000000, NE_MU));
      IF ABS(NE_MU) > exCM THEN
        NE_MU := SIGN(NE_MU)*exCM;
        exMsg := "μ stops here: the limit is " + ne_Cm(ne_Fx(exCM, 0));
      END;
      exRedo := 1;
''')
P.r('      NE_SG := MIN(exNew, MAX(NE_SG, 10000000000));\n', '''      NE_SG := MIN(exNew, exCS);
      IF exNew > exCS THEN exMsg := "σ stops here: the limit is " + ne_Cm(ne_Fx(exCS, 0)); END;
''')
P.r('''      IF exArw == 1 THEN NE_XO := exNew; ELSE NE_XB := exNew; END;
      // two bounds''', '''      // ver02: a bound stays in the window, where it can be seen
      IF exNew < NE_WLO OR exNew > NE_WHI THEN
        exNew := MAX(NE_WLO, MIN(NE_WHI, exNew));
        exMsg := "Edge of the window: Center moves the window";
      END;
      IF exArw == 1 THEN NE_XO := exNew; ELSE NE_XB := exNew; END;
      // two bounds''')
# a message wins over "arrows move" for one frame
P.r('      IF exArw == 1 AND NE_XM == 0 THEN neHint := ""; END;\n', '      IF exArw == 1 AND NE_XM == 0 THEN neHint := ""; END;\n      IF DIM(exMsg) > 0 THEN neHint := exMsg; END;\n')
P.r('    IF exCmd == 6 THEN exDone := 1; END;                     // Menu\n', '''    IF exCmd == 6 THEN exDone := 1; END;                     // Menu
    IF exCmd == 12 THEN ne_HelpPages(5); exRedo := 1; END;   // ver02: Help
''')

# ---- opening page and help
P.cut('// =====================================================\n//  MODULE 10 — HELP (three pages', '// =====================================================\n//  RESET', '''// =====================================================
//  OPENING PAGE (ver02) -- what the program is for and what to do
// =====================================================
ne_Hello()
BEGIN
  LOCAL hlK;
  DIMGROB_P(G1, 320, 240, NWHITE);
  RECT_P(G1, 4, 4, 315, 235, NBLUE, NPANL);
  TEXTOUT_P("NormExplorer: The Normal Curve", G1, 12, 8, 2, NBLUE, 296);
  TEXTOUT_P("Heights, test scores and measurement errors often pile up", G1, 12, 30, 1, NBLACK, 298);
  TEXTOUT_P("around a middle value in a bell shape: the normal curve.", G1, 12, 43, 1, NBLACK, 298);
  TEXTOUT_P("Two numbers fix the curve: μ, the mean (the middle), and σ,", G1, 12, 61, 1, NBLUE, 298);
  TEXTOUT_P("the standard deviation, SD (how spread out it is).", G1, 12, 74, 1, NBLUE, 298);
  TEXTOUT_P("The area under the curve is probability. All of it is 1.", G1, 12, 87, 1, NBLUE, 298);
  TEXTOUT_P("The program starts with μ = 0 and σ = 1, written N(0,1).", G1, 12, 105, 1, NBLACK, 298);
  TEXTOUT_P("N(100,15) is the usual scale of IQ scores.", G1, 12, 118, 1, NBLACK, 298);
  TEXTOUT_P("A teaching aid, not checked for casework.", G1, 12, 136, 1, NGRAY, 298);
  TEXTOUT_P("What to do: press any key. Pick Set μ and σ, type 100 and 15.", G1, 12, 154, 1, NRED, 298);
  TEXTOUT_P("Then pick Probability from x, the first line, and type 130.", G1, 12, 167, 1, NRED, 298);
  TEXTOUT_P("Any key or tap = start     NormExplorer beta ver02, Dec 2026", G1, 12, 222, 1, neFOOT, 296);
  BLIT_P(G0, 0, 0, G1);
  hlK := ne_WaitAny();
END;


// =====================================================
//  MODULE 10 — HELP, item 10 of the main menu (the Prime labels it
//  "A") and the Explorer's third row of soft keys.  ver02: seven
//  pages, with the words, the limits and the sources; Esc leaves.
//  Each page is a list of lines, {text, x, y, colour}, composed on
//  G1 and shown at once; hpStart is the first page.
// =====================================================
ne_HpShow(hsNr, hsTtl, hsL)
BEGIN
  LOCAL hsI, hsR;
  DIMGROB_P(G1, 320, 240, NWHITE);
  RECT_P(G1, 4, 4, 315, 235, NBLUE, NPANL);
  TEXTOUT_P("Help " + ne_Fx(hsNr, 0) + "/7: " + hsTtl, G1, 12, 8, 2, NBLUE, 298);
  LINE_P(G1, 12, 28, 307, 28, NGRAY);
  FOR hsI FROM 1 TO SIZE(hsL) DO
    hsR := hsL(hsI);
    TEXTOUT_P(hsR(1), G1, hsR(2), hsR(3), 1, hsR(4), 312 - hsR(2));
  END;
  IF hsNr == 7 THEN
    TEXTOUT_P("any key or tap = leave the help", G1, 12, 222, 1, neFOOT);
  ELSE
    TEXTOUT_P("any key or tap = next page, Esc = leave the help", G1, 12, 222, 1, neFOOT);
  END;
  BLIT_P(G0, 0, 0, G1);
  RETURN ne_WaitAny();
END;

ne_HelpPages(hpStart)
BEGIN
  LOCAL hpN, hpK;
  hpN := hpStart;
  WHILE hpN <= 7 DO
    hpK := 0;
    IF hpN == 1 THEN hpK := ne_HpShow(1, "What it does", {
      {"Set μ and σ once. Every other item uses that curve.", 12, 34, NBLACK},
      {"Explore the curve: move and stretch it, and shade an area.", 12, 51, NBLACK},
      {"Probability from x: type a value, get the area below it,", 12, 68, NBLACK},
      {"above it, or between or outside two values.", 20, 81, NBLACK},
      {"x from probability: type an area, get the value that cuts", 12, 98, NBLACK},
      {"it off, such as the 90th percentile or a critical value.", 20, 111, NBLACK},
      {"Z-formula solver: type three of x, μ, σ and z, get the fourth.", 12, 128, NBLACK},
      {"Data & histogram: your own data, or a sample drawn at", 12, 145, NBLACK},
      {"random, with the curve on top.", 20, 158, NBLACK},
      {"Compare curves: a second curve, d, and the power picture.", 12, 175, NBLACK},
      {"Standardize animation: how any curve becomes N(0,1).", 12, 192, NBLACK}}); END;
    IF hpN == 2 THEN hpK := ne_HpShow(2, "The words, part 1", {
      {"N(μ,σ)", 12, 34, NBLUE}, {"the normal curve with mean μ and SD σ", 72, 34, NBLACK},
      {"z", 12, 51, NBLUE}, {"how many SDs a value is from the mean:", 72, 51, NBLACK},
      {"z = (x − μ)/σ. Above the mean z is positive.", 72, 64, NBLACK},
      {"Area", 12, 81, NBLUE}, {"the proportion of values in a stretch of the", 72, 81, NBLACK},
      {"x-axis, and the probability of landing there", 72, 94, NBLACK},
      {"Density", 12, 111, NBLUE}, {"the height of the curve. It is not a probability", 72, 111, NBLACK},
      {"and can be above 1 when σ is small.", 72, 124, NBLACK},
      {"CDF", 12, 141, NBLUE}, {"the area to the left of x, drawn as an S-curve", 72, 141, NBLACK},
      {"68-95-99.7", 12, 158, NBLUE}, {"about 68% of values are within 1 SD of the", 72, 158, NBLACK},
      {"mean, 95% within 2 SDs, 99.7% within 3 SDs", 72, 171, NBLACK},
      {"Percentile", 12, 188, NBLUE}, {"the value with that percent of the area below it", 72, 188, NBLACK}}); END;
    IF hpN == 3 THEN hpK := ne_HpShow(3, "The words, part 2", {
      {"H₀, H₁", 12, 34, NBLUE}, {"H₀: nothing is going on, the mean is μ.", 72, 34, NBLACK},
      {"H₁: the mean is really μ₂.", 72, 47, NBLACK},
      {"α", 12, 64, NBLUE}, {"how often you accept rejecting a true H₀,", 72, 64, NBLACK},
      {"usually 0.05", 72, 77, NBLACK},
      {"x*, z*", 12, 94, NBLUE}, {"critical values: beyond them you reject H₀", 72, 94, NBLACK},
      {"Power", 12, 111, NBLUE}, {"how often you reject H₀ when H₁ is true:", 72, 111, NBLACK},
      {"the area of curve 2 beyond x*", 72, 124, NBLACK},
      {"β", 12, 141, NBLUE}, {"1 − power: how often a real difference is missed", 72, 141, NBLACK},
      {"d", 12, 158, NBLUE}, {"Cohen's d: the distance between the two means", 72, 158, NBLACK},
      {"in SDs, d = (μ₂ − μ)/σ", 72, 171, NBLACK},
      {"With two groups, σ is their pooled SD.", 72, 188, NBLACK}}); END;
    IF hpN == 4 THEN hpK := ne_HpShow(4, "Reading a result", {
      {"Every result opens on a page with the numbers and one", 12, 34, NBLACK},
      {"sentence. Any key or tap then shows it on the curve.", 12, 47, NBLACK},
      {"On the curve:", 12, 66, NBLUE},
      {"tap the plot to explore it, with the shading kept", 20, 79, NBLACK},
      {"tap a histogram bar to read its counts", 20, 92, NBLACK},
      {"any key goes back to the menu", 20, 105, NBLACK},
      {"The second row under the plot is the z-score of the value", 12, 124, NBLACK},
      {"above it.", 12, 137, NBLACK},
      {"< 0.0001 means smaller than four decimals can show, and", 12, 156, NBLACK},
      {"> 0.9999 means closer to 1 than they can show.", 12, 169, NBLACK},
      {"After you quit, Home keeps the last result in NE_Z, NE_X", 12, 188, NBLACK},
      {"and NE_P (the last area).", 12, 201, NBLACK}}); END;
    IF hpN == 5 THEN hpK := ne_HpShow(5, "Explorer soft keys", {
      {"Bands", 12, 34, NBLUE}, {"the 68-95-99.7 bands, on or off  (+)", 72, 34, NBLACK},
      {"Ref", 12, 47, NBLUE}, {"N(0,1) in gray, then the CDF, then neither  (−)", 72, 47, NBLACK},
      {"Center", 12, 60, NBLUE}, {"moves the window back over the curve  (0)", 72, 60, NBLACK},
      {"Shade", 12, 73, NBLUE}, {"left, right, between, outside, none", 72, 73, NBLACK},
      {"Hist", 12, 86, NBLUE}, {"then tap a bar for its counts", 72, 86, NBLACK},
      {"More", 12, 99, NBLUE}, {"the next row of soft keys", 72, 99, NBLACK},
      {"Second row: what the left and right arrows move", 12, 118, NBLUE},
      {"Bnd A is the lower boundary (or x₀), Bnd B the upper one", 20, 131, NBLACK},
      {"μ is the mean, σ the SD: left narrower, right wider", 20, 144, NBLACK},
      {"Tap the same key again to go back to the usual arrows:", 12, 163, NBLACK},
      {"left and right move μ, up and down change σ.", 12, 176, NBLACK},
      {"The window stays where it is, so you can see the curve move.", 12, 193, NBLACK}}); END;
    IF hpN == 6 THEN hpK := ne_HpShow(6, "Touch in the Explorer", {
      {"Tap or drag in the plot: the boundary x₀ goes to your finger.", 12, 34, NBLACK},
      {"With two boundaries, the nearer one goes.", 12, 47, NBLACK},
      {"Press on the μ line and drag sideways to move the curve.", 12, 66, NBLACK},
      {"Press a small square, one SD from the mean, and drag it", 12, 85, NBLACK},
      {"outward to make the curve wider.", 12, 98, NBLACK},
      {"When you lift your finger, μ and σ go to round values.", 12, 117, NBLACK},
      {"The number in the white box is the shaded area. The height", 12, 136, NBLACK},
      {"at x₀ is a density, not an area.", 12, 149, NBLACK}}); END;
    IF hpN == 7 THEN hpK := ne_HpShow(7, "Limits and sources", {
      {"μ, x and z: from -10,000 to 10,000. σ: above 0, to 1,000.", 12, 34, NBLACK},
      {"α: from 0.001 to 0.2. Data in the lists have no such limit.", 12, 47, NBLACK},
      {"Real data are never exactly normal. Look at the histogram", 12, 66, NBLACK},
      {"before you trust an area from the curve.", 12, 79, NBLACK},
      {"A sample is drawn new each time, so its mean and s differ", 12, 98, NBLACK},
      {"a little from μ and σ. Values more than 4 SDs out are", 12, 111, NBLACK},
      {"counted in n but have no bar.", 12, 124, NBLACK},
      {"d: Cohen, Statistical Power Analysis for the Behavioral", 12, 143, NBLACK},
      {"Sciences, 2nd edition, 1988.", 20, 156, NBLACK},
      {"Random samples: Marsaglia and Bray, SIAM Review, 1964.", 12, 173, NBLACK},
      {"NormExplorer beta ver02, December 2026", 12, 196, NGRAY}}); END;
    hpN := hpN + 1;
    IF hpK == 4 THEN hpN := 8; END;        // Esc
  END;
END;


''')
P.r('ne_HelpPages(); END;                // Help (A)', 'ne_HelpPages(1); END;               // Help (A)')
P.r('''                                             // and are NOT reset again
''', '''                                             // and are NOT reset again
  ne_Hello();                                // ver02: what it is for
''')
P.r('''    mnPick := 0;
    // beta 42a (D-NE-1): the title's''', '''    mnPick := 0;
    // ver02: no key or finger left over from the last item
    ne_Drain();
    REPEAT mnPick := GETKEY; UNTIL mnPick == -1;
    mnPick := 0;
    // beta 42a (D-NE-1): the title's''')
P.r('  RETURN "NormExp: z = "', '''  IF NE_Z == 0 AND NE_X == 0 AND NE_P == 0 THEN RETURN "NormExp: no result this time"; END;
  RETURN "NormExp: z = "''')
P.r('  IF ndBand == 1 AND ndC2 == 0 AND (NE_KH <> 1 OR ndMode == 0) THEN\n', '  // ver02: nor in a result view, where the block pushed the area down onto the curve\n  IF ndBand == 1 AND ndC2 == 0 AND ndMode == 0 THEN\n')
P.r('  IF ndFlag == 0 AND NE_KH == 1 THEN ndRY := 44; END;\n', '  IF ndFlag == 0 AND (NE_KH == 1 OR ndC2 == 0) THEN ndRY := 44; END;\n')
P.r('IF exK == 42 THEN exCmd := 3; END;                       // 0  = Centre', 'IF exK == 47 THEN exCmd := 3; END;                       // 0  = Centre (47; 42 is the 1 key)')
P.r('int(ppl("NEpn"))', 'int(float(ppl("NEpn")) + 0.5)')      # MicroPython may get a hair less than 5,000
P.r('int(ppl("NBINS"))', 'int(float(ppl("NBINS")) + 0.5)')
P.save()
META = dict(changed=[
 ('The 0 key works.', 'It centers the window. The program asked for key 42, which is the 1 key; the 0 key is 47 (Virtual Calculator, 22 December 2026).'),
 ('No area reads 0.0000 or 1.0000.', 'The area below 190 on N(100, 15) read 1.0000; it reads "> 0.9999" now. An area is never exactly 0 or 1.'),
 ('Numbers as typed.', 'σ = 0.125 read 0.13 on the picture, and a σ of 0.0025 read "< 0.01". The worked line of the z-solver rounded what was typed to two decimals, so that it did not give the answer beside it.'),
 ('The line left in Home belongs to the last result.', 'After the z-solver it gave the new z and x with the area of an earlier page.'),
 ('The power picture asks for μ₂', 'in the same form as α. It used whatever second mean was left over.'),
 ('Every result in a sentence,', 'such as "That is about 2 of 100 values above x."'),
 ('The standardize animation can be seen.', 'For N(100, 15) the curve was a flat line, and at the end a spike. The window and the height go with σ now, so the shape stays and the axis changes, which is what standardizing does. A key or a tap ends it, the last picture stays until a key, and N(0,1) says that there is nothing to do.'),
 ('"N(0,1) reference does not fit at this scale"', 'stood on nearly every picture. It shows once, when Ref is switched on.'),
 ('With an area on the picture its numbers stand at the top,', 'where the bands block pushed them onto the curve.'),
 ('Limits.', 'In the Explorer μ stops at ±10,000, σ at 1,000 and a boundary at the edge of the window, each with a word. Two equal boundaries are asked for again. A solver that changes the curve says so, and so does a new curve that clears the histogram.'),
 ('"Working ..."', 'while 1,000 or 5,000 values are drawn (12 s on a G1 without MicroPython), and MicroPython rounds the number of values and does not cut it.'),
 ('An opening page, seven help pages with the words, the limits and the sources, and Help on a third row of soft keys in the Explorer.', 'Esc leaves the help at once, and the version is on the screen.')],
 fixed=[('The 0 key did nothing, and the 1 key did its work', 'The program asked for key 42, which is the 1 key; the 0 key is 47'),
  ('An area just below 1 was printed as 1.0000, and 99.99% as 100.0%', 'Rounding without a look at the limit'),
  ('σ = 0.125 was shown as 0.13, and the worked line of the z-solver did not give its answer', 'Two decimals everywhere'),
  ('After the z-solver Home got the area of an earlier page', 'The area was not worked out again'),
  ('The power picture used a second mean that the form did not show', 'It asked for α alone'),
  ('The standardize animation was a flat line and then a spike', 'The height and the window were made for N(0,1) only'),
  ('With the arrows μ and σ could pass the limits of the form', 'The limit was only in the form')],
 steps=['The opening page and help 1 to 7: every line is whole, μ, σ, H₀ and the arrows are drawn.', 'Set 100 and 15. Probability from x, right tail, 130: 0.0228, "That is about 2 of 100 values above x."', 'Left tail, 190: "> 0.9999".', 'Set 0.125 and 0.125, Plot window, Auto: both numbers read as typed.', 'Standardize animation from N(100, 15): the curve can be seen in every picture; a key ends it. Note the time.', 'Explore: the 0 key centers; More twice shows Help and Menu; Help, Esc comes back to the curve.', 'Data & histogram, Simulate, 5,000: "Working", then the bars; the counts add up to 5,000 or a few less.', 'Compare curves, Power picture, 115 and 0.05: power 0.2595.'],
 choices=[('α from 0.001 to 0.2', 'real-world values (Roger, 2 November 2026)'), ('μ to ±10,000, σ to 1,000', 'reasonable limits (Roger, 5 November 2026)'), ('The bars cover μ ± 4σ', 'values further out are counted in n but have no bar; help 7 says so')],
 limits='The MicroPython sampler did not run here; the slower one of the program did. A drag was tried by sending positions, not with a finger.',
 book=['A picture of a result, of the animation or of the help needs a new capture.', 'The program opens with a page before the menu: a step list that starts at the menu needs "press any key" first.', 'The Power picture asks for two numbers now: μ₂ first, then α.'],
 same='No area, critical value, percentile or z changed.')
