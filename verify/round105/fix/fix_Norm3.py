"""fix_Norm3.py -- round 105: programs/Norm3_beta_ver03.txt from beta ver02, by exact replacements."""
from r105 import B
b = B('programs/Norm3_beta_ver02.txt', 'programs/Norm3_beta_ver03.txt')
b.r('// NORM3 - beta ver02\n', '// NORM3 - beta ver03\n')
b.r('// beta ver02 (20 Dec 2026): Round 99:', '''// beta ver03 (22 Dec 2026): Round 105: x₀, z AND THE PROBABILITY AGREE.  x₀ was always written with two decimals,
//   whatever σ is, so Norm3(3.1, 0.02, 3.115) said "x₀ = 3.12, z = 0.75" and "P(X ≤ 3.12) = 0.7734", and P(X ≤ 3.12)
//   is 0.8413.  x₀ and z now have as many decimals as the four decimals of the probability need (new n3_Dc: from
//   σ for x₀, four for z), with no zeros added after the second: "x₀ = 3.115, z = 0.75"; a round x₀ reads as
//   before.  The title's μ and σ keep three decimals (decision D14 is still open).  One press of σ− or σ+ takes
//   about 4.7 seconds on a G1 instead of 7: while σ moves, every second column is worked out and drawn, and the last picture
//   is worked out in full.  A key that has no use here draws nothing again.  "Ent = menu" stands beside the two
//   areas, because no other place on the picture named the menu that has the help.  "0 = re-center" is now "0 = fit
//   window", because 0 sets the width of the window as well.  verify/round105/test/test_Norm3.py is the check.
// beta ver02 (20 Dec 2026): Round 99:''')
# 1. decimals of x0 and z
b.r('''// ---- a value in a slot the text already names (v2.4b) ----''', '''// ---- how many decimals x₀ or z needs beside its probability (beta ver03) ----
// The probability has four decimals.  It moves by less than one of its last
// digit when x₀ is within 0.00005 σ, so x₀ gets 4 - FLOOR(LOG(σ)) decimals
// (at least 2, at most 12), and z, whose own σ is 1, gets 4.  Zeros at the
// end are not wanted after the second decimal: 1.0000 reads 1.00.
n3_Dc(dcV, dcS)
BEGIN
  LOCAL dcD;
  dcD := MAX(2, MIN(12, 4 - FLOOR(LOG(dcS))));
  WHILE dcD > 2 AND ROUND(dcV, dcD - 1) == ROUND(dcV, dcD) DO dcD := dcD - 1; END;
  RETURN dcD;
END;

// ---- a value in a slot the text already names (v2.4b) ----''')
b.r('''" x₀"+n3_Eq(n3_Cm(n3_Fx(n3X0,2)))+
                ", z"+n3_Eq(n3_Cm(n3_Fx(zz,2)))''', '''" x₀"+n3_Eq(n3_Cm(n3_Fx(n3X0,n3_Dc(n3X0,sd))))+
                ", z"+n3_Eq(n3_Cm(n3_Fx(zz,n3_Dc(zz,1))))''')
b.r('''TEXTOUT_P("x₀"+n3_Eq(n3_Cm(n3_Fx(n3X0,2)))+", z"+n3_Eq(n3_Cm(n3_Fx(zz,2)))+''',
    '''TEXTOUT_P("x₀"+n3_Eq(n3_Cm(n3_Fx(n3X0,n3_Dc(n3X0,sd))))+", z"+n3_Eq(n3_Cm(n3_Fx(zz,n3_Dc(zz,1))))+''')
