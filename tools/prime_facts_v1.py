#!/usr/bin/env python3
"""prime_facts_v1.py -- what the Prime does that the harness (ppl_run_v3e.py) does not model yet, added to it by a
patch.  Roger Metcalf & Claude, 1 Nov 2026.

WHY.  The harness is a PC model of the calculator.  When the Virtual Calculator shows a behaviour the harness gets
wrong, the verify scripts and the monkey test must see it at once, before the harness's next version absorbs it.
This module holds those facts, each with where and when it was seen, and applies them to the harness class.

THE FACTS (Virtual Calculator 2.4.2, build 2026-09-09, Rogers-HP, typed in Home, 1 Nov 2026):
  1. STRING(x, 2, d) is "Error: Invalid input" for d of 13 or more, whatever x:
       STRING(2*10^(-44), 2, 44), STRING(5*10^(-13), 2, 13) and STRING(0.5, 2, 13) all gave "Invalid input";
       STRING(5*10^(-12), 2, 12) gave "0.000000000005" and STRING(5*10^(-12), 2, 11) gave "5.00000000000ᴇ-12"
       (scientific, as the harness already models for x below 10^-d).
     The harness printed any number of decimals.  SampDist v2.3d stopped with "Error: Invalid input" at
     sigma = 1E12 (its density labels took d = 13), on the same calculator the same evening.
     Only mode 2 (fixed) was tried for this; the other modes are not patched for it.
  2. STRING(x, 3, d), scientific, writes the calculator's small capital E: STRING(4*10^8, 3, 1) = "4.0ᴇ8",
     STRING(0.00015, 3, 1) = "1.5ᴇ-4", STRING(150000000, 3, 1) = "1.5ᴇ8" (and STRING(0.00015, 2, 1) = "1.5ᴇ-4", as
     the harness already writes it).  The harness wrote a plain "E" in mode 3.  The exponent's minus sign was not
     read from the screen; it is written as the harness writes mode 2's (Home's minus with home_minus=True,
     CASProbe beta 1c T43b, 17 Oct 2026).

  3. RANDSEED(value) seeds the random numbers (HP Prime User Guide, 2018 edition, Probability - Random:
     "RANDSEED(value)"; the edition bundled with the Virtual Calculator 2.4.2).  Added 4 Nov 2026: the harness
     stopped on it as "not covered", so the monkey test could not see past BurrLab's and ResampLab's seed field.
     Modelled as seeding the harness's own generator; it returns 0.  (This file keeps its name, v1: the verify
     scripts and the monkey import it by name, Lessons Learned s14 rule 7.)

  4. A CHOOSE title shows 31 characters and no more (Virtual Calculator 2.4.2, build 2026-09-09, under Wine in the
     cloud workspace, 15 Nov 2026).  AnovaLab beta 1i's "Dunnett d crit: about 14-41 s on a G1", 37 characters, stood
     in the box's title bar as "Dunnett d crit: about 14-41 s o"; "Dunnett: about 37-112 s on a G1", 31 characters,
     stood whole; and the box of the cut title was the narrower of the two, so the limit is a count of characters and
     not a width.  The harness keeps every title whole.  Modelled as a record, not an error: every title longer than
     31 characters that a program shows goes into the list Harness.cut_titles as (title, the 31 characters shown, the
     routine, the program's file name), and every title shown into the dictionary Harness.shown_titles (file name ->
     set of titles), for a verify script or the monkey to read.  (Items are a separate matter: a menu item is cut at
     the box's width, about 30 characters; CLAUDE.md.)

  5. STRING writes the decimal mark that Home's Digit Grouping sets (Virtual Calculator 2.4.2, build 2026-09-09, under
     Wine in the cloud workspace, 22 Nov 2026).  With Digit Grouping 123.456,789, STRING(1234.5678) typed in Home gave
     "1234,5678", and a running program's numbers came out the same way, pragma line or not: Norm3 showed
     P(X <= x0) = 0,9,772 for 0.9772 and StatDist v2.7n showed 0,758,036 for 0.758036, because the fleet's comma
     routine takes a run of four or more digits that no period stands before for a whole number.  An INPUT form took
     and showed 1.234,5.  NOT PATCHED: the harness has no Home setting for the mark and always writes a period, so a
     verify script or the monkey says nothing about a calculator set to a comma.  (Lessons Learned v7zy.)

  6. A program reads and assigns Home's settings (the same calculator, 22 Nov 2026; diagnostics/SetProbe_beta1.txt,
     SetOdd_beta1.txt, SetBook_beta1.txt): HSeparator, HAngle, HFormat, HDigits and Entry.  A change acts at once
     (HAngle:=1 made SIN(90) 1; HFormat:=1 with HDigits:=2 made STRING(0.046) "0.05") and stays after the program ends
     unless the program puts it back.  The book's settings are all code 0.  MODELLED IN PART (6 Dec 2026, round 62):
     a new harness holds HSeparator, HFormat and Entry as 0, the book's settings, and HDigits as 4, a stand-in (the
     Prime's own start is not recorded), so that a program may read them, as FinanceLab beta ver04 reads HDigits to put
     it back after a form shown in Fixed 6; what they do to STRING and to a form is NOT PATCHED.

  7. The current app's own Angle Measure, when it is not System, is the unit of SIN, ASIN and the rest, in Home and in a
     running program, whatever HAngle says (the same calculator, 23 Nov 2026, round 19; verify/round19/vc_record.txt).
     With the Solve app current and its Symbolic Setup's Angle Measure at Degrees, Home Settings read "Angle Measure:
     See Symbolic Setup" with no choice, ASIN(1) in Home gave 90 before and after HAngle:=0, and PowerViz v2.5u, which
     sets HAngle := 0 at its start and converted ASIN's answer by HAngle, showed Cohen's h = 11.54 for p0 0.5 and p1 0.6
     (0.2014 is right); the setting stayed through Calculator > Exit and a new start.  MODELLED as an attribute,
     Harness.app_angle: None (the default, an app at System: the harness as before) or 'rad', 'deg' or 'grad', which
     then decides the unit and HAngle does not.  Set it on a harness to test a program against an app set to Degrees.

  8. ROUND rounds the decimal number the calculator holds, and a tie away from zero (the same calculator, 28 Nov 2026,
     round 21; diagnostics/RoundProbe_beta1a.txt, run in the cloud workspace's Virtual Calculator 2.4.2): 162.45/10 is
     16.245 and ROUND(162.45/10, 2) is 16.25; ROUND(16.245, 2) 16.25, ROUND(-16.245, 2) -16.25, ROUND(0.125, 2) 0.13,
     ROUND(2.5, 0) 3, ROUND(3.5, 0) 4, ROUND(-2.5, 0) -3 and ROUND(16.245, -4) 16.25.  The harness's binary floats hold
     162.45/10 as 16.244999999999997, and its ROUND gave 16.24: TTestLab beta 1n's one-sample step 4 showed SE =
     162.45/root 100 = 16.24, where a student and the calculator give 16.25.  The calculator also held more digits than
     it shows: (1 + 1E-15) - 1 gave 1E-15, and ROUND((0.0078125 + 123101)^2, 0) gave 15153858124 where STRING showed
     15153858124.5.  MODELLED: ROUND takes its argument as the decimal of 15 significant digits nearest the harness's
     float (the binary error lies below that) and rounds it half away from zero, to n decimals or, for n < 0, to -n
     significant digits; a list or anything else not a real goes to the harness's own ROUND as before.  NOT
     MODELLED: the rest of the harness's arithmetic stays binary, so (1 + 1E-12) - 1 is 1.00008890058E-12 there.
     And a negative value that rounds to zero is 0, with no sign (typed in Home, round 2; Lessons Learned v7zze s3:
     STRING(ROUND(-0.004, 2), 2, 2) is "0.00", not "-0.00").  Added 29 Nov 2026, round 27, when SampleLab's
     difference in prior convictions, -0.0046, printed as "-0.00" in the harness: Python's ROUND gives a negative
     zero, which STRING writes with its sign.  MODELLED: ROUND's zero is always 0.

  9. A list holds at most 10,000 elements (the same calculator, 29 Nov 2026, round 27; diagnostics/RandProbe_beta1a.txt,
     verify/round27/vc/randprobe_beta1a_vc.png): MAKELIST of 10,000 elements gave a list of 10,000, and of 10,001,
     12,000, 16,000 and 20,000 an error (caught by IFERR, so its words were not read); D9, a list of the Statistics
     1Var app, took 10,000 values.  The harness made lists of any length.  MODELLED: MAKELIST and CONCAT raise when
     the list they would make holds more than 10,000 elements.  NOT MODELLED: a list grown past 10,000 one element
     at a time, by assigning to the element after its last.
 10. The calculator's random numbers are HP's own, and the harness's are Python's (the same probe): RANDSEED(3.14)
     and then RANDOM(5) gave 3.34681220106, the value of HP's Command tree; RANDSEED(1) and then RANDOM gave
     0.731362440213, twice; RANDINT(1, 6) drew 1 to 6 and nothing else in 6,000 draws (1,033, 991, 993, 988, 984 and
     1,011); RANDOM's 10,000 draws lay from 0.000189 to 0.999939.  NOT PATCHED: the harness keeps Python's generator,
     so a seeded run in the harness and on the calculator give different numbers; a tour reads the numbers a page
     works from off its own screen.  RANDINT(n, a, b), RANDOM(a), RANDNORM and randperm are not in the harness.
 11. TEXTOUT_P's width argument (after the colour) must be a whole number of 0 or more (the same calculator, 29 Nov
     2026, round 28; diagnostics/TextOutProbe_beta1.txt, each call inside IFERR, verify/round28/textoutprobe_vc.png):
     a width of 100.5 and a width of -5 were "Invalid input"; a width of 0, an empty text, an x of 10.5 and an x of
     330 were not.  DescribeLab beta ver01's first file stopped so on its first table, whose right-aligned cells took
     the width 320 - (x - a text's width estimated in steps of 0.5), where the harness drew it.  MODELLED: TEXTOUT_P
     raises for a width argument that is not a whole number of 0 or more.
 12. A MSGBOX wraps its words itself and shows five lines; a sixth is lost without a mark (the same calculator, 29 Nov
     2026, round 28; verify/round28/vc_boxes.py over the 24 boxes of DescribeLab's two tours).  A long text is set in
     the 14-pixel font, words wrapped at a space at 225 to 228 pixels by the third column of
     verify/round11/glyph_widths_vc.json (225 since round 29, when AgreeLab's note on ICC(2,1) showed a line of 225
     whole; round 28 had seen 223); DescribeLab's refusal "... it then starts above 45.142857 and at 50.142857
     at most." took six lines and the calculator showed five, without "most.".  The harness kept a box's text whole,
     and MsgBox.over_five counted its line breaks only, so no check saw it.  MODELLED: MsgBox.over_five counts the
     lines tools/msgbox_fit_v1.py sets the text in (225 pixels a line, the widest seen whole), and MsgBox.shown gives
     those lines.
 13. A name spelled exactly alike as a variable of the file (a file-level LOCAL or EXPORT) and as a routine of the
     file is "Error: Syntax Error" at Check (the same calculator, 30 Nov 2026, round 36): TippettLab beta ver01's
     first file declared LOCAL tpCm, its Cllr min, beside the routine tpCm(cmS) that writes commas, and the editor
     stood at that routine, tpCm(cmS), when Check stopped (verify/round36/vc_record.txt).  The same letters in
     another case are not an error: ChiTable's variable csGRID beside its routine csGrid, ErrorRate's erlCM beside
     erlCm, GaltonBoard's gbFOOT and TestChooser's tcHATCH all pass Check, and ChiTable has run on a G1 and a G2.
     The harness ran TippettLab's first file, and the gate passed it; tools/case_scan_v3.py --strict reports it
     (SAME-NAME), and was not run before the first Check.  MODELLED: the harness refuses to load a file in which a
     variable of the file and a routine are spelled exactly alike, with their names.
 14. LNP1(x) is ln(1 + x) and EXPM1(x) is e^x - 1, each keeping its digits where 1 + x would round x away: hp-prime-kit
     read LNP1(0.5) = 0.405465108108 and EXPM1(0.5) = 0.6487212707 on the Virtual Calculator 2.4, build 2025-09-15
     (its docs/commands/results.tsv, 13 Sep 2026).  The harness had neither command, so FinanceLab beta ver01's
     time-value routines (6 Dec 2026, round 56), which use them to keep 12 digits at small rates, could not run.
     Read again by our own probe, diagnostics/FinProbe_beta1.txt, on the Virtual Calculator 2.4.2, build 2026-09-09
     (6 Dec 2026): LNP1(0.5) = 0.405465108108, EXPM1(0.5) = 0.6487212707, LNP1(1E-10) = 9.9999999995E-11,
     EXPM1(1E-10) = 1.00000000005E-10, LNP1(-0.999) = -6.90775527898, EXPM1(-30) = -1 (verify/round56/vc_record_FinanceLab.txt).
     MODELLED: LNP1 and EXPM1 are Python's math.log1p and math.expm1 (an argument of -1 or less for LNP1 raises).
 16. ARITHMETIC ON LISTS IS ELEMENT BY ELEMENT.  diagnostics/ListMath_beta1.txt on the Virtual Calculator 2.4.2, build
     2026-09-09 (9 Dec 2026, 14:54; verify/round78/vc_listmath.png), with A = {1,2,3} and B = {10,20,30}, in a compiled
     program: A+B = {11,22,33}; A-B = {-9,-18,-27}; 2*A = {2,4,6}; A*2.5 = {2.5,5,7.5}; A*B = {10,40,90}; B/4 =
     {2.5,5,7.5}; B/A = {10,10,10}; 28-A = {27,26,25}; A+0.5 = {1.5,2.5,3.5}; -A = {-1,-2,-3}; A*(28-B)-A = {17,14,-9};
     A+0.005*(10*(B-A)) = {1.45,2.9,4.35}; (A*A+B*B)^0.5 = {10.0498756211, 20.0997512422, ...}; A+{1,2} and A*{1,2}
     are errors.  The kit's interpreter joined two lists at "+" and refused the rest.
     MODELLED: +, -, *, / and ^ between two flat lists of numbers of the same length, or between such a list and a
     number, element by element; two lists of different lengths raise.  A minus sign before a list is still refused by
     the harness (write (0 - A), or put the sign on a number).

 17. DIM OF A LIST IS NOT ITS LENGTH, AND MOD IS WRITTEN BETWEEN ITS NUMBERS.  On the Virtual Calculator 2.4.2, build
     2026-09-09, in small programs of our own (9 Dec 2026, while we read a printed manual of the Prime,
     verify/round80/README.md): DIM({5,12,8,3,17}) gave
     {1,1,1,1,1}, where SIZE gives 5 (DIM of a string is its length, as the fleet uses it); MOD(17,5) is "Syntax Error"
     at Check and an error when run, where 17 MOD 5 gives 2; L1(0) is the last element of a list, as the harness has
     it; and 1/3 + 1/4 inside a program is 0.583333333333, a decimal, as the harness has it.
     MODELLED: DIM of a flat list of numbers gives a list of 1s of the same length; DIM of anything else is the
     kit's; MOD( ... ) as a function raises "Syntax Error".
 18. "!=" IS A FACTORIAL AND A TEST, NOT "NOT EQUAL".  Same calculator and day: 3 != 4 gave 0 and 3 != 6 gave 1, because
     the Prime reads "3 !" as 3 factorial and then "= 4" as a test, and a program with != passes Check.  The harness
     reads != as "not equal" (Lessons Learned s14).  MODELLED: a file whose PPL code (outside strings, comments and
     #PYTHON blocks) holds != is refused at load as not covered, so that a verify script or the monkey sees it; write
     <> for "not equal".  (FOR i FROM 10 TO 1 STEP -1 makes no passes on the calculator, and none in the harness
      either, so nothing is patched for it: count down with DOWNTO.)
 19. BINOMIAL_CDF IS WRONG, WITH NO ERROR, WHEN n IS VERY LARGE.  The Virtual Calculator 2.4.2, revision 15751, build
     2026-09-09 (22 Dec 2026; diagnostics/HHCProbe_beta1.txt and 18 more values asked for in Home; the whole table is in
     diagnostics/HHCProbe_beta1_NOTES.md, and verify/hhcprobe/check_hhcprobe_v1.py works out the exact values in 40
     digits).  With p = 0.5 and k at or next to n/2: n = 200,000 gave 0.500892048023 (exact 0.500892060943); 1,000,000
     gave 0.500388553668 (0.500398942181); 5,000,000 gave 0.494222839012 (0.500178412403); 9,999,999 gave
     0.473181293467 (0.500252313246).  The error is smaller when p is farther from 0.5: at n = 9,999,999 and p = 0.001,
     k = 10,000 gave 0.502664285983 (0.502663572938).  BINOMIAL, the chance of exactly k, kept about 6 digits at
     n = 9,999,998, and did not overflow at (1900, 0.37, 712), where a forum post of October 2025 has "Numerical
     overflow".  The harness gives SciPy's value, which is right at any n.
     MODELLED: BINOMIAL_CDF is refused as not covered when n is above 200,000 and n p (1 - p) is above 50,000 (its value
     at n = 200,000 and p = 0.5), so that a verify script or the monkey sees a program that goes there.  A larger n with p
     close to 0 or 1 is let through, because the calculator is right there: StatDist's negative binomial takes n to
     1,105,839 with a success chance of 0.001 or 0.999, and 12 questions of that kind (n from 250,000) differed from the
     exact values by at most 2.2E-8 (verify/hhcprobe/check_statdist_binomial_v1.py, 22 Dec 2026, night).
     (The form with four arguments was not tried at a large n; the same rule is used for it.)
 20. COMB GIVES 9.99999999999E499, WITH NO ERROR, WHEN THE TRUE NUMBER IS TOO LARGE.  Same calculator and day:
     COMB(1700, 850), which is about 1.09E510, gave 9.99999999999E499, the Prime's largest number.  (An overflowing power
     gives infinity, and 999! gives "Numerical overflow": Lessons Learned s3 and s5.)  The harness's own limit is written
     9.99999999999e499, which is infinity in a double, so it took COMB(1700, 850) for a number that fits the Prime.
     MODELLED: such a COMB is still refused as not covered, because a double cannot hold 9.99999999999E499, and the
     message now says what the Prime does.  PERM was not tried.
 21. RANDSEED TAKES 0.3 AND 0.7 FOR THE SAME SEED.  Same calculator and day: RANDOM gave 0.430520770198 after each of them,
     and 0.731362440213 after RANDSEED(1), as in fact 10.  A forum post of January 2025 says that every seed below 1 is
     alike; only these two were tried.  MODELLED: every seed between 0 and 1 is one seed in the harness (0 itself is kept
     apart: it was not tried).  Use a whole number of 1 or more.
 22. FORMS OF FOUR COMMANDS THAT THE HARNESS DOES NOT HAVE.  Same calculator and day.  INSTRING takes a third argument, the
     place to start, and a fourth, which occurrence to find: INSTRING("abcabc", "b", 3) and INSTRING("abcabc", "b", 1, 2)
     are both 5.  LEFT("abcdef", -2) is "abcdef".  HP's release notes give both as new in 2.4.2, so a program that uses
     them would not run the same on an older calculator, and ours do not use them.  TYPE(1/3, 1), inside EXPR, is 0.2, the
     value for an exact fraction.  VERSION(1) is 15751, the software revision, and VERSION(2) is "Emu" on the Virtual
     Calculator; neither was tried on a G1 or a G2.
     NOT PATCHED: the harness stops on INSTRING with more than two arguments, on LEFT with a negative length and on
     VERSION, which is what we want it to do.  MODELLED: it answered 0 to TYPE(1/3, 1), leaving out the second argument;
     TYPE with two arguments is now refused as not covered.
 23. ASKED ON THE SAME DAY, AND ALREADY RIGHT IN THE HARNESS OR ONLY RECORDED.  STUDENT_CDF gave all of 8 large values of t
     right, from (5, -50) = 3.0238788133E-8 to (5, -1000000) = 9.49016724545E-30, each in under a millisecond, so it does
     not stall there.  EXPR of 2 and pi written with no * between them is an error (the harness stops on it too).  A
     MSGBOX showed 200 characters in five lines, so the limit is the lines (fact 12) and not a count of characters.
     LOCAL red and LOCAL table pass Check and hold their values.
 24. ROUND AND TRUNCATE TAKE AT MOST 12 DECIMALS.  Same calculator, 25 Dec 2026 (diagnostics/RoundLimit_beta1.txt):
     ROUND(x, d) with d of 13, 14, 15 or 16 is "Invalid input" for x = 1E-30, 1234.5678 and 0 alike, and so is d of -13 to
     -16; d of 9 to 12 and of -9 to -12 is taken.  TRUNCATE(1234.5678, d) stops at 13 too (its negative d was not tried).
     JuryLab beta ver01 kept 2 significant digits of a probability p with ROUND(p, 1 - FLOOR(LOG(p))) and stopped with
     "Error: Invalid input" when p was below 1E-11: on its first page, after 16 presses of Down.  The harness rounded to
     any number of decimals, so 1,000 random sessions did not see it.  Write MIN(12, ...) around decimals that are worked
     out.  MODELLED: ROUND and TRUNCATE with d above 12 or below -12 raise "Invalid input".
 25. A LIST OF LISTS TAKES TWO PLACES IN ONE PAIR OF PARENTHESES.  Same probe: with L = {{"a","b"},{"c","d",7}}, L(2,1) is
     "c", L(1,2) is "b" and L(2,3) is 7; M(2,1) := 9 turns {{1,2},{3,4}} into {{1,2},{9,4}}; and M(2,3), which is not
     there, is an error.  The kit stopped on reading one ("is indexed with a single index", 77 of the 1,000 random sessions
     of JuryLab beta ver01) and, in writing one, left out the second place without a word.
     MODELLED: reading and writing with two places when the first one holds a list.  A place of 0, three places, and a
     string in the first place were not tried, and are refused as not covered.
 (Facts 15 and 26 to 30 are described in the list FACTS below.)
 31. A VARIABLE OF THE FILE THAT IS DECLARED TWICE IS "SYNTAX ERROR" AT CHECK.  AlarmLab beta ver01's first file had
     LOCAL awMn; among its colors and LOCAL awMn, ...; again among its numbers (Virtual Calculator, 2 Jan 2027, round 155).
     Five small files tried the same night: LOCAL twice, in two statements or in one; EXPORT and LOCAL; and EXPORT twice
     are each "Syntax Error"; the same letters in another case pass.  The harness ran AlarmLab's file, and the gate and
     case_scan_v3 --strict passed it.  MODELLED: the harness refuses to load such a file (tools/declared_twice_v1.py finds
     the names).
 32. THE WORD OF A SOFT KEY IS CUT WHEN IT IS TOO WIDE FOR ITS BUTTON.  DRAWMENU draws it in the largest of the three
     measured fonts, and the button shows about 50 pixels of it: AlarmLab's "Headline", 57 pixels, stood there as
     "Headlin"; in SoftProbe beta 1 words of 50 pixels stand whole, and words of 52 to 57 lose a part of their last letter
     (Virtual Calculator, 2 Jan 2027, round 155).  MODELLED: a word of more than 50 pixels goes into the harness's warnings.

USE.  import prime_facts_v1; prime_facts_v1.apply()      -- once, before the first Harness is made.
      It returns the harness module.  Applying it twice does nothing more.
"""

