#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_fitcheck_ver03.py -- round 41 (1 Dec 2026): FitCheck beta ver03, a lineup of plots on the normality pages.

Roger, 30 Nov 2026, 17:41: "Ok, and incorporate the two ideas you got from TISE" (the journal Technology Innovations in
Statistics Education).  The first idea became BenfordLab (round 40).  The second is Casement and McSweeney's (2022)
classroom lineup, "NormalityAssessment": a student looks at 20 plots, one of the real data and 19 of samples drawn from a
normal distribution, and tries to pick the real one (the lineup of Buja et al. 2009 and Wickham et al. 2010).

FitCheck beta ver03 is built from beta ver02 on main by exact replacements: each old text must stand exactly once, or the
build stops.  What changes:
  * the header: the title line and a "What changed" entry;
  * the file-level variables of the lineup, set in fc_Init, and fcLuOK := 0 wherever a new sample is loaded (fc_NormSet,
    fc_NormSetBin), as fcDxOK is for Dixon's test;
  * the lineup's routines, before fc_NorLoop (fc_LuUnit, fc_LuMake, fc_LuVal, fc_LuDraw, fc_LuBox, fc_LuMarks, fc_LuWhy,
    fc_LuLoop);
  * fc_NorLoop: slot 6 is More on two rows of soft keys (the house convention for more than six actions): the first row
    is as before but for its sixth key, and the second row holds Lineup and Menu;
  * help: the first page names the lineup, two new pages explain it, and the page of keys names More and Lineup;
  * the opening page: the version and a line that names the lineup;
  * Quit: the lineup's made-up values are let go.

    python3 verify/round41/make_fitcheck_ver03.py            (writes programs/FitCheck_beta_ver03.txt, removes ver02)

verify/verify_FitCheck_beta_ver03.py imports make() and REPS without writing anything, builds the file again in memory
and compares it with programs/.
"""
import io, os, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE = os.environ.get('R41_BASE', '0658978')       # main once round 40 (#60) was merged
OLD = 'programs/FitCheck_beta_ver02.txt'
NEW = 'programs/FitCheck_beta_ver03.txt'


def old_source():
    s = subprocess.run(['git', 'show', BASE + ':' + OLD], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, OLD
    return s


def entry(lines):
    """a "What changed" entry of the header: each line a comment of the header's width"""
    return ''.join('// ' + l + '\n' if i == 0 else '//   ' + l + '\n' for i, l in enumerate(lines))


ENTRY_TEXT = (
    'beta ver03 (1 Dec 2026): Round 41: A LINEUP OF PLOTS.  Roger, 30 Nov 2026: "Ok, and incorporate the two ideas '
    'you got from TISE" (the journal Technology Innovations in Statistics Education).  This is the second idea, '
    'Casement and McSweeney\'s (2022) classroom lineup, after the lineup of Buja et al. (2009) and Wickham et al. '
    '(2010).  On the normality pages the sixth soft key is More, which turns to a second row of keys, Lineup and Menu '
    '(Menu was the sixth key of the one row; Esc and Enter still go back to the menu).  Lineup draws 20 small plots: '
    'one is the loaded sample, and the other 19 are samples of the same size that the calculator draws from a normal '
    'distribution (Marsaglia\'s polar method, as CICatcher draws them), with the data\'s plot at a random place.  Every '
    'plot shows its sample in standard units, (x - mean)/SD with the sample\'s own mean and SD, so that only the shape '
    'can tell the plots apart.  Values written to a unit (Rossi\'s whole years) make steps on a plot, so the made-up '
    'values are rounded to the same unit, from the data\'s mean and Sheppard\'s SD, sqrt(s^2 - u^2/12), exactly; '
    'otherwise the steps alone would give the data away.  A tap picks a plot, and the page then frames the data\'s '
    'plot in red: if the data were normal, a pick would find them 1 time in 20, so finding them is evidence against '
    'normality with p = 0.05.  Q-Q and Hist choose the kind of plot, New makes another lineup, Show frames the data\'s '
    'plot without a pick, and Why explains the lineup.  Casement and McSweeney\'s app also adds up the picks of '
    'several people with the binomial distribution, which needs the picks to be independent; in a class everyone\'s '
    'lineup shows the same data, so they are not, and FitCheck gives no p-value for a class '
    '(verify/round41/lineup_sim.py: a simulated class looking at the same normal data, against the binomial).  A '
    'sample in bins (crimtab) and a sample of more than 500 values are refused with a sentence (19 more samples of 500 '
    'are 9,500 values, and a list holds 10,000).  Help has 14 pages (two on the lineup), and the opening page names '
    'the lineup.  At Quit the lineup\'s made-up values are let go, so that FitCheck keeps no more of the calculator\'s '
    'memory than before (on the Virtual Calculator, the first file of this version, which kept them, grew in the '
    'Program Catalog from 441 KB to 533 KB with a lineup of Rossi\'s 432 ages, whose 8,208 made-up values it kept).  '
    'Every other screen is beta ver02\'s, and so is the line that FitCheck returns.')


