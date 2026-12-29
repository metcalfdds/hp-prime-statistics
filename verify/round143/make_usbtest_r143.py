#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r143.py -- round 143 (28 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as round 142 left it, by exact replacements (each old text must stand as often as this script says, or the
run stops).

The test counts the programs of programs/ and sends all of them to a pretend G1 and a pretend G2.  Round 143 took
seven more programs into programs/ (BetaDistLab, BloodLab, DamagesLab, DisparityLab, EyewitnessLab, JuryLab and
MatchLab), so the three checks that count programs, characters and reports count the new numbers: A18, F1 and F2.
The two programs that the test sends by name, DataLoad and EpiStats, and the longest one, FinanceLab, did not change,
so no other check changes.  No check of the cable's own behaviour changes.

Where the numbers come from.  The test was run first as round 142 left it (usbtest_before_output.txt): 92 checks
passed, and the three that failed printed the new numbers.  The counts of characters and reports were also worked out
apart from the test, from the programs inside the built page and the size of a report (verify/round143/loader_counts.py
wrote loader_counts.json), and the two agree.
    python3 verify/round143/make_usbtest_r143.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
ANCHOR = "// (verify/round142/make_usbtest_r142.py).\n"
NOTE = ("// 28 Dec 2026 (round 143): seven more programs are in programs/ (BetaDistLab, BloodLab, DamagesLab, DisparityLab,\n"
        "// EyewitnessLab, JuryLab and MatchLab), so A18, F1 and F2 count the new numbers: the 72 programs are 7,964,488\n"
        "// characters, 252,944 reports of a G1 and 15,608 of a G2; the longest is still FinanceLab_beta_ver19, 324,929\n"
        "// characters.  The test sends DataLoad and EpiStats as before.  No check of the cable's own behaviour changed\n"
        "// (verify/round143/make_usbtest_r143.py).\n")
NUMBERS = [      # (old text, new text, times, the check)
    (ANCHOR, ANCHOR + NOTE, 1, 'the note'),
    ("programs are 7,522,801 characters: 238,912 reports of a G1 and 14,742 of a G2,",
     "programs are 7,964,488 characters: 252,944 reports of a G1 and 15,608 of a G2,", 1, 'A18, words'),
    ("rawAll.length === 65 && chars === 7522801 && g1Reports === 238912 && g2Reports === 14742 &&",
     "rawAll.length === 72 && chars === 7964488 && g1Reports === 252944 && g2Reports === 15608 &&", 1, 'A18, numbers'),
    ("want = product === G1 ? 238912 : 14742;", "want = product === G1 ? 252944 : 15608;", 1, 'F1 and F2, reports'),
    ("res.ok && res.done.length === 65 && whole && sent === want &&", "res.ok && res.done.length === 72 && whole && sent === want &&", 1, 'F1 and F2, programs'),
]
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
for a, b, n, what in NUMBERS:
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r143: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r143: wrote', os.path.relpath(P, ROOT).replace(os.sep, '/'))
