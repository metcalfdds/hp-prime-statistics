"""fix_TTestLab.py -- round 105: TTestLab beta ver03 from beta ver02, by exact, counted replacements.
fix_TTestLabG.py uses the same routine, common(), with its own tag (tz for tt), so the two programs get the same words."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r105 import B

def common(b, tag):
    f = lambda s: re.sub(r'\btt(?=[_A-Z])', tag, s)
    r = lambda a, c, n=1: b.r(f(a), f(c), n)
    # ---- the pairs' decimals, counted once, when the pairs are read
    r('LOCAL ttX1:={0}, ttX2:={0}, ttXD:={0};\n',
      'LOCAL ttX1:={0}, ttX2:={0}, ttXD:={0};\n'
      '// (beta ver03) the decimals that the columns x1 and x2 need, counted once,\n// when the pairs come in\n'
      'LOCAL ttK1:=0, ttK2:=0;\n')
    r(' FOR cq FROM 1 TO SIZE(cl) DO cm := MAX(cm, tt_NDec(cl(cq))); END;\n',
      ' // (beta ver03) a value that cm decimals already hold cannot raise cm, so\n // it is passed over: the same answer, and a long list takes far less time\n'
      ' FOR cq FROM 1 TO SIZE(cl) DO\n'
      '  IF cm < 5 THEN\n'
      '   IF ABS(cl(cq)*10^cm - ROUND(cl(cq)*10^cm,0)) >= 0.000001 THEN cm := MAX(cm, tt_NDec(cl(cq))); END;\n'
      '  END;\n'
      ' END;\n')
    r('MAX(tt_ColDec(ttX1),tt_ColDec(ttX2))', 'MAX(ttK1,ttK2)')
    r('   sk1 := tt_ColDec(ttX1); sk2 := tt_ColDec(ttX2);\n', '   sk1 := ttK1; sk2 := ttK2;\n')
    r('   ttX1 := dl1; ttX2 := dl2;\n', '   ttX1 := dl1; ttX2 := dl2;\n   ttK1 := tt_ColDec(ttX1); ttK2 := tt_ColDec(ttX2);\n')
    # ---- a word while a long list is read
    r('// ---------------- numbers as text ----------------\n',
      '// (beta ver03) A word on the screen before a list of more than 100 values is\n// read, which can take a few seconds; the next page covers it.\n'
      'LOCAL tt_Busy(yn)\nBEGIN\n IF yn > 100 THEN\n'
      '  RECT_P(G0,90,100,230,124,ttORNG,ttLORN);\n  TEXTOUT_P("Working ...",G0,132,107,1,ttBLK);\n END;\nEND;\n\n'
      '// ---------------- numbers as text ----------------\n')
    r('at least 2 scores in each.");\n    tt_Settle();\n    RETURN 0;\n   END;\n', 'at least 2 scores in each.");\n    tt_Settle();\n    RETURN 0;\n   END;\n   tt_Busy(MAX(SIZE(dl1),SIZE(dl2)));\n')
    r('the same number of values in each, at least 2.");\n    tt_Settle();\n    RETURN 0;\n   END;\n', 'the same number of values in each, at least 2.");\n    tt_Settle();\n    RETURN 0;\n   END;\n   tt_Busy(SIZE(dl1));\n')
    # ---- the page is drawn only when the step or the numbers changed
    r('LOCAL tt_Steps()\nBEGIN\n LOCAL sst, sk, sm, sm1, sgo, sslt;\n sst := 1; sgo := 1;\n',
      '// (beta ver03) A page is drawn when the step changed or after the menu, and\n// not after a key or a tap that does nothing (sdr = 1: draw it).\n'
      'LOCAL tt_Steps()\nBEGIN\n LOCAL sst, sk, sm, sm1, sgo, sslt;\n LOCAL sdr, sps;\n sst := 1; sgo := 1; sdr := 1;\n')
    r('   sgo := tt_Menu();\n  ELSE\n   tt_Page(sst);\n', '   sgo := tt_Menu();\n   sdr := 1;\n  ELSE\n   IF sdr THEN tt_Page(sst); END;\n   sdr := 0; sps := sst;\n')
    r('   IF sk == 4 THEN sgo := 0; END;\n', '   IF sst <> sps THEN sdr := 1; END;\n   IF sk == 4 THEN sgo := 0; END;\n')
    r('    tt_Settle();\n    sgo := tt_Menu();\n   END;\n', '    tt_Settle();\n    sgo := tt_Menu();\n    sdr := 1;\n   END;\n')
    r(' BLIT_P(G0,0,0,G1);\n // a z-test has no df and no t: its second and fourth keys say so\n',
      ' // (beta ver03) every step says what Esc does\n TEXTOUT_P("Esc = quit",G1,266,8,1,ttGRAY);\n BLIT_P(G0,0,0,G1);\n // a z-test has no df and no t: its second and fourth keys say so\n')
    # ---- the lowest SD
    low = ' THEN ttOK := 0; ttMSG := "An SD above 0 must be at least 0.00001. Choose Edit the numbers to change it."; RETURN 0; END;\n'
    r('   // Round 10: the fleet\'s limits for a typed mean and SD\n', '   // Round 10: the fleet\'s limits for a typed mean and SD\n   // (beta ver03) and the lowest SD, the smallest that five decimals show\n   IF ttSDv > 0 AND ttSDv < 0.00001' + low)
    r('   IF MAX(ABS(ttM1), ABS(ttM2)) > 10000 OR', '   IF (ttS1 > 0 AND ttS1 < 0.00001) OR (ttS2 > 0 AND ttS2 < 0.00001)' + low + '   IF MAX(ABS(ttM1), ABS(ttM2)) > 10000 OR')
    r('   IF MAX(ABS(ttMO), ABS(ttMU)) > 10000 OR', '   IF ttSO > 0 AND ttSO < 0.00001' + low + '   IF MAX(ABS(ttMO), ABS(ttMU)) > 10000 OR')
    r('"SD (N - 1), at most 1,000"', '"SD (N - 1), 0.00001 to 1,000"')
    r('"SD 1 (N - 1), at most 1,000"', '"SD 1 (N - 1): 0, or 0.00001 to 1,000"')
    r('"SD 2 (N - 1), at most 1,000"', '"SD 2 (N - 1): 0, or 0.00001 to 1,000"')
    r('"SD of the differences, at most 1,000"', '"SD of the differences, 0.00001 to 1,000"')
    # ---- brackets round a negative second mean; tt_Par moves up, unchanged, above step 4
    par = ('// A number\'s text in brackets when it is negative: "1.2 - (-3)".  On the\n// Prime a negative number\'s text begins with the true minus sign,\n// CHAR(8722) (Lessons Learned s3), not the hyphen of the keyboard.\n'
           'LOCAL tt_Par(prs)\nBEGIN\n IF DIM(prs) > 0 THEN\n  IF LEFT(prs,1) == "-" OR LEFT(prs,1) == CHAR(8722) THEN RETURN "("+prs+")"; END;\n END;\n RETURN prs;\nEND;\n\n')
    r(par, '')
    r('// A row of the pairs\' table, from the mean shown', par + '// A row of the pairs\' table, from the mean shown')
    r('"      = ("+tt_WV(sw,6)+" - "+tt_WV(sw,7)+")/"', '"      = ("+tt_WV(sw,6)+" - "+tt_Par(tt_WV(sw,7))+")/"')
    # ---- the exact answer where the numbers shown are rounded too far to give it
    exa = ('// (beta ver03) A typed number is shown with 5 decimals at most.  Where one\n// with more decimals makes the chain on steps 2 and 4 miss the program\'s own\n// answer (item 1 of the chain is 0), this line gives that answer.\n'
           'LOCAL tt_Exact(eol, eot, eoy)\nBEGIN\n LOCAL eos;\n IF eol(1) == 0 THEN\n  eos := "The numbers above are rounded.  Exact: "+eot;\n  TEXTOUT_P(eos,G1,8,eoy,1,ttGRAY);\n END;\nEND;\n\n')
    r('// ---------------- step 1: the hypotheses and the data ----------------\n', exa + '// ---------------- step 1: the hypotheses and the data ----------------\n')
    r('tt_WV(sw,16),G1,8,106,1,ttBLUE);\n', 'tt_WV(sw,16),G1,8,106,1,ttBLUE);\n  IF sw(16) <> ROUND(ttDF,2) THEN tt_Exact(sw,"df = "+tt_Cm(tt_Fmt(ttDF,2)),190); END;\n')
    r('+"/"+tt_WV(sw,9)+" = "+tt_WV(sw,10),G1,8,sy+13,1,ttMAG);\n END;\n', '+"/"+tt_WV(sw,9)+" = "+tt_WV(sw,10),G1,8,sy+13,1,ttMAG);\n END;\n tt_Exact(sw,"t obt = "+tt_Cm(tt_Fmt(ttT,2)),IFTE(ttTY == 1,170,176));\n')
    r('  TEXTOUT_P("sample mean and μ"+CHAR(8320)+".",G1,8,137,1,ttGRAY);\n', '  TEXTOUT_P("sample mean and μ"+CHAR(8320)+".",G1,8,137,1,ttGRAY);\n  tt_Exact(sw,"t obt = "+tt_Cm(tt_Fmt(ttT,2)),160);\n')
    r('  TEXTOUT_P("out what would happen if H"+CHAR(8320)+" were true.",G1,8,137,1,ttGRAY);\n', '  TEXTOUT_P("out what would happen if H"+CHAR(8320)+" were true.",G1,8,137,1,ttGRAY);\n  tt_Exact(sw,"z obt = "+tt_Cm(tt_Fmt(ttT,2)),160);\n')
    # ---- a difference of proportions below 0.001
    r('CHAR(57345)+" - p"+CHAR(8320)+" = "+tt_Cm(tt_Fmt(ttD,3))', 'CHAR(57345)+" - p"+CHAR(8320)+" = "+tt_Dif()')
    r('CHAR(57345)+CHAR(8322)+" = "+tt_Cm(tt_Fmt(ttD,3))', 'CHAR(57345)+CHAR(8322)+" = "+tt_Dif()')
    r('// ---- step 5: the decision ----\n',
      '// (beta ver03) The difference of two proportions: 3 decimals, or 3\n// significant digits when it is below 0.001, so that a difference that is\n// significant never reads 0.000.\n'
      'LOCAL tt_Dif()\nBEGIN\n IF ttD <> 0 AND ABS(ttD) < 0.001 THEN RETURN tt_Cm(tt_Txt(tt_RdK(ttD,3),tt_WkD(ttD,3))); END;\n RETURN tt_Cm(tt_Fmt(ttD,3));\nEND;\n\n'
      '// ---- step 5: the decision ----\n')
    # ---- the same N and the same s: nothing differs
    r(' IF ttN1 == ttN2 THEN\n  TEXTOUT_P(', ' IF ttN1 == ttN2 AND ttS1 == ttS2 THEN\n  TEXTOUT_P("N"+CHAR(8321)+" = N"+CHAR(8322)+" and s"+CHAR(8321)+" = s"+CHAR(8322)+": the two tests are the same.",G1,8,ctl,1,ttBLK);\n ELSE\n IF ttN1 == ttN2 THEN\n  TEXTOUT_P(')
    r('it misses real effects.",G1,8,ctl+13,1,ttBLUE);\n   END;\n  END;\n END;\n', 'it misses real effects.",G1,8,ctl+13,1,ttBLUE);\n   END;\n  END;\n END;\n END;\n')

NOTE = [
 "// beta ver03 (22 Dec 2026): Round 105: faults that a reading of the whole program found.",
 "%(extra1)s",
 "//   \"Pooled or separate?\" said \"only df differs\" when both N and both s are equal, as in the form's own starting",
 "//   numbers, and nothing differs then; it says so now.  An SD above 0 and below 0.00001 was taken, shown as 0",
 "//   and divided by on step 4; it is refused with a sentence.  A typed number of more than 5 decimals is shown",
 "//   rounded, so the worked lines of steps 2 and 4 could miss the program's answer; where they do, one line now",
 "//   gives the exact df, t or z.  Step 4 puts brackets round a negative second mean: (5 - (-3)).  Step 5 shows a",
 "//   difference of two proportions below 0.001 with 3 significant digits, not as 0.000.  %(extra2)s",
 "//   A key or a tap that does nothing no longer draws the step again (14 seconds on step 4 with 1,000 pairs on a",
 "//   G1); the decimals of the pairs are counted once, when the pairs are read, and \"Working ...\" shows then.",
 "//   Every step says \"Esc = quit\".  No formula and no other number changed.",
]
def note(b, tag, e1, e2):
    import textwrap
    txt = ' '.join(l.lstrip('/ ') for l in NOTE) % dict(extra1=e1, extra2=e2)
    txt = re.sub(r'\s+', ' ', txt)
    ls = textwrap.wrap(txt, 112, break_long_words=False)
    out = '// ' + ls[0] + '\n' + ''.join('//   ' + l + '\n' for l in ls[1:])
    b.r('// beta ver02 (20 Dec 2026): Round 99:', out + '// beta ver02 (20 Dec 2026): Round 99:')

if __name__ == '__main__':
    b = B('programs/TTestLab_beta_ver02.txt', 'programs/TTestLab_beta_ver03.txt')
    common(b, 'tt')
    b.r('// TTESTLAB - beta ver02\n', '// TTESTLAB - beta ver03\n')
    b.r('  ttX2 := {1.00,0.76,0.99,1.10,1.85};\n', '  ttX2 := {1.00,0.76,0.99,1.10,1.85};\n  ttK1 := 2; ttK2 := 2;\n')
    # the row of the printed table: the help says what tt_TabDF does
    b.r('"df the table lacks uses the next smaller row: df 73 uses row 60)"', '"df the table lacks uses the closest row: 73 uses 60, 100 uses 120)"')
    # a p that rounds to alpha, as TTestLabG's step 5 has it
    # where the printed table's row decides the other way as well, that line gives the p too (both pages)
    b.r('  TEXTOUT_P("(Table row "+tt_Cm(', '  // (beta ver03) with the 4 digits of a p that rounds to alpha\n  TEXTOUT_P("("+tt_Near()+"Table row "+tt_Cm(', 2)
    b.r('// ---------------- step 5: the decision ----------------\n', '// (beta ver03) "p = 0.05006.  " when p rounds to alpha at 3 decimals but is\n// not alpha, else nothing: it goes before the note on the table\'s row\n'
        'LOCAL tt_Near()\nBEGIN\n IF ttAL >= 0.001 AND ROUND(ttP,3) == ROUND(ttAL,3) AND ttP <> ttAL THEN RETURN "p = "+tt_Cm(tt_Sig(ttP))+".  "; END;\n RETURN "";\nEND;\n\n'
        '// ---------------- step 5: the decision ----------------\n')
    b.r('", decides the other way.)",G1,8,84,1,ttGRAY);\n END;\n TEXTOUT_P("Report "',
        '", decides the other way.)",G1,8,84,1,ttGRAY);\n ELSE\n'
        '  // (beta ver03) a p that rounds to alpha at 3 decimals also gets its 4\n  // significant digits, as on the one-sample page and in TTestLabG\n'
        '  IF ttAL >= 0.001 AND ROUND(ttP,3) == ROUND(ttAL,3) AND ttP <> ttAL THEN\n'
        '   TEXTOUT_P("(p = "+tt_Cm(tt_Sig(ttP))+": just "+tt_Cm(IFTE(ttP < ttAL,"below","above"))+" α = "+tt_Cm(tt_Fmt(ttAL,3))+".)",G1,8,84,1,ttGRAY);\n'
        '  END;\n END;\n TEXTOUT_P("Report "')
    note(b, 'tt', "Help page 2 gave the wrong rule for the printed table's row (\"the next smaller\"); the program takes the closest row, the lecture's rule, and the help says so now.",
         "A p that rounds to alpha shows its 4 digits on the two-mean page too, as on the one-sample page, and beside the note on the table's row.")
    b.write()