def wrap_entry(text, width=112):
    import textwrap
    lines = textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False)
    return entry(lines)


ENTRY = wrap_entry(ENTRY_TEXT)
VER02 = '// beta ver02 (30 Nov 2026): Round 39: THE RETURNED LINE IN FIVE LINES.'

STATE_OLD = '''// ---- the exact binomial test ----
LOCAL fcTx, fcTn, fcTp0, fcTLC, fcTLp, fcTLq;'''
STATE_NEW = '''// ---- beta ver03: the lineup ----
LOCAL fcLuOK, fcLuV, fcLuPos, fcLuUn, fcLuBd, fcLuTy;
LOCAL fcLuPk, fcLuShw, fcLuCa;
//  fcLuOK 1 once a lineup is made for the loaded sample; fcLuV the 19
//  made-up samples, each sorted and in standard units, one after the
//  other in one list (19 n values, 9,500 at most: a list holds at most
//  10,000); fcLuPos the plot (1 to 20) that holds the data; fcLuUn the
//  unit the data are written to (0 = none); fcLuBd the largest size of
//  a value of the 20 plots, in standard units; fcLuTy 1 Q-Q plots, 2
//  histograms; fcLuPk the plot picked (0 = none yet); fcLuShw 1 once the
//  data's plot is framed; fcLuCa 1 when G2 holds the 20 plots as drawn.

// ---- the exact binomial test ----
LOCAL fcTx, fcTn, fcTp0, fcTLC, fcTLp, fcTLq;'''

INIT_OLD = '''  fcDxE := 2; fcDxPx := {0}; fcDxLv := {0}; fcDxMx := 0;
'''
INIT_NEW = '''  fcDxE := 2; fcDxPx := {0}; fcDxLv := {0}; fcDxMx := 0;
  // beta ver03: no lineup yet (G2 may hold another program's picture)
  fcLuOK := 0; fcLuV := {0}; fcLuPos := 1; fcLuUn := 0; fcLuBd := 1; fcLuTy := 1;
  fcLuPk := 0; fcLuShw := 0; fcLuCa := 0;
'''

SET_OLD = '''  fcDxOK := 0;                         // beta 1i: Dixon's test belongs to the sample it was worked out for
'''
SET_NEW = '''  fcDxOK := 0;                         // beta 1i: Dixon's test belongs to the sample it was worked out for
  fcLuOK := 0;                         // beta ver03: and so does the lineup
'''
SETBIN_OLD = '''  fcDxOK := 0;                         // beta 1i
'''
SETBIN_NEW = '''  fcDxOK := 0;                         // beta 1i
  fcLuOK := 0;                         // beta ver03
'''

