#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r96.py -- round 96 (20 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as rounds 93 and 95 changed it, by exact replacements.

The test sends DataLoad as its example of a program of middle size, by its name in the pack, so its code names
DataLoad_beta_ver02 now (31 places; the header's history keeps ver01).  DataLoad beta ver02 is 585 characters longer by
the cable (its version note, the credit and the one help line): 49,521 characters, 99,090 bytes in 97 reports, and a
reply of 99,056 bytes, so D6, E2 and E5 want those numbers, and A18, F1 and F2 count the 64 programs as 6,659,658 characters, 211,507 reports of a G1 and
13,055 of a G2.  Each new number was first printed by the test itself (verify/round96/usbtest_before_output.txt).
    python3 verify/round96/make_usbtest_r96.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')
STAGE1 = '--stage1' in sys.argv         # names and characters only, to let the test print the other numbers


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r96: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


# the name, in the code only: a line that is a comment keeps the history
lines, k = s.split('\n'), 0
for i, ln in enumerate(lines):
    if not ln.strip().startswith('//') and 'DataLoad_beta_ver01' in ln:
        k += ln.count('DataLoad_beta_ver01')
        lines[i] = ln.replace('DataLoad_beta_ver01', 'DataLoad_beta_ver02')
if k != 31:
    sys.exit('make_usbtest_r96: DataLoad_beta_ver01 stands %d times in the code, not 31' % k)
s = '\n'.join(lines)
rep('/DataLoad_beta_ver02: 48,936 characters\\.\\n', '/DataLoad_beta_ver02: 49,521 characters\\.\\n', 'E2, characters')
rep('characters came back against 48,936 sent;', 'characters came back against 49,521 sent;', 'E5, characters')
if not STAGE1:
    NOTE = ('// 20 Dec 2026 (round 96): DataLoad beta ver02, the test\'s program of middle size, is 585 characters longer: 49,521\n'
            '// characters, 99,090 bytes in 97 reports and a reply of 99,056 (D6, E2, E5); A18, F1 and F2 count 6,659,658 characters, 211,507 reports of a\n'
            '// G1 and 13,055 of a G2.  No check of the cable\'s own behaviour changed (verify/round96/make_usbtest_r96.py).\n')
    rep('// own behaviour changed (verify/round95/make_usbtest_r95.py).\n',
        '// own behaviour changed (verify/round95/make_usbtest_r95.py).\n' + NOTE, 'the note')
    rep('  Sent 97,920 bytes in 96 reports,', '  Sent 99,090 bytes in 97 reports,', 'E2, bytes and reports')
    rep('3,061 of 97,886 bytes', '3,061 of 99,056 bytes', 'D6, the bytes of the reply', 2)
    rep("programs are 6,659,073 characters: 211,489 reports of a G1 and 13,054 of a G2, not compressed",
        "programs are 6,659,658 characters: 211,507 reports of a G1 and 13,055 of a G2, not compressed", 'A18, words')
    rep("chars === 6659073 && g1Reports === 211489 && g2Reports === 13054 &&",
        "chars === 6659658 && g1Reports === 211507 && g2Reports === 13055 &&", 'A18, numbers')
    rep('want = product === G1 ? 211489 : 13054;', 'want = product === G1 ? 211507 : 13055;', 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r96: wrote', os.path.relpath(P, ROOT), '(stage 1)' if STAGE1 else '')
