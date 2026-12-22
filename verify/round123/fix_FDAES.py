"""fix_FDAES.py: builds FDAES beta ver04 from beta ver03 (round 123)"""
from pk import *
S = Prg('FDAES', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 123: A WARNING WHEN THE METHODS DISAGREE, AND "POOLED ESTIMATE".  Roger, 22 Dec
//   2026, of the eleven changes that the testing had brought up: "Make all 11".
//   - When the 95% intervals (2 SD) of two pooled methods do not overlap, the pool's page opens with three red lines
//     that say so, and the curve, the forest plot, the report and the line kept in Home say it too (fdClash).  Before,
//     11.74 and 100.54 years were pooled to 14.4 years, with a verdict and without a word.
//   - The pool uses no prior age, so it is a weighted mean and not a Bayesian posterior.  Its page is now POOLED
//     ESTIMATE, its interval "95% interval", and the menus, the questions and the help use the same words.
//   No mean, SD, weight, probability or cut-point changed.
''')
# ---- the test
r('''// ------------------------------------------------------------
// THE FOREST PLOT (v3.6).''', '''// ------------------------------------------------------------
// beta ver04: 1 when the 95% intervals (mean +/- 2 SD) of at least two
// stored methods have no age in common, else 0.  For intervals that is
// so exactly when the highest lower end is above the lowest upper end.
// ------------------------------------------------------------
fdClash(clM, clS)
BEGIN
  LOCAL clI, clLo, clHi;
  clLo := clM(1) - 2*clS(1); clHi := clM(1) + 2*clS(1);
  FOR clI FROM 2 TO SIZE(clM) DO
    clLo := MAX(clLo, clM(clI) - 2*clS(clI));
    clHi := MIN(clHi, clM(clI) + 2*clS(clI));
  END;
  RETURN IFTE(clLo > clHi + 0.000000001, 1, 0);
END;

// ------------------------------------------------------------
// THE FOREST PLOT (v3.6).''')
r('\nLOCAL fdFtX;\n', '\nLOCAL fdFtX;\n// beta ver04: 1 when two pooled methods disagree (fdClash)\nLOCAL fdCl;\n')
r('\nfdTabs();\n', '\nfdTabs();\nfdCl := 0;\n')
r('''        IF MID(pgLine, 1, 6) == "RESULT" THEN pgCol := #C800C8h; END;
''', '''        IF MID(pgLine, 1, 6) == "RESULT" THEN pgCol := #C800C8h; END;
        // beta ver04: "!" at the start of a line = a warning, in red
        IF MID(pgLine, 1, 1) == "!" THEN pgCol := #FF0000h; pgLine := MID(pgLine, 2, DIM(pgLine) - 1); END;
''')
# ---- the pool's page
r('''      postOk := 1;

''', '''      postOk := 1;
      fdCl := fdClash(means, sds);                  // beta ver04

''')
r('        "68% CI: [" + fdF1(c68lo)', '        "68% interval: [" + fdF1(c68lo)')
r('''        "95% CI (2 SD): [" + fdF1(c95lo) + ", " + fdUpEnd(c95hi) + "]",
        ("P(age "''', '''        "95% interval (2 SD): [" + fdF1(c95lo) + ", " + fdUpEnd(c95hi) + "]",
        ("P(age "''')
r('''      fdFtX := "any key or tap = next";          // the curve follows
      fdPageV("BAYESIAN POSTERIOR", wmsg, p18/100);
''', '''      // beta ver04: the warning comes first
      IF fdCl == 1 THEN
        wmsg := CONCAT({"!THE METHODS DISAGREE: some 95%",
                        "!intervals do not overlap. Do not",
                        "!trust this pool: see the Forest plot."}, wmsg);
      END;
      fdFtX := "any key or tap = next";          // the curve follows
      fdPageV("POOLED ESTIMATE", wmsg, p18/100);
''')
r('''        "95% CI (2 SD): [" + fdF1(c95lo) + ", " + fdUpEnd(c95hi) + "] yr",
''', '''        "95% interval: [" + fdF1(c95lo) + ", " + fdUpEnd(c95hi) + "] yr",
''')
r('''      IF rlam == 1 THEN
        wmsg := CONCAT(wmsg, fdLamLbl(fdLamSD()));
''', '''      IF fdCl == 1 THEN
        wmsg := CONCAT({"!THE METHODS DISAGREE: some 95%",
                        "!intervals do not overlap. Do not",
                        "!rely on this age."}, wmsg);
      END;
      IF rlam == 1 THEN wmsg := CONCAT(wmsg, fdLamLbl(fdLamSD())); END;
      IF rlam == 1 OR fdCl == 1 THEN
''')
r('          TEXTOUT_P("POSTERIOR  N("' if False else 'TEXTOUT_P("POSTERIOR  N(" + fdF2(pmu) + ", " + fdF2(psd) + ")  age in yr",', 'TEXTOUT_P("POOLED  N(" + fdF2(pmu) + ", " + fdF2(psd) + ")" + IFTE(fdCl == 1, "  methods disagree", "  age in yr"),')
r('      CHOOSE(poCh, "Posterior",\n', '      CHOOSE(poCh, "Pooled estimate",\n')
r('      MSGBOX("No posterior yet." + NL +\n             "Run Bayesian Combination first" + NL +\n', '      MSGBOX("No pooled estimate yet." + NL +\n             "Run Pooled estimate first" + NL +\n')
# ---- the forest plot
r('''  TEXTOUT_P(foT2, G1, 8, 197, 1, #000000h, 305);
''', '''  IF fdClash(fmu, fsd) == 1 THEN                  // beta ver04
    TEXTOUT_P("The methods disagree: some 95% bars do not overlap.", G1, 8, 197, 1, #FF0000h, 305);
  ELSE
    TEXTOUT_P(foT2, G1, 8, 197, 1, #000000h, 305);
  END;
''')
# ---- the words of the menus, the questions, the help and About
r('"4  BAYESIAN COMBINATION pools them:"', '"4  POOLED ESTIMATE combines them:"')
r('      "Bayesian Combination",\n', '      "Pooled estimate",\n')
r('"Add to Bayesian pool?"', '"Add to the pool?"', 7)
r('"BAYESIAN (P-U + Joh + B&R):"', '"POOL (P-U + Joh + B&R):"')
r('fdPageN("BAYESIAN FRAMEWORK", {', 'fdPageN("HOW THE POOL WORKS", {')
r('"it the posterior came out tighter"', '"it the pool came out tighter"')
r('"Posterior: drag the red line;"', '"Pool\'s curve: drag the red line;"')
r('"Typed posterior age kept to 0-110."', '"Typed threshold age kept to 0-110."')
r('''      "   FDAES does not test whether the",
      "   methods agree: look at the forest",
      "   plot, and do not trust a pool of",
      "   ages that lie far apart.",
''', '''      "   FDAES warns in red when two 95%",
      "   intervals do not overlap: do not",
      "   trust such a pool. The forest",
      "   plot shows which methods they are.",
''')
r('" yr, 95% CI [" + fdF1(c95lo)', '" yr, 95% interval [" + fdF1(c95lo)')
r('("], P(age " + CHAR(8805) + " 18)") + fdEq(fdPctN(p18)) + "%";', '("], P(age " + CHAR(8805) + " 18)") + fdEq(fdPctN(p18)) + "%" + IFTE(fdCl == 1, "; THE METHODS DISAGREE", "");')
r('      "FDAES beta ver03 has run on a PC",', '      "FDAES beta ver04 has run on a PC",'); r('fdPage("FDAES beta ver03", {', 'fdPage("FDAES beta ver04", {'); r('fdPageN("ABOUT FDAES beta ver03", {', 'fdPageN("ABOUT FDAES beta ver04", {')
r('//   beta ver03 (round 107, 22 Dec 2026) has run on a PC runner only.', '//   beta ver04 (round 123, 22 Dec 2026) has run on a PC runner only.')
S.save()
META = dict(changed=[('A warning when the methods disagree.', 'When the 95% intervals (2 SD) of two pooled methods do not overlap, the pool\'s page opens with three red lines that say so. The curve\'s title, the forest plot, the report and the line in Home say it too. Before, 11.74 and 100.54 years were pooled to 14.4 years with a verdict and no warning.'),
   ('"Pooled estimate" and "95% interval".', 'The pool uses no prior age, so it is a weighted mean and not a Bayesian posterior. The page, the menu item, the question after each method ("Add to the pool?"), the help and the line in Home now all use these words.')],
  same='No mean, SD, weight, probability or cut-point changed. The SD is still multiplied by 1.25, as Roger chose to keep it.',
  book=['Menu item "Bayesian Combination" is now "Pooled estimate"; the question "Add to Bayesian pool?" is now "Add to the pool?"; the page titles "BAYESIAN POSTERIOR" and "BAYESIAN FRAMEWORK" are "POOLED ESTIMATE" and "HOW THE POOL WORKS"; "95% CI" is "95% interval".', 'A walk-through that pools ages far apart now shows the red warning first.'],
  choice={'The titles "Bayesian posterior" and "95% CI", though no prior age is used': ('The titles "Pooled estimate" and "95% interval"', 'The page, the menu, the questions, the help and the line in Home'),
          'No warning when the pooled methods disagree widely (11.7 and 100.5 years are pooled to 14.4 years)': ('A red warning when the 95% intervals of two pooled methods do not overlap', 'Three red lines at the top of the pool\'s page, and a line on the curve, the forest plot, the report and in Home'),
          'The SD is multiplied by 1.25, also when only one method is used': (None, None)},
  limits='The published papers were not opened again.',
  steps=['Setup: male. Willems 2001: all seven teeth at G (pool: Willems). More options, Johanson: 3 for all six scores, two or more teeth (pool: Yes). More options, Pooled estimate: three red lines come first, on two pages, and none is cut.', 'The curve: the title says "methods disagree"; Forest: the red line under the plot; then the report, on two pages; Exit: the line in Home ends with THE METHODS DISAGREE.', 'Clear, then two Johanson estimates close together: no red line anywhere, and the first page holds everything as before.'])