LINEUP = r'''// ============================================================
// beta ver03 (round 41): THE LINEUP (normality pages: More, Lineup)
//   Roger, 30 Nov 2026: "Ok, and incorporate the two ideas you got
//   from TISE" (the journal Technology Innovations in Statistics
//   Education).  This is the second idea: Casement and McSweeney's
//   (2022) classroom lineup, after the lineup of Buja et al. (2009)
//   and Wickham et al. (2010).  Twenty small plots: one is the loaded
//   sample, the other 19 are samples of the same size that the
//   calculator draws from a normal distribution, and the student taps
//   the plot that seems to be the data.  If the data were normal, the
//   20 plots would be alike, and any way of picking would find the
//   data only 1 time in 20, so finding them is evidence against
//   normality with p = 1/20 = 0.05.
//   * Every plot shows its sample in STANDARD UNITS, (x - mean)/SD,
//     with the sample's own mean and SD, so only the shape can tell
//     the plots apart.
//   * Values written to a UNIT (Rossi's ages in whole years) make
//     steps on a plot, which would give the data away, so the made-up
//     values are rounded to the same unit, from the data's mean and
//     Sheppard's SD exactly, before they are put in standard units.
//   * A CLASS gets no p-value: everyone's lineup shows the same data,
//     so the picks are not independent, and Casement and McSweeney's
//     binomial p for several people needs them to be (Why says so).
//   Plot j (1 to 20) sits in column c = (j - 1) MOD 5 and row
//   r = IP((j - 1) / 5): x from 2 + 64 c to 61 + 64 c, y from 32 + 40 r
//   to 68 + 40 r.  The drawing and the tap code use these numbers.
// ============================================================

// The unit the loaded values are written to: the largest power of ten
// that every value is a whole number of (ages in whole years give 1,
// Darwin's eighths of an inch give 0.001), or 0 when there is none down
// to 1/10,000 of the SD, where rounding would change nothing that a plot
// can show.  The power stays in the Prime's range (round 40: LOG of the
// largest value the Prime holds is 500, and 10^500 is beyond it).  The
// values are sorted, so the largest size is at one end.
fc_LuUnit()
BEGIN
  LOCAL luE, luU, luI, luOK, luQ, luC;
  luE := MIN(499, FLOOR(LOG(MAX(ABS(fcX(1)), ABS(fcX(fcNX))))));
  luC := 0;
  WHILE luC < 40 DO
    IF luE < -499 THEN RETURN 0; END;
    luU := 10^luE;
    IF luU < 0.0001 * fcSd THEN RETURN 0; END;
    luOK := 1; luI := 1;
    WHILE luOK == 1 AND luI <= fcNX DO
      luQ := fcX(luI) / luU;
      IF ABS(luQ - ROUND(luQ, 0)) > 0.000000001 * MAX(1, ABS(luQ)) THEN luOK := 0; END;
      luI := luI + 1;
    END;
    IF luOK == 1 THEN RETURN luU; END;
    luE := luE - 1; luC := luC + 1;
  END;
  RETURN 0;
END;

// One lineup: the data's plot at a random place among the 20, and 19
// made-up samples of the same size n.  A made-up value is drawn from the
// standard normal distribution by Marsaglia's polar method (as CICatcher
// draws them: no sine or cosine, so the angle mode cannot spoil it), and
// the sample is put in standard units with its own mean and SD (the SD
// from the deviations, in a second pass).  When the data have a unit,
// each value is then moved onto the data's grid: in numbers of the unit
// it is the data's mean plus the data's SD times the value, rounded to a
// whole number.  The SD used is Sheppard's, the data's SD with the share
// that rounding adds taken out, sqrt(s^2 - u^2/12), because the made-up
// values are rounded too; and the whole part of the mean is left out,
// because it changes nothing once the sample is put in standard units.
// So before it is rounded a made-up sample has the data's mean and that
// SD exactly, and its steps are like the data's (verify/round41/
// lineup_sim.py: drawn with an SD of its own, a made-up sample's steps
// gave the data away more often than 1 time in 20).  Then the sample is
// put in standard units again and sorted.  A sample whose rounded values
// all came out the same is drawn again, up to 20 times (the data's own
// values are not all the same).  Esc stops the work, and then nothing is
// kept: fcAbort is 1 for Esc, and 2 when 20 tries were not enough.
fc_LuMake()
BEGIN
  LOCAL lmJ, lmI, lmN, lmW, lmS, lmM;
  LOCAL lmD, lmA, lmB, lmR, lmF, lmFr;
  LOCAL lmQ, lmT, lmBd, lmK;
  lmN := fcNX;
  fcLuOK := 0; fcLuCa := 0; fcLuPk := 0; fcLuShw := 0;
  fcLuPos := MIN(20, 1 + IP(RANDOM * 20));
  fcLuUn := fc_LuUnit();
  lmFr := 0; lmQ := 1;
  IF fcLuUn > 0 THEN
    lmFr := fcXb / fcLuUn - ROUND(fcXb / fcLuUn, 0);
    lmQ := MAX(fcSd^2 - fcLuUn^2 / 12, 0.01 * fcSd^2)^0.5 / fcLuUn;
  END;
  // the data's own largest size in standard units
  lmBd := MAX(ABS(fcX(1) - fcXb), ABS(fcX(lmN) - fcXb)) / fcSd;
  fcLuV := {};
  fcAbort := 0;
  IF lmN > 30 THEN fc_Busy("Lineup: 19 normal samples of " + fc_Cm(fc_I(lmN))); END;
  FOR lmJ FROM 1 TO 19 DO
    IF fcAbort == 0 THEN
      lmT := 0; lmD := 0;
      WHILE lmD <= 0 AND lmT < 20 DO
        lmW := MAKELIST(0, lmI, 1, lmN, 1);
        lmI := 0;
        WHILE lmI < lmN DO
          // a random point inside the circle of radius 1, not its center
          REPEAT
            lmA := 2 * RANDOM - 1;
            lmB := 2 * RANDOM - 1;
            lmR := lmA * lmA + lmB * lmB;
          UNTIL lmR > 0 AND lmR < 1;
          lmF := (-2 * LN(lmR) / lmR)^0.5;
          // two normal values from the one point; the second only if needed
          lmI := lmI + 1; lmW(lmI) := lmA * lmF;
          IF lmI < lmN THEN lmI := lmI + 1; lmW(lmI) := lmB * lmF; END;
        END;
        // the made-up sample's mean and SD
        lmS := 0;
        FOR lmI FROM 1 TO lmN DO lmS := lmS + lmW(lmI); END;
        lmM := lmS / lmN;
        lmS := 0;
        FOR lmI FROM 1 TO lmN DO lmS := lmS + (lmW(lmI) - lmM)^2; END;
        lmD := (lmS / (lmN - 1))^0.5;
        IF fcLuUn > 0 AND lmD > 0 THEN
          // onto the data's grid, from standard units; then the mean and
          // SD of the rounded values
          FOR lmI FROM 1 TO lmN DO lmW(lmI) := ROUND(lmFr + lmQ * (lmW(lmI) - lmM) / lmD, 0); END;
          lmS := 0;
          FOR lmI FROM 1 TO lmN DO lmS := lmS + lmW(lmI); END;
          lmM := lmS / lmN;
          lmS := 0;
          FOR lmI FROM 1 TO lmN DO lmS := lmS + (lmW(lmI) - lmM)^2; END;
          lmD := (lmS / (lmN - 1))^0.5;
        END;
        lmT := lmT + 1;
      END;
      IF lmD > 0 THEN
        FOR lmI FROM 1 TO lmN DO lmW(lmI) := (lmW(lmI) - lmM) / lmD; END;
        lmW := SORT(lmW);
        lmBd := MAX(lmBd, MAX(ABS(lmW(1)), ABS(lmW(lmN))));
        fcLuV := CONCAT(fcLuV, lmW);
      ELSE
        fcAbort := 2;
      END;
      // a count in the busy box after each sample, and Esc stops
      IF lmN > 30 AND fcAbort == 0 THEN
        RECT_P(G0, 36, 126, 284, 140, fcLORN, fcLORN);
        TEXTOUT_P("sample " + fc_I(lmJ) + " of 19, Esc = stop", G0, 40, 128, 1, fcBLUE, 240);
        lmK := GETKEY;
        IF lmK == 4 THEN fcAbort := 1; END;
      END;
    END;
  END;
  IF fcAbort == 0 THEN fcLuBd := lmBd; fcLuOK := 1; END;
END;

// The i-th smallest value of plot j, in standard units: the data's own
// for the data's plot, a made-up sample's for the other 19.
fc_LuVal(lvJ, lvI)
BEGIN
  IF lvJ == fcLuPos THEN RETURN (fcX(lvI) - fcXb) / fcSd; END;
  IF lvJ < fcLuPos THEN RETURN fcLuV((lvJ - 1) * fcNX + lvI); END;
  RETURN fcLuV((lvJ - 2) * fcNX + lvI);
END;

// The 20 plots, drawn on G1 and kept in G2, so that a pick, a frame or a
// line of text costs one copy and not 20 plots.  Q-Q plots: each value
// (up) against its normal score z (across), the Blom scores of the
// sample's own size (fcZq), with the line y = z, which is the Q-Q page's
// line x-bar + s z in standard units.  Histograms: bins 1 SD wide below
// n = 50 and 0.5 SD wide from there, made wider until at most 18 bins
// cover the plots, with the normal curve n w phi(z) over them.  Every
// plot has the same axes, so the plots can be compared.  The plot area
// of a plot is 54 x 31 pixels, 3 pixels inside its edge.
fc_LuDraw()
BEGIN
  LOCAL ldJ, ldI, ldX, ldY, ldA, ldB;
  LOCAL ldT, ldPx, ldPy, ldW, ldH, ldNB;
  LOCAL ldK, ldCt, ldTop, ldCv, ldX1, ldX2;
  LOCAL ldO;
  fc_Frame("Lineup: " + fcNTtl);
  ldA := 1.08 * MAX(ABS(fcZq(1)), ABS(fcZq(fcNX)));
  ldB := 1.08 * fcLuBd;
  IF fcLuTy == 2 THEN
    ldW := 0.5; IF fcNX < 50 THEN ldW := 1; END;
    ldH := ldW * CEILING(fcLuBd / ldW);
    WHILE 2 * ldH / ldW > 18 DO ldW := 2 * ldW; ldH := ldW * CEILING(fcLuBd / ldW); END;
    ldNB := ROUND(2 * ldH / ldW, 0);
    // every plot's counts, and the tallest bar or curve, for one scale
    ldCt := MAKELIST(0, ldI, 1, 20 * ldNB, 1);
    FOR ldJ FROM 1 TO 20 DO
      ldO := (ldJ - 1) * ldNB;
      FOR ldI FROM 1 TO fcNX DO
        ldK := MIN(ldNB, MAX(1, FLOOR((fc_LuVal(ldJ, ldI) + ldH) / ldW) + 1));
        ldCt(ldO + ldK) := ldCt(ldO + ldK) + 1;
      END;
    END;
    ldTop := fcNX * ldW * 0.398942280401;
    FOR ldI FROM 1 TO 20 * ldNB DO ldTop := MAX(ldTop, ldCt(ldI)); END;
    // the curve's height in pixels at each of the 54 columns
    ldCv := MAKELIST(0, ldI, 1, 54, 1);
    FOR ldI FROM 1 TO 54 DO
      ldT := -ldH + (ldI - 1) / 53 * 2 * ldH;
      ldCv(ldI) := IP(fcNX * ldW * 0.398942280401 * EXP(-ldT * ldT / 2) / ldTop * 30 + 0.5);
    END;
  END;
  FOR ldJ FROM 1 TO 20 DO
    ldX := 2 + 64 * ((ldJ - 1) MOD 5);
    ldY := 32 + 40 * IP((ldJ - 1) / 5);
    RECT_P(G1, ldX, ldY, ldX + 59, ldY + 36, fcGRID, #FFFFFFh);
    IF fcLuTy == 1 THEN
      ldT := MIN(ldA, ldB);
      LINE_P(G1, ldX + 3 + IP((ldA - ldT) / (2 * ldA) * 53 + 0.5), ldY + 33 - IP((ldB - ldT) / (2 * ldB) * 30 + 0.5),
        ldX + 3 + IP((ldA + ldT) / (2 * ldA) * 53 + 0.5), ldY + 33 - IP((ldB + ldT) / (2 * ldB) * 30 + 0.5), fcGRN);
      FOR ldI FROM 1 TO fcNX DO
        ldPx := ldX + 3 + IP((fcZq(ldI) + ldA) / (2 * ldA) * 53 + 0.5);
        ldPy := ldY + 33 - IP((fc_LuVal(ldJ, ldI) + ldB) / (2 * ldB) * 30 + 0.5);
        IF fcNX <= 50 THEN fc_Dot(ldPx, ldPy, 1, fcBLUE); ELSE PIXON_P(G1, ldPx, ldPy, fcBLUE); END;
      END;
    ELSE
      ldO := (ldJ - 1) * ldNB;
      FOR ldK FROM 1 TO ldNB DO
        IF ldCt(ldO + ldK) > 0 THEN
          ldX1 := ldX + 3 + IP((ldK - 1) / ldNB * 53 + 0.5);
          ldX2 := ldX + 3 + IP(ldK / ldNB * 53 + 0.5) - 1;
          ldT := MAX(1, IP(ldCt(ldO + ldK) / ldTop * 30 + 0.5));
          RECT_P(G1, ldX1, ldY + 33 - ldT, MAX(ldX1, ldX2 - 1), ldY + 33, fcBLUE, fcBLUE);
        END;
      END;
      FOR ldI FROM 2 TO 54 DO
        LINE_P(G1, ldX + 1 + ldI, ldY + 33 - ldCv(ldI - 1), ldX + 2 + ldI, ldY + 33 - ldCv(ldI), fcGRN);
      END;
    END;
    TEXTOUT_P(fc_I(ldJ), G1, ldX + 3, ldY + 2, 1, fcGRAY, 14);
  END;
  DIMGROB_P(G2, 320, 240, #FFFFFFh);
  BLIT_P(G2, 0, 0, G1);
  fcLuCa := 1;
END;

// A frame 2 pixels wide around plot bxJ, inside its edge, in colour bxC.
fc_LuBox(bxJ, bxC)
BEGIN
  LOCAL bxX, bxY;
  bxX := 2 + 64 * ((bxJ - 1) MOD 5); bxY := 32 + 40 * IP((bxJ - 1) / 5);
  RECT_P(G1, bxX, bxY, bxX + 59, bxY + 1, bxC, bxC);
  RECT_P(G1, bxX, bxY + 35, bxX + 59, bxY + 36, bxC, bxC);
  RECT_P(G1, bxX, bxY, bxX + 1, bxY + 36, bxC, bxC);
  RECT_P(G1, bxX + 58, bxY, bxX + 59, bxY + 36, bxC, bxC);
END;

// The frames and the three lines of text over the 20 plots: what to do
// before a pick; after it, the plot picked, the data's plot and what the
// pick means (red: evidence against normality, green: none, the colours
// of the Tests page).
fc_LuMarks()
BEGIN
  LOCAL lkT;
  lkT := "The other 19 are normal samples of the same size.";
  IF fcLuUn > 0 AND 20 * fcLuUn >= fcSd THEN lkT := "The other 19 are normal samples, rounded like yours."; END;
  IF fcLuShw == 0 THEN
    TEXTOUT_P("One of the 20 plots shows your data.  Which one?", G1, 6, 20, 1, #000000h, 308);
    TEXTOUT_P(lkT, G1, 6, 191, 1, #000000h, 308);
    TEXTOUT_P("tap a plot = pick it, Show = reveal, Esc = back", G1, 6, 204, 1, fcFOOT, 308);
    RETURN;
  END;
  fc_LuBox(fcLuPos, fcRED);
  IF fcLuPk > 0 AND fcLuPk <> fcLuPos THEN fc_LuBox(fcLuPk, fcBLUE); END;
  IF fcLuPk == fcLuPos THEN
    TEXTOUT_P("You picked plot " + fc_I(fcLuPk) + ", and plot " + fc_I(fcLuPos) + " is your data.", G1, 6, 20, 1, fcRED, 308);
    TEXTOUT_P("If the data were normal, a pick would find them only", G1, 6, 191, 1, fcRED, 308);
    TEXTOUT_P("1 time in 20 (p = 0.05): evidence the data are not normal.", G1, 6, 204, 1, fcRED, 308);
    RETURN;
  END;
  IF fcLuPk > 0 THEN
    TEXTOUT_P("You picked plot " + fc_I(fcLuPk) + ", and your data are plot " + fc_I(fcLuPos) + ".", G1, 6, 20, 1, fcGRN, 308);
    TEXTOUT_P("You did not find your data, so this lineup gives no", G1, 6, 191, 1, fcGRN, 308);
    TEXTOUT_P("evidence that the data are not normal.", G1, 6, 204, 1, fcGRN, 308);
    RETURN;
  END;
  TEXTOUT_P("Your data are plot " + fc_I(fcLuPos) + ", in the red frame.", G1, 6, 20, 1, #000000h, 308);
  TEXTOUT_P(lkT, G1, 6, 191, 1, #000000h, 308);
  TEXTOUT_P("New = a new lineup, Why = what it means, Esc = back", G1, 6, 204, 1, fcFOOT, 308);
END;

// Why: what the lineup shows and what a pick means, on a page of text.
// A class gets a sentence and no p-value: everyone's lineup shows the
// same data, so the picks are not independent, and the binomial
// distribution would make many finds look far less likely than they are
// (Casement and McSweeney 2022 say the binomial model needs the picks to
// be independent).
fc_LuWhy()
BEGIN
  LOCAL lwN, lwPg, lwK, lwF;
  fc_TL0();
  fc_TL("WHY A LINEUP?  If your data were normal, their plot would look like the 19 others, and a pick would find it only 1 time in 20.", fcBLUE);
  fc_TL("Every plot is in standard units (each value minus its sample's mean, divided by its SD), so only the shape can differ.", #000000h);
  IF fcLuUn > 0 AND 20 * fcLuUn >= fcSd THEN
    IF fcLuUn == 1 THEN
      fc_TL("Your values are whole numbers, so the made-up samples are rounded to whole numbers too.", #000000h);
    ELSE
      fc_TL("Your values are whole multiples of " + fc_Num(fcLuUn, 9) + ", so the made-up samples are rounded the same way.", #000000h);
    END;
  END;
  fc_TL("Finding your data is evidence that they are not normal, with a p-value of 0.05; not finding them is no evidence either way.", fcMAG);
  fc_TL("In a class, everyone's lineup shows the same data, so FitCheck gives no p-value for the class's picks.", fcGRAY);
  lwN := fc_NPg(); lwPg := 1;
  WHILE lwPg <= lwN DO
    lwF := "any key or tap = back to the lineup";
    IF lwPg < lwN THEN lwF := "any key or tap = next page, Esc = back"; END;
    fc_TextPage("Lineup: why", lwPg, lwF);
    BLIT_P(G0, 0, 0, G1);
    lwK := fc_WaitAny();
    lwPg := lwPg + 1;
    IF lwK == 4 THEN lwPg := lwN + 1; END;
  END;
END;

// The lineup page.  A tap on a plot picks it, and the page frames the
// data's plot; Q-Q and Hist choose the kind of plot, New makes another
// lineup, Show frames the data's plot without a pick, Why explains the
// lineup, and Back (or Esc, Enter) goes back to the normality pages.  A sample in bins, or of more than 500 values, gets a
// sentence instead.
fc_LuLoop()
BEGIN
  LOCAL luGo, luK, luM, luM1, luX, luY;
  LOCAL luC, luR, luS;
  IF fcBin == 1 THEN
    MSGBOX("The lineup needs the values one by one, and this sample is in bins, so FitCheck cannot draw a lineup of it.");
    RETURN;
  END;
  IF fcNX > 500 THEN
    MSGBOX("The lineup takes samples of up to 500 values, and this one has " + fc_Cm(fc_I(fcNX)) + ", so FitCheck did not draw a lineup of it.");
    RETURN;
  END;
  fcAbort := 0;
  IF fcLuOK == 0 THEN fc_LuMake(); END;
  IF fcAbort == 1 THEN fcAbort := 0; MSGBOX("Stopped (Esc): no lineup was made."); RETURN; END;
  IF fcAbort == 2 THEN
    fcAbort := 0;
    MSGBOX("These values take so few different values that a normal sample rounded like them had all its values the same, so FitCheck cannot draw a lineup of them.");
    RETURN;
  END;
  fcLuCa := 0;
  luGo := 1;
  REPEAT luK := GETKEY; UNTIL luK == -1;
  fc_Drain();
  WHILE luGo == 1 DO
    IF fcLuCa == 0 THEN fc_LuDraw(); ELSE BLIT_P(G1, 0, 0, G2); END;
    fc_LuMarks();
    fc_Show({"Q-Q", "Hist", "New", "Show", "Why", "Back"});
    REPEAT
      luK := GETKEY;
      luM := MOUSE;
      luM1 := luM(1);
    UNTIL luK > -1 OR SIZE(luM1) > 0;
    IF SIZE(luM1) > 0 THEN
      luX := luM1(1); luY := luM1(2);
      fc_Drain();
      IF luY >= 218 THEN
        luS := MIN(6, IP(luX / 53.4) + 1);
        IF luS == 1 AND fcLuTy <> 1 THEN fcLuTy := 1; fcLuCa := 0; END;
        IF luS == 2 AND fcLuTy <> 2 THEN fcLuTy := 2; fcLuCa := 0; END;
        IF luS == 3 THEN
          fc_LuMake();
          IF fcAbort == 1 THEN fcAbort := 0; MSGBOX("Stopped (Esc): no lineup was made."); luGo := 0; END;
          IF fcAbort == 2 THEN
            fcAbort := 0;
            MSGBOX("These values take so few different values that a normal sample rounded like them had all its values the same, so FitCheck cannot draw a lineup of them.");
            luGo := 0;
          END;
        END;
        IF luS == 4 THEN fcLuShw := 1; END;
        IF luS == 5 THEN fc_LuWhy(); END;
        IF luS == 6 THEN luGo := 0; END;
      ELSE
        // a tap on a plot picks it, until the data's plot is framed
        IF fcLuShw == 0 AND luX >= 2 AND luY >= 32 THEN
          luC := IP((luX - 2) / 64); luR := IP((luY - 32) / 40);
          IF luC <= 4 AND luR <= 3 AND luX - 2 - 64 * luC <= 59 AND luY - 32 - 40 * luR <= 36 THEN
            fcLuPk := 5 * luR + luC + 1; fcLuShw := 1;
          END;
        END;
      END;
    ELSE
      IF luK == 4 OR luK == 30 THEN luGo := 0; END;
      REPEAT luK := GETKEY; UNTIL luK == -1;
    END;
  END;
  REPEAT luK := GETKEY; UNTIL luK == -1;
END;

'''

