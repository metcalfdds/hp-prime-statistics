"""fix_ProfileLab.py: builds ProfileLab beta ver04 from beta ver03 (round 114)"""
from pk import *
S = Prg('ProfileLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 114: THE FOUR-POINT STANDARD.  A profile that everyone has (one locus, one allele of
//   frequency 1) stopped the program: ln(1 - p) was ln(0).  The form "1 in" offered 1,000,000 for a profile rarer
//   than 1 in 1E12, so that OK alone changed the probability; it offers the profile's own number, and OK alone
//   changes nothing.  A box says "Working ..." while a group is changed or 20 loci are loaded.  A refusal says which
//   alleles the table has, or how to see another group, and every form comes back with what was typed.  The page of a
//   database search says that its two last numbers are two views of the LR.  Help opens at the page on the screen,
//   and has a ninth page with the limits.  "Pater." is "Family", and "Prof. p" is "Reset p".
''')
r('  RETURN LN(1 + lpV);\n', '''  // beta ver04: a probability of 1 leaves ln(0); any large negative number
  // gives the right answer, a probability of 0 of no match
  IF lpV <= -1 THEN RETURN -1000000; END;
  RETURN LN(1 + lpV);
''')
r('''// Holds a page until a key or a tap''', '''// beta ver04: a box on the screen while something takes a while.
pfBusy()
BEGIN
  RECT_P(G0, 90, 96, 229, 128, pfORNG, pfLORN);
  TEXTOUT_P("Working ...", G0, 118, 104, 2, pfORNG, 100);
END;

// Holds a page until a key or a tap''') if '// Holds a page until a key or a tap' in S.t else sys.exit('waitany')
r('  gpOld := pfGrp; pfGrp := gpI;\n', '  gpOld := pfGrp; pfGrp := gpI;\n  pfBusy();\n')
r('    MSGBOX(gpM + "  So the group was not changed.");', '    MSGBOX(gpM + "  So the group was not changed.  Common types (Menu, Load an example) works with every NIST group.");')
r('  IF exN == 4 THEN\n    pfCommon();', '  IF exN == 4 THEN\n    pfBusy();\n    pfCommon();')
# ---- the alleles that a table has
r('''// A sentence for an allele that the table on the screen lacks.
''', '''// beta ver04: the alleles that the table on the screen has at a locus, for a
// sentence: all of them when they are few, else the ends of the list.
pfHasS(haX)
BEGIN
  LOCAL hsT, hsS, hsI, hsN;
  hsT := pfAlls(haX);
  hsT := hsT(1);
  hsN := SIZE(hsT);
  IF hsN == 0 THEN RETURN ""; END;
  IF hsN > 8 THEN RETURN pfF(hsN, 0) + " alleles from " + pfAl(hsT(1)) + " to " + pfAl(hsT(hsN)); END;
  hsS := pfAl(hsT(1));
  FOR hsI FROM 2 TO hsN DO hsS := hsS + ", " + pfAl(hsT(hsI)); END;
  RETURN hsS;
END;

// A sentence for an allele that the table on the screen lacks.
''')
# ---- the forms come back
S.cut('  ftOK := INPUT({{ftV', '  pfTh := ftV;', '''  ftOK := 0;
  WHILE ftOK == 0 DO
    IF INPUT({{ftV,[0]}}, "θ, the co-ancestry coefficient", {"θ:"},
      {"From 0 to 0.1; Weir (2021): 0.01 to 0.05"}) <> 1 THEN pfAfter(); RETURN 0; END;
    pfAfter();
    IF ftV >= 0 AND ftV <= 0.1 THEN ftOK := 1; ELSE
      MSGBOX("θ must be from 0 to 0.1, so nothing was changed.");
      pfAfter();
    END;
  END;
''')
S.cut('  flOK := INPUT({{flA', '  // the smaller allele first\n  IF flA > flB', '''  flOK := 0;
  WHILE flOK == 0 DO
    IF INPUT({{flA,[0]},{flB,[0]},{flP,[0]},{flQ,[0]}}, "Type the alleles of " + pfLocN(flL),
      {"Allele 1:", "Allele 2:", "Frequency 1:", "Frequency 2:"},
      {"Its repeats: 1 to 99, such as 9 or 9.3", "Its repeats: 1 to 99, such as 9 or 9.3",
       "How common allele 1 is: 0.0001 to 1", "How common allele 2 is: 0.0001 to 1"}) <> 1 THEN pfAfter(); RETURN 0; END;
    pfAfter();
    flV := "";
    IF flA <> flB AND flP + flQ > 1 THEN
      flV := "Two different alleles cannot be more common together than all the alleles, so their frequencies must add up to 1 or less.  Nothing was changed.";
    END;
    IF flA == flB AND flP <> flQ THEN
      flV := "The two alleles are the same, so their two frequencies must be the same too.  Nothing was changed.";
    END;
    IF flP < 0.0001 OR flP > 1 OR flQ < 0.0001 OR flQ > 1 THEN
      flV := "Each frequency must be from 0.0001 to 1, so nothing was changed.";
    END;
    IF pfBadA(flA) == 1 OR pfBadA(flB) == 1 THEN
      flV := "An allele is a number of repeats from 1 to 99, with at most one decimal, such as 9 or 9.3, so nothing was changed.";
    END;
    IF DIM(flV) == 0 THEN flOK := 1; ELSE MSGBOX(flV); pfAfter(); END;
  END;
''')
S.cut('  fqOK := INPUT({{fqC1', '  // each pair with its smaller allele first', '''  fqT := pfAlls(fqL); fqT := fqT(1);
  fqH := ", " + pfAl(fqT(1)) + " to " + pfAl(fqT(SIZE(fqT))) + " in the table";
  fqOK := 0;
  WHILE fqOK == 0 DO
    IF INPUT({{fqC1,[0]},{fqC2,[0]},{fqM1,[0]},{fqM2,[0]},{fqF1,[0]},{fqF2,[0]}}, "The trio at " + pfLocN(fqL),
      {"Child:", "and:", "Mother:", "and:", "Father:", "and:"},
      {"The child's first allele" + fqH, "The child's second allele" + fqH, "The mother's first allele: 1 to 99",
       "The mother's second allele: 1 to 99", "The alleged father's first allele: 1 to 99", "The alleged father's second allele: 1 to 99"}) <> 1 THEN pfAfter(); RETURN 0; END;
    pfAfter();
    fqS := "";
    IF pfBadA(fqC1) + pfBadA(fqC2) + pfBadA(fqM1) + pfBadA(fqM2) + pfBadA(fqF1) + pfBadA(fqF2) > 0 THEN
      fqS := "An allele is a number of repeats from 1 to 99, with at most one decimal, such as 9 or 9.3, so nothing was changed.";
    END;
    IF DIM(fqS) == 0 AND pfPass(fqM1, fqM2, fqC1) + pfPass(fqM1, fqM2, fqC2) == 0 THEN
      fqS := "The mother has neither of the child's alleles at " + pfLocN(fqL) + ", so she cannot be the child's mother as typed.  Nothing was changed.";
    END;
    fqP := pfFreq(fqL, fqC1); fqQ := pfFreq(fqL, fqC2);
    IF DIM(fqS) == 0 AND fqQ < 0 THEN fqS := pfMissS(fqL, fqC2) + "  It has " + pfHasS(fqL) + ".  Nothing was changed."; END;
    IF DIM(fqS) == 0 AND fqP < 0 THEN fqS := pfMissS(fqL, fqC1) + "  It has " + pfHasS(fqL) + ".  Nothing was changed."; END;
    IF DIM(fqS) == 0 THEN fqOK := 1; ELSE MSGBOX(fqS); pfAfter(); END;
  END;
''')
r('  LOCAL fqOK, fqV, fqP, fqQ, fqT;', '  LOCAL fqOK, fqV, fqP, fqQ, fqT, fqH;\n  LOCAL fqS;')
S.cut('  LOCAL fdV, fdOK;\n', '  pfDT := 1; pfDX := fdV;', '''  LOCAL fdV, fdOK, fdO;
  // the form offers the X on the page: as the student typed it, or
  // the profile's, rounded as the page writes it.  beta ver04: whatever
  // its size (up to the form's limit), and OK alone changes nothing
  fdV := pfDX;
  IF pfDT == 0 THEN fdV := pfR3(pfDX); END;
  fdV := MAX(2, MIN(10 ^ 99, fdV));
  fdO := fdV; fdOK := 0;
  WHILE fdOK == 0 DO
    IF INPUT({{fdV,[0]}}, "How rare the profile is", {"1 in:"},
      {"X in 1 in X: from 2 to 1E99, such as 1000000"}) <> 1 THEN pfAfter(); RETURN 0; END;
    pfAfter();
    IF fdV >= 2 AND fdV <= 10 ^ 99 THEN fdOK := 1; ELSE
      MSGBOX("X must be from 2 to 1E99, so nothing was changed.");
      pfAfter();
    END;
  END;
  IF fdV == fdO THEN RETURN 0; END;
''')
S.cut('  fnOK := INPUT({{fnV', '  pfDN := fnV;', '''  fnOK := 0;
  WHILE fnOK == 0 DO
    IF INPUT({{fnV,[0]}}, "The database", {"N:"},
      {"How many people: 1 to 10,000,000,000"}) <> 1 THEN pfAfter(); RETURN 0; END;
    pfAfter();
    IF fnV >= 1 AND fnV <= 10000000000 AND FP(fnV) == 0 THEN fnOK := 1; ELSE
      MSGBOX("N must be a whole number from 1 to 10,000,000,000, so nothing was changed.");
      pfAfter();
    END;
  END;
''')
# ---- the page of a database search
S.cut('  TEXTOUT_P("NRC (1996): 1/(N p) =", G1', '  pfHint("Drag the red line', '''  TEXTOUT_P("The LR, in two views:", G1, 206, 132, 1, pfBLK, 110);
  TEXTOUT_P("NRC (1996), 1/(N p):", G1, 206, 145, 1, pfGRAY, 110);
  TEXTOUT_P(pfIn(pfDX / pfDN), G1, 206, 157, 1, pfBLK, 110);
  TEXTOUT_P("most others, about 1/p:", G1, 206, 170, 1, pfGRAY, 110);
  TEXTOUT_P(pfDXs(), G1, 206, 182, 1, pfBLK, 110);
''')
r('DRAWMENU({"1 in", "N", "Prof. p", "Profile", "Pater.", "Menu"});', 'DRAWMENU({"1 in", "N", "Reset p", "Profile", "Family", "Menu"});')
r('DRAWMENU({"Locus", "Group", "θ", "Pater.", "Search", "Menu"});', 'DRAWMENU({"Locus", "Group", "θ", "Family", "Search", "Menu"});')
# ---- a probability of exactly 1, and a probability of none that is too small to hold
r('  TEXTOUT_P(pfPr(pfDP), G1, 206, 116, 1, pfBLUE, 110);', '  IF pfDX <= 1 THEN ddS := "1: everyone has it"; ELSE ddS := pfPr(pfDP); END;\n  TEXTOUT_P(ddS, G1, 206, 116, 1, pfBLUE, 110);')
r('  pfLn("The probability of none, (1 " + pfMn + " p)^N: " + pfPr(pfDQ), 74, pfBLK);\n  pfLn("The probability of at least one: " + pfPr(pfDP), 87, pfBLUE);', '''  shS := pfPr(pfDQ);
  IF pfDQ < 10 ^ (-99) THEN shS := "below 1E" + pfMn + "99"; END;
  IF pfDX <= 1 THEN shS := "0"; END;
  pfLn("The probability of none, (1 " + pfMn + " p)^N: " + shS, 74, pfBLK);
  shS := pfPr(pfDP);
  IF pfDX <= 1 THEN shS := "1, because everyone has it"; END;
  pfLn("The probability of at least one: " + shS, 87, pfBLUE);''')
# ---- help
r('// HELP: eight drawn pages.', '// HELP: nine drawn pages.')
r('pfHelp()\nBEGIN\n  LOCAL hpK;\n', 'pfHelp(hpS)\nBEGIN\n  // beta ver04: hpS is the page to open at\n  LOCAL hpK;\n')
S.t = S.t.replace('/8, tap or key = next page', '/9, tap or key = next page').replace('ProfileLab help %d' % 0, ''); 
import re as _re
S.t = _re.sub(r'(ProfileLab help \d)/8: ', r'\1/9: ', S.t)
r('  pfPgEnd("8/8, tap or key = back to the chart");\n  RETURN 0;\n', '''  hpK := pfPgEnd("8/9, tap or key = next page, Esc = back");
  IF hpK == 4 THEN RETURN 0; END;
  END;
  // ---- 9 (beta ver04) ----
  pfPage("ProfileLab help 9/9: What it does not do", pfRED, pfWHT);
  pfLn("It takes one person's whole profile, clean and complete.", 30, pfBLK);
  pfLn("A mixture of several people is a job for DNAMixLR; a stain", 43, pfBLK);
  pfLn("with alleles missing is a job for neither.", 56, pfBLK);
  pfLn("An allele that a survey did not find is in no table here.", 74, pfBLUE);
  pfLn("Laboratories give such an allele a smallest frequency; here", 87, pfBLUE);
  pfLn("you type one.", 100, pfBLUE);
  pfLn("The paternity index uses no θ and allows for no mutation,", 118, pfMAG);
  pfLn("and it compares the man with an unrelated man, not with his", 131, pfMAG);
  pfLn("brother.", 144, pfMAG);
  pfLn("Every number here is about coincidence. None of them counts", 162, pfRED);
  pfLn("a mistake in the laboratory, which may be more likely.", 175, pfRED);
  pfLn("Limits: θ 0 to 0.1; frequencies 0.0001 to 1; N to 1E10.", 193, pfGRAY);
  pfLn("ProfileLab beta ver04, December 2026. Roger D. Metcalf.", 206, pfGRAY);
  pfPgEnd("9/9, tap or key = back to the chart");
  RETURN 0;
''')
for k in range(1, 9):
    a = '  // ---- %d ----\n  pfPage("ProfileLab help %d/9' % (k, k); r(a, ('' if k == 1 else '  END;\n') + '  // ---- %d ----\n  IF hpS <= %d THEN\n  pfPage("ProfileLab help %d/9' % (k, k, k))
S.cut('  pfLn("Lucy rounds his numbers at each step', '  pfLn("(p. 331) prints about', '''  pfLn("Lucy rounds his numbers at each step, and ProfileLab rounds", 124, pfBLUE);
  pfLn("only the answer, so a few of his printed numbers differ: 60.23", 137, pfBLUE);
  pfLn("for the paternity case's PI of 60.31, for example.  For", 150, pfBLUE);
  pfLn("N = 100,000 and p = 1 in a billion, the Handbook", 163, pfBLUE);
''')
r('"Show every number", "Load an example", "Help", "Quit"}', '"Show every number", "Load an example", "Help for this page", "Help from page 1", "Quit"}')
r('  IF muI == 6 THEN pfHelp(); END;\n  IF muI == 7 THEN RETURN 0; END;', '  // the profile: page 2; paternity: 5; a database search: 7\n  IF muI == 6 THEN pfHelp(2 + 3 * (pfPg == 2) + 5 * (pfPg == 3)); END;\n  IF muI == 7 THEN pfHelp(1); END;\n  IF muI == 8 THEN RETURN 0; END;')
# ---- the opening page
r('"beta ver03", G1, 244', '"beta ver04", G1, 244')
S.cut('  TEXTOUT_P("Drag θ and watch', '  TEXTOUT_P("A teaching aid: not', '''  TEXTOUT_P("What to do: tap each bar and read how rare that pair is.", G1, 14, 115, 1, pfGRN, 292);
  TEXTOUT_P("Then drag θ, and watch the profile become less rare.", G1, 14, 128, 1, pfGRN, 292);
  TEXTOUT_P("Family shows a paternity case, and Search the matches by", G1, 14, 148, 1, pfMAG, 292);
  TEXTOUT_P("coincidence in a database.  Menu has examples and help.", G1, 14, 161, 1, pfMAG, 292);
''')
r('"Any key or tap to begin"', '"Any key or tap = start"')
# ---- the main loop
r('  LOCAL mnY, mnS, mnI, mnP;\n', '  LOCAL mnY, mnS, mnI, mnP, mnNew;\n'); r('  mnGo := 1;\n', '  mnGo := 1; mnNew := 1;\n')
r('''    pfVals();
    IF pfPg == 1 THEN pfDrawP(); END;
    IF pfPg == 2 THEN pfDrawQ(); END;
    IF pfPg == 3 THEN pfDrawD(); END;
''', '''    // beta ver04: a key or a tap without a job draws nothing
    IF mnNew == 1 THEN
      pfVals();
      IF pfPg == 1 THEN pfDrawP(); END;
      IF pfPg == 2 THEN pfDrawQ(); END;
      IF pfPg == 3 THEN pfDrawD(); END;
    END;
    mnNew := 1;
''')
r('''        pfDrain();
      ELSE
        IF mnP == 1 THEN''', '''        pfDrain();
      ELSE
        mnNew := 0;
        IF mnX >= pfXL - 8 AND mnX <= pfXR + 8 AND mnY >= pfYT AND mnY <= 180 THEN mnNew := 1; END;
        IF mnX >= 204 AND mnY >= 22 AND mnY <= 190 THEN mnNew := 1; END;
        IF mnP == 1 THEN''')
r('      IF mnK == 30 THEN mnAct := 6; END;                     // Enter = Menu\n', '      IF mnK == 30 THEN mnAct := 6; END;                     // Enter = Menu\n      IF POS({4, 30, 7, 8}, mnK) == 0 THEN mnNew := 0; END;\n      IF (mnK == 2 OR mnK == 12) AND mnP <> 2 THEN mnNew := 1; END;\n')
S.save()
META = dict(changed=[
 ('A profile that everyone has no longer stops the program.', 'One locus with the same allele twice and a frequency of 1 is allowed by the form; the search for matches then took ln(0). The search page now says "1: everyone has it".'),
 ('The form "1 in" offers the profile\'s own number,', 'up to 1E99, and OK alone changes nothing. It offered 1,000,000 for every profile rarer than 1 in 1E12, so a student who opened it to look and pressed OK changed the page from 1 in 1.86E18 to 1 in 1,000,000.'),
 ('A probability of none that is too small to hold reads "below 1E-99".', 'It read 0.'),
 ('A refusal says what to do next.', 'An allele that a table lacks: "It has 6, 8, 9, 10, 11, 12." A group that lacks one: the example Common types works with every NIST group.'),
 ('Every form comes back with what was typed,', 'after a sentence with the limits.'),
 ('The search page heads its last two numbers "The LR, in two views:"', 'and names both. They read "NRC (1996): 1/(N p)" and "Others: a little over 1/p".'),
 ('"Working ..." shows', 'while a group is changed or the 20 common types are loaded, about 4 to 5 s on a G1 by the count of steps.'),
 ('Help opens at the page on the screen', '(2, 5 or 7), and "Help from page 1" is beside it. A ninth page says what the program does not do.'),
 ('"Pater." is "Family" and "Prof. p" is "Reset p".', 'Both short forms were explained nowhere.'),
 ('The opening page says what to do first.', 'A key or a tap without a job draws nothing.')],
 fixed=[('A profile of one locus that everyone shares stopped the program', 'ln(1 - p) with p = 1 is ln(0)'),
  ('OK in the form "1 in", with nothing typed, made a very rare profile a million times more common, or worse', 'The form could not hold the number, so it offered 1,000,000')],
 steps=['The opening page: every line is whole.', 'Search: "The LR, in two views:" and the four lines under it are whole and touch nothing.', 'Menu, Load an example, Common types, 20 loci: "Working ..." shows first. Then Search, 1 in, OK without typing: p stays 1 in 1.86E18.', 'Locus, Take it out, twice; then Locus, Type its alleles: 9, 9, 1, 1. The page reads 1 in 1.000. Search: "1: everyone has it".', 'Group, Asian, from the opening case: the box says which allele is missing and how to go on, and nothing changes.', 'Family, Trio, child 7 and 9 at TPOX: the box ends "It has 6, 8, 9, 10, 11, 12.  Nothing was changed."', 'Menu, Help for this page, from the three pages: help 2, 5 and 7. Help page 9: every line is whole.'],
 choices=[('An allele that a survey did not find is refused, not given a smallest frequency', 'help page 9 says so'), ('The paternity index uses no theta and no mutation', 'help pages 5 and 9 say so'), ('Two views of the LR after a search stand side by side, with no verdict', 'help page 7 and the page of every number say who holds which')],
 limits='The books were not opened again: Lucy, Aitken and Taroni, Weir and the NRC stand as they were checked for beta ver01. The times were worked out from the number of steps, not measured.',
 book=['The keys "Pater." and "Prof. p" are "Family" and "Reset p" now.', 'Help has nine pages, not eight.', 'A picture of the search page, of the opening page or of the help needs a new capture.'],
 same='No profile probability, LR, paternity index or probability of a match changed for the same entries.')
