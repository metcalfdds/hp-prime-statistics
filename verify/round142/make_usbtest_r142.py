#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r142.py -- round 142 (28 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 141 changed it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the 65 programs and sends two of them by name, DataLoad and EpiStats, and it names the longest one,
FinanceLab.  In round 142 EpiStats has a new version (beta ver11) and so have Norm3 and AnovaLab, so EpiStats's name
becomes today's in the code, and the checks that count characters and reports count the new numbers.  No check of the
cable's own behaviour changes.

Where the numbers come from.  With --names-only the script changes only the name: that is the test as it was run
first (usbtest_before_output.txt), whose failures printed the new numbers.  The counts of characters and reports were
also worked out apart from the test, from the programs inside the built page and the size of a report
(verify/round139/loader_counts.py PAGE PACK FinanceLab StatDist EpiStats DataLoad Norm3 AnovaLab wrote
loader_counts.json), and the two agree.
    python3 verify/round142/make_usbtest_r142.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
NAMES = [('EpiStats_beta_ver10', 'EpiStats_beta_ver11', 17)]
ANCHOR = "// (verify/round141/make_usbtest_r141.py).\n"
NOTE = ("// 28 Dec 2026 (round 142): EpiStats, Norm3 and AnovaLab have a new version.  The test sends EpiStats_beta_ver11\n"
        "// (323,544 characters: 10,273 reports of a G1, with 134 acknowledgements, the last numbered C1, and 633 reports of a\n"
        "// G2).  The 65 programs are 7,522,801 characters, 238,912 reports of a G1 and 14,742 of a G2; the longest is still\n"
        "// FinanceLab_beta_ver19, 324,929 characters.  No check of the cable's own behaviour changed\n"
        "// (verify/round142/make_usbtest_r142.py).\n")
SEQ, POS = 'C1', '647191'      # the last acknowledgement: its number (hex) and its position, 63 x 10,273 - 8
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,520,306 characters: 238,832 reports of a G1 and 14,738 of a G2,",
     "programs are 7,522,801 characters: 238,912 reports of a G1 and 14,742 of a G2,", 1, 'A18, words'),
    ("chars === 7520306 && g1Reports === 238832 && g2Reports === 14738 &&",
     "chars === 7522801 && g1Reports === 238912 && g2Reports === 14742 &&", 1, 'A18, numbers'),
    ("to a G1: 10,247 reports, the last numbered A7; 134 acknowledgements (133 at every 77th report, and the whole);",
     "to a G1: 10,273 reports, the last numbered " + SEQ + "; 134 acknowledgements (133 at every 77th report, and the whole);", 1, 'C10, words'),
    ("out.reports === 10247 && out.acks.length === 134 && multiples(out.acks, 63, 10247) && out.acks[133].seq === 0xA7 && out.acks[133].pos === 645553 &&",
     "out.reports === 10273 && out.acks.length === 134 && multiples(out.acks, 63, 10273) && out.acks[133].seq === 0x" + SEQ + " && out.acks[133].pos === " + POS + " &&", 1, 'C10, numbers'),
    ("seenG1.filter(x => /\\/10247$/.test(x)).length === 134 && seenG1[0] === '77/10247' && seenG1[133] === '10247/10247', JSON.stringify([out.reports, out.acks.length, out.acks[133], seenG1.length]));",
     "seenG1.filter(x => /\\/10273$/.test(x)).length === 134 && seenG1[0] === '77/10273' && seenG1[133] === '10273/10273', JSON.stringify([out.reports, out.acks.length, out.acks[133], seenG1.length]));", 1, 'C10, progress'),
    ("out.reports === 632 && mock.programs.EpiStats_beta_ver11 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,",
     "out.reports === 633 && mock.programs.EpiStats_beta_ver11 === EPI && mock.outOfTurn === 0 && out.acks.length === 9,", 1, 'C14'),
    ("with 4,\\d\\d\\d of its 10,247 reports acknowledged", "with 4,\\d\\d\\d of its 10,273 reports acknowledged", 1, 'E14'),
    ("want = product === G1 ? 238832 : 14738;", "want = product === G1 ? 238912 : 14742;", 1, 'F1 and F2, reports'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
lines = s.split('\n')
code = [i for i, l in enumerate(lines) if not l.lstrip().startswith('//')]
for a, b, n in NAMES:
    c = sum(lines[i].count(a) for i in code)
    if c != n:
        sys.exit('make_usbtest_r142: %s stands %d times in the code, not %d' % (a, c, n))
    for i in code:
        lines[i] = lines[i].replace(a, b)
s = '\n'.join(lines)
if not NAMES_ONLY:
    for a, b, n, what in NUMBERS:
        c = s.count(a)
        if c != n:
            sys.exit('make_usbtest_r142: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
        s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r142: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'), '(the names only)' if NAMES_ONLY else '')
