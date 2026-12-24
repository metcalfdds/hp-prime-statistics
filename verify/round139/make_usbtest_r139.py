#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r139.py -- round 139 (23 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 138 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the programs of programs/ and sends two of them by name, DataLoad and EpiStats, and it names the
longest one, FinanceLab.  Round 139 took PhotoGramLab beta ver02 into programs/, so there are 65 programs where there
were 64, and the checks that count characters and reports count the new numbers (A14, A18, F1 and F2).  The three programs it names are as
they were.  No check of the cable's own behaviour changes.
    python3 verify/round139/make_usbtest_r139.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
ANCHOR = "// (verify/round138/make_usbtest_r138.py).\n"
NOTE = ("// 23 Dec 2026 (round 139): one more program, PhotoGramLab_beta_ver02 (144,479 characters), taken in from\n"
        "// candidates/.  The test sends DataLoad_beta_ver06 and EpiStats_beta_ver09 as before.  The 65 programs are 7,489,698\n"
        "// characters, 237,856 reports of a G1 and 14,672 of a G2; the longest is still FinanceLab_beta_ver18, 323,900\n"
        "// characters.  Not compressed, 21 programs take more than 255 reports of a G2 (20 before: PhotoGramLab takes 283).\n"
        "// No check of the cable's own behaviour changed (verify/round139/make_usbtest_r139.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,345,219 characters: 233,268 reports of a G1 and 14,389 of a G2,",
     "programs are 7,489,698 characters: 237,856 reports of a G1 and 14,672 of a G2,", 1, 'A18, words'),
    ("rawAll.length === 64 && chars === 7345219 && g1Reports === 233268 && g2Reports === 14389 &&",
     "rawAll.length === 65 && chars === 7489698 && g1Reports === 237856 && g2Reports === 14672 &&", 1, 'A18, numbers'),
    ("want = product === G1 ? 233268 : 14389;", "want = product === G1 ? 237856 : 14672;", 1, 'F1 and F2, reports'),
    ("res.ok && res.done.length === 64 && whole && sent === want &&", "res.ok && res.done.length === 65 && whole && sent === want &&", 1, 'F1 and F2, the count'),
    ("fit.length + past === progs.length && past === 20 &&", "fit.length + past === progs.length && past === 21 &&", 1,
     'A14: not compressed, PhotoGramLab is the 21st program that takes more than 255 reports of a G2 (283)'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
for a, b, n, what in NUMBERS:
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r139: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r139: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'))
