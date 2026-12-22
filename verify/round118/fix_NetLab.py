"""fix_NetLab.py: builds NetLab beta ver04 from beta ver03 (round 118)"""
from pk import *
import hlp
S = Prg('NetLab', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 118: THE FOUR-POINT STANDARD.  Steps said that each step multiplies the odds by its LR and
//   showed percents only, so the multiplication could not be seen; the odds stand beside each percent now.  Typed
//   numbers, or a tap, with which what is known could not happen were refused without a way out; the sentence now says
//   to use Forget, and the form comes back with what was typed.  On the page of the tables a tap beside a table no
//   longer closes the page.  Help opens at the page about the screen in sight, the opening page says what to do first,
//   and a key without a job draws nothing.
''')
# ---- Steps: the odds beside the percent
S.cut('    RECT_P(G1, 12, spY + 13, 211, spY + 21, nwGRID, nwGRID);\n', '    spPo := spO;\n', '''    // beta ver04: the bar is shorter, and the odds stand beside the percent
    RECT_P(G1, 12, spY + 13, 121, spY + 21, nwGRID, nwGRID);
    spL := ROUND(109 * spP, 0);
    IF spL >= 1 THEN RECT_P(G1, 12, spY + 13, 12 + spL, spY + 21, spC, spC); END;
    spT := nwPct(spP);
    IF spO > 0 THEN spT := spT + ", odds " + nwOddT(spO); END;
    TEXTOUT_P(spT, G1, 128, spY + 12, 1, spC, 180);
''')
# ---- what is known could not happen: the way out
r('because its probability is 0, so nothing was changed.");', 'because its probability is 0, so nothing was changed.  Tap Forget first to say that nothing is known.");')
r('  LOCAL fmM, fmOa, fmOb;\n', '  LOCAL fmM, fmOa, fmOb, fmEr, fmGo;\n')
S.cut('  IF fmU == 0 THEN\n    fmOK := INPUT(', '  nwRow := 0;\n  nwPrior(); nwWork();\n', '''  fmGo := 0;
  WHILE fmGo == 0 DO
    IF fmU == 0 THEN
      fmOK := INPUT({{fmA,[0]}}, "The table of " + nwNm(fmB), {nwSa(fmB) + ":"}, {nwHa(fmB)});
    ELSE
      fmOK := INPUT({{fmA,[0]},{fmZ,[0]}}, "The table of " + nwNm(fmB), {"If " + nwSa(fmU) + ":", "If " + nwSb(fmU) + ":"},
        {nwHa(fmB), nwHb(fmB)});
    END;
    nwAfter();
    IF fmOK <> 1 THEN RETURN 0; END;
    fmEr := "";
    IF fmA < 0 OR fmA > 1 OR fmZ < 0 OR fmZ > 1 THEN
      fmEr := "A probability must be from 0 to 1, so nothing was changed.";
    ELSE
      IF (fmA > 0 AND fmA < 1E-40) OR (fmZ > 0 AND fmZ < 1E-40) THEN
        fmEr := "A probability above 0 must be at least 1E" + nwMn + "40, because a product of four smaller probabilities could be too small for the calculator, so nothing was changed.";
      ELSE
        fmOa := nwTa; fmOb := nwTb;
        fmL := nwTa; fmL(fmB) := fmA; fmM := nwTb; fmM(fmB) := fmZ;
        nwTa := fmL; nwTb := fmM;
        fmR := nwSums(nwKn);
        IF fmR(1) <= 0 THEN
          nwTa := fmOa; nwTb := fmOb;
          fmEr := "With these numbers, what is known now could not happen, because its probability would be 0, so nothing was changed.  Use Forget on the network first, and then type them again.";
        END;
      END;
    END;
    IF DIM(fmEr) > 0 THEN nwMsg(fmEr); ELSE fmGo := 1; END;
  END;
''')
# ---- the tables: a tap beside a table keeps the page
r('    IF tbK == -1 THEN\n      tbH := 0;\n', '    IF tbK == -1 THEN\n      // beta ver04: any tap keeps the page; a key closes it\n      tbGo := 1; tbH := 0;\n')
r('IF tbH > 0 THEN nwForm(tbH); tbGo := 1; END;', 'IF tbH > 0 THEN nwForm(tbH); END;')
r('"Tap a table to change it, key = back"', '"Tap a table to change it; any key = back"')
# ---- help
i = S.t.index('// ---- the help, 10 pages, laid out'); j = S.t.index('// ---- a row of Table 13.8: the DNA network'); pg = hlp.split(S.t[i:j], 'nwPgEnd'); assert len(pg) == 10
def e(k, a, b): assert pg[k].count(a) == 1, (k, a); pg[k] = pg[k].replace(a, b)
e(10, 'help 10/10: Sources', 'help 10/10: Limits and sources')
e(10, 'A teaching aid, not validated for forensic or legal use.", 193, nwRED', 'Each box has two states, and real cases have more.  Not", 193, nwRED);\n  nwLn("validated for forensic, clinical or legal use.", 206, nwRED')
S.t = S.t[:i] + hlp.join(pg, 'nw', 'nwPgEnd') + S.t[j:]
r('  IF muI == 7 THEN nwHelp(); END;', '  IF muI == 7 THEN nwHelp(1); END;')
r('      IF mnAct == 5 THEN nwHelp(); END;', '''      // beta ver04: the DNA match, odds and the LR once something is
      // known, or the first page
      IF mnAct == 5 THEN nwHelp(IFTE(SIZE(nwOrd) > 0, 4, IFTE(nwNt == 2, 7, 1))); END;''')
# ---- the opening page and the main loop
r('"beta ver03", G1', '"beta ver04", G1'); r('"Any key or tap to begin"', '"Any key or tap = start"')
r('another.  Tap what is known, and every box works out its", G1, 14, 82, 1, nwBLK, 292);\n  TEXTOUT_P("probabilities again.", G1, 14, 95, 1, nwBLK, 292);', 'another.  Say what is known, and every box is worked out again.", G1, 14, 82, 1, nwBLK, 292);\n  TEXTOUT_P("What to do: under Eye witness says, tap blue.", G1, 14, 95, 1, nwBLUE, 292);')
r('  LOCAL mnY, mnS, mnB, mnN;\n', '  LOCAL mnY, mnS, mnB, mnN, mnNew;\n'); r('  nwWelcome();\n  mnGo := 1;\n', '  nwWelcome();\n  mnGo := 1; mnNew := 1;\n')
r('    nwVals();\n    nwDraw();\n    nwNote := ""; nwNot2 := "";        // a note lasts one frame\n', '    // beta ver04: drawn when something changed; a note lasts one frame\n    IF mnNew == 1 THEN nwVals(); nwDraw(); nwNote := ""; nwNot2 := ""; END;\n    mnNew := 0;\n')
r('        nwTap(mnX, mnY);\n', '        nwTap(mnX, mnY); mnNew := 1;\n'); r('      IF mnK == 7 THEN                                     // Left', '      IF mnK == 7 OR mnK == 8 OR mnK == 2 OR mnK == 12 THEN mnNew := 1; END;\n      IF mnK == 7 THEN                                     // Left'); r('    IF mnAct > 0 THEN\n      IF mnAct == 1 THEN\n        nwForget', '    IF mnAct > 0 THEN\n      mnNew := 1;\n      IF mnAct == 1 THEN\n        nwForget')
S.save()
META = dict(changed=[
 ('Steps shows the odds beside each percent.', 'It said "Each step multiplies the odds by its LR" and showed "LR 3.5", 38.0% and 68.2%, and 38.0% times 3.5 is not 68.2%. It now reads "38.0%, odds 1 to 1.6316" and "68.2%, odds 2.1452 to 1".'),
 ('A refusal that rests on what is known says the way out:', 'Forget. The form of a table comes back with the numbers that were typed; they were lost.'),
 ('On the page of the tables a tap beside a table keeps the page.', 'The line at the bottom says "Tap a table to type its numbers", and a tap on that line closed the page. Any key closes it.'),
 ('Help opens at the page about the screen in sight:', 'page 1 at the start, page 7 on the DNA match, page 4 (odds and the LR) once something is known; the left key goes back.'),
 ('The opening page says what to do first,', 'and a key without a job draws nothing. Help page 10 names the limits.')],
 fixed=[('Steps spoke of odds and showed none', 'The page was written with percents, and the sentence came from the help'),
  ('A tap beside a table closed the page', 'Only a tap on a table kept it open')],
 steps=['The opening page: every line is whole.', 'Tap blue under Eye witness says, then blue under Paint flake; Steps: "38.0%, odds 1 to 1.6316", "68.2%, odds 2.1452 to 1", "95.1%, odds 19.306 to 1", each whole and clear of its bar.', 'Tables, tap the bottom line: the page stays. Tap the witness, type 1 and 1: refused with the word Forget, and the form comes back with 1 and 1.', 'Menu, A row of Table 13.8, the first; Steps: the odds "2E9"-size texts are whole.', 'Help with nothing known: page 1; with something known: page 4; page 10 is whole.'],
 choices=[('Two states for each box', 'help pages 1 and 10 say so'), ('A probability above 0 is at least 1E-40', 'the refusal says why')],
 limits='The two books were not opened again; their numbers were taken from the record of round 38.',
 book=['A picture of Steps, of the opening page or of help needs a new capture. No number changed.'],
 same='No probability, no LR and no odds is worked out in another way.')
