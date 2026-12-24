#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r138.py -- round 138 (23 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 136 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 64 programs and sends two of them by name, DataLoad and EpiStats, and it names the longest one,
FinanceLab.  Since round 138 FinanceLab is beta ver18 (DataLoad is beta ver06 and EpiStats beta ver09 still).  So that
name becomes today's in the code, and the checks that count characters and reports count the new numbers.  No check of
the cable's own behaviour changes.
    python3 verify/round138/make_usbtest_r138.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES = [('FinanceLab_beta_ver17', 'FinanceLab_beta_ver18', 2)]
ANCHOR = "// characters.  No check of the cable's own behaviour changed (verify/round136/make_usbtest_r136.py).\n"
NOTE = ("// 23 Dec 2026 (round 138): five programs have a new version.  The test sends DataLoad_beta_ver06 and\n"
        "// EpiStats_beta_ver09 as before.  The 64 programs are 7,345,219 characters, 233,268 reports of a G1 and 14,389 of a G2;\n"
        "// the longest, FinanceLab_beta_ver18, is 323,900 characters.  No check of the cable's own behaviour changed\n"
        "// (verify/round138/make_usbtest_r138.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,342,998 characters: 233,197 reports of a G1 and 14,384 of a G2,",
     "programs are 7,345,219 characters: 233,268 reports of a G1 and 14,389 of a G2,", 1, 'A18, words'),
    ("is 323,372 characters (10,267 and 633 reports)", "is 323,900 characters (10,284 and 634 reports)", 1, 'A18, the largest, words'),
    ("chars === 7342998 && g1Reports === 233197 && g2Reports === 14384 &&",
     "chars === 7345219 && g1Reports === 233268 && g2Reports === 14389 &&", 1, 'A18, numbers'),
    ("biggest.chars === 323372 && reportsOf(biggest, 63) === 10267 && reportsOf(biggest, 1023) === 633,",
     "biggest.chars === 323900 && reportsOf(biggest, 63) === 10284 && reportsOf(biggest, 1023) === 634,", 1, 'A18, the largest'),
    ("want = product === G1 ? 233197 : 14384;", "want = product === G1 ? 233268 : 14389;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r138: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
for a, b, n, what in NUMBERS:
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r138: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r138: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'))
