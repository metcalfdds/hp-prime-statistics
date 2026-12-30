"""extra_c.py: round 148, the instruction on five main pages where the first picture had none, or where a note stood in its place."""
X = {}
X['LRLab'] = [('''    TEXTOUT_P(lrNot2, G1, 6, 205, 1, lrORNG, 196);
  ELSE
    IF lrFit() == 0 THEN
''', '''    TEXTOUT_P(lrNot2, G1, 6, 205, 1, lrORNG, 196);
    // round 148: a note takes the place of the instruction, which then stands at the right
    TEXTOUT_P("Drag the red line", G1, 224, 98, 1, lrGRAY, 94);
    TEXTOUT_P("to change x.", G1, 224, 110, 1, lrGRAY, 94);
  ELSE
    IF lrFit() == 0 THEN
''')]
X['BenfordLab'] = [('''  TEXTOUT_P(bjPl(bjN, "value") + drS, G1, 6, 19, 1, bjGRAY, 308);
''', '''  drS := bjPl(bjN, "value") + drS;
  // round 148: what to tap stands here when the last line has a caution in its place
  IF (bjLow > 0 OR DIM(bjNote) > 0) AND bjTW(drS + "  Tap a bar.") <= 306 THEN drS := drS + "  Tap a bar."; END;
  TEXTOUT_P(drS, G1, 6, 19, 1, bjGRAY, 308);
''')]
X['SpatterLab'] = [('''  IF sxErr == 1 THEN TEXTOUT_P("Measuring error is on.", G1, 82, 205, 1, sxGRAY, 120); END;
''', '''  IF sxErr == 1 THEN TEXTOUT_P("Measuring error is on.", G1, 82, 205, 1, sxGRAY, 120); END;
  // round 148: what to drag, when the menu has turned nothing on
  IF sxGrav == 0 AND sxErr == 0 AND sxHide == 0 THEN TEXTOUT_P("Drag the red ring to move the source.", G1, 4, 205, 1, sxGRAY, 180); END;
''')]
X['NormExplorer'] = [('''        neHint := "Dragging " + CHAR(963) + ": outward widens, lift to snap";
      END;
''', '''        neHint := "Dragging " + CHAR(963) + ": outward widens, lift to snap";
      END;
      // round 148: with nothing else to say, the line says what the arrow keys do
      IF DIM(neHint) == 0 AND NE_CFG(2) <> 2 AND (NE_CFG(2) <> 1 OR neRefN <> 1) THEN
        neHint := "Press the left or right arrow key to move " + CHAR(956) + ", up or down to change " + CHAR(963) + ".";
      END;
''')]
X['NormExplorer'] += [('"Dragging " + CHAR(956) + ": lift to snap to a round value"', '"Lift your finger, and " + CHAR(956) + " moves to a round value."'),
                      ('"Dragging " + CHAR(963) + ": outward widens, lift to snap"', '"Drag outward to widen the curve.  Lift your finger for a round " + CHAR(963) + "."')]
X['PhotoGramLab'] = [('''G1, 212, 138, 1, hjGRAY, 106);''', '''G1, 212, 135, 1, hjGRAY, 106);'''), ('''TEXTOUT_P("Uprights: parallel", G1, 212, 151,''', '''TEXTOUT_P("Uprights: parallel", G1, 212, 146,'''),
                     ('''TEXTOUT_P("Uprights: " + hjF(hjVu, 1), G1, 212, 151,''', '''TEXTOUT_P("Uprights: " + hjF(hjVu, 1), G1, 212, 146,'''),
                     ('''  TEXTOUT_P("Arrow key: 1 pixel", G1, 212, 165, 1, hjGRAY, 106);
''', '''  TEXTOUT_P("Arrow keys move the", G1, 212, 157, 1, hjGRAY, 106);
  TEXTOUT_P("mark 1 pixel at a time.", G1, 212, 168, 1, hjGRAY, 106);
''')]
X['LRLab:note'] = 'The first example\'s note takes the place of the instruction under the chart, so "Drag the red line to change x." now stands at the right while a note is shown.'
X['BenfordLab:note'] = 'The line under the title ends with "Tap a bar." when a caution takes the place of the instruction at the bottom.'
X['SpatterLab:note'] = 'The scene had no instruction, and now says "Drag the red ring to move the source."'
X['NormExplorer:note'] = 'The Explorer had no instruction when it opened, and now has one line under its title: the left or right arrow key moves μ, up or down changes σ.'
