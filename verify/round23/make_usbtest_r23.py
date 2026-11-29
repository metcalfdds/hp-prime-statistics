#!/usr/bin/env python3
"""make_usbtest_r23.py -- Round 23 (28 Nov 2026): the cable's own test under the labeled names, by exact replacements.

  prime-loader/usb/tests/kit_reference_v2.py     from v1: a program's name is the whole name that travels on the cable
                                                 now, <Name>_beta_verNN (v1's pattern read "AgreeLab_beta" out of
                                                 AgreeLab_beta_ver01.txt, which is no program's name).
  prime-loader/usb/tests/test_usb_core_v3d.js    in place, as rounds 18 to 21 changed it (its name is the library's,
                                                 prime_usb_v3d.js, which does not change): the two programs it sends by
                                                 name are sent under their labeled names, and the numbers it counts
                                                 from programs/ are the new ones.  No check of the cable's own behaviour
                                                 changed.

Called by make_tools_r23.py:   python3 verify/round23/make_tools_r23.py usbtest
"""
import re

NOTE = '''// 28 Nov 2026, evening (round 23): THE LABEL.  A program's name on the cable is <Name>_beta_verNN now, so the reference
// (kit_reference_v2.py) gives hp-prime-kit's messages under those names, and the two programs this test sends by name go
// as EpiStats_beta_ver01 and DataLoad_beta_ver01.  Each name is 11 characters longer (22 bytes of every message), and
// each program has seven lines more in its header, so A18, C10, C14, D6, E2, E4, E5, E14, F1 and F2 count the new numbers:
// the fleet is 4,232,858 characters, 134,421 reports of a G1 and 8,294 of a G2; EpiStats is 293,172 characters, 9,308 and
// 574 reports, its last acknowledgement numbered EC; DataLoad is 48,936 characters, 97,920 bytes in 96 reports, and the
// wait in proportion to it is 5.0 s against the mock, where it was 4.9.
// No check of the cable's own behaviour changed.
'''


