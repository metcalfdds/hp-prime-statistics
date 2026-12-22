"""fix_BayesTree.py: builds BayesTree beta ver06 from beta ver05 (round 123)"""
from pk import *
S = Prg('BayesTree', 5); r = S.r
S.head('''// beta ver06 (22 Dec 2026): Round 123: NEVER A FALSE 1.000.  Roger, 22 Dec 2026, of the eleven changes that the testing
//   had brought up: "Make all 11".  A PPV, an NPV or another proportion a little below 1 was printed as 1.000, which
//   says that a result is certain (the NPV is 0.99999 at a prior of 0.0001).  It now reads "> 0.999", as one a little
//   above 0 has read "< 0.001" since beta 8 (bt_fmtp, bt_fmtq).  An exact 1 still reads 1.000.  Where a line
//   multiplies by 1 - prior, the number has as many decimals as it takes: 1,000 x 0.9999 (bt_fmtN).
''')
r('''    RETURN "> -" + STRING(thr,2,dg);
  END;
  RETURN STRING(pv,2,dg);
END;
''', '''    RETURN "> -" + STRING(thr,2,dg);
  END;
  // beta ver06: below 1, and yet 1 at dg decimals
  IF pv < 1 AND pv >= 1 - thr/2 THEN RETURN "> " + STRING(1-thr,2,dg); END;
  RETURN STRING(pv,2,dg);
END;

// beta ver06: a proportion as a number to work with, in a product: three
// decimals, and more when three would say 1.000 ("0.9999").
bt_fmtN(nmV)
BEGIN
  LOCAL nmD;
  IF nmV >= 1 OR nmV < 0.9995 THEN RETURN bt_fmtp(nmV, 3); END;
  nmD := MIN(9, 1 - FLOOR(LOG(1 - nmV)));
  WHILE nmD > 4 AND ROUND(nmV, nmD) == ROUND(nmV, nmD - 1) DO nmD := nmD - 1; END;
  RETURN STRING(ROUND(nmV, nmD), 2, nmD);
END;
''')
r('  IF fqV <= 0 AND fqR > 0 THEN RETURN "< 0.001"; END;\n', '  IF fqV <= 0 AND fqR > 0 THEN RETURN "< 0.001"; END;\n  IF fqV >= 1 AND fqR < 1 THEN RETURN "> 0.999"; END;      // beta ver06\n')
r('" × " + bt_Cm(bt_fmtp(1-niPr,3))', '" × " + bt_Cm(bt_fmtN(1-niPr))', 2)
r('niV := "1 − prior = " + bt_Cm(bt_fmtp(1-niPr,3));', 'niV := "1 − prior = " + bt_Cm(bt_fmtN(1-niPr));')
r('bt_Cm(bt_fmtp(niN/niNN,3)) + " of N)";', 'bt_Cm(bt_fmtp(MIN(niN/niNN, 0.9999),3)) + " of N)";      // beta ver06: a part of N is never all of it')
# " = " in front of a formatted proportion: the relation is written by bt_Eq
def close(t, i):
    d = 0
    for j in range(i, len(t)):
        d += (t[j] == '(') - (t[j] == ')')
        if d == 0: return j
t = S.t; a = ' = " + bt_Cm(bt_fmtp('; n = 0; k = t.index('\nbt_fmtp(pv, dg)')
while True:
    i = t.find(a, k)
    if i < 0: break
    p = i + len(' = " + '); q = close(t, p + len('bt_Cm')); t = t[:i] + '" + bt_Eq(' + t[p:q + 1] + ')' + t[q + 1:]; n += 1; k = i + 10
assert n == 19, n; S.t = t
S.save()
META = dict(changed=[('A value just below 1 reads "> 0.999".', 'A PPV, an NPV or another proportion such as 0.99989 was printed as 1.000, which says that the result is certain. It now reads "> 0.999", on the tree, the number pages, the tables, the plots and in Home. A value of exactly 1 still reads 1.000. Where a line multiplies by 1 - prior, it shows the decimals it takes (0.9999).')],
  same='No number is worked out in another way, and "< 0.001" is as it was.',
  book=['A screen picture or an example with NPV = 1.000 or PPV = 1.000 now shows "> 0.999".'],
  choice={'A PPV or NPV a little below 1 is printed as 1.000 (0.99989, for example)': ('A PPV or NPV a little below 1 is printed as "> 0.999"', 'Every page; an exact 1 still reads 1.000')},
  limits='The exact fractions and formulas made by the calculator\'s algebra system were not run.',
  steps=['Enter values: prior 0.0001, sens 0.9, spec 0.95: the tree and the panel read "NPV > 0.999", and the box of D- reads "> 0.999"; nothing is cut or on top of another number.', 'Tap the D- box: "N × (1 − prior) = 1,000 × 0.9999".', 'Menu, the 2x2 table and the measures; then Quit: Home reads "NPV > 0.999".'])
