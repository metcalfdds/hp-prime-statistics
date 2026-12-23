"""fix_PowerViz.py: builds PowerViz beta ver04 from beta ver03 (round 126)"""
from pk import *
S = Prg('PowerViz', 3); r = S.r
S.head('''// beta ver04 (22 Dec 2026): Round 126: A FORMULA LOST ITS LAST DIGIT AT THE EDGE (Virtual Calculator, 22 Dec 2026).
//   * "Where n comes from", two means with unequal sigma and n: the line with your numbers ended in "^2/2" where it is
//     "^2/22", so a student who works it out gets 3,140 and not 285.43.  The width was measured before the thousands
//     commas went in.  It is measured with them now, by the calculator's own widths, and a line that is too wide goes on below.  When that makes more
//     than 15 lines, they stand closer, so the last ones are not lost ("trying n: n80 > 5,000" was).
//   * Power vs sample size: the curve ran through the word "formula:".  It stands under the 0.80 line now, where the
//     curve cannot be.
''')
r('''// v2.5l: a readout's text, or the same number in the scientific form
''', '''// beta ver04: a line of the formula page, with its thousands commas, in
// as many pieces as it needs to end before x = 316.  The widths are what
// TEXTOUT_P gives back on the Virtual Calculator for font 1 (22 Dec 2026)
LOCAL pv_WrapW(wfs)
BEGIN
 LOCAL wfl, wfn, wfi, wfk, wfj, wfw;
 LOCAL wfc;
 wfl := {wfs}; wfn := 57; wfk := 1;
 IF DIM(wfs) < 45 THEN wfk := 0; END;
 WHILE wfk == 1 AND wfn > 30 DO
  wfk := 0;
  FOR wfi FROM 1 TO SIZE(wfl) DO
   wfw := 8;
   FOR wfj FROM 1 TO DIM(wfl(wfi)) DO
    wfc := MID(wfl(wfi), wfj, 1);
    wfw := wfw + 6;
    IF INSTRING(" ,.();:₀₁₂²'til", wfc) > 0 THEN wfw := wfw - 3; END;
    IF INSTRING("/zr", wfc) > 0 THEN wfw := wfw - 2; END;
    IF INSTRING("√→mwMW", wfc) > 0 THEN wfw := wfw + 4; END;
   END;
   IF wfw > 316 THEN wfk := 1; END;
  END;
  IF wfk == 1 THEN wfn := wfn - 3; wfl := pv_Wrap(wfs, wfn); END;
 END;
 RETURN wfl;
END;

// v2.5l: a readout's text, or the same number in the scientific form
''')
r('''  fwt := {fln(fii)};
  IF 8+pv_TxW(fln(fii)) > 316 THEN fwt := pv_Wrap(fln(fii), 54); END;
''', '''  fwt := pv_WrapW(pv_Cm(fln(fii)));     // beta ver04: measured with the commas
''')
r(''' // up to 15 lines of the small font, 13 px apart: y 30 ... 212
 FOR fii FROM 1 TO MIN(15, SIZE(fln)) DO
  TEXTOUT_P(pv_Cm(fln(fii)),G1,8,17+13*fii,1,fcl(fii));
 END;
''', ''' // up to 15 lines of the small font, 13 px apart: y 30 ... 212;
 // beta ver04: 16 to 18 lines stand closer, 12 to 10.8 px apart
 fwj := 13;
 IF SIZE(fln) > 15 THEN fwj := MAX(10.7, 183/(SIZE(fln)-1)); END;
 FOR fii FROM 1 TO MIN(18, SIZE(fln)) DO
  TEXTOUT_P(fln(fii),G1,8,IP(fwj*(fii-1))+30,1,fcl(fii));
 END;
''')
r('''    IF x0p>PCR-100 THEN tickx:=x0p-6*DIM(lbs)-3; END;
    TEXTOUT_P(pv_Cm(lbs),G1,MAX(PCL+2,tickx),PCT+14,1,calt);
''', '''    // beta ver04: right of n80 it stands under the 0.80 line, where the
    // curve cannot be; left of n80 at the top, as before
    cmx:=ticky+3;
    IF x0p>PCR-100 THEN tickx:=x0p-6*DIM(lbs)-3; cmx:=PCT+14; END;
    TEXTOUT_P(pv_Cm(lbs),G1,MAX(PCL+2,tickx),cmx,1,calt);
''')
r('PowerViz beta ver03, December 2026', 'PowerViz beta ver04, December 2026', 2)
S.save()
