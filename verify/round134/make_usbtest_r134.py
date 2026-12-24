#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r134.py -- round 134 (23 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 130 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 64 programs and sends two of them by name, DataLoad and EpiStats, and it names the longest one,
FinanceLab.  Since round 133 all three have a new version: EpiStats beta ver09, DataLoad beta ver05, FinanceLab beta
ver16.  So the three names become today's in the code, and the checks that count characters and reports count the new
numbers.  No check of the cable's own behaviour changes.
With --names-only the script changes only the names: that is the test as it was run first
(verify/round134/usbtest_before_output.txt), whose failures printed the new numbers.
    python3 verify/round134/make_usbtest_r134.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
NAMES = [('EpiStats_beta_ver08', 'EpiStats_beta_ver09', 17), ('DataLoad_beta_ver04', 'DataLoad_beta_ver05', 31), ('FinanceLab_beta_ver15', 'FinanceLab_beta_ver16', 2)]
ANCHOR = "// of a G2.  No check of the cable's own behaviour changed (verify/round130/make_usbtest_r130.py).\n"
NOTE = ("// 23 Dec 2026 (round 134): all 64 programs have a new version (round 133).  The test sends EpiStats_beta_ver09 (322,182\n"
        "// characters: 10,229 reports of a G1, its last acknowledgement numbered 95, and 630 of a G2) and DataLoad_beta_ver05\n"
        "// (57,955 characters with its line end: 115,958 bytes in 114 reports of a G2).  The 64 programs are 7,327,015 characters,\n"
        "// 232,690 reports of a G1 and 14,356 of a G2; the longest, FinanceLab_beta_ver16, is 322,968 characters.  No check of the\n"
        "// cable's own behaviour changed (verify/round134/make_usbtest_r134.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,237,718 characters: 229,857 reports of a G1 and 14,187 of a G2,",
     "programs are 7,327,015 characters: 232,690 reports of a G1 and 14,356 of a G2,", 1, 'A18, words'),
    ("is 324,063 characters (10,289 and 634 reports)", "is 322,968 characters (10,254 and 632 reports)", 1, 'A18, the largest, words'),
    ("chars === 7237718 && g1Reports === 229857 && g2Reports === 14187 &&",
     "chars === 7327015 && g1Reports === 232690 && g2Reports === 14356 &&", 1, 'A18, numbers'),
    ("biggest.chars === 324063 && reportsOf(biggest, 63) === 10289 && reportsOf(biggest, 1023) === 634,",
     "biggest.chars === 322968 && reportsOf(biggest, 63) === 10254 && reportsOf(biggest, 1023) === 632,", 1, 'A18, the largest'),
    ("to a G1: 10,167 reports, the last numbered 57; 133 acknowledgements (132 at every 77th report, and the whole);",
     "to a G1: 10,229 reports, the last numbered 95; 133 acknowledgements (132 at every 77th report, and the whole);", 1, 'C10, words'),
    ("out.reports === 10167 && out.acks.length === 133 && multiples(out.acks, 63, 10167) && out.acks[132].seq === 0x57 && out.acks[132].pos === 640513 &&",
     "out.reports === 10229 && out.acks.length === 133 && multiples(out.acks, 63, 10229) && out.acks[132].seq === 0x95 && out.acks[132].pos === 644419 &&", 1, 'C10, numbers'),
    ("seenG1.filter(x => /\\/10167$/.test(x)).length === 133 && seenG1[0] === '77/10167' && seenG1[132] === '10167/10167',",
     "seenG1.filter(x => /\\/10229$/.test(x)).length === 133 && seenG1[0] === '77/10229' && seenG1[132] === '10229/10229',", 1, 'C10, progress'),
    ("out.reports === 627 && mock.programs.EpiStats_beta_ver09 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,",
     "out.reports === 630 && mock.programs.EpiStats_beta_ver09 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,", 1, 'C14'),
    ("stopped after 3,061 of 111,916 bytes", "stopped after 3,061 of 115,924 bytes", 2, 'D6'),
    ("/DataLoad_beta_ver05: 55,951 characters\\.\\n(.*\\n)*?  Sent 111,950 bytes in 110 reports,",
     "/DataLoad_beta_ver05: 57,955 characters\\.\\n(.*\\n)*?  Sent 115,958 bytes in 114 reports,", 1, 'E2'),
    ("characters came back against 55,951 sent;", "characters came back against 57,955 sent;", 1, 'E5'),
    ("with 4,\\d\\d\\d of its 10,167 reports acknowledged", "with 4,\\d\\d\\d of its 10,229 reports acknowledged", 1, 'E14'),
    ("want = product === G1 ? 229857 : 14187;", "want = product === G1 ? 232690 : 14356;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r134: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
if not NAMES_ONLY:
    for a, b, n, what in NUMBERS:
        c = s.count(a)
        if c != n:
            sys.exit('make_usbtest_r134: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
        s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r134: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'), '(the names only)' if NAMES_ONLY else '')
