#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r141.py -- round 141 (25 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 139 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 65 programs and sends two of them by name, DataLoad and EpiStats, and it names the longest one,
FinanceLab.  In round 141 every program has a new version, so the three names become today's in the code, and the
checks that count characters and reports count the new numbers.  No check of the cable's own behaviour changes.

Where the numbers come from.  With --names-only the script changes only the names: that is the test as it was run
first (usbtest_before_output.txt), whose failures printed the new numbers.  The counts of characters and reports were
also worked out apart from the test, from the programs inside the built page and the size of a report
(verify/round139/loader_counts.py PAGE PACK FinanceLab StatDist EpiStats DataLoad wrote loader_counts.json), and the
two agree.
    python3 verify/round141/make_usbtest_r141.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
NAMES = [('EpiStats_beta_ver09', 'EpiStats_beta_ver10', 17), ('DataLoad_beta_ver06', 'DataLoad_beta_ver07', 31), ('FinanceLab_beta_ver18', 'FinanceLab_beta_ver19', 2)]
ANCHOR = "// No check of the cable's own behaviour changed (verify/round139/make_usbtest_r139.py).\n"
NOTE = ("// 25 Dec 2026 (round 141): all 65 programs have a new version (the same warning on every first screen).  The test\n"
        "// sends EpiStats_beta_ver10 (322,732 characters: 10,247 reports of a G1, with 134 acknowledgements, the last numbered\n"
        "// A7, and 632 reports of a G2) and DataLoad_beta_ver07 (58,852 characters with its line end: 117,752 bytes in 116\n"
        "// reports of a G2).  The 65 programs are 7,520,306 characters, 238,832 reports of a G1 and 14,738 of a G2; the longest,\n"
        "// FinanceLab_beta_ver19, is 324,929 characters.  Not compressed, 23 programs take more than 255 reports of a G2 (21\n"
        "// before: ScatterLab and TTestLabG take 256 now).  E4's wait for an answer to begin is 3 s and 0.04 ms a character, so\n"
        "// 5.355 s for DataLoad now, which the log writes as 5.4 s (5.3 s before).  No check of the cable's own behaviour changed\n"
        "// (verify/round141/make_usbtest_r141.py).\n")
SEQ, POS = 'A7', '645553'      # the last acknowledgement: its number (hex) and its position, 63 x 10,247 - 8
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("fit.length + past === progs.length && past === 21 &&", "fit.length + past === progs.length && past === 23 &&", 1,
     'A14: not compressed, ScatterLab and TTestLabG now take 256 reports of a G2'),
    ("programs are 7,489,698 characters: 237,856 reports of a G1 and 14,672 of a G2,",
     "programs are 7,520,306 characters: 238,832 reports of a G1 and 14,738 of a G2,", 1, 'A18, words'),
    ("is 323,900 characters (10,284 and 634 reports)", "is 324,929 characters (10,317 and 636 reports)", 1, 'A18, the largest, words'),
    ("chars === 7489698 && g1Reports === 237856 && g2Reports === 14672 &&",
     "chars === 7520306 && g1Reports === 238832 && g2Reports === 14738 &&", 1, 'A18, numbers'),
    ("biggest.chars === 323900 && reportsOf(biggest, 63) === 10284 && reportsOf(biggest, 1023) === 634,",
     "biggest.chars === 324929 && reportsOf(biggest, 63) === 10317 && reportsOf(biggest, 1023) === 636,", 1, 'A18, the largest'),
    ("to a G1: 10,229 reports, the last numbered 95; 133 acknowledgements (132 at every 77th report, and the whole);",
     "to a G1: 10,247 reports, the last numbered " + SEQ + "; 134 acknowledgements (133 at every 77th report, and the whole);", 1, 'C10, words'),
    ("out.reports === 10229 && out.acks.length === 133 && multiples(out.acks, 63, 10229) && out.acks[132].seq === 0x95 && out.acks[132].pos === 644419 &&",
     "out.reports === 10247 && out.acks.length === 134 && multiples(out.acks, 63, 10247) && out.acks[133].seq === 0x" + SEQ + " && out.acks[133].pos === " + POS + " &&", 1, 'C10, numbers'),
    ("seenG1.filter(x => /\\/10229$/.test(x)).length === 133 && seenG1[0] === '77/10229' && seenG1[132] === '10229/10229', JSON.stringify([out.reports, out.acks.length, out.acks[132], seenG1.length]));",
     "seenG1.filter(x => /\\/10247$/.test(x)).length === 134 && seenG1[0] === '77/10247' && seenG1[133] === '10247/10247', JSON.stringify([out.reports, out.acks.length, out.acks[133], seenG1.length]));", 1, 'C10, progress'),
    ("out.reports === 630 && mock.programs.EpiStats_beta_ver10 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,",
     "out.reports === 632 && mock.programs.EpiStats_beta_ver10 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,", 1, 'C14'),
    ("stopped after 3,061 of 116,482 bytes", "stopped after 3,061 of 117,718 bytes", 2, 'D6'),
    ("/DataLoad_beta_ver07: 58,234 characters\\.\\n(.*\\n)*?  Sent 116,516 bytes in 114 reports,",
     "/DataLoad_beta_ver07: 58,852 characters\\.\\n(.*\\n)*?  Sent 117,752 bytes in 116 reports,", 1, 'E2'),
    ("characters came back against 58,234 sent;", "characters came back against 58,852 sent;", 1, 'E5'),
    ("and sent nothing in 5\\.[23] s\\./", "and sent nothing in 5\\.[34] s\\./", 1,
     'E4: the test allows 3 s and 0.04 ms a character for an answer to begin: 5.355 s for 58,852 characters, which reads "5.4 s" (5.330 s for 58,234, "5.3 s")'),
    ("with 4,\\d\\d\\d of its 10,229 reports acknowledged", "with 4,\\d\\d\\d of its 10,247 reports acknowledged", 1, 'E14'),
    ("want = product === G1 ? 237856 : 14672;", "want = product === G1 ? 238832 : 14738;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r141: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
if not NAMES_ONLY:
    for a, b, n, what in NUMBERS:
        c = s.count(a)
        if c != n:
            sys.exit('make_usbtest_r141: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
        s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r141: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'), '(the names only)' if NAMES_ONLY else '')