FACTS = ['STRING(x, 2, d): "Invalid input" for d >= 13 (Virtual Calculator, 1 Nov 2026)',
         'STRING(x, 3, d): the small capital E, "4.0\u1d078" (Virtual Calculator, 1 Nov 2026)',
         'RANDSEED(value) seeds the random numbers (User Guide 2018; added 4 Nov 2026)',
         'CHOOSE: a title shows 31 characters; longer ones are listed in Harness.cut_titles (Virtual Calculator, '
         '15 Nov 2026)',
         'STRING writes the decimal mark of Home\'s Digit Grouping, "1234,5678" with 123.456,789: recorded, not '
         'patched (Virtual Calculator, 22 Nov 2026)',
         'a program reads and assigns HSeparator, HAngle, HFormat, HDigits and Entry: a new harness holds the book\'s '
         'settings and HDigits 4, a stand-in, so that they can be read; their effects are not patched (Virtual '
         'Calculator, 22 Nov 2026; modelled in part 6 Dec 2026)',
         'the current app\'s own Angle Measure, when not System, is the unit of SIN and ASIN whatever HAngle says: '
         'Harness.app_angle (Virtual Calculator, 23 Nov 2026)',
         'ROUND rounds the decimal the calculator holds, a tie away from zero: ROUND(162.45/10, 2) = 16.25 '
         '(Virtual Calculator, 28 Nov 2026); a value that rounds to zero is 0, with no sign (Home, round 2; '
         'added 29 Nov 2026)',
         'a list holds at most 10,000 elements: MAKELIST and CONCAT raise past it (Virtual Calculator, 29 Nov 2026)',
         'the random numbers are HP\'s own (RANDSEED(3.14); RANDOM(5) = 3.34681220106): recorded, not patched '
         '(Virtual Calculator, 29 Nov 2026)',
         'TEXTOUT_P\'s width argument must be a whole number of 0 or more: 100.5 and -5 are "Invalid input", '
         'an x of 10.5 and an empty text are not (Virtual Calculator, TextOutProbe beta1, 29 Nov 2026)',
         'a MSGBOX wraps its words at 225 to 228 pixels of its 14-pixel font and shows five lines: MsgBox.over_five '
         'counts the wrapped lines (Virtual Calculator, DescribeLab\'s two tours and AgreeLab\'s ICC note, 29 Nov 2026)',
         'a variable of the file and a routine of the file spelled exactly alike are "Syntax Error" at Check (in '
         'another case they are not): the harness refuses to load such a file (Virtual Calculator, TippettLab\'s '
         'first file, 30 Nov 2026)',
         'LNP1(x) = ln(1 + x) and EXPM1(x) = e^x - 1 keep their digits at a small x: modelled as math.log1p and '
         'math.expm1 (hp-prime-kit on the Virtual Calculator 2.4; added 6 Dec 2026, round 56)',
         'a picture in a program: a line ICON name <a PNG file in hexadecimal>; is read past, and its picture is kept in '
         'Harness.icons[name] (width, height, and the share of its pixels whose alpha is 0, which are the pixels that the '
         'Prime draws); BLIT_P(grob, x, y, "name") puts a Shape "ICON" on the page, and a name with no ICON line is an '
         'error (Virtual Calculator, IconProbe beta 1, 9 Dec 2026, round 74; added in round 75)',
         'arithmetic on lists is element by element: a list and a list of the same length, or a list and a number, with '
         '+, -, *, / and ^ ({1,2,3}*{10,20,30} = {10,40,90}; 28-{1,2,3} = {27,26,25}; {1,2,3}+{10,20,30} = {11,22,33}, not '
         'the six elements that the kit joined); two lists of different lengths are an error; a minus sign before a list '
         'works on the calculator and is not modelled (Virtual Calculator, ListMath beta 1, 9 Dec 2026, round 78)',
         'DIM of a flat list of numbers is a list of 1s, not the length (SIZE is); MOD(a, b) is "Syntax Error", '
         'a MOD b is right (Virtual Calculator, 9 Dec 2026, a manual\'s programs tried)',
         '!= is a factorial and a test on the Prime (3 != 4 is 0): a file with != in its PPL code is refused as '
         'not covered (Virtual Calculator, 9 Dec 2026)',
         'BINOMIAL_CDF is wrong, with no error, when n is very large (n = 5,000,000, p 0.5: 0.4942 for 0.5002): n above '
         '200,000 with n p (1 - p) above 50,000 is refused as not covered (Virtual Calculator, HHCProbe beta 1, 22 Dec 2026)',
         'COMB gives 9.99999999999E499, with no error, when the true number is 1E500 or more: refused as not covered '
         '(Virtual Calculator, HHCProbe beta 1, 22 Dec 2026)',
         'RANDSEED takes 0.3 and 0.7 for the same seed: every seed between 0 and 1 is one seed in the harness (Virtual '
         'Calculator, HHCProbe beta 1, 22 Dec 2026)',
         'INSTRING with a third and a fourth argument, LEFT with a negative length, VERSION(1) and VERSION(2): recorded, not '
         'patched; TYPE with two arguments is refused as not covered (Virtual Calculator, HHCProbe beta 1, 22 Dec 2026)',
         'STUDENT_CDF is right and quick at a very large t; EXPR needs its *; a MSGBOX shows 200 characters in five lines; '
         'LOCAL red and LOCAL table are allowed: recorded (Virtual Calculator, 22 Dec 2026)',
         'ROUND(x, d) and TRUNCATE(x, d): "Invalid input" for d of 13 or more, and for ROUND of -13 or less, whatever x is '
         '(Virtual Calculator, RoundLimit beta 1, 25 Dec 2026)',
         'a list of lists takes two places in one pair of parentheses, L(2,1), in reading and in writing (Virtual Calculator, '
         'RoundLimit beta 1, 25 Dec 2026)',
         'Time is the hour as degrees, minutes and seconds: STRING(Time) is 21\u00b045\u203246\u2033, and IP(Time) keeps the form '
         '(21\u00b000\u203200\u2033), though the arithmetic is on the hour as a number (IP((Time - IP(Time)) * 60) is the minutes): '
         'modelled as 21:45:46, whatever the hour is; STRING(x, 1, d) is STRING(x, 1) for d of 0, 4 and 12 (Virtual Calculator, '
         'LcdProbe beta 1 and StrProbe beta 1, 25 Dec 2026)',
         'a graphic G1 to G9 has no size until DIMGROB_P gives it one, and a BLIT_P into it copies nothing and says nothing: '
         'recorded in Harness.unsized and in the warnings (Virtual Calculator, RetroRPN\'s first file, 25 Dec 2026)',
         'STRING(x, 4, d), the engineering form: d + 1 digits, filled up with zeros before the point where there are fewer, and a '
         'power of ten that is a multiple of 3 (12345.678 is 10E3, 12E3, 12.3E3, 12.35E3 for d = 0 to 3; 0 is 0E0, 0.0E0); '
         'COMB and PERM are quick and right with n = 1,000,000, and COMB(0,0) and PERM(5,0) are 1; CONCAT and SORT take an '
         'empty or a one-element list; INSTRING tells "a" from "A"; LEFT("abc", 0) is the whole text (Virtual Calculator, '
         'EngProbe beta 1, 25 Dec 2026)',
         'STRING in standard form writes a number out when it is below 1E12 and needs no more than 12 decimals (2.3E-9 is '
         '0.0000000023, 5E-12 is 0.000000000005, 999999999999 as it is), and otherwise with a power of ten and the small '
         'capital E (4.9E-12, 1.2E-12, 1.23456789012E-5, 1.00000000001E-3, 1E12): modelled only when Harness.std_device is '
         'set, because the fleet\'s verify scripts read the runner\'s own form (Virtual Calculator, StdProbe beta 1, 25 Dec 2026)',
         'MOD is worked out on the 12 decimal digits that the calculator holds, and exactly: 0.3 MOD 0.1 is 0, 1E20 MOD 0.7 is '
         '0.6, 1E30 MOD 7 and 1E300 MOD 7 are 1: modelled for numbers with decimals and for whole ones from 1E15 on (the harness had 0.3 MOD 0.1 = 0.1); '
         'e^x and y^x answer 0 below 1E-499 and are right above it (Virtual Calculator, EdgeProbe beta 1, 26 Dec 2026)',
         'a variable of the file that is declared twice, spelled alike, is "Syntax Error" at Check: the harness refuses to load '
         'such a file (Virtual Calculator, AlarmLab\'s first file, 2 Jan 2027)',
         'the word of a soft key is cut when it is too wide for its button ("Headline", 57 pixels of font 3, was "Headlin"): a '
         'word of more than 50 pixels goes into the warnings (Virtual Calculator, AlarmLab\'s first file and SoftProbe beta 1, '
         '2 Jan 2027)']
