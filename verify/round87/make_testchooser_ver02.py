#!/usr/bin/env python3
"""verify/round87/make_testchooser_ver02.py -- round 87 (14 Dec 2026): TestChooser beta ver02 from beta ver01.

The book's Volume I now has an entry for TTestLabG, the general t-test program, and none for TTestLab, the advanced one,
which goes to Volume III (Roger, 14 Dec 2026, 20:00: "2) to volume 3").  So the two t-test pages of TestChooser, which
sent a student to TTestLab since beta 2c (31 Oct 2026), send the student to TTestLabG: the line "On the Prime" of test 1
(two independent groups) and of test 3 (matched pairs).  TTestLabG does what the two lines say (the pooled and the
separate-variances t, and pairs in D1 and D2).  And the line "On the Prime" of test 10 (two nominal variables: the
relative risk, the odds ratio and chi-square) names ChiTable first, because ChiTable, in Volume I, gives the relative
risk and the odds ratio with their 95% intervals, where the line named only EpiStats, which is in Volume IV, and the
Prime's own Inference app; verify/verify_TestChooser_beta_ver02.py checks both programs too.

Exact replacements, each found exactly as often as the table says, and nothing else:
  the banner's label; a new entry at the head of the version notes; the status line of the header, which says where
  this version has run; the credit for AI assistance in the house's words (it goes into a header at the program's next
  version: the folder's CLAUDE.md, 19 Oct 2026); the three strings of tcDetail; and the comment above tcDetail, whose
  count of characters the line of test 1 now passes (43), so that it gives the measure that counts, in pixels.
Run from the repository's root:  python3 verify/round87/make_testchooser_ver02.py [--check]
  writes programs/TestChooser_beta_ver02.txt from beta ver01 (programs/ or, once it has gone, git); --check only
  compares what it would write with the file that is there.
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'programs/TestChooser_beta_ver01.txt', 'programs/TestChooser_beta_ver02.txt'


def old_source():
    p = os.path.join(ROOT, OLD)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read()
    for c in subprocess.run(['git', 'log', '--format=%H', '--', OLD], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, OLD)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is neither in programs/ nor in git' % OLD)


NOTE = (
    "// beta ver02 (14 Dec 2026): Round 87: the two t-test pages name TTestLabG, and test 10 names ChiTable.  The book's\n"
    "//   Volume I now has an entry for TTestLabG, the general t-test program, and none for TTestLab, the advanced one,\n"
    "//   which goes to Volume III (Roger, 14 Dec 2026: \"2) to volume 3\").  So the line \"On the Prime\" of test 1 (two\n"
    "//   independent groups) reads \"Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.\" and that of test 3 (matched pairs)\n"
    "//   \"Fleet: TTestLabG, pairs in D1 and D2.\"; TTestLabG has the pooled and the separate-variances t and reads pairs\n"
    "//   from D1 and D2, as TTestLab does.  The line of test 10 (two nominal variables) reads \"Fleet: ChiTable;\n"
    "//   EpiStats > Risk; Inference χ².\", because ChiTable, in Volume I, gives the relative risk and the odds ratio with\n"
    "//   their 95% intervals, and EpiStats is in Volume IV.  Only these three strings changed, with the label, this note,\n"
    "//   the status line, the credit for AI assistance, and the comment above tcDetail, which now gives each line's room\n"
    "//   in pixels (the line of test 1 has 43 characters): no statement, number or variable.  The other pointers to\n"
    "//   EpiStats (tests 6 and 8) and to TrendTest (tests 7 and 10) stay: test 6 names ChiTable already, and no program\n"
    "//   of Volume I does McNemar's test or the chi-square test for trend.  verify/verify_TestChooser_beta_ver02.py is\n"
    "//   the check.\n"
)
STATUS_OLD = (
    "// Firmware: written for the 2026-09-09 firmware (2.4.2).  This\n"
    "//   version has NOT yet been run on hardware or on the emulator,\n"
    "//   only in the PC harness (ppl_run_v3e, 31 Oct 2026); beta 2\n"
    "//   passed the emulator (HP Prime Virtual Calculator, build\n"
    "//   2026-09-09, 17 Oct 2026).\n"
)
STATUS_NEW = (
    "// Firmware: written for the 2026-09-09 firmware (2.4.2).  beta\n"
    "//   ver02 was Checked on the HP Prime Virtual Calculator (build\n"
    "//   2026-09-09, 14 Dec 2026), and its three changed pages were\n"
    "//   shown there; beta 2 passed the emulator on 17 Oct 2026.  It\n"
    "//   has not yet been run on a G1 or a G2.\n"
)
CREDIT_OLD = (
    "// Author: Roger Metcalf, 2026.  Written with AI assistance\n"
    "//   (Anthropic Claude); concept, direction and all hardware\n"
    "//   testing by the author.\n"
)
CREDIT_NEW = (
    "// Author: Roger Metcalf, 2026.\n"
    "// Written with AI assistance. The concept, direction, decisions and all\n"
    "// hardware testing are Roger D. Metcalf's; the code, drafting and\n"
    "// source-checking were done with Claude Opus 5.5 (Anthropic), October to\n"
    "// December 2026.\n"
)
# (old, new, how many times the old text stands in beta ver01)
TABLE = [
    ('// TESTCHOOSER - beta ver01\n', '// TESTCHOOSER - beta ver02\n', 1),
    ('// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', NOTE + '// beta ver01 (28 Nov 2026): Round 23: THE LABEL, AND NOTHING ELSE.', 1),
    (STATUS_OLD, STATUS_NEW, 1),
    (CREDIT_OLD, CREDIT_NEW, 1),
    ('      "Fleet: TTestLab.  Inference: T-Test μ₁-μ₂.",\n', '      "Fleet: TTestLabG.  Inference: T-Test μ₁-μ₂.",\n', 1),
    ('      "Fleet: TTestLab, pairs in D1 and D2.",\n', '      "Fleet: TTestLabG, pairs in D1 and D2.",\n', 1),
    ('      "Fleet: EpiStats > Risk; Inference χ².",\n', '      "Fleet: ChiTable; EpiStats > Risk; Inference χ².",\n', 1),
    # a number in a comment is a claim: the line of test 1 now has 43 characters, so the comment gives the measure that
    # counts, the pixels (verify_TestChooser_beta_ver02.py measures every line of the 24 pages)
    ('// Each line is at most 42 characters (font 1 from x = 14).\n',
     '// Each line fits its box, 296 px at font 1 from x = 14: the widest is\n'
     '// 209 px (the glyph widths measured on the Virtual Calculator).\n', 1),
]


def make(src):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in TABLE:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in beta ver01, not %d' % (old[:60], k, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


if __name__ == '__main__':
    out = make(old_source())
    path = os.path.join(ROOT, NEW)
    if '--check' in sys.argv:
        same = os.path.exists(path) and io.open(path, encoding='utf-8', newline='').read() == out
        print('the build gives %s byte for byte: %s' % (NEW, same)); sys.exit(0 if same else 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('wrote %s, %d characters (beta ver01: %d)' % (NEW, len(out), len(old_source())))
