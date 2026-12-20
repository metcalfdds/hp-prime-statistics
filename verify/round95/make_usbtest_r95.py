#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r95.py -- round 95 (20 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 93's make_usbtest_r93.py changed it, by exact replacements.

DrugSampLab beta ver02 is 999 characters longer than ExhibitLab beta ver01 by the cable (its version note and the credit),
so A18, F1 and F2 count the new numbers: the 64 programs are 6,659,073 characters, 211,489 reports of a G1 and 13,054 of
a G2; the largest is still FinanceLab_beta_ver11, and A14 is as it was.  Each new number was first printed by the test
itself (verify/round95/usbtest_before_output.txt: 92 PASS and those 3 FAIL).
    python3 verify/round95/make_usbtest_r95.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r95: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 20 Dec 2026 (round 95): DrugSampLab beta ver02, which was ExhibitLab beta ver01, is 999 characters longer, so\n'
        '// A18, F1 and F2 count 6,659,073 characters, 211,489 reports of a G1 and 13,054 of a G2.  No check of the cable\'s\n'
        '// own behaviour changed (verify/round95/make_usbtest_r95.py).\n')
rep('// changed (verify/round93/make_usbtest_r93.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// changed (verify/round93/make_usbtest_r93.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
rep("programs are 6,658,074 characters: 211,457 reports of a G1 and 13,052 of a G2, not compressed",
    "programs are 6,659,073 characters: 211,489 reports of a G1 and 13,054 of a G2, not compressed", 'A18, words')
rep("chars === 6658074 && g1Reports === 211457 && g2Reports === 13052 &&",
    "chars === 6659073 && g1Reports === 211489 && g2Reports === 13054 &&", 'A18, numbers')
rep('want = product === G1 ? 211457 : 13052;', 'want = product === G1 ? 211489 : 13054;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r95: wrote', os.path.relpath(P, ROOT))
