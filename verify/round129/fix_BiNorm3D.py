"""fix_BiNorm3D.py: BiNorm3D beta ver06 from beta ver05 (round 129): three of Hewlett-Packard's published examples"""
from pk import *
P = Prg('BiNorm3D', 5)
P.head('''// beta ver06 (22 Dec 2026): Round 129: HP'S PUBLISHED EXAMPLES.  Roger, 22 Dec 2026: "I think that it's cool to use the
//   old HP examples--and credit them too please" and "Yes please add many of the HP examples, especially in Vol 4".
//   The menu has a new item, HP's published examples: the bivariate normal density at two points (HP 9100, 1969), the
//   math and reading scores of seven students (HP-75) and a sample correlation of 0.12 (HP-55, 1974).  Each opens on a
//   page with the book and its page, the numbers that HP printed and the same numbers worked out here; then the picture
//   with that rho.  Help pages 6 and 8 name them.  No formula and no other page changed.
''')
P.r('''// Author: Roger Metcalf, 2026.  Written with AI assistance
//   (Anthropic Claude); concept, direction and all hardware
//   testing by the author.
''', '''// Author: Roger D. Metcalf, 2026.
// Written with AI assistance. The concept, direction, decisions and all
//   hardware testing are Roger D. Metcalf's; the code, drafting and
//   source-checking were done with Anthropic's Claude, August to
//   December 2026 (beta ver06: Claude Opus 5.6).
''')
P.r('''//   for legal purposes.
//
// Firmware''', '''//   for legal purposes.
//
// HP'S PUBLISHED EXAMPLES (in the menu).  The numbers are from
//   Hewlett-Packard's books of its programs; the page of each names
//   its book, HP's answer and BiNorm3D's.  No HP program is in this
//   file.
//   1 HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program II-14,
//     page 50; HP-55 Statistics Programs, 00055-90004, 1974, page 59;
//     HP-65 Stat Pac 1, 00065-90212, 1974, page 37
//   2 HP-75 Users' Library Solutions: Statistics, 00075-90067, pages
//     55 and 56 (program by George and Richard Rankin)
//   3 HP-55 Statistics Programs, 00055-90004, 1974, pages 96 and 97
//
// Firmware''')
P.r('LOCAL bnTgt;\n', 'LOCAL bnTgt, bnZMax;\n')
P.r('LOCAL bnLRED, bnLGRN;\n', 'LOCAL bnLRED, bnLGRN, bnLSKY;\n')
P.r('  bnLGRN := #E8F6EBh;\n', '  bnLGRN := #E8F6EBh; bnLSKY := #6D9ECCh;\n')
P.r('  bnPL := 196; bnPW := 104;\n', '  bnPL := 196; bnPW := 104; bnZMax := 7184076;\n')
PAGE = credit_page('bn', 'BiNorm3D', [
    ('two points', ['HP 9100A/B Stat-Pac, Vol. I (1969), part no. 09100-70800,', 'program II-14, page 50; also for the HP-55 and the HP-65:', 'means −1 and 1, SDs 1.5 and 0.5, ρ = 0.7.'],
     ['f(1, 2) = .0400399 and f(−1, 1) = .2971487'],
     ['="f(1, 2) = " + bnF(bnHPf(1, 2), 7) + " and f(−1, 1) = " + bnF(bnHPf(-1, 1), 7)'],
     ['f is the height of the surface.  BiNorm3D counts x and y in', 'SDs from their means: x = 1 is 1.33 and y = 2 is 2.  Its', 'peak, 0.223, divided by the two SDs, 1.5 × 0.5 = 0.75, is', "HP's f(−1, 1).  The picture is cut near HP's x = 1."]),
    ('math and reading', ["HP-75 Users' Library Solutions: Statistics, part no.", '00075-90067, pages 55 and 56: the scores of 7 students,', 'means 86 and 86.8571, SDs 11.7352 and 8.0255.'],
     ['r = .6477; the math score 70 predicts the reading 79.77'],
     ['="math 70 is " + bnCm(bnF(-16 / 11.7352, 2)) + " SD from its mean; times r = " + bnCm(bnF(-16 / 11.7352 * 0.6477, 2)) + " SD"', '="reading = 86.8571 − 8.0255 × 0.88 = " + bnF(86.8571 - 8.0255 * 0.6477 * 16 / 11.7352, 2)'],
     ['In SDs the prediction is nearer the mean than the math', 'score is: regression to the mean.  The picture has ρ to two', 'decimals and x₀ in steps of 0.05: 0.65 and −1.35.', 'These two SDs of HP divide by n = 7, not by (n − 1).'],
     "HP's numbers; its program is by George and Richard Rankin."),
    ('r = 0.12 from 31 pairs', ['HP-55 Statistics Programs (1974), part no. 00055-90004,', 'pages 96 and 97: is a sample correlation r = 0.12 from', 'n = 31 pairs evidence of a true correlation?'],
     ['t = .65, and z = .64 for a true correlation of 0'],
     ['="t = r√(n − 2)/√(1 − r²) = " + bnF(0.12 * 29^0.5 / (1 - 0.12^2)^0.5, 3) + " with 29 df"', '="z = √(n − 3) LN((1 + r)/(1 − r))/2 = " + bnF(28^0.5 * LN(1.12 / 0.88) / 2, 3)'],
     ['It is not: at α = 0.05 t would have to be above 2.05, or', 'below −2.05.  The test assumes that the pairs come from a', 'surface like this one.  With ρ = 0.12 the ellipses are', 'almost circles, and x tells little about y.']),
], res='the picture')
for a, b in (('x₀', 'bnX0S'), ('ρ', 'bnRS'), ('−', 'bnMin'), ('²', 'bnSq'), ('√', 'CHAR(8730)'), ('×', 'CHAR(215)'), ('α', 'CHAR(945)')): PAGE = PAGE.replace(a, '" + %s + "' % b)
PAGE = PAGE.replace('"" + ', '').replace(' + "",', ',').replace(' + ""}', '}'); assert PAGE.isascii()
MENU = '// The Enter / Menu choices.  Returns 0 to quit, 1 to carry on.\n'
P.r(MENU, '''// beta ver06: HP's example 1: the height of the bivariate normal
// surface in HP's own units: means -1 and 1, SDs 1.5 and 0.5, rho 0.7.
bnHPf(hfX, hfY)
BEGIN
  LOCAL hfU, hfV;
  hfU := (hfX + 1) / 1.5; hfV := (hfY - 1) / 0.5;
  RETURN EXP(-(hfU^2 - 1.4 * hfU * hfV + hfV^2) / 1.02) / (2 * bnPI * 0.75 * 0.51^0.5);
END;

// beta ver06: the page of HP's example hpI: the book, HP's answer,
// the same numbers worked out here, and what there is to see.
''' + PAGE + '''
// beta ver06: HP's published examples: the page, then the picture
// with the example's rho and slice.
bnHPEx()
BEGIN
  LOCAL hxI;
  hxI := 0;
  CHOOSE(hxI, "HP's published examples", {"Two points (HP 9100)", "Math and reading (HP-75)", "r = 0.12, 31 pairs (HP-55)"});
  IF hxI < 1 OR hxI > 3 THEN RETURN 0; END;
  bnHPPg(hxI);
  bnView := 2; bnSlc := 1;
  IF hxI == 1 THEN bnView := 1; bnSetRho(0.7); bnSetX0(2 / 1.5); END;
  IF hxI == 2 THEN bnSetRho(0.6477); bnSetX0(-16 / 11.7352); END;
  IF hxI == 3 THEN bnSlc := 0; bnSetRho(0.12); END;
  RETURN hxI;
END;

''' + MENU)
P.r('''    "Frame timing (G1 test)",
''', '''    "Frame timing (G1 test)",
    "HP's published examples",
''')
P.r('  IF muI == 7 THEN bnHelp(', '  IF muI == 7 THEN bnHPEx(); END;\n  IF muI == 8 THEN bnHelp(')
P.r('  IF muI == 8 THEN RETURN 0; END;', '  IF muI == 9 THEN RETURN 0; END;')
P.r('while dragging, frame timing, help, quit. Esc = quit.', "while dragging, timing, HP's examples, help, quit. Esc = quit.")
P.r('BiNorm3D beta ver05, December 2026.', 'BiNorm3D beta ver06, December 2026.')
P.r('''    bnLn("written with AI assistance (Anthropic Claude).", 187, bnGRAY);
''', '''    bnLn("written with AI assistance (Anthropic Claude).", 187, bnGRAY);
    bnLn("HP's examples (menu): Hewlett-Packard's books, 1969 on.", 200, bnGRAY);
''')
P.r('"BiNorm3D beta ver05"', '"BiNorm3D beta ver06"')
P.save()