def main(old, wr, rep, git_rm, N):
    n0 = N[0]
    # ---- the reference ----
    s = old('prime-loader/usb/tests/kit_reference_v1.py')
    s = rep(s, '"""kit_reference_v1.py -- what hp-prime-kit\'s own code makes of every program in programs/, for test_usb_core_v1.js\n'
               'to compare prime_usb_v1.js with, byte for byte.  Roger Metcalf & Claude, 17 Nov 2026.\n',
            '"""kit_reference_v2.py -- what hp-prime-kit\'s own code makes of every program in programs/, for test_usb_core_v3d.js\n'
            'to compare prime_usb_v3d.js with, byte for byte.  Roger Metcalf & Claude, 17 Nov 2026.\n\n'
            'v2 (28 Nov 2026, round 23): a program\'s name is the whole name of its file, <Name>_beta_verNN, which is the name it\n'
            'has on the calculator and on the cable from this round (v1 took the name from before "_beta" or "_v", and read\n'
            '"AgreeLab_beta" out of AgreeLab_beta_ver01.txt).\n', where='usb ref head')
    s = rep(s, '    python3 kit_reference_v1.py OUTDIR [--kit PATH]\n', '    python3 kit_reference_v2.py OUTDIR [--kit PATH]\n', where='usb ref usage')
    s = rep(s, "    m = re.match(r'^(.+?)_(beta|v)[^_]*\\.txt$', os.path.basename(p))\n", "    m = re.match(r'^(.+_beta_ver\\d\\d)\\.txt$', os.path.basename(p))\n", where='usb ref name')
    wr('prime-loader/usb/tests/kit_reference_v2.py', s)
    git_rm('prime-loader/usb/tests/kit_reference_v1.py')
    # ---- the test, in place ----
    s = old('prime-loader/usb/tests/test_usb_core_v3d.js')
    k = s.index('const fs = require(')
    head, body = s[:k], s[k:]
    N[0] += 1
    a = '//     python3 kit_reference_v1.py REF      (writes hp-prime-kit\'s message for every program in programs/)\n'
    assert head.count(a) == 1
    head = head.replace(a, '//     python3 kit_reference_v2.py REF      (writes hp-prime-kit\'s message for every program in programs/)\n')
    a = '// No check of the cable\'s own behaviour changed.\n//\n// NOTHING HERE TOUCHES A CALCULATOR.'
    assert head.count(a) == 1
    head = head.replace(a, '// No check of the cable\'s own behaviour changed.\n' + NOTE + '//\n// NOTHING HERE TOUCHES A CALCULATOR.')
    # the two programs sent by name: every use in the code (23 and 29), but for the text of a program of last term
    keep = "mock.programs.DataLoad = 'EXPORT DataLoad()\\nBEGIN\\n// the version of last term\\nEND;';"
    assert body.count(keep) == 1
    body = body.replace(keep, '@@KEEP@@')
    n1 = len(re.findall(r'\bEpiStats\b', body)); n2 = len(re.findall(r'\bDataLoad\b', body))
    assert (n1, n2) == (23, 29), (n1, n2)
    body = re.sub(r'\bEpiStats\b', 'EpiStats_beta_ver01', body)
    body = re.sub(r'\bDataLoad\b', 'DataLoad_beta_ver01', body)
    body = body.replace('@@KEEP@@', "mock.programs.DataLoad_beta_ver01 = 'EXPORT DataLoad()\\nBEGIN\\n// the version of last term\\nEND;';")
    N[0] += n1 + n2 + 1
    s = head + body
    s = rep(s, "before the next program began\\)\\nDataLoad: /.test(text) &&", "before the next program began\\)\\nDataLoad_beta_ver01: /.test(text) &&", where='usb E6g')
    # the numbers counted from programs/
    s = rep(s, "programs are 4,210,652 characters: 133,704 reports of a G1 and 8,246 of a G2, not compressed in the newer framing; the largest, EpiStats_beta_ver01, is 292,430 characters (9,285 and 572 reports)',",
            "programs are 4,232,858 characters: 134,421 reports of a G1 and 8,294 of a G2, not compressed in the newer framing; the largest, EpiStats_beta_ver01, is 293,172 characters (9,308 and 574 reports)',", where='usb A18 words')
    s = rep(s, "chars === 4210652 && g1Reports === 133704 && g2Reports === 8246 && biggest.name === 'EpiStats_beta_ver01' && biggest.chars === 292430 && reportsOf(biggest, 63) === 9285 && reportsOf(biggest, 1023) === 572,",
            "chars === 4232858 && g1Reports === 134421 && g2Reports === 8294 && biggest.name === 'EpiStats_beta_ver01' && biggest.chars === 293172 && reportsOf(biggest, 63) === 9308 && reportsOf(biggest, 1023) === 574,", where='usb A18')
    s = rep(s, "check('C10 EpiStats_beta_ver01 to a G1: 9,285 reports, the last numbered D5;", "check('C10 EpiStats_beta_ver01 to a G1: 9,308 reports, the last numbered EC;", where='usb C10 words')
    s = rep(s, "out.reports === 9285 && out.acks.length === 121 && multiples(out.acks, 63, 9285) && out.acks[120].seq === 0xD5 && out.acks[120].pos === 584947 &&",
            "out.reports === 9308 && out.acks.length === 121 && multiples(out.acks, 63, 9308) && out.acks[120].seq === 0xEC && out.acks[120].pos === 586396 &&", where='usb C10')
    s = rep(s, "seenG1.filter(x => /\\/9285$/.test(x)).length === 121 && seenG1[0] === '77/9285' && seenG1[120] === '9285/9285',",
            "seenG1.filter(x => /\\/9308$/.test(x)).length === 121 && seenG1[0] === '77/9308' && seenG1[120] === '9308/9308',", where='usb C10 seen')
    s = rep(s, "out.reports === 572 && mock.programs.EpiStats_beta_ver01 === EPI && mock.outOfTurn === 0 && out.acks.length === 8,",
            "out.reports === 574 && mock.programs.EpiStats_beta_ver01 === EPI && mock.outOfTurn === 0 && out.acks.length === 8,", where='usb C14')
    s = rep(s, '"the reply stopped after 3,061 of 96,478 bytes"', '"the reply stopped after 3,061 of 97,886 bytes"', where='usb D6 words')
    s = rep(s, "/stopped after 3,061 of 96,478 bytes, 3 reports/", "/stopped after 3,061 of 97,886 bytes, 3 reports/", where='usb D6')
    s = rep(s, "/DataLoad_beta_ver01: 48,232 characters\\.\\n(.*\\n)*?  Sent 96,490 bytes in 95 reports,", "/DataLoad_beta_ver01: 48,936 characters\\.\\n(.*\\n)*?  Sent 97,920 bytes in 96 reports,", where='usb E2')
    s = rep(s, "characters came back against 48,232 sent;", "characters came back against 48,936 sent;", where='usb E5')
    s = rep(s, "it acknowledged the request for DataLoad_beta_ver01 and sent nothing in 4\\.9 s\\./", "it acknowledged the request for DataLoad_beta_ver01 and sent nothing in 5\\.0 s\\./", where='usb E4')
    s = rep(s, "of its 9,285 reports acknowledged", "of its 9,308 reports acknowledged", where='usb E14')
    s = rep(s, "want = product === G1 ? 133704 : 8246;", "want = product === G1 ? 134421 : 8294;", where='usb F')
    wr('prime-loader/usb/tests/test_usb_core_v3d.js', s)
    print('prime-loader/usb/tests: kit_reference_v2.py written, v1 removed; test_usb_core_v3d.js changed in place (%d replacements)' % (N[0] - n0))