NOR_HEAD_OLD = '''// The normality screens: 1 Q-Q, 2 ECDF, 3 Tests, 4 (beta 1i) Outlier; Bins
// opens the chi-square fit on bins; Menu (or Esc, Enter) goes back.
fc_NorLoop(nlScr)
BEGIN
  LOCAL nlGo, nlK, nlM, nlM1, nlSl, nlPg;
  LOCAL nlX, nlY, nlI, nlB, nlD, nlJ;
  nlGo := 1; nlPg := 1;
'''
NOR_HEAD_NEW = LINEUP + '''// The normality screens: 1 Q-Q, 2 ECDF, 3 Tests, 4 (beta 1i) Outlier; Bins
// opens the chi-square fit on bins; Menu (or Esc, Enter) goes back.  beta
// ver03: two rows of soft keys, with More in slot 6 of both (the house
// convention for more than six actions); the second row holds Lineup
// and Menu.
fc_NorLoop(nlScr)
BEGIN
  LOCAL nlGo, nlK, nlM, nlM1, nlSl, nlPg;
  LOCAL nlX, nlY, nlI, nlB, nlD, nlJ;
  LOCAL nlSKP;
  nlGo := 1; nlPg := 1; nlSKP := 1;
'''

SHOW_OLD = '''    fc_Show({"Q-Q", "ECDF", "Tests", "Bins", "Outlier", "Menu"});
'''
SHOW_NEW = '''    IF nlSKP == 1 THEN
      fc_Show({"Q-Q", "ECDF", "Tests", "Bins", "Outlier", "More"});
    ELSE
      fc_Show({"Lineup", "", "", "", "Menu", "More"});
    END;
'''

