#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_usbtest_r100.py -- round 100 (21 Dec 2026): the cable's own test, prime-loader/usb/tests/test_usb_core_v3d.js,
in place, as rounds 81, 87, 88 and 99 changed it, by exact replacements (each old text must stand as often as this
script says, or the run stops).

The test reads hp-prime-kit's message for every program in programs/ (kit_reference_v2.py REF), counts the whole
fleet in four checks, and sends two programs by name, DataLoad and EpiStats.  Round 100 makes EpiStats beta ver03,
DNAMixLR beta ver04 and BurrLab beta ver03 (the labels of their forms, whole).  So, as in round 81:
  the name   EpiStats goes as EpiStats_beta_ver03 wherever the test sends it, asks for it or reads the mock's copy of
             it (17 places).  The labels of B13, E6b and E6f keep "EpiStats_beta_ver01": they tell what a G2 and a G1
             did on 18 Nov 2026 with the EpiStats of that day.
  A18        the 64 programs are 6,664,073 characters, 211,647 reports of a G1 and 13,065 of a G2; the largest is
             still FinanceLab_beta_ver11
  C10        EpiStats_beta_ver03 is 294,686 characters: 9,356 reports to a G1, the last numbered 20, at position
             589,420; 122 acknowledgements (121 at every 77th report, and the whole)
  C14        577 reports to a G2
  E14        the log's sentence names 9,356 reports
  F1, F2     211,647 and 13,065 reports of programs
Every other check is as it was.  With --names-only the script changes only the name (and writes no note): that is
the test as it was run first (verify/round100/usbtest_before_output.txt), whose failures printed the new numbers.
    python3 verify/round100/make_usbtest_r100.py
    cd prime-loader/usb/tests && python3 kit_reference_v2.py REF && node test_usb_core_v3d.js REF
(HPKIT must name an hp-prime-kit with hpkit/usb.py, for both.)
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = os.path.join(ROOT, 'prime-loader', 'usb', 'tests', 'test_usb_core_v3d.js')
NAMES_ONLY = '--names-only' in sys.argv[1:]
OLD = (6662114, 211585, 13061)
CHARS, G1REP, G2REP = 6664073, 211647, 13065
EG1, EACK, ESEQ, EPOS, EG2 = 9356, 122, 0x20, 589420, 577
s = io.open(P, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_usbtest_r100: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


def th(x):
    return '{:,}'.format(x)


# ---- the name, where the test sends EpiStats, asks for it or reads the mock's copy ----
rep("epi = progs.find(r => r.name === 'EpiStats_beta_ver02');", "epi = progs.find(r => r.name === 'EpiStats_beta_ver03');", 'the program')
rep("link.sendProgram('EpiStats_beta_ver02', EPI)", "link.sendProgram('EpiStats_beta_ver03', EPI)", 'sendProgram', 5)
rep("link.readProgram('EpiStats_beta_ver02', {", "link.readProgram('EpiStats_beta_ver03', {", 'readProgram', 3)
rep("P.requestMessage('EpiStats_beta_ver02', 3, true)", "P.requestMessage('EpiStats_beta_ver03', 3, true)", 'requestMessage')
rep('mock.programs.EpiStats_beta_ver02 === EPI', 'mock.programs.EpiStats_beta_ver03 === EPI', 'the mock\'s copy', 4)
rep("[{ name: 'EpiStats_beta_ver02', source: EPI }, { name: 'ZZZ', source: tiny }]", "[{ name: 'EpiStats_beta_ver03', source: EPI }, { name: 'ZZZ', source: tiny }]", 'the two loads of E13 and E14', 2)
rep("check('C10 EpiStats_beta_ver02 to a G1:", "check('C10 EpiStats_beta_ver03 to a G1:", 'C10, the name')
if not NAMES_ONLY:
    NOTE = ('// 21 Dec 2026 (round 100): EpiStats beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03 (the labels of their forms,\n'
            '// whole).  EpiStats goes as EpiStats_beta_ver03 now, 294,686 characters.  So A18, C10, C14, E14, F1 and F2 count the\n'
            '// new numbers: the 64 programs are %s characters, %s reports of a G1 and %s of a G2; the largest is still\n'
            '// FinanceLab_beta_ver11; EpiStats is %s reports of a G1, its last acknowledgement numbered %02X, and %d of a G2.  No\n'
            '// check of the cable\'s own behaviour changed (verify/round100/make_usbtest_r100.py).\n') % (th(CHARS), th(G1REP), th(G2REP), th(EG1), ESEQ, EG2)
    rep("// of a G1 and 13,061 of a G2.  No check of the cable's own behaviour changed (verify/round99/make_usbtest_r99.py).\n",
        "// of a G1 and 13,061 of a G2.  No check of the cable's own behaviour changed (verify/round99/make_usbtest_r99.py).\n" + NOTE, 'the note')
    # ---- A18 ----
    rep("programs are %s characters: %s reports of a G1 and %s of a G2, not compressed" % (th(OLD[0]), th(OLD[1]), th(OLD[2])),
        "programs are %s characters: %s reports of a G1 and %s of a G2, not compressed" % (th(CHARS), th(G1REP), th(G2REP)), 'A18, words')
    rep("chars === %d && g1Reports === %d && g2Reports === %d &&" % OLD,
        "chars === %d && g1Reports === %d && g2Reports === %d &&" % (CHARS, G1REP, G2REP), 'A18, numbers')
    # ---- C10 ----
    rep("to a G1: 9,334 reports, the last numbered 0A; 122 acknowledgements (121 at every 77th report, and the whole);",
        "to a G1: %s reports, the last numbered %02X; %d acknowledgements (%d at every 77th report, and the whole);" % (th(EG1), ESEQ, EACK, EACK - 1), 'C10, words')
    rep("out.reports === 9334 && out.acks.length === 122 && multiples(out.acks, 63, 9334) && out.acks[121].seq === 0x0A && out.acks[121].pos === 588034 &&",
        "out.reports === %d && out.acks.length === %d && multiples(out.acks, 63, %d) && out.acks[%d].seq === 0x%02X && out.acks[%d].pos === %d &&" % (EG1, EACK, EG1, EACK - 1, ESEQ, EACK - 1, EPOS), 'C10, numbers')
    rep("seenG1.filter(x => /\\/9334$/.test(x)).length === 122 && seenG1[0] === '77/9334' && seenG1[121] === '9334/9334', JSON.stringify([out.reports, out.acks.length, out.acks[121], seenG1.length]));",
        "seenG1.filter(x => /\\/%d$/.test(x)).length === %d && seenG1[0] === '77/%d' && seenG1[%d] === '%d/%d', JSON.stringify([out.reports, out.acks.length, out.acks[%d], seenG1.length]));" % (EG1, EACK, EG1, EACK - 1, EG1, EG1, EACK - 1),
        'C10, progress')
    # ---- C14 ----
    rep("out.reports === 575 && mock.programs.EpiStats_beta_ver03 === EPI", "out.reports === %d && mock.programs.EpiStats_beta_ver03 === EPI" % EG2, 'C14')
    # ---- E14 ----
    rep("with 4,\\d\\d\\d of its 9,334 reports acknowledged", "with 4,\\d\\d\\d of its %s reports acknowledged" % th(EG1), 'E14')
    # ---- F1 and F2 ----
    rep('want = product === G1 ? %d : %d;' % OLD[1:], 'want = product === G1 ? %d : %d;' % (G1REP, G2REP), 'F1 and F2, reports')
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_usbtest_r100: wrote', os.path.relpath(P, ROOT), '(the name only)' if NAMES_ONLY else '')
