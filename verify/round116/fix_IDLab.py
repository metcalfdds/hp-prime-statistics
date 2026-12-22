"""fix_IDLab.py: builds IDLab beta ver04 from beta ver03 (round 116)"""
from pk import *
import hlp
S = Prg('IDLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 116: THE FOUR-POINT STANDARD.  The paper multiplies the LRs of sex and of stature, though
//   the two go together: taken together they give 1.26, not 2.13, and the product would be 1.87 million, not 3.16
//   million.  The program still multiplies as the paper does; the stature page and help page 9 now say so, with both
//   numbers.  A what-if on the pages of stature, teeth and fracture no longer keeps the title "W. Johnson's case":
//   it says "your numbers", and Menu, W. Johnson's case brings back the paper's numbers and N = 40,479 (N stayed).
//   The two dashed lines of the Prior page are named.  The chart has a sentence and a Help key, and so have the
//   pages of stature, teeth, fracture and Prior; Help opens at the page about the screen in sight.  The pages of
//   sex, age and fracture explain their terms, and help page 10 says how the 40,479 and the 32,628 differ.  The two
//   curves of stature are worked out once, not at every key, and a key or a tap without a job draws nothing.
''')
r('LOCAL idTX, idTY, idLGR;\n', '''LOCAL idTX, idTY, idLGR;
// ---- beta ver04: the stature page's two curves, worked out once ----
LOCAL idSCv;
''')
# ---- the case and its what-ifs
r('  idFem := 476; idMt := 0; idFr := 1;\n', '  idFem := 476; idMt := 0; idFr := 1;\n  idNp := 40479;                       // beta ver04: N too\n')
r('// TYPE 0 or 1 (a real or an integer) for every', '''// beta ver04: the title of the chart: "your numbers" once the femur,
// the number of matches or the fracture sample is not the paper's.
idTitle()
BEGIN
  IF idSet == 1 AND (idFem <> 476 OR idMt <> 0 OR idFr <> 1) THEN RETURN "Johnson's case, your numbers"; END;
  RETURN idTtl;
END;

// beta ver04: sex and stature taken together, as the product of their
// two LRs is not: if it is someone else, the pelvis has nearly ruled
// out a woman, so nearly all of the stature curve is the men's.  The
// densities are idStatD's.
idBoth()
BEGIN
  LOCAL ibD;
  ibD := idStatD(idFem);
  RETURN 427 / 432 * ibD(1) / ((427 / 432 * ibD(3) + 7 / 361 * ibD(4)) / 2);
END;

// TYPE 0 or 1 (a real or an integer) for every''')
r('  RETURN {sdA, (sdB + sdC) / 2};\n', '  RETURN {sdA, (sdB + sdC) / 2, sdB, sdC};\n'); r('''long, {if him, if
// someone else}.''', '''long, {if him, if
// someone else, if another man, if a woman}.''')
# ---- the chart
r('  idTop := 24; idP := MIN(20, IP(132 / (idNk + 1)));\n', '''  // beta ver04: a sentence under the title, where the rows leave room
  IF idNk <= 7 THEN
    idTop := 37; idP := MIN(20, IP(120 / (idNk + 1)));
  ELSE
    idTop := 24; idP := IP(132 / (idNk + 1));
  END;
''')
r('  TEXTOUT_P(idTtl + ": "', '  IF idNk <= 7 THEN TEXTOUT_P("Likelihood ratios (LR): a longer bar to the right favors him more.", G1, 6, 20, 1, idGRAY, 308); END;\n  TEXTOUT_P(idTitle() + ": "')
r('  DRAWMENU({drS, "Detail", "Prior", "", "", "Menu"});', '  DRAWMENU({drS, "Detail", "Prior", "", "Help", "Menu"});')
r('    IF tpR >= 1 AND tpR <= idNk THEN idSel := tpR; END;\n  END;\n', '    IF tpR >= 1 AND tpR <= idNk AND tpR <> idSel THEN idSel := tpR; RETURN 1; END;\n  END;\n  RETURN 0;\n')
r('// A tap on the main page: a row picks its piece of evidence.\n', '// A tap on the main page: a row picks its piece of evidence; 1 if the\n// page has to be drawn again.\n')
r('  LOCAL mnY, mnS;\n', '  LOCAL mnY, mnS, mnNew;\n'); r('  idWelcome();\n  mnGo := 1;\n', '  idWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    idVals();\n    idDraw();\n', '    // beta ver04: drawn when something changed\n    IF mnNew == 1 THEN idVals(); idDraw(); END;\n    mnNew := 0;\n')
r('        idTap(mnX, mnY);\n', '        mnNew := idTap(mnX, mnY);\n')
r('        idSel := idSel - 1;\n', '        idSel := idSel - 1; mnNew := 1;\n'); r('        idSel := idSel + 1;\n', '        idSel := idSel + 1; mnNew := 1;\n')
r('    IF mnAct == 1 THEN idDrop(); END;\n    IF mnAct == 2', '    IF mnAct > 0 AND mnAct <> 4 THEN mnNew := 1; END;\n    IF mnAct == 1 THEN idDrop(); END;\n    IF mnAct == 2')
r('    IF mnAct == 6 THEN mnGo := idMenu(); END;\n', '    IF mnAct == 5 THEN idHelp(3); END;\n    IF mnAct == 6 THEN mnGo := idMenu(); END;\n'); r('  IF muI == 5 THEN idHelp(); END;', '  IF muI == 5 THEN idHelp(1); END;')
# ---- sex and age: their terms
r('idLn("half of everyone has the sex that he has.", 173, idGRAY);', 'idLn("half of everyone has the sex that he has.", 173, idGRAY);\n  idLn("The Phenice traits (1969) are three features of the pubic", 191, idBLK);\n  idLn("bone, the front of the pelvis.  Men and women differ in them.", 204, idBLK);')
r('1999; a model (Gompertz-Makeham) smoothed their ages.', '1999; a formula (Gompertz-Makeham) smoothed their ages.')
r('smoothed their ages.", 178, idGRAY);', 'smoothed their ages.", 178, idGRAY);\n  idLn("Pubic symphysis: where the hip bones meet in front.", 193, idBLK);\n  idLn("Auricular surface: where a hip bone meets the spine.", 206, idBLK);')
# ---- stature
r('''  spGo := 1;
  spTop := 0.03;
''', '''  spGo := 1;
  spTop := 0.03;
  spNew := 1;
  IF SIZE(idSCv) == 0 THEN
    FOR spI FROM 0 TO 135 DO
      spD := idStatD(380 + spI * 180 / 135);
      idSCv(spI + 1) := {150 - ROUND(120 * spD(1) / spTop, 0), 150 - ROUND(120 * spD(2) / spTop, 0)};
    END;
  END;
''')
r('  LOCAL spQx, spQy, spS;\n', '  LOCAL spQx, spQy, spS, spNew, spOld;\n')
r('''      spV := 380 + spI * 180 / 135;
      spD := idStatD(spV);
''', '      spD := idSCv(spI + 1);\n')
r('  LOCAL spY, spD, spV, spTop,', '  LOCAL spY, spD, spTop,')
r('      spY := 150 - ROUND(120 * spD(1) / spTop, 0);\n      IF', '      spY := spD(1);\n      IF'); r('      spY := 150 - ROUND(120 * spD(2) / spTop, 0);\n      IF', '      spY := spD(2);\n      IF')
S.cut('    TEXTOUT_P("The case\'s femur: 476 mm.', '    REPEAT spK := GETKEY; UNTIL spK == -1;', '''    TEXTOUT_P("With sex: 1.96 × " + idBig(idLRstat()) + " = " + idBig(idLRsex() * idLRstat()) + ", but together " + idBig(idBoth()), G1, 6, 194, 1, idORNG, 308);
    TEXTOUT_P("Tap or drag: length.  Left/Right: 1 mm.  Up/Down: 10 mm.", G1, 6, 207, 1, idFOOT, 308);
    BLIT_P(G0, 0, 0, G1);
    DRAWMENU({"", "", "", "", "Help", "Back"});
    END;
    spOld := idFem; spNew := 0;
''')
i = S.t.index('idStatPg()\nBEGIN'); a = S.t.index('  WHILE spGo == 1 DO\n    DIMGROB_P', i) + len('  WHILE spGo == 1 DO\n'); S.t = S.t[:a] + '    IF spNew == 1 THEN\n' + S.t[a:]
r('''        idFem := MAX(380, MIN(560, 380 + ROUND((spM1(1) - 40) / 1.5, 0)));
      END;
''', '''        idFem := MAX(380, MIN(560, 380 + ROUND((spM1(1) - 40) / 1.5, 0)));
      END;
      IF spM1(2) >= 218 THEN
        spX := spM1(1);
        idDrain();
        IF spX >= 267 THEN spGo := 0; END;
        IF spX >= 213 AND spX < 267 THEN idHelp(6); spNew := 1; END;
      END;
''')
r('      IF spK == 12 THEN idFem := MAX(380, idFem - 10); END;\n    END;\n', '      IF spK == 12 THEN idFem := MAX(380, idFem - 10); END;\n    END;\n    IF idFem <> spOld THEN spNew := 1; END;\n')
# ---- teeth
r('  LOCAL ttGo, ttK, ttM, ttM1, ttI, ttX;\n  ttGo := 1;\n  WHILE ttGo == 1 DO\n', '  LOCAL ttGo, ttK, ttM, ttM1, ttI, ttX;\n  LOCAL ttNew, ttOld;\n  ttGo := 1; ttNew := 1;\n  WHILE ttGo == 1 DO\n    IF ttNew == 1 THEN\n')
S.cut('    TEXTOUT_P("Left/Right = 1 match more or fewer', '    REPEAT ttK := GETKEY;', '''    TEXTOUT_P("Left/Right: 1 match fewer or more.  Up/Down: 10.", G1, 12, 204, 1, idFOOT, 296);
    BLIT_P(G0, 0, 0, G1);
    DRAWMENU({"", "", "", "", "Help", "Back"});
    END;
    ttOld := idMt; ttNew := 0;
''')
r('''    IF SIZE(ttM1) > 0 THEN
      idDrain();
''', '''    IF SIZE(ttM1) > 0 THEN
      ttX := ttM1(1); ttI := ttM1(2);
      idDrain();
      IF ttI >= 218 AND ttX >= 267 THEN ttGo := 0; END;
      IF ttI >= 218 AND ttX >= 213 AND ttX < 267 THEN idHelp(7); ttNew := 1; END;
''')
r('      IF ttK == 12 THEN idMt := MAX(0, idMt - 10); END;\n    END;\n', '      IF ttK == 12 THEN idMt := MAX(0, idMt - 10); END;\n    END;\n    IF idMt <> ttOld THEN ttNew := 1; END;\n')
# ---- fracture
r('  LOCAL fpC;\n  fpGo := 1;\n  WHILE fpGo == 1 DO\n', '  LOCAL fpC, fpNew, fpOld;\n  fpGo := 1; fpNew := 1;\n  WHILE fpGo == 1 DO\n    IF fpNew == 1 THEN\n')
S.cut('    idLn("Steadman et al. used the Korean War MIAs', '    TEXTOUT_P("Up/Down or a tap = the group', '''    idLn("Steadman et al. used the Korean War MIAs (missing in action),", 175, idMAG);
    idLn("with medical records: an old skeleton can hide a healed one.", 188, idMAG);
''')
S.cut('    TEXTOUT_P("Up/Down or a tap = the group in use', '    REPEAT fpK := GETKEY;', '''    TEXTOUT_P("Up/Down or a tap: the group to compare with.", G1, 12, 204, 1, idFOOT, 296);
    BLIT_P(G0, 0, 0, G1);
    DRAWMENU({"", "", "", "", "Help", "Back"});
    END;
    fpOld := idFr; fpNew := 0;
''')
r('''    IF SIZE(fpM1) > 0 THEN
      idDrain();
''', '''    IF SIZE(fpM1) > 0 THEN
      idDrain();
      IF fpM1(2) >= 218 AND fpM1(1) >= 267 THEN fpGo := 0; END;
      IF fpM1(2) >= 218 AND fpM1(1) >= 213 AND fpM1(1) < 267 THEN idHelp(8); fpNew := 1; END;
''')
r('        IF idFr < 1 THEN idFr := 7; END;\n      END;\n    END;\n', '        IF idFr < 1 THEN idFr := 7; END;\n      END;\n    END;\n    IF idFr <> fpOld THEN fpNew := 1; END;\n')
# ---- the prior
r('  LOCAL prL, prE;\n  prGo := 1;\n', '  LOCAL prL, prE, prNew, prOld;\n  prGo := 1; prNew := 1;\n')
r('  prL := {2, 40479, 105847};\n  WHILE prGo == 1 DO\n', '  prL := {2, 40479, 105847};\n  WHILE prGo == 1 DO\n    IF prNew == 1 THEN\n')
r('TEXTOUT_P("The prior and the posterior", G1, 6, 2, 2, idBLUE, 230);', 'TEXTOUT_P("The more people it could be, the less sure", G1, 6, 2, 2, idBLUE, 308);')
r('    TEXTOUT_P("10 to 1", G1, 268, 144 - ROUND(120 * 10 / 11, 0) + 2, 1, idORNG, 40);\n    TEXTOUT_P("99 to 1", G1, 268, 144 - ROUND(120 * 0.99, 0) - 11, 1, idRED, 40);\n', '''''')
for a, b in (('G1, 6, 162, 1, idBLK', 'G1, 6, 159, 1, idBLK'), ('G1, 6, 175, 1, idBLK, 308);\n    TEXTOUT_P("The prob', 'G1, 6, 171, 1, idBLK, 308);\n    TEXTOUT_P("The prob')): r(a, b)
S.cut('    TEXTOUT_P("The probability that it is him: " + idPct(prP), G1', '    REPEAT prK := GETKEY;', '''    TEXTOUT_P("The probability that it is him: " + idPct(prP), G1, 6, 183, 1, idMAG, 308);
    TEXTOUT_P("Dashed: old standards for guilt, 99 to 1 (red), 10 to 1 (orange).", G1, 6, 195, 1, idGRAY, 308);
    TEXTOUT_P("Tap or Left/Right: N.  Up/Down: 2, 40,479 or 105,847 missing.", G1, 6, 207, 1, idFOOT, 308);
    BLIT_P(G0, 0, 0, G1);
    DRAWMENU({"", "", "", "", "Help", "Back"});
    END;
    prOld := idNp; prNew := 0;
''')
r('        idNp := MAX(2, MIN(1E9, prV));\n      END;\n', '''        idNp := MAX(2, MIN(1E9, prV));
      END;
      IF prM1(2) >= 218 THEN
        prX := prM1(1);
        idDrain();
        IF prX >= 267 THEN prGo := 0; END;
        IF prX >= 213 AND prX < 267 THEN idHelp(10); prNew := 1; END;
      END;
''')
r('        idNp := prL(prI);\n      END;\n    END;\n', '        idNp := prL(prI);\n      END;\n    END;\n    IF idNp <> prOld THEN prNew := 1; END;\n')
r('  idTables();\n  idCase();\n', '  idTables();\n  idSCv := {};\n  idCase();\n')
# ---- help
i = S.t.index('// Twelve pages of help; Esc'); j = S.t.index('idInit()\nBEGIN'); pg = hlp.split(S.t[i:j], 'idPgEnd'); assert len(pg) == 12
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
def L(k, y0, lines):
    "replaces the page's lines from y0 on"
    out = []
    for l in pg[k].rstrip('\n').split('\n'):
        m = re.search(r', (\d+), id[A-Z]+\);$', l)
        if m and 'idLn' in l and int(m[1]) >= y0: continue
        out.append(l)
    pg[k] = '\n'.join(out) + '\n' + ''.join('  idLn("%s", %d, %s);\n' % x for x in lines)
pg[6] += '  idLn("Sex and height go together: see help page 9.", 201, idORNG);\n'
e(3, 'second line under the chart.', 'second line under the chart.'); L(3, 139, [('puts it back.  Detail shows how its LR was found, and Prior', 139, 'idMAG'), ('shows what the product means.  Enter opens Menu; Esc quits.', 152, 'idMAG'),
 ('On the pages of stature, teeth, and fracture you can try other', 170, 'idGRN'), ("numbers.  The title then says 'your numbers'.  Menu, W.", 183, 'idGRN'), ("Johnson's case brings back the paper's numbers and N.", 196, 'idGRN')])
L(9, 69, [('Steadman et al. rounded their LRs first and gave 3.14 million.', 69, 'idBLK'), ('The teeth and the fracture carry most of the weight.', 82, 'idBLK'),
 ('Independence matters: the two joints of the pelvis age', 100, 'idBLUE'), ('together, so they were taken together (help page 5).', 113, 'idBLUE'),
 ('Sex and height go together too.  Someone else could be a', 131, 'idMAG'), ('woman, and women are shorter, but the pelvis has already', 144, 'idMAG'), ('said male.  Steadman et al. multiplied the two, 1.96 × 1.09 =', 157, 'idMAG'),
 ('2.13, and so does IDLab.  Taken together they give 1.26, and', 170, 'idMAG'), ('the product is then 1.87 million.  With N = 40,479 that is 46', 183, 'idMAG'), ('to 1, or 97.9%, not 98.7%.', 196, 'idMAG')])
L(10, 100, [('Steadman et al. counted 40,479 adults of 18 to 99 reported', 98, 'idBLUE'), ('missing in October 1999.  (The 32,628 of help 5 are 20 or', 111, 'idBLUE'), ('older.)  With that N, the LR of 3.16 million gives odds of 78.0', 124, 'idBLUE'), ('to 1, a probability of 98.7%.', 137, 'idBLUE'),
 ('Two old sayings set a bar for a guilty verdict.  Blackstone:', 153, 'idMAG'), ('better that 10 guilty people go free than 1 innocent suffer, so', 166, 'idMAG'), ('odds of 10 to 1.  Starkie: better 99 than 1, so odds of 99 to 1.', 179, 'idMAG'), ('A court does not have to use either one.', 192, 'idMAG')])
L(11, 131, [('Multiply only LRs of independent evidence: IDLab cannot tell', 131, 'idRED'), ('whether yours are.', 144, 'idRED'),
 ('ID_VALS in Home holds the product, its logarithm to base 10,', 162, 'idGRAY'), ('how many LRs are in use, N, the probability that it is him, and', 175, 'idGRAY'), ('each LR.', 188, 'idGRAY')])
L(12, 162, [("What it does not do: it covers one published case with the", 162, 'idGRAY'), ("paper's own numbers; it cannot identify anyone.", 175, 'idGRAY'), ('A teaching aid: not validated for forensic, clinical or legal', 193, 'idRED'), ('use.  IDLab beta ver04, December 2026.', 206, 'idRED')])
S.t = S.t[:i] + hlp.join(pg, 'id', 'idPgEnd') + S.t[j:]
r('"beta ver03", G1', '"beta ver04", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
S.cut('  TEXTOUT_P("Menu also has the prior', '  TEXTOUT_P("A teaching aid', '''  TEXTOUT_P("What to do: tap a row of the chart, then Detail, to see how", G1, 14, 154, 1, idMAG, 292);
  TEXTOUT_P("its LR was found.  Prior shows what the product means.", G1, 14, 167, 1, idMAG, 292);
''')
S.save()
META = dict(changed=[
 ('The screen says that sex and stature go together.', 'The LR of stature compares him with someone else who is a woman half of the time, though the LR of sex has already nearly ruled a woman out. Multiplied, as Steadman, Adams and Konigsberg (2006) did, the two give 2.13; taken together from the paper\'s own numbers they give 1.26, and the product is 1.87 million, not 3.16 million (N = 40,479: 97.9%, not 98.7%). The program still multiplies as the paper does. Help 9 told the student that independence matters and did not say this; it does now, with both numbers, and the stature page shows both for the femur in sight.'),
 ('A what-if no longer goes under the name of the case.', 'After another femur, another number of matching teeth or another fracture sample the chart\'s title says "Johnson\'s case, your numbers"; it still said "W. Johnson\'s case".'),
 ('Menu, W. Johnson\'s case brings back N = 40,479 as well.', 'With N = 1,000,000,000 left from the Prior page the case came back with 0.3% in place of 98.7%.'),
 ('The Prior page says what its two dashed lines are,', 'old standards for a guilty verdict (Blackstone\'s 10 to 1 and Starkie\'s 99 to 1), and its title says what the curve shows: "The more people it could be, the less sure".'),
 ('The chart has a sentence and a Help key.', '"Likelihood ratios (LR): a longer bar to the right favors him more." The pages of stature, teeth, fracture and Prior have Help and Back keys. Help opens at the page about the screen in sight, and the left key goes back.'),
 ('The pages of sex, age and fracture explain their terms:', 'the Phenice traits, the pubic symphysis, the auricular surface, missing in action.'),
 ('Help 10 says how 40,479 and 32,628 differ:', 'adults of 18 to 99, and those of 20 or older whose ages were used for the LR of age.'),
 ('Help 11 says that only LRs of independent evidence may be multiplied,', 'and help 12 what the program does not do.'),
 ('The stature page draws faster.', 'Its two curves are worked out once, not at every key. A key or a tap without a job draws nothing.')],
 fixed=[('The product was given without a word that two of its LRs are not independent', 'The program follows the paper, and the help page on independence named only the two joints'),
  ('A what-if stood under "W. Johnson\'s case"', 'The title was set once, when the case was loaded'),
  ('W. Johnson\'s case did not bring back N', 'idCase set everything but N')],
 steps=['The opening page and the chart: every line is whole; "Likelihood ratios (LR): a longer bar to the right favors him more." stands under the title.', 'Stature, Detail: "With sex: 1.96 × 1.09 = 2.13, but together 1.26". Up three times (506 mm): 14.7 and 7.6. Back: the title says "Johnson\'s case, your numbers".', 'Menu, W. Johnson\'s case: the old title, "LR 3.16 million", 98.7%.', 'Prior, tap at the right end, Back, then Menu, W. Johnson\'s case: N is 40,479 again.', 'Prior: the line "Dashed: old standards for guilt, 99 to 1 (red), 10 to 1 (orange)." is whole; Help opens page 10, Left page 9.', 'Teeth and Fracture: Help and Back on the soft keys work, and the lines above them are whole.', 'Sex and Age: every line is whole.', 'Ten LRs in D1: ten rows and the product fit.'],
 choices=[('The LRs of sex and stature are multiplied, as in the paper', 'the stature page and help page 9 say so and give the number of the two together'), ('The frequency of the teeth is (matches + 1)/(29,152 + 1)', 'help page 7 says why'), ('Someone else is a man half of the time', 'help page 4 says why')],
 limits='The paper was not opened again; its numbers are those copied on 1 Dec 2026 in verify/round43/source_numbers.json. "Someone else" keeps the paper\'s two normal curves; only the way they are joined with sex differs in the 1.26.',
 book=['Volume 2, Chapter 5: where the text multiplies the LRs of sex and stature or gives 3.16 million and 98.7%, it may add that sex and height go together: 1.26, 1.87 million, 97.9%.', 'Where the text says that a what-if keeps the title of the case, or that N is kept, it no longer does.', 'The Prior page has another title and says what its dashed lines are.', 'A picture of the chart, of any Detail page, of Prior or of help needs a new capture.'],
 same='No LR, product or probability is worked out in another way.')
