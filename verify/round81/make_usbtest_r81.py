#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r81.py -- round 81 (13 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 72's make_usbtest_r72.py changed it, by exact replacements (each old text must stand as often as
this script says, or the run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF), counts the whole
fleet in four checks, and sends two programs by name, DataLoad and EpiStats.  Round 81 gave 48 programs a new version
with a few more lines in the header and some longer words, EpiStats among them (beta ver02), and round 79 had made
FinanceLab beta ver11 (this test was not run in round 79).  So:
  the name   EpiStats goes as EpiStats_beta_ver02 wherever the test sends it, asks for it or reads the mock's copy of
             it (15 places).  The labels of B13, E6b and E6f keep "EpiStats_beta_ver01": they tell what a G2 and a G1
             did on 18 Nov 2026 with the EpiStats of that day, and their numbers are of that day.
  A18        the 64 programs are 6,634,391 characters, 210,705 reports of a G1 and 13,006 of a G2, and the largest
             is FinanceLab_beta_ver11 (311,291 characters, 9,884 and 609 reports)
  C10        EpiStats_beta_ver02 is 293,972 characters: 9,334 reports to a G1, the last numbered 0A, at position
             588,034; 122 acknowledgements (121 at every 77th report, and the whole)
  C14        575 reports to a G2
  E14        the log's sentence names 9,334 reports
  F1, F2     210,705 and 13,006 reports of programs
Every other check is as it was.  Each new number was first printed by the test itself, from the sources.
    python3 verify/round81/make_usbtest_r81.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
s = io.open(P, encoding='utf-8', newline='').read()


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r81: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 13 Dec 2026 (round 81): 48 programs have a new version with new words on their screens ("probability" and\n'
        '// "proportion" where they said "chance" and "share"), EpiStats among them, and round 79 had made FinanceLab beta ver11\n'
        '// (this test was not run in round 79).  EpiStats goes as EpiStats_beta_ver02 now, 293,972 characters.  So A18, C10,\n'
        '// C14, E14, F1 and F2 count the new numbers: the 64 programs are 6,634,391 characters, 210,705 reports of a G1 and\n'
        '// 13,006 of a G2; the largest is FinanceLab_beta_ver11 (311,291 characters, 9,884 and 609 reports); EpiStats is 9,334\n'
        '// reports of a G1, its last acknowledgement numbered 0A, and 575 of a G2.  The labels of B13, E6b and E6f keep the\n'
        '// name EpiStats_beta_ver01, because they tell what the calculators did on 18 Nov 2026.  No check of the cable\'s own\n'
        '// behaviour changed (verify/round81/make_usbtest_r81.py).\n')
rep('// changed (verify/round72/make_usbtest_r72.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// changed (verify/round72/make_usbtest_r72.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
# ---- the name, where the test sends EpiStats, asks for it or reads the mock's copy ----
rep("epi = progs.find(r => r.name === 'EpiStats_beta_ver01');", "epi = progs.find(r => r.name === 'EpiStats_beta_ver02');", 'the program')
rep("link.sendProgram('EpiStats_beta_ver01', EPI)", "link.sendProgram('EpiStats_beta_ver02', EPI)", 'sendProgram', 5)
rep("link.readProgram('EpiStats_beta_ver01', {", "link.readProgram('EpiStats_beta_ver02', {", 'readProgram', 3)
rep("P.requestMessage('EpiStats_beta_ver01', 3, true)", "P.requestMessage('EpiStats_beta_ver02', 3, true)", 'requestMessage')
rep('mock.programs.EpiStats_beta_ver01 === EPI', 'mock.programs.EpiStats_beta_ver02 === EPI', 'the mock\'s copy', 4)
rep("[{ name: 'EpiStats_beta_ver01', source: EPI }, { name: 'ZZZ', source: tiny }]", "[{ name: 'EpiStats_beta_ver02', source: EPI }, { name: 'ZZZ', source: tiny }]", 'the two loads of E13 and E14', 2)
# ---- A18 ----
rep("check('A18 the book\\'s ' + rawAll.length + ' programs are 6,595,667 characters: 209,479 reports of a G1 and 12,932 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver10, is 310,124 characters (9,847 and 607 reports)',",
    "check('A18 the book\\'s ' + rawAll.length + ' programs are 6,634,391 characters: 210,705 reports of a G1 and 13,006 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver11, is 311,291 characters (9,884 and 609 reports)',",
    'A18, words')
rep("rawAll.length === 64 && chars === 6595667 && g1Reports === 209479 && g2Reports === 12932 && biggest.name === 'FinanceLab_beta_ver10' && biggest.chars === 310124 && reportsOf(biggest, 63) === 9847 && reportsOf(biggest, 1023) === 607,",
    "rawAll.length === 64 && chars === 6634391 && g1Reports === 210705 && g2Reports === 13006 && biggest.name === 'FinanceLab_beta_ver11' && biggest.chars === 311291 && reportsOf(biggest, 63) === 9884 && reportsOf(biggest, 1023) === 609,",
    'A18, numbers')
# ---- C10 ----
rep("check('C10 EpiStats_beta_ver01 to a G1: 9,308 reports, the last numbered EC; 121 acknowledgements (120 at every 77th report, and the whole); no report twice; progress is told at each',",
    "check('C10 EpiStats_beta_ver02 to a G1: 9,334 reports, the last numbered 0A; 122 acknowledgements (121 at every 77th report, and the whole); no report twice; progress is told at each',",
    'C10, words')
rep("out.reports === 9308 && out.acks.length === 121 && multiples(out.acks, 63, 9308) && out.acks[120].seq === 0xEC && out.acks[120].pos === 586396 && out.backs === 0 && mock.outOfTurn === 0 &&",
    "out.reports === 9334 && out.acks.length === 122 && multiples(out.acks, 63, 9334) && out.acks[121].seq === 0x0A && out.acks[121].pos === 588034 && out.backs === 0 && mock.outOfTurn === 0 &&",
    'C10, numbers')
rep("seenG1.filter(x => /\\/9308$/.test(x)).length === 121 && seenG1[0] === '77/9308' && seenG1[120] === '9308/9308', JSON.stringify([out.reports, out.acks.length, out.acks[120], seenG1.length]));",
    "seenG1.filter(x => /\\/9334$/.test(x)).length === 122 && seenG1[0] === '77/9334' && seenG1[121] === '9334/9334', JSON.stringify([out.reports, out.acks.length, out.acks[121], seenG1.length]));",
    'C10, progress')
# ---- C14 ----
rep("out.reports === 574 && mock.programs.EpiStats_beta_ver02 === EPI", "out.reports === 575 && mock.programs.EpiStats_beta_ver02 === EPI", 'C14')
# ---- E14 ----
rep("with 4,\\d\\d\\d of its 9,308 reports acknowledged", "with 4,\\d\\d\\d of its 9,334 reports acknowledged", 'E14')
# ---- F1 and F2 ----
rep('want = product === G1 ? 209479 : 12932;', 'want = product === G1 ? 210705 : 13006;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r81: wrote', os.path.relpath(P, ROOT))
