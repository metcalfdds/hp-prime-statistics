#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r136.py -- round 136 (23 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 134 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 64 programs and sends two of them by name, DataLoad and EpiStats, and it names the longest one,
FinanceLab.  Since round 135 two of the three have a new version: DataLoad beta ver06 and FinanceLab beta ver17
(EpiStats is beta ver09 still).  So the two names become today's in the code, and the checks that count characters and
reports count the new numbers.  No check of the cable's own behaviour changes.
    python3 verify/round136/make_usbtest_r136.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES = [('DataLoad_beta_ver05', 'DataLoad_beta_ver06', 31), ('FinanceLab_beta_ver16', 'FinanceLab_beta_ver17', 2)]
ANCHOR = "// cable's own behaviour changed (verify/round134/make_usbtest_r134.py).\n"
NOTE = ("// 23 Dec 2026 (round 136): 27 programs have a new version (round 135).  The test sends DataLoad_beta_ver06 (58,234\n"
        "// characters with its line end: 116,516 bytes in 114 reports of a G2) and EpiStats_beta_ver09 as before.  The 64 programs\n"
        "// are 7,342,998 characters, 233,197 reports of a G1 and 14,384 of a G2; the longest, FinanceLab_beta_ver17, is 323,372\n"
        "// characters.  No check of the cable's own behaviour changed (verify/round136/make_usbtest_r136.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,327,015 characters: 232,690 reports of a G1 and 14,356 of a G2,",
     "programs are 7,342,998 characters: 233,197 reports of a G1 and 14,384 of a G2,", 1, 'A18, words'),
    ("is 322,968 characters (10,254 and 632 reports)", "is 323,372 characters (10,267 and 633 reports)", 1, 'A18, the largest, words'),
    ("chars === 7327015 && g1Reports === 232690 && g2Reports === 14356 &&",
     "chars === 7342998 && g1Reports === 233197 && g2Reports === 14384 &&", 1, 'A18, numbers'),
    ("biggest.chars === 322968 && reportsOf(biggest, 63) === 10254 && reportsOf(biggest, 1023) === 632,",
     "biggest.chars === 323372 && reportsOf(biggest, 63) === 10267 && reportsOf(biggest, 1023) === 633,", 1, 'A18, the largest'),
    ("stopped after 3,061 of 115,924 bytes", "stopped after 3,061 of 116,482 bytes", 2, 'D6'),
    ("/DataLoad_beta_ver06: 57,955 characters\\.\\n(.*\\n)*?  Sent 115,958 bytes in 114 reports,",
     "/DataLoad_beta_ver06: 58,234 characters\\.\\n(.*\\n)*?  Sent 116,516 bytes in 114 reports,", 1, 'E2'),
    ("characters came back against 57,955 sent;", "characters came back against 58,234 sent;", 1, 'E5'),
    ("want = product === G1 ? 232690 : 14356;", "want = product === G1 ? 233197 : 14384;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r136: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
for a, b, n, what in NUMBERS:
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r136: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r136: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'))
