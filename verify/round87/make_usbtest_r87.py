#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r87.py -- round 87 (14 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 81's make_usbtest_r81.py changed it, by exact replacements (each old text must stand as often as
this script says, or the run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF) and counts the whole
fleet in four checks.  Rounds 85 and 86 made CentralLimit beta ver03 and beta ver04 (this test was not run in those
rounds), and round 87 makes TestChooser beta ver02.  CentralLimit is an app and does not travel by the cable, but its
program is in programs/ and the test counts it with the others.  So:
  A14        16 of the 64 programs do not fit 255 reports of a G2 without compression, where 15 did not: the
             sixteenth is CentralLimit_beta_ver04, 133,845 characters and 262 reports (beta ver02 was 121,113 and 237)
  A18        the 64 programs are 6,648,733 characters, 211,161 reports of a G1 and 13,034 of a G2 (CentralLimit 12,732
             characters, 405 and 25 reports more; TestChooser 1,610 characters, 51 and 3 reports more); the largest is
             still FinanceLab_beta_ver11
  F1, F2     211,161 and 13,034 reports of programs
Every other check is as it was.  Each new number was first printed by the test itself, from the sources
(verify/round87/usbtest_before_output.txt: 91 PASS and those 4 FAIL, with the numbers that the test counted).
    python3 verify/round87/make_usbtest_r87.py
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
        sys.exit('make_usbtest_r87: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 14 Dec 2026 (round 87): rounds 85 and 86 made CentralLimit beta ver03 and ver04 (this test was not run in those\n'
        '// rounds), and round 87 makes TestChooser beta ver02.  CentralLimit is an app and does not travel by the cable, but\n'
        '// its program is in programs/ and this test counts it.  So A14, A18, F1 and F2 count the new numbers: the 64 programs\n'
        '// are 6,648,733 characters, 211,161 reports of a G1 and 13,034 of a G2; the largest is still FinanceLab_beta_ver11;\n'
        '// and 16 of them do not fit 255 reports of a G2 without compression, where 15 did not: the sixteenth is\n'
        '// CentralLimit_beta_ver04 (133,845 characters, 262 reports; beta ver02 was 121,113 and 237).  No check of the\n'
        '// cable\'s own behaviour changed (verify/round87/make_usbtest_r87.py).\n')
rep('// behaviour changed (verify/round81/make_usbtest_r81.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// behaviour changed (verify/round81/make_usbtest_r81.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
# ---- A14 ----
rep("fit.length + past === progs.length && past === 15 && rawAll.every(",
    "fit.length + past === progs.length && past === 16 && rawAll.every(", 'A14')
# ---- A18 ----
rep("check('A18 the book\\'s ' + rawAll.length + ' programs are 6,634,391 characters: 210,705 reports of a G1 and 13,006 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver11, is 311,291 characters (9,884 and 609 reports)',",
    "check('A18 the book\\'s ' + rawAll.length + ' programs are 6,648,733 characters: 211,161 reports of a G1 and 13,034 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver11, is 311,291 characters (9,884 and 609 reports)',",
    'A18, words')
rep("rawAll.length === 64 && chars === 6634391 && g1Reports === 210705 && g2Reports === 13006 && biggest.name === 'FinanceLab_beta_ver11'",
    "rawAll.length === 64 && chars === 6648733 && g1Reports === 211161 && g2Reports === 13034 && biggest.name === 'FinanceLab_beta_ver11'",
    'A18, numbers')
# ---- F1 and F2 ----
rep('want = product === G1 ? 210705 : 13006;', 'want = product === G1 ? 211161 : 13034;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r87: wrote', os.path.relpath(P, ROOT))