SOFT_MAX = 50                           # the widest soft-key word that stands whole, in pixels of font 3
BINOM_CDF_NMAX = 200000
BINOM_CDF_VMAX = 50000                  # n p (1 - p) at n = 200,000 and p = 0.5
LIST_MAX = 10000
DEC_MAX = 12
TITLE_MAX = 31


def icon_info(hexdigits):
    """what an ICON line holds: {'w', 'h', 'bytes', 'drawn'}.  'drawn' is the share of the picture's pixels whose alpha is 0:
    the Prime draws a pixel only there (an ordinary PNG, with no alpha, has 0.0 and is not drawn at all).  Pillow reads the
    picture; without Pillow 'drawn' is None."""
    import binascii, struct
    data = binascii.unhexlify(hexdigits)
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('an ICON line that does not hold a PNG file')
    w, h = struct.unpack('>II', data[16:24])
    drawn = None
    try:
        import io as _io
        from PIL import Image
        import warnings as _w
        with _w.catch_warnings():
            _w.simplefilter('ignore')
            al = Image.open(_io.BytesIO(data)).convert('RGBA').getchannel('A')
        hist = al.histogram()
        drawn = hist[0] / float(w * h)
    except ImportError:
        pass
    return {'w': w, 'h': h, 'bytes': len(data), 'drawn': drawn}