SLOT_OLD = '''        nlSl := MIN(6, IP(nlX / 53.4) + 1);
        IF nlSl <= 3 THEN
'''
SLOT_NEW = '''        nlSl := MIN(6, IP(nlX / 53.4) + 1);
        // beta ver03: More turns the row; the second row's keys are the
        // actions 7 (Lineup) and 11 (Menu), and its slots 2 to 4 are empty
        IF nlSl == 6 THEN
          nlSKP := 3 - nlSKP; nlSl := 0;
        ELSE
          IF nlSKP == 2 THEN nlSl := nlSl + 6; END;
        END;
        IF nlSl >= 1 AND nlSl <= 3 THEN
'''

MENU_OLD = '''        IF nlSl == 6 THEN nlGo := 0; END;
      ELSE
        IF nlScr == 1 AND nlY >= 40 AND nlY <= 166 THEN
'''
MENU_NEW = '''        IF nlSl == 7 THEN fc_LuLoop(); END;
        IF nlSl == 11 THEN nlGo := 0; END;
      ELSE
        IF nlScr == 1 AND nlY >= 40 AND nlY <= 166 THEN
'''

HELP1_OLD = '''"normal distribution (Q-Q plot, W, A" + fcSq + ", D, " + fcX2S + " on bins)?'''
HELP1_NEW = '''"normal distribution (Q-Q plot, a lineup of plots, W, A" + fcSq + ", D, " + fcX2S + " on bins)?'''

