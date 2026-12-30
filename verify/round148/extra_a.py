"""extra_a.py: round 148, where code changed with the words, each with its reason."""
X = {}
# TippettLab: "Tap LR = to type an LR" pointed at a red number that did not look like something to tap. A button says it.
X['TippettLab'] = [
 ('''  BLIT_P(G0, 0, 0, G1);
  IF tpBar == 1 THEN d1S := "Curves"; ELSE d1S := "Bars"; END;''',
  '''  tpTypeB();
  BLIT_P(G0, 0, 0, G1);
  IF tpBar == 1 THEN d1S := "Curves"; ELSE d1S := "Bars"; END;'''),
 ('''"its cost.  Drag the red line to move it.");
  BLIT_P(G0, 0, 0, G1);''', '''"its cost.  Drag the red line to move it.");
  tpTypeB();
  BLIT_P(G0, 0, 0, G1);'''),
 ('''// The two lines of hints under the chart, or the note of one frame.
''', '''// The button that opens the form for an LR (beta ver08).
tpTypeB()
BEGIN
  RECT_P(G1, 206, 193, 313, 213, tpBLUE, tpLBLU);
  TEXTOUT_P("Type an LR", G1, 206 + IP((108 - tpTW("Type an LR")) / 2), 198, 1, tpBLUE, 104);
END;

// The two lines of hints under the chart, or the note of one frame.
'''),
 ('''IF mnX >= 204 AND mnY >= 24 AND mnY <= 50 THEN tpFormL(); mnNew := 1; END;''',
  '''IF mnX >= 204 AND (mnY >= 24 AND mnY <= 50 OR mnY >= 191) THEN tpFormL(); mnNew := 1; END;'''),
 ('''flH := "An LR from " + tpEnd(tpX0) + " to " + tpEnd(tpX1);''', '''flH := "Type an LR from " + tpEnd(tpX0) + " to " + tpEnd(tpX1);'''),
 ('''INPUT({{flV,[0]}}, "The red line", {"LR:"}, {flH})''', '''INPUT({{flV,[0]}}, "An LR for the red line", {"LR:"}, {flH})'''),
 # the Math Lab TwinPrimeLab_Claude has routines of these two names (TPFrHelp and TPFrNote), and the Prime does not tell capitals from small letters
 ('// tpFrNote: a page', '// tpLrFrNote: a page'), ('\ntpFrNote(ntT, ntL, ntF)\n', '\ntpLrFrNote(ntT, ntL, ntF)\n'), ('RETURN tpFrNote(', 'RETURN tpLrFrNote('),
 ('// tpFrHelp: the first', '// tpLrFrHelp: the first'), ('\ntpFrHelp()\n', '\ntpLrFrHelp()\n'), ('IF tpFrHelp() == 4', 'IF tpLrFrHelp() == 4'),
]
X['TippettLab:note'] = 'A button, Type an LR, stands under the numbers of both charts; a tap on it opens the form that a tap on LR = opened, which still works. The routines tpFrHelp and tpFrNote are now tpLrFrHelp and tpLrFrNote, because the Math Lab TwinPrimeLab_Claude has routines of the old names.  '