b.r('n3XS := n3_Cm(n3_Fx(n3X0,2)); n3XT := "";', 'n3XS := n3_Cm(n3_Fx(n3X0,n3_Dc(n3X0,sd))); n3XT := "";')
# 2. sigma animation: every second column while sigma moves
b.r('  LOCAL n3TL,n3TR,n3Tt;\n', '  LOCAL n3TL,n3TR,n3Tt,n3St;\n')
b.r('''    // frame (n3Anim = 1) refits the y-scale to the new peak.
    IF n3Anim > 0 THEN
      IF n3Anim > 1 THEN
        sd := n3SdB + (n3SdA - n3SdB)*(n3Anim - 2)/4;
        n3Re := 1;
      ELSE
        n3YFit := 1;
      END;''', '''    // frame (n3Anim = 1) refits the y-scale to the new peak.
    // beta ver03: while σ moves, every second column is worked out and
    // drawn (n3St = 2); the last frame works out all of them.
    n3St := 1;
    IF n3Anim > 0 THEN
      IF n3Anim > 1 THEN
        sd := n3SdB + (n3SdA - n3SdB)*(n3Anim - 2)/4;
        n3St := 2;
      ELSE
        n3YFit := 1;
      END;
      n3Re := 1;''')
b.r('''      FOR n3I FROM 1 TO N DO
        n3Pdf(n3I) :=''', '''      FOR n3I FROM n3St TO N STEP n3St DO
        n3Pdf(n3I) :=''')
b.r('''      FOR n3I FROM 1 TO N DO
        n3Cdf(n3I) :=''', '''      FOR n3I FROM n3St TO N STEP n3St DO
        n3Cdf(n3I) :=''')
b.r('''    FOR n3I FROM 1 TO N DO
      pxx := LFT + n3I;''', '''    FOR n3I FROM n3St TO N STEP n3St DO
      pxx := LFT + n3I;''')
b.r('''        LINE_P(G1, pxx, BOT, pxx, pyy, cSh);''', '''        RECT_P(G1, pxx-n3St+1, MAX(pyy, ppy*(n3St-1)), pxx, BOT, cSh);''')
b.r('''        LINE_P(G1, pxx, BOT, pxx, pyy, cCp);''', '''        RECT_P(G1, pxx-n3St+1, MAX(pyy, ppy*(n3St-1)), pxx, BOT, cCp);''')
b.r('''    ppx := -1;
    FOR''', '''    ppx := -1; ppy := BOT;
    FOR''')
b.r('''      FOR n3I FROM 1 TO N DO
        n3J := n3I - n3Sh;''', '''      FOR n3I FROM n3St TO N STEP n3St DO
        n3J := n3I - n3Sh;''')
b.r('LINE_P(G1, pxx-1, lastcy, pxx, cy, cTx)', 'LINE_P(G1, pxx-n3St, lastcy, pxx, cy, cTx)')
# 3. a key with no use here
b.r('''        IF kk > -1 THEN n3Ev := 3; END;
      UNTIL n3Ev > 0;''', '''        // beta ver03: a key with no use here (not one of the nine of the
        // list below) does not leave the loop, so nothing is drawn again;
        // while something is held, any key still ends the hold
        IF kk > -1 AND (n3Drag > 0 OR POS({7, 8, 12, 2, 4, 45, 50, 42, 30}, kk) > 0) THEN n3Ev := 3; END;
      UNTIL n3Ev > 0;''')
# 4. the menu is named on the picture
b.r('''    BLIT_P(G0, 0, 0, G1);             // one flicker-free page flip''', '''    TEXTOUT_P("Ent = menu", G1, 266, 23, 1, cGy);   // beta ver03: Help is in that menu

    BLIT_P(G0, 0, 0, G1);             // one flicker-free page flip''')
# 5. what 0 does
b.r('TEXTOUT_P("0 = re-center", G1, 236, 1, 1, cOrg);', 'TEXTOUT_P("0 = fit window", G1, 236, 1, 1, cOrg);')
b.r('+/- = x₀, 0 = re-center, Ent = menu,", G1', '+/- = x₀, 0 = fit window, Ent = menu,", G1')
b.r('"Re-center the window", "Quit"});', '"Fit the window to the bell", "Quit"});')
b.write()