HELPLU_OLD = '''  fc_TLsec("Keys and presets");
'''
HELPLU_NEW = '''  // beta ver03: two pages on the lineup
  fc_TLsec("A lineup of plots");
  fc_TL("A LINEUP (normality pages: More, Lineup) is 20 small plots: one of your data, and 19 of samples of the same size that the calculator draws from a normal distribution.  " +
      "Tap the plot that you think is your data.", fcBLUE);
  fc_TL("Each plot shows its sample in standard units (each value minus the sample's mean, divided by its SD), so the plots differ only in their shape.", #000000h);
  fc_TL("If your data were normal, a pick would find their plot only 1 time in 20.  So finding it is evidence that the data are not normal, with a p-value of 0.05; " +
      "not finding it is no evidence either way.", fcMAG);
  fc_TLsec("A lineup: rounding, a class");
  fc_TL("Values written to a unit (ages in whole years, for instance) make steps on a plot, so FitCheck rounds the made-up samples to the same unit; otherwise the steps alone would give your data away.", #000000h);
  fc_TL("A CLASS: everyone's lineup shows the same data, so the picks are not independent, and FitCheck does not add them up into one p-value.", fcBLUE);
  fc_TL("Lineups: Buja et al. (2009) and Wickham et al. (2010); in class, Casement and McSweeney (2022).  Q-Q or Hist chooses the plots, New makes another lineup, and Why explains it.", fcGRAY);
  fc_TLsec("Keys and presets");
'''

