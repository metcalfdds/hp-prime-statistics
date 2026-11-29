#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r30.py -- round 30 (29 Nov 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as rounds 18 to 23 changed it (its name is the library's, prime_usb_v3d.js, which does not change), by exact
replacements (each old text must stand exactly once, or the run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF) and counts the whole
fleet in four checks.  programs/ holds 36 programs now, the five of round 30 among them, and round 29 made four
programs longer (this test was not run in round 29), so those four checks count the new numbers:

  A14  13 of the 36 do not fit 255 reports of a G2 without compression, where 12 of the 31 did not: the thirteenth is
       AgreeLab beta ver02 (131,397 characters, 257 reports; beta ver01 was 130,106 characters, 255 reports)
  A18  the 36 programs are 4,675,322 characters, 148,476 reports of a G1 and 9,161 of a G2
  F1   all 36 onto a pretend G1: 148,476 reports of programs
  F2   all 36 onto a pretend G2: 9,161 reports of programs

Every other check is as it was, and every check that compares prime_usb_v3d.js's message with hp-prime-kit's now
does so for the five new programs too.

    python3 verify/round30/make_usbtest_r30.py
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
        sys.exit('make_usbtest_r30: %s: the old text stands %d times, not once: %r' % (what, c, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 29 Nov 2026 (round 30): programs/ holds 36 programs, the five that round 30 took from candidates/ (OCLab, BayesLab,\n'
        '// RegressLab, SampleLab and DescribeLab) among them, and round 29 made AgreeLab, BiNorm3D, DNAMixLR and PowerViz\n'
        '// 4,439 characters longer in all (this test was not run in round 29).  So A14, A18, F1 and F2 count the new numbers:\n'
        '// the 36 programs are 4,675,322 characters, 148,476 reports of a G1 and 9,161 of a G2, and 13 of them do not fit\n'
        '// 255 reports of a G2 without compression, where 12 did not: the thirteenth is AgreeLab beta ver02, 131,397\n'
        '// characters and 257 reports (beta ver01 was 130,106 and 255).  No check of the cable\'s own behaviour changed\n'
        '// (verify/round30/make_usbtest_r30.py).\n')
rep('// No check of the cable\'s own behaviour changed.\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// No check of the cable\'s own behaviour changed.\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
rep('fit.length + past === progs.length && past === 12 &&', 'fit.length + past === progs.length && past === 13 &&', 'A14')
rep("check('A18 the book\\'s ' + rawAll.length + ' programs are 4,232,858 characters: 134,421 reports of a G1 and 8,294 of a G2,",
    "check('A18 the book\\'s ' + rawAll.length + ' programs are 4,675,322 characters: 148,476 reports of a G1 and 9,161 of a G2,", 'A18, words')
rep('rawAll.length === 31 && chars === 4232858 && g1Reports === 134421 && g2Reports === 8294 &&',
    'rawAll.length === 36 && chars === 4675322 && g1Reports === 148476 && g2Reports === 9161 &&', 'A18, numbers')
rep('want = product === G1 ? 134421 : 8294;', 'want = product === G1 ? 148476 : 9161;', 'F1 and F2, reports')
rep('res.ok && res.done.length === 31 && whole && sent === want', 'res.ok && res.done.length === 36 && whole && sent === want', 'F1 and F2, programs')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r30: wrote', os.path.relpath(P, ROOT))
