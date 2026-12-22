"""fix_FDAES.py: builds FDAES beta ver05 from beta ver04 (round 124)"""
from pk import *
S = Prg('FDAES', 4); r = S.r
S.head('''// beta ver05 (22 Dec 2026): Round 124: FOUR SMALL POINTS from the Virtual Calculator, where beta ver04 gave every
//   listed result.  No mean, SD, weight, probability or cut-point changed.
//   - A Johanson age of 17.96 was refused with "These scores give 18.0 yr ... no Johanson age below 18".  An age that
//     rounds to 18.0 is now written with two decimals.
//   - A second or third Bang and Ramm root that was refused (a wrong X, the same root twice) ended that person without
//     a word.  The program now asks: finish this person, or add another root.
//   - With one tooth the Liversidge page spoke of several ("SE if they move together").  It gives the one SE.
//   - The help said that this version had run on a PC only; it now says how FDAES is tested.
''')
r('''//   beta ver04 (round 123, 22 Dec 2026) has run on a PC runner only.
''', '''//   beta ver04 (round 123) was Checked and run there on 22 Dec 2026;
//   beta ver05 (round 124, 22 Dec 2026) has run on a PC runner only.
''')
r('''      "FDAES beta ver04 has run on a PC",
      "test harness only (beta ver01 also",
      "on the Virtual Calculator); it is",
      "not validated on casework.",
''', '''      "FDAES is tested on a PC and on HP's",
      "Virtual Calculator, never on",
      "casework: it is not validated.",
''')
r('fdPage("FDAES beta ver04", {', 'fdPage("FDAES beta ver05", {'); r('"ABOUT FDAES beta ver04"', '"ABOUT FDAES beta ver05"')
r('"These scores give " + STRING(ae,2,1) + " yr.', '"These scores give " + IFTE(ROUND(ae, 1) >= 18, fdF2(ae), STRING(ae,2,1)) + " yr.')
r('''                        "SE if independent: " + fdF2(lpR(3)) + " yr",
                        "SE if they move together: " + fdF2(lpR(4)) + " yr",
                        "Teeth in one child develop together,",
                        "so the truth is nearer the larger SE.",
                        ("P(age " + CHAR(8805) + " 18) from N(") + fdF2(lpR(2)) + ", " + fdF2(lpR(4)) + ")."});
''', '''                        IFTE(lpR(1) == 1, "SE: ", "SE if independent: ") + fdF2(lpR(3)) + " yr"});
    IF lpR(1) > 1 THEN                                 // beta ver05: one tooth has one SE
      lpL := CONCAT(lpL, {"SE if they move together: " + fdF2(lpR(4)) + " yr",
                          "Teeth in one child develop together,",
                          "so the truth is nearer the larger SE."});
    END;
    lpL := CONCAT(lpL, {("P(age " + CHAR(8805) + " 18) from N(") + fdF2(lpR(2)) + ", " + fdF2(lpR(4)) + ")."});
''')
r('''        // a cancelled menu or a refused root ends this person: the roots
        // already measured (if any) are finished below
        brgo := 0;
''', '''        // beta ver05: a cancelled menu or a refused root: with roots
        // already measured the student chooses (it ended the person
        // without a word); with none there is nothing to finish
        brMore := 0;
        IF SIZE(brAg) > 0 THEN
          CHOOSE(brMore, "This root was not added",
            "Finish with " + STRING(SIZE(brAg), 1, 0) + IFTE(SIZE(brAg) == 1, " root", " roots"),
            "Add another root");
        END;
        IF brMore <> 2 THEN brgo := 0; END;
''')
S.save()