KEYS_OLD = '''(Bars, Table, Curve, Test; Q-Q, ECDF, Tests, Bins, Outlier; Plot, Why, " + fcX2S + ")'''
KEYS_NEW = '''(Bars, Table, Curve, Test; Q-Q, ECDF, Tests, Bins, Outlier, More, Lineup; Plot, Why, " + fcX2S + ")'''

OPEN_OLD = '''  fc_Frame("FitCheck - beta ver02");'''
OPEN_NEW = '''  fc_Frame("FitCheck - beta ver03");'''
OPEN2_OLD = '''  TEXTOUT_P("(Castaneda v. Partida).", G1, 12, 122, 1, #000000h, 300);'''
OPEN2_NEW = '''  TEXTOUT_P("(Castaneda v. Partida);  a lineup of plots.", G1, 12, 122, 1, #000000h, 300);'''

QUIT_OLD = '''  // the summary goes back to Home as the program's value (no Terminal)
  mnS := "FitCheck:";'''
QUIT_NEW = '''  // beta ver03: the lineup's made-up values (up to 9,500 numbers) are not
  // kept after Quit, so that FitCheck keeps no more of the calculator's
  // memory than before (the next run makes a new lineup anyway)
  fcLuV := {0}; fcLuOK := 0;
  // the summary goes back to Home as the program's value (no Terminal)
  mnS := "FitCheck:";'''

