#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r99.py -- round 99 (20 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as rounds 93, 95 and 96 changed it, by exact replacements.

Norm3, TTestLab and TTestLabG are beta ver02 (the usability round), so the 64 programs that go down the cable are
6,662,114 characters, 211,585 reports of a G1 and 13,061 of a G2: A18, F1 and F2 want those numbers.  The test names no program
of the three by a version (its Norm3 and ChiTable are made-up programs on the mock calculator), and its program of middle size is
still DataLoad_beta_ver02, so nothing else changes.  Each new number was first printed by the test itself
(verify/round99/usbtest_before_output.txt).
    python3 verify/round99/make_usbtest_r99.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
CHARS, G1REP, G2REP = 6662114, 211585, 13061
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r99: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


def th(x):
    return '{:,}'.format(x)


if None in (CHARS, G1REP, G2REP):
    sys.exit('make_usbtest_r99: the counts are not filled in yet')
NOTE = ('// 20 Dec 2026 (round 99): Norm3, TTestLab and TTestLabG beta ver02; A18, F1 and F2 count %s characters, %s reports\n'
        '// of a G1 and %s of a G2.  No check of the cable\'s own behaviour changed (verify/round99/make_usbtest_r99.py).\n') % (th(CHARS), th(G1REP), th(G2REP))
rep("// G1 and 13,055 of a G2.  No check of the cable's own behaviour changed (verify/round96/make_usbtest_r96.py).\n",
    "// G1 and 13,055 of a G2.  No check of the cable's own behaviour changed (verify/round96/make_usbtest_r96.py).\n" + NOTE, 'the note')
rep("programs are 6,659,658 characters: 211,507 reports of a G1 and 13,055 of a G2, not compressed",
    "programs are %s characters: %s reports of a G1 and %s of a G2, not compressed" % (th(CHARS), th(G1REP), th(G2REP)), 'A18, words')
rep("chars === 6659658 && g1Reports === 211507 && g2Reports === 13055 &&",
    "chars === %d && g1Reports === %d && g2Reports === %d &&" % (CHARS, G1REP, G2REP), 'A18, numbers')
rep('want = product === G1 ? 211507 : 13055;', 'want = product === G1 ? %d : %d;' % (G1REP, G2REP), 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r99: wrote', os.path.relpath(P, ROOT))