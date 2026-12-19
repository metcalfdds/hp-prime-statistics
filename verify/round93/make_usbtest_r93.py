#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r93.py -- round 93 (19 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 88's make_usbtest_r88.py changed it, by exact replacements.

ErrorRate beta ver03 is 1,070 characters longer than beta ver02 (its version note, the header's status sentence, the
credit and one help line), so A18, F1 and F2 count the new numbers: the 64 programs are 6,658,074 characters, 211,457
reports of a G1 and 13,052 of a G2; the largest is still FinanceLab_beta_ver11, and A14 is as it was.  Each new number
was first printed by the test itself (verify/round93/usbtest_before_output.txt: 92 PASS and those 3 FAIL).
    python3 verify/round93/make_usbtest_r93.py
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
        sys.exit('make_usbtest_r93: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


NOTE = ('// 19 Dec 2026 (round 93): ErrorRate beta ver03 is 1,070 characters longer than beta ver02, so A18, F1 and F2\n'
        '// count 6,658,074 characters, 211,457 reports of a G1 and 13,052 of a G2.  No check of the cable\'s own behaviour\n'
        '// changed (verify/round93/make_usbtest_r93.py).\n')
rep('// (verify/round88/make_usbtest_r88.py).\n//\n// NOTHING HERE TOUCHES A CALCULATOR.',
    '// (verify/round88/make_usbtest_r88.py).\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.', 'the note')
rep("programs are 6,657,004 characters: 211,423 reports of a G1 and 13,050 of a G2, not compressed",
    "programs are 6,658,074 characters: 211,457 reports of a G1 and 13,052 of a G2, not compressed", 'A18, words')
rep("chars === 6657004 && g1Reports === 211423 && g2Reports === 13050 &&",
    "chars === 6658074 && g1Reports === 211457 && g2Reports === 13052 &&", 'A18, numbers')
rep('want = product === G1 ? 211423 : 13050;', 'want = product === G1 ? 211457 : 13052;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('make_usbtest_r93: wrote', os.path.relpath(P, ROOT))