REPS = [
    ('// FITCHECK - beta ver02  (30 Nov 2026)\n', '// FITCHECK - beta ver03  (1 Dec 2026)\n', 'the title line'),
    (VER02, ENTRY + VER02, 'the What changed entry'),
    (STATE_OLD, STATE_NEW, 'the lineup\'s file-level variables'),
    (INIT_OLD, INIT_NEW, 'fc_Init: no lineup yet'),
    (SET_OLD, SET_NEW, 'fc_NormSet: a new sample has no lineup'),
    (SETBIN_OLD, SETBIN_NEW, 'fc_NormSetBin: a new sample has no lineup'),
    (NOR_HEAD_OLD, NOR_HEAD_NEW, 'the lineup\'s routines, and fc_NorLoop\'s head'),
    (SHOW_OLD, SHOW_NEW, 'fc_NorLoop: two rows of soft keys'),
    (SLOT_OLD, SLOT_NEW, 'fc_NorLoop: More turns the row'),
    (MENU_OLD, MENU_NEW, 'fc_NorLoop: Lineup and Menu on the second row'),
    (HELP1_OLD, HELP1_NEW, 'help page 1 names the lineup'),
    (HELPLU_OLD, HELPLU_NEW, 'help: two pages on the lineup'),
    (KEYS_OLD, KEYS_NEW, 'help: the keys name More and Lineup'),
    (OPEN_OLD, OPEN_NEW, 'the opening page\'s version'),
    (OPEN2_OLD, OPEN2_NEW, 'the opening page names the lineup'),
    (QUIT_OLD, QUIT_NEW, 'Quit lets the lineup\'s values go'),
]


def make(s):
    for a, b, what in REPS:
        c = s.count(a)
        if c != 1:
            raise SystemExit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:70]))
        s = s.replace(a, b)
    return s


if __name__ == '__main__':
    s = make(old_source())
    io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
    old = os.path.join(ROOT, OLD)
    if os.path.exists(old):
        os.remove(old)
    print('wrote %s (%d lines)' % (NEW, s.count('\n') + 1))