def _eng(x, d):
    """fact 28: x with d + 1 digits and a power of ten that is a multiple of 3"""
    import decimal
    v = decimal.Decimal('%.11e' % x)
    if v == 0:
        return '0' + ('.' + '0' * d if d else '') + u'\u1d070'
    v = v.quantize(decimal.Decimal(1).scaleb(v.adjusted() - d), rounding=decimal.ROUND_HALF_UP)
    e = v.adjusted() // 3 * 3
    k = max(0, d - (v.adjusted() - e))
    return '%.*f%s%d' % (k, v.scaleb(-e), u'\u1d07', e)


def _std(x):
    """fact 29: x as STRING writes it in standard form"""
    import decimal
    if x != x or x in (float('inf'), float('-inf')):
        return str(x)
    v = decimal.Decimal('%.11e' % x).normalize()
    if v == 0:
        return '0'
    if abs(v) < decimal.Decimal(10) ** 12 and v.as_tuple().exponent >= -12:
        return format(v, 'f')
    m = v.scaleb(-v.adjusted()).normalize()
    return format(m, 'f') + u'\u1d07' + str(v.adjusted())


class _Hms(float):
    """fact 26: a time as the Prime's variable Time holds it"""
    def parts(self):
        n = int(round(self * 3600))
        return n // 3600, n // 60 % 60, n % 60


