#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r72.py -- round 72 (8 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 30's make_usbtest_r30.py changed it, by exact replacements (each old text must stand exactly once,
or the run stops).
The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF) and counts the whole
fleet in four checks.  programs/ holds 64 programs now, the 28 of round 72 among them, and rounds 39 and 41 made
BayesTree, BurrLab, FitCheck and TrendTest a little longer (this test was not run in those rounds), so those four
checks count the new numbers:
  A14  15 of the 64 do not fit 255 reports of a G2 without compression, where 13 of the 36 did not: the two more are
       FDAES beta ver01 and FinanceLab beta ver10
  A18  the 64 programs are 6,595,667 characters, 209,479 reports of a G1 and 12,932 of a G2, and the largest is
       FinanceLab_beta_ver10 (310,124 characters, 9,847 and 607 reports), where it was EpiStats_beta_ver01
  F1   all 64 onto a pretend G1: 209,479 reports of programs
  F2   all 64 onto a pretend G2: 12,932 reports of programs
Every other check is as it was, and every check that compares prime_usb_v3d.js's message with hp-prime-kit's now
does so for the 28 new programs too.  (The 64 here are every file of programs/, the app CentralLimit's source among
them; the Prime Loader's test counts the 63 that travel by cable, which leave the app out.)
    python3 verify/round72/make_usbtest_r72.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
s = io.open(P, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('make_usbtest_r72: %s: the old text stands %d times, not once: %r' % (what, c, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 8 Dec 2026 (round 72): programs/ holds 64 programs, the 28 that round 72 took from candidates/ among them, and\n'
        '// rounds 39 and 41 made BayesTree, BurrLab, FitCheck and TrendTest a little longer (this test was not run in those\n'
        '// rounds).  So A14, A18, F1 and F2 count the new numbers: the 64 programs are 6,595,667 characters, 209,479 reports\n'
        '// of a G1 and 12,932 of a G2; the largest is FinanceLab_beta_ver10 (310,124 characters, 9,847 and 607 reports),\n'
        '// where it was EpiStats_beta_ver01; and 15 of them do not fit 255 reports of a G2 without compression, where 13\n'
        '// did not: the two more are FDAES beta ver01 and FinanceLab beta ver10.  No check of the cable\'s own behaviour\n'
        '// changed (verify/round72/make_usbtest_r72.py).\n')
rep('// (verify/round30/make_usbtest_r30.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// (verify/round30/make_usbtest_r30.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
rep('fit.length + past === progs.length && past === 13 &&', 'fit.length + past === progs.length && past === 15 &&', 'A14')
rep("check('A18 the book\\'s ' + rawAll.length + ' programs are 4,675,322 characters: 148,476 reports of a G1 and 9,161 of a G2, not compressed in the newer framing; the largest, EpiStats_beta_ver01, is 293,172 characters (9,308 and 574 reports)',",
    "check('A18 the book\\'s ' + rawAll.length + ' programs are 6,595,667 characters: 209,479 reports of a G1 and 12,932 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver10, is 310,124 characters (9,847 and 607 reports)',",
    'A18, words')
rep("rawAll.length === 36 && chars === 4675322 && g1Reports === 148476 && g2Reports === 9161 && biggest.name === 'EpiStats_beta_ver01' && biggest.chars === 293172 && reportsOf(biggest, 63) === 9308 && reportsOf(biggest, 1023) === 574,",
    "rawAll.length === 64 && chars === 6595667 && g1Reports === 209479 && g2Reports === 12932 && biggest.name === 'FinanceLab_beta_ver10' && biggest.chars === 310124 && reportsOf(biggest, 63) === 9847 && reportsOf(biggest, 1023) === 607,",
    'A18, numbers')
rep('want = product === G1 ? 148476 : 9161;', 'want = product === G1 ? 209479 : 12932;', 'F1 and F2, reports')
rep('res.ok && res.done.length === 36 && whole && sent === want', 'res.ok && res.done.length === 64 && whole && sent === want', 'F1 and F2, programs')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r72: wrote', os.path.relpath(P, ROOT))
