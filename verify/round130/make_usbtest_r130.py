#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r130.py -- round 130 (23 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 128 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 64 programs and sends two of them by name, DataLoad and EpiStats.  EpiStats is beta ver08 since
round 129; DataLoad and FinanceLab have the versions they had.  So the name EpiStats_beta_ver07 becomes today's in the
code, and A14, A18, C10, C14, E14, F1 and F2 count the new numbers.  No check of the cable's own behaviour changes.
With --names-only the script changes only the name: that is the test as it was run first
(verify/round130/usbtest_before_output.txt), whose failures printed the new numbers.
    python3 verify/round130/make_usbtest_r130.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
NAMES = [('EpiStats_beta_ver07', 'EpiStats_beta_ver08', 17)]
ANCHOR = "// of the cable's own behaviour changed (verify/round128/make_usbtest_r128.py).\n"
NOTE = ("// 23 Dec 2026 (round 130): 31 programs have a new version.  The test sends EpiStats_beta_ver08 (320,206 characters: 10,167\n"
        "// reports of a G1, its last acknowledgement numbered 57, and 627 of a G2) and DataLoad_beta_ver04 as before.  The 64\n"
        "// programs are 7,237,718 characters, 229,857 reports of a G1 and 14,187 of a G2; 20 of them take more than 255 reports\n"
        "// of a G2.  No check of the cable's own behaviour changed (verify/round130/make_usbtest_r130.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("fit.length + past === progs.length && past === 18 &&", "fit.length + past === progs.length && past === 20 &&", 1, 'A14'),
    ("programs are 7,117,213 characters: 226,033 reports of a G1 and 13,949 of a G2,",
     "programs are 7,237,718 characters: 229,857 reports of a G1 and 14,187 of a G2,", 1, 'A18, words'),
    ("chars === 7117213 && g1Reports === 226033 && g2Reports === 13949 &&",
     "chars === 7237718 && g1Reports === 229857 && g2Reports === 14187 &&", 1, 'A18, numbers'),
    ("to a G1: 9,876 reports, the last numbered 30; 129 acknowledgements (128 at every 77th report, and the whole);",
     "to a G1: 10,167 reports, the last numbered 57; 133 acknowledgements (132 at every 77th report, and the whole);", 1, 'C10, words'),
    ("out.reports === 9876 && out.acks.length === 129 && multiples(out.acks, 63, 9876) && out.acks[128].seq === 0x30 && out.acks[128].pos === 622180 &&",
     "out.reports === 10167 && out.acks.length === 133 && multiples(out.acks, 63, 10167) && out.acks[132].seq === 0x57 && out.acks[132].pos === 640513 &&", 1, 'C10, numbers'),
    ("seenG1.filter(x => /\\/9876$/.test(x)).length === 129 && seenG1[0] === '77/9876' && seenG1[128] === '9876/9876', JSON.stringify([out.reports, out.acks.length, out.acks[128], seenG1.length]));",
     "seenG1.filter(x => /\\/10167$/.test(x)).length === 133 && seenG1[0] === '77/10167' && seenG1[132] === '10167/10167', JSON.stringify([out.reports, out.acks.length, out.acks[132], seenG1.length]));", 1, 'C10, progress'),
    ("out.reports === 609 && mock.programs.EpiStats_beta_ver08 === EPI && mock.outOfTurn === 0 && out.acks.length === 8,",
     "out.reports === 627 && mock.programs.EpiStats_beta_ver08 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,", 1, 'C14'),
    ("with 4,\\d\\d\\d of its 9,876 reports acknowledged", "with 4,\\d\\d\\d of its 10,167 reports acknowledged", 1, 'E14'),
    ("want = product === G1 ? 226033 : 13949;", "want = product === G1 ? 229857 : 14187;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r130: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
if not NAMES_ONLY:
    for a, b, n, what in NUMBERS:
        c = s.count(a)
        if c != n:
            sys.exit('make_usbtest_r130: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
        s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r130: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'), '(the names only)' if NAMES_ONLY else '')