def apply():
    import ppl_run_v3e as R
    if getattr(R.Harness, '_prime_facts_v1', False):
        return R
    orig = R.Harness._string_home

    def _string_home(self, a):
        if a and isinstance(a[0], _Hms):                           # fact 26
            return u'%d\u00b0%02d\u2032%02d\u2033' % a[0].parts()
        if getattr(self, 'std_device', False) and a and type(a[0]) is float and (len(a) == 1 or a[1] == 1):   # fact 29
            r = _std(a[0])
            return r.replace('-', u'\u2212') if getattr(self, 'home_minus', False) else r
        if len(a) >= 3 and a[1] == 4 and isinstance(a[0], float) and isinstance(a[2], float):   # fact 28
            r = _eng(a[0], int(a[2]))
            return r.replace('-', u'\u2212') if getattr(self, 'home_minus', False) else r
        # fact 1: fixed format takes at most 12 decimals
        if len(a) >= 3 and not isinstance(a[1], str) and not isinstance(a[2], str):
            try:
                mode, d = int(a[1]), int(a[2])
            except (TypeError, ValueError):
                mode, d = None, None
            if mode == 2 and d is not None and d > 12:
                raise R.PPLError('Invalid input: STRING(x, 2, %d) -- the Prime takes at most 12 decimals '
                                 '(Virtual Calculator, 1 Nov 2026; prime_facts_v1)' % d)
            # fact 2: scientific form with the small capital E, and the exponent's minus as mode 2's
            if mode == 3 and isinstance(a[0], float):
                r = orig(self, a)
                if isinstance(r, str) and 'E' in r:
                    mant, ex = r.split('E', 1)
                    if ex.startswith('-') and getattr(self, 'home_minus', False):
                        ex = u'\u2212' + ex[1:]
                    if ex.startswith('+'):
                        ex = ex[1:]
                    r = mant + u'\u1d07' + ex
                return r
        return orig(self, a)

    R.Harness._string_home = _string_home
    # fact 3: RANDSEED
    ob = R.Harness._build_table

    def _build_table(self):
        t = ob(self)
        t['RANDSEED'] = lambda a, site: (self.rng.seed(a[0] if a else 0), 0.0)[1]
        t['ROUND'] = lambda a, site: _round_decimal(self, a)       # fact 8
        return t

    # fact 8: ROUND rounds the decimal number the calculator holds, a tie away from zero
    def _round_decimal(machine, a):
        import decimal
        x = a[0] if a else None
        if not isinstance(x, float) or x != x or x in (float('inf'), float('-inf')) or len(a) > 2:
            return R.interp.BUILTINS['ROUND'](machine, a)
        n = int(a[1]) if len(a) > 1 else 0
        if x == 0.0:
            return 0.0
        with decimal.localcontext() as c:
            c.prec = 80
            d = decimal.Decimal(repr(x))
            last = d.adjusted() - 14                     # the exponent of its 15th significant digit
            d = d.quantize(decimal.Decimal(1).scaleb(last), rounding=decimal.ROUND_HALF_UP)
            if d == 0:
                return 0.0
            t = -n if n >= 0 else d.adjusted() + n + 1     # the exponent of the last digit kept
            if t <= last:                                  # nothing to round off (1E300 to 2 decimals)
                return float(d)
            r = float(d.quantize(decimal.Decimal(1).scaleb(t), rounding=decimal.ROUND_HALF_UP))
            return 0.0 if r == 0 else r                    # no negative zero: ROUND(-0.004, 2) is 0 (round 2)
    R.Harness._build_table = _build_table
    # fact 4: a CHOOSE title of more than 31 characters is cut; keep a record of each one shown
    oc = R.Harness._choose
    R.Harness.cut_titles = []
    R.Harness.shown_titles = {}

    def _choose(self, nodes, frame):
        import os
        n0 = len(self.dialogs)
        try:
            return oc(self, nodes, frame)
        finally:
            fn = os.path.basename(str(self.files[0])) if getattr(self, 'files', None) else ''
            for c in self.dialogs[n0:]:
                if isinstance(c, R.Choose):
                    R.Harness.shown_titles.setdefault(fn, set()).add(c.title)
                    if len(c.title) > TITLE_MAX:
                        R.Harness.cut_titles.append((c.title, c.title[:TITLE_MAX], c.func, fn))
    R.Harness._choose = _choose
    # fact 7: the current app's own Angle Measure decides the unit of the trigonometric functions when it is set
    R.Harness.app_angle = None
    oau = R.Harness._angle_unit

    def _angle_unit(self):
        import math
        aa = getattr(self, 'app_angle', None)
        if aa is not None:
            return {'rad': 1.0, 'deg': math.pi / 180, 'grad': math.pi / 200}[aa]
        return oau(self)
    R.Harness._angle_unit = _angle_unit
    # fact 9: a list holds at most 10,000 elements
    obuild = R.Harness._build

    def _build(self, which, arg_nodes, frame):
        r = obuild(self, which, arg_nodes, frame)
        if which == 'MAKELIST' and isinstance(r, list) and len(r) > LIST_MAX:
            raise R.PPLError('MAKELIST of %d elements: a list holds at most 10,000 (Virtual Calculator, 29 Nov 2026; '
                             'prime_facts_v1)' % len(r))
        return r
    R.Harness._build = _build
    ob9 = R.Harness._build_table

    def _build_table9(self):
        t = ob9(self)
        oc9 = t.get('CONCAT')

        def concat(a, site):
            r = oc9(a, site) if oc9 is not None else R.interp.BUILTINS['CONCAT'](self, a)
            if isinstance(r, list) and len(r) > LIST_MAX:
                raise R.PPLError('CONCAT of %d elements: a list holds at most 10,000 (Virtual Calculator, '
                                 '29 Nov 2026; prime_facts_v1)' % len(r))
            return r
        t['CONCAT'] = concat
        # fact 14: LNP1 and EXPM1
        import math as _m

        def lnp1(a, site):
            if a[0] <= -1:
                raise R.PPLError('LNP1(%r): the argument must be above -1 (prime_facts_v1, fact 14)' % (a[0],))
            return float(_m.log1p(a[0]))
        t['LNP1'] = lnp1
        t['EXPM1'] = lambda a, site: float(_m.expm1(a[0]))
        return t
    R.Harness._build_table = _build_table9
    # fact 11: TEXTOUT_P's width argument must be a whole number of 0 or more
    otx = R.Harness._textout

    def _textout(self, a, cmd):
        rest = list(a[2:]) if len(a) > 1 and isinstance(a[1], R.Grob) else list(a[1:])
        if len(rest) >= 5 and isinstance(rest[4], float) and (rest[4] != int(rest[4]) or rest[4] < 0):
            raise R.PPLError('Invalid input: %s with a width argument of %r -- the Prime takes a whole number of 0 or '
                             'more (Virtual Calculator, TextOutProbe beta1, 29 Nov 2026; prime_facts_v1)' % (cmd, rest[4]))
        return otx(self, a, cmd)
    R.Harness._textout = _textout
    # fact 12: a message box wraps its words and shows five lines
    import msgbox_fit_v1 as MF

    def _shown(self):
        return MF.box_lines(self.text)
    R.MsgBox.shown = property(_shown)
    R.MsgBox.over_five = property(lambda self: len(MF.box_lines(self.text)) > MF.LINES)
    # fact 13: a variable of the file and a routine spelled exactly alike are a Syntax Error at Check
    old_load = R.Harness.load_text

    def load_text(self, text, filename='<ppl>'):
        src, _notes = R.preprocess(text)
        p = R._Parser(R.interp.lex(src), filename)
        funcs, globs = p.program()
        both = sorted(set(g for g, _i in globs if g in funcs))
        if both:
            raise R.PPLError('Syntax Error at Check: %s is both a variable of the file and a routine, spelled alike '
                             '(Virtual Calculator, TippettLab beta ver01\'s first file, 30 Nov 2026; prime_facts_v1)'
                             % ', '.join(both))
        return old_load(self, text, filename)
    R.Harness.load_text = load_text
    # fact 15: a picture in a program (ICON lines, and BLIT_P from a picture's name)
    import re as _re
    icon_re = _re.compile(r'^\s*ICON\s+([A-Za-z_][A-Za-z0-9_]*)\s+([0-9A-Fa-f]+)\s*;\s*$')
    load13 = R.Harness.load_text

    def load_icons(self, text, filename='<ppl>'):
        if not hasattr(self, 'icons'):
            self.icons = {}
        out = []
        for ln in text.replace('\r\n', '\n').replace('\r', '\n').split('\n'):
            m = icon_re.match(ln) if ln.lstrip().startswith('ICON') else None
            if m:
                self.icons[m.group(1)] = icon_info(m.group(2))
                out.append('')                       # the line numbers stay as they are
            else:
                out.append(ln)
        return load13(self, '\n'.join(out), filename)
    R.Harness.load_text = load_icons
    # fact 16: arithmetic on lists is element by element
    arith0 = R.Harness._arith

    def _arith(self, op, a, b):
        la, lb = isinstance(a, list), isinstance(b, list)
        if (la or lb) and op in ('+', '-', '*', '/', '^') and not isinstance(a, str) and not isinstance(b, str):
            flat = lambda v: all(isinstance(x, float) for x in v)
            if (la and not flat(a)) or (lb and not flat(b)) or (not la and not isinstance(a, float)) or (not lb and not isinstance(b, float)):
                raise R.Unsupported('%s on a list that holds anything but numbers is not covered (prime_facts_v1, fact 16)' % op)
            if la and lb:
                if len(a) != len(b):
                    raise R.PPLError('Invalid dimension: %s between a list of %d and a list of %d (prime_facts_v1, fact 16)' % (op, len(a), len(b)))
                return [arith0(self, op, x, y) for x, y in zip(a, b)]
            if la:
                return [arith0(self, op, x, b) for x in a]
            return [arith0(self, op, a, y) for y in b]
        return arith0(self, op, a, b)
    R.Harness._arith = _arith
    blit0 = R.Harness._blit
    dim0 = R.Harness._dimgrob

    def _dimgrob(self, a):                                         # fact 27
        out = dim0(self, a)
        self.__dict__.setdefault('_sized', set()).add(a[0].name)
        return out
    R.Harness._dimgrob = _dimgrob

    def _blit(self, a):
        gs27 = [v for v in a if isinstance(v, R.Grob)]
        if len(gs27) == 2 and gs27[0].name != 'G0' and gs27[0].name not in self.__dict__.get('_sized', ()):
            un = self.__dict__.setdefault('unsized', [])
            if gs27[0].name not in un:
                un.append(gs27[0].name)
                self.warnings.append('BLIT_P into %s, which DIMGROB_P has given no size: the Prime copies nothing (prime_facts_v1, fact 27)' % gs27[0].name)
        names = [v for v in a if isinstance(v, str)]
        if not names:
            return blit0(self, a)
        nm = names[0]
        ic = getattr(self, 'icons', {}).get(nm)
        if ic is None:
            raise R.PPLError('BLIT_P from "%s": the program has no ICON line of that name (prime_facts_v1, fact 15)' % nm)
        gs = [v for v in a if isinstance(v, R.Grob)]
        trg = gs[0] if gs else self.grobs['G0']
        nums = [v for v in a[:a.index(nm)] if isinstance(v, float)]
        trg.items.append(R.Shape('ICON', [nm] + nums + [float(ic['w']), float(ic['h']), ic['drawn']], trg.name))
        self.log.append(('BLIT_P', a))
        self._draws += 1
        if trg.name == 'G0':
            self._g0_dirty = True
        return 0.0
    R.Harness._blit = _blit
    # fact 6, in part: Home's settings can be read (HAngle is the harness's own, from its angle argument)
    oinit = R.Harness.__init__

    def __init__(self, *a, **k):
        oinit(self, *a, **k)
        for n_, v_ in (('HSeparator', 0.0), ('HFormat', 0.0), ('HDigits', 4.0), ('Entry', 0.0), ('Time', _Hms(21 + 45 / 60.0 + 46 / 3600.0))):
            self.globals_.setdefault(n_, v_)
        # fact 15: GROBW_P and GROBH_P of a picture's name (IconProbe: 72 and 54)
        for key_, dim_ in (('GROBW_P', 'w'), ('GROBH_P', 'h')):
            old_ = self._table[key_]

            def size(a, site, old_=old_, dim_=dim_):
                if a and isinstance(a[0], str):
                    ic = getattr(self, 'icons', {}).get(a[0])
                    if ic is None:
                        raise R.PPLError('%s("%s"): the program has no ICON line of that name (prime_facts_v1, fact 15)' % (key_, a[0]))
                    return float(ic[dim_])
                return old_(a, site)
            self._table[key_] = size
    R.Harness.__init__ = __init__
    # fact 17: DIM of a list, and MOD as a function
    init17 = R.Harness.__init__

    def __init__17(self, *a, **k):
        init17(self, *a, **k)
        import hpkit.interp as KI
        def dim(args, site):
            if len(args) == 1 and isinstance(args[0], list) and all(isinstance(x, float) for x in args[0]):
                return [1.0] * len(args[0])
            return KI._b_dim(self, args)
        def mod(args, site):
            raise R.PPLError('Syntax Error: MOD is written between its two numbers (a MOD b), not as MOD(a, b) '
                             '(prime_facts_v1, fact 17)')
        self._table['DIM'] = dim
        self._table['MOD'] = mod
    R.Harness.__init__ = __init__17
    # fact 18: != is a factorial and a test on the Prime
    load17 = R.Harness.load_text

    def load_ne(self, text, filename='<ppl>'):
        inpy = False
        for no, ln in enumerate(text.replace('\r\n', '\n').replace('\r', '\n').split('\n'), 1):
            st = ln.strip()
            if st.upper().startswith('#PYTHON'):
                inpy = True; continue
            if inpy:
                if st.upper().startswith('#END'):
                    inpy = False
                continue
            code_ = _re.sub(r'"[^"]*"', '""', ln).split('//')[0]
            if '!=' in code_:
                raise R.Unsupported('%s line %d: != is a factorial and a test on the Prime, not "not equal"; write <> '
                                    '(prime_facts_v1, fact 18)' % (filename, no))
        return load17(self, text, filename)
    R.Harness.load_text = load_ne
    # facts 19 to 22: BINOMIAL_CDF at a very large n, COMB past the Prime's range, RANDSEED below 1, TYPE's second argument
    ob19 = R.Harness._build_table

    def _build_table19(self):
        import math as _m
        t = ob19(self)
        bcdf, comb, seed, typ = t['BINOMIAL_CDF'], t['COMB'], t['RANDSEED'], t['TYPE']

        def binomial_cdf(a, site):
            if len(a) > 2 and all(isinstance(x, float) for x in a[:2]) and a[0] > BINOM_CDF_NMAX \
                    and a[0] * a[1] * (1 - a[1]) > BINOM_CDF_VMAX:
                raise R.Unsupported('BINOMIAL_CDF with n = %d and p = %g: the Prime gives a wrong number, with no error, when '
                                    'n is very large; keep n at 200,000 or less (prime_facts_v1, fact 19)' % (a[0], a[1]))
            return bcdf(a, site)

        def comb20(a, site):
            if len(a) == 2 and all(isinstance(x, float) for x in a) and 0 <= a[1] <= a[0]:
                n, k = a
                if (_m.lgamma(n + 1) - _m.lgamma(k + 1) - _m.lgamma(n - k + 1)) / _m.log(10) >= 500:
                    raise R.Unsupported('COMB(%d, %d) is 1E500 or more: the Prime gives 9.99999999999E499, with no error '
                                        '(prime_facts_v1, fact 20)' % (n, k))
            return comb(a, site)

        def type22(a, site):
            if len(a) > 1:
                raise R.Unsupported('TYPE with two arguments is not covered (prime_facts_v1, fact 22)')
            return typ(a, site)
        t['BINOMIAL_CDF'] = binomial_cdf
        t['COMB'] = comb20
        t['RANDSEED'] = lambda a, site: seed([0.3] if a and isinstance(a[0], float) and 0 < a[0] < 1 else a, site)
        t['TYPE'] = type22
        return t
    R.Harness._build_table = _build_table19
    # fact 24: ROUND and TRUNCATE take at most 12 decimals
    ob24 = R.Harness._build_table

    def _build_table24(self):
        t = ob24(self)
        for nm_ in ('ROUND', 'TRUNCATE'):
            def limited(a, site, old_=t[nm_], nm_=nm_):
                if len(a) > 1 and isinstance(a[1], float) and abs(a[1]) > DEC_MAX:
                    raise R.PPLError('Invalid input: %s(x, %g) -- the Prime takes at most 12 decimals (Virtual Calculator, '
                                     'RoundLimit beta 1, 25 Dec 2026; prime_facts_v1, fact 24)' % (nm_, a[1]))
                return old_(a, site)
            t[nm_] = limited
        return t
    R.Harness._build_table = _build_table24
    # fact 30: MOD is worked out on the decimals that the calculator holds
    import hpkit.interp as _HI
    from fractions import Fraction as _Fr
    mod0 = _HI.BUILTINS['MOD']

    def mod30(m, a):
        x, b = a[0], a[1]
        if isinstance(x, float) and isinstance(b, float) and b and abs(x) < 1e308 and not (x.is_integer() and b.is_integer() and abs(x) < 1e15):
            X, B = _Fr('%.12g' % x), _Fr('%.12g' % b)
            if B:
                return float(X - B * (X // B))
        return mod0(m, a)
    _HI.BUILTINS['MOD'] = mod30
    # fact 25: a list of lists takes two places in one pair of parentheses
    index0, assign0 = R.Harness._index, R.Harness._assign

    def _two(self, lst, idx, name):
        # the inner list that a list and its first place name, once both places have been looked at
        if len(idx) > 2 or 0 in idx or not isinstance(lst[min(max(idx[0], 1), len(lst)) - 1] if lst else None, list):
            raise R.Unsupported('%s(%s): only two places, neither of them 0, in a list of lists are covered (prime_facts_v1, '
                                'fact 25)' % (name, ', '.join(str(i) for i in idx)))
        self._check_range(idx[0], 1, len(lst), name)
        self._check_range(idx[1], 1, len(lst[idx[0] - 1]), name)
        return lst[idx[0] - 1]

    def _index25(self, container, idx, name):
        if isinstance(container, list) and len(idx) > 1:
            ie = [int(round(x)) for x in idx]
            return _two(self, container, ie, name)[ie[1] - 1]
        return index0(self, container, idx, name)

    def _assign25(self, target, value, frame):
        if target[0] == 'call' and target[1][0] == 'var' and len(target[2]) > 1:
            name = target[1][1]
            c = frame[name] if name in frame else self.globals_.get(name)
            if isinstance(c, list):
                import copy as _copy
                ie = [int(self.evaluate(a, frame)) for a in target[2]]
                _two(self, c, ie, name)[ie[1] - 1] = _copy.deepcopy(value) if isinstance(value, list) else value
                return
        return assign0(self, target, value, frame)
    R.Harness._index = _index25
    R.Harness._assign = _assign25
    # fact 31: a variable of the file that is declared twice is a Syntax Error at Check
    import declared_twice_v1 as DT
    load31 = R.Harness.load_text

    def load_twice(self, text, filename='<ppl>'):
        bad = DT.dup_text(text)[0]
        if bad:
            raise R.PPLError('Syntax Error at Check: %s is declared on line %d and again on line %d (Virtual Calculator, AlarmLab '
                             'beta ver01\'s first file, 2 Jan 2027; prime_facts_v1, fact 31)' % bad[0])
        return load31(self, text, filename)
    R.Harness.load_text = load_twice
    # fact 32: a soft key's word of more than 50 pixels is cut
    import json as _json
    import os as _os
    gw32 = _json.load(open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'verify', 'round11', 'glyph_widths_vc.json')))
    ob32 = R.Harness._build_table

    def _build_table32(self):
        t = ob32(self)
        old_ = t['DRAWMENU']

        def drawmenu(a, site):
            for w in (a[0] if len(a) == 1 and isinstance(a[0], list) else a):
                if isinstance(w, str):
                    px_ = sum(gw32.get(str(ord(c)), [6, 7, 8])[2] for c in w)
                    if px_ > SOFT_MAX:
                        msg = 'DRAWMENU: "%s" is %d pixels wide, and its button shows about %d (prime_facts_v1, fact 32)' % (w, px_, SOFT_MAX)
                        if msg not in self.warnings:
                            self.warnings.append(msg)
            return old_(a, site)
        t['DRAWMENU'] = drawmenu
        return t
    R.Harness._build_table = _build_table32
    R.Harness._prime_facts_v1 = True
    return R


if __name__ == '__main__':
    print(__doc__)
