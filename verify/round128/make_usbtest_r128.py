#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r128.py -- round 128 (22 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 100 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF), counts the whole fleet
in four checks, and sends two programs by name, DataLoad and EpiStats.  Since round 100 every program has a new version.
So the names DataLoad_beta_ver02, EpiStats_beta_ver03 and FinanceLab_beta_ver11 become today's (in the code; the notes
at the top keep what they say of their own day), and A18, C10, C14, D6, E2, E5, E14, F1 and F2 count the new numbers.
No check of the cable's own behaviour changes.  With --names-only the script changes only the names: that is the test
as it was run first (verify/round128/usbtest_before_output.txt), whose failures printed the new numbers.
    python3 verify/round128/make_usbtest_r128.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
NAMES = [('DataLoad_beta_ver02', 'DataLoad_beta_ver04', 31), ('EpiStats_beta_ver03', 'EpiStats_beta_ver07', 17),
         ('FinanceLab_beta_ver11', 'FinanceLab_beta_ver15', 2)]
ANCHOR = ("// FinanceLab_beta_ver11; EpiStats is 9,356 reports of a G1, its last acknowledgement numbered 20, and 577 of a G2.  No\n"
          "// check of the cable's own behaviour changed (verify/round100/make_usbtest_r100.py).\n")
NOTE = ("// 22 Dec 2026 (round 128): every program has a new version.  The test sends DataLoad_beta_ver04 (55,951 characters:\n"
        "// 111,950 bytes in 110 reports, and a reply of 111,916) and EpiStats_beta_ver07 (311,058: 9,876 reports of a G1, its\n"
        "// last acknowledgement numbered 30, and 609 of a G2).  The 64 programs are 7,117,213 characters, 226,033 reports of a\n"
        "// G1 and 13,949 of a G2; 18 of them take more than 255 reports of a G2; the largest is FinanceLab_beta_ver15.  No check\n"
        "// of the cable's own behaviour changed (verify/round128/make_usbtest_r128.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("fit.length + past === progs.length && past === 16 &&", "fit.length + past === progs.length && past === 18 &&", 1, 'A14'),
    ("programs are 6,664,073 characters: 211,647 reports of a G1 and 13,065 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver15, is 311,291 characters (9,884 and 609 reports)'",
     "programs are 7,117,213 characters: 226,033 reports of a G1 and 13,949 of a G2, not compressed in the newer framing; the largest, FinanceLab_beta_ver15, is 324,063 characters (10,289 and 634 reports)'", 1, 'A18, words'),
    ("chars === 6664073 && g1Reports === 211647 && g2Reports === 13065 && biggest.name === 'FinanceLab_beta_ver15' && biggest.chars === 311291 && reportsOf(biggest, 63) === 9884 && reportsOf(biggest, 1023) === 609,",
     "chars === 7117213 && g1Reports === 226033 && g2Reports === 13949 && biggest.name === 'FinanceLab_beta_ver15' && biggest.chars === 324063 && reportsOf(biggest, 63) === 10289 && reportsOf(biggest, 1023) === 634,", 1, 'A18, numbers'),
    ("to a G1: 9,356 reports, the last numbered 20; 122 acknowledgements (121 at every 77th report, and the whole);",
     "to a G1: 9,876 reports, the last numbered 30; 129 acknowledgements (128 at every 77th report, and the whole);", 1, 'C10, words'),
    ("out.reports === 9356 && out.acks.length === 122 && multiples(out.acks, 63, 9356) && out.acks[121].seq === 0x20 && out.acks[121].pos === 589420 &&",
     "out.reports === 9876 && out.acks.length === 129 && multiples(out.acks, 63, 9876) && out.acks[128].seq === 0x30 && out.acks[128].pos === 622180 &&", 1, 'C10, numbers'),
    ("seenG1.filter(x => /\\/9356$/.test(x)).length === 122 && seenG1[0] === '77/9356' && seenG1[121] === '9356/9356', JSON.stringify([out.reports, out.acks.length, out.acks[121], seenG1.length]));",
     "seenG1.filter(x => /\\/9876$/.test(x)).length === 129 && seenG1[0] === '77/9876' && seenG1[128] === '9876/9876', JSON.stringify([out.reports, out.acks.length, out.acks[128], seenG1.length]));", 1, 'C10, progress'),
    ("out.reports === 577 && mock.programs.EpiStats_beta_ver07 === EPI", "out.reports === 609 && mock.programs.EpiStats_beta_ver07 === EPI", 1, 'C14'),
    ('"the reply stopped after 3,061 of 99,056 bytes", 0.3 s', '"the reply stopped after 3,061 of 111,916 bytes", 0.3 s', 1, 'D6, words'),
    ("/stopped after 3,061 of 99,056 bytes, 3 reports/", "/stopped after 3,061 of 111,916 bytes, 3 reports/", 1, 'D6'),
    ("/DataLoad_beta_ver04: 49,521 characters\\.\\n(.*\\n)*?  Sent 99,090 bytes in 97 reports,", "/DataLoad_beta_ver04: 55,951 characters\\.\\n(.*\\n)*?  Sent 111,950 bytes in 110 reports,", 1, 'E2'),
    ("characters came back against 49,521 sent;", "characters came back against 55,951 sent;", 1, 'E5'),
    # E4 gives an answer 3 s and 0.04 ms a character to begin: 4.98 s for DataLoad beta ver02's 49,521 characters, 5.24 s
    # for beta ver04's 55,951, which the clock reads as 5.2 or 5.3
    ("sent nothing in 5\\.0 s\\./", "sent nothing in 5\\.[23] s\\./", 1, 'E4, the wait'),
    ("with 4,\\d\\d\\d of its 9,356 reports acknowledged", "with 4,\\d\\d\\d of its 9,876 reports acknowledged", 1, 'E14'),
    ("want = product === G1 ? 211647 : 13065;", "want = product === G1 ? 226033 : 13949;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r128: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
if not NAMES_ONLY:
    for a, b, n, what in NUMBERS:
        c = s.count(a)
        if c != n:
            sys.exit('make_usbtest_r128: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
        s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r128: wrote', os.path.relpath(P, ROOT), '(the names only)' if NAMES_ONLY else '')
