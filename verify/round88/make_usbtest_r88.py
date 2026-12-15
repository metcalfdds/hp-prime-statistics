#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r88.py -- round 88 (15 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 87's make_usbtest_r87.py changed it, by exact replacements (each old text must stand as often as
this script says, or the run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF) and counts the whole
fleet in four checks.  Round 88 makes CentralLimit beta ver05, an ordinary program, which travels by the cable like the
other 63 (until beta ver04 it was an app, which did not travel by the cable, but its program was in programs/ and this
test counted it all the same).  So:
  A14        still 16 of the 64 programs do not fit 255 reports of a G2 without compression: CentralLimit_beta_ver05 is
             142,116 characters (beta ver04 was 133,845), and it was one of the 16 before
  A18        the 64 programs are 6,657,004 characters, 211,423 reports of a G1 and 13,050 of a G2 (CentralLimit 8,271
             characters, 262 and 16 reports more); the largest is still FinanceLab_beta_ver11
  F1, F2     211,423 and 13,050 reports of programs
Every other check is as it was.  Each new number was first printed by the test itself, from the sources
(verify/round88/usbtest_before_output.txt: 92 PASS and those 3 FAIL, with the numbers that the test counted), and the
same numbers are the Prime Loader's test's (prime-loader/tests/test_loader_v3i.js), which reads them from the pack.
    python3 verify/round88/make_usbtest_r88.py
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
        sys.exit('make_usbtest_r88: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 15 Dec 2026 (round 88): CentralLimit beta ver05 is an ordinary program, which travels by the cable like the\n'
        '// other 63 (until beta ver04 it was an app, whose program this test counted all the same).  So A18, F1 and F2 count\n'
        '// the new numbers: the 64 programs are 6,657,004 characters, 211,423 reports of a G1 and 13,050 of a G2; the\n'
        '// largest is still FinanceLab_beta_ver11; and 16 of them still do not fit 255 reports of a G2 without compression\n'
        '// (CentralLimit_beta_ver05 is 142,116 characters).  No check of the cable\'s own behaviour changed\n'
        '// (verify/round88/make_usbtest_r88.py).\n')
rep('// cable\'s own behaviour changed (verify/round87/make_usbtest_r87.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// cable\'s own behaviour changed (verify/round87/make_usbtest_r87.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    'the note')
# ---- A18 ----
rep("check('A18 the book\\'s ' + rawAll.length + ' programs are 6,648,733 characters: 211,161 reports of a G1 and 13,034 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver11, is 311,291 characters (9,884 and 609 reports)',",
    "check('A18 the book\\'s ' + rawAll.length + ' programs are 6,657,004 characters: 211,423 reports of a G1 and 13,050 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver11, is 311,291 characters (9,884 and 609 reports)',",
    'A18, words')
rep("rawAll.length === 64 && chars === 6648733 && g1Reports === 211161 && g2Reports === 13034 && biggest.name === 'FinanceLab_beta_ver11'",
    "rawAll.length === 64 && chars === 6657004 && g1Reports === 211423 && g2Reports === 13050 && biggest.name === 'FinanceLab_beta_ver11'",
    'A18, numbers')
# ---- F1 and F2 ----
rep('want = product === G1 ? 211161 : 13034;', 'want = product === G1 ? 211423 : 13050;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r88: wrote', os.path.relpath(P, ROOT))
