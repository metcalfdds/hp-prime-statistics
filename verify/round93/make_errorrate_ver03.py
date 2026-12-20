#!/usr/bin/env python3
"""verify/round93/make_errorrate_ver03.py -- round 93 (19 Dec 2026): ErrorRate beta ver03 from beta ver02.

The last line of help page 10, "Three engines", said "It has run on the Virtual Calculator."  ErrorRate has also run on
Roger's G1: beta 1j went down the cable with the Prime Loader v2g on 18 Nov 2026 (Advanced 1: EpiStats, ErrorRate,
TrendTest; prime-loader/usb/logs/PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt, 115,298 characters, the size of
programs/ErrorRate_beta1j.txt at 98b4b7d less its last newline), and Roger reported that ErrorRate and TrendTest ran
(prime-loader/usb/README.md, "What ran afterwards").  Since beta 1j one statement was added (beta 1k: the four Home
settings at the start), with the label (ver01) and words on the screen (ver02).  The book's checklist for the next
draft asks for this test status (the BUS, 19 Dec 2026, Appendix A), so the line now names the G1.

Exact replacements, each found exactly as often as the table says, and nothing else: the banner's label; a new entry
at the head of the version notes; the header's status sentence, which said nothing had run on a G1 or G2; the credit
for AI assistance in the house's words (it goes into a header at the program's next version, as in round 87); and the
help line.  The new line is 272 px at font 1, of the 296 px its TEXTOUT_P allows (verify/round81/fit.py).
Run from the repository's root:  python3 verify/round93/make_errorrate_ver03.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'programs/ErrorRate_beta_ver02.txt', 'programs/ErrorRate_beta_ver03.txt'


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
    "// beta ver03 (19 Dec 2026): Round 93: help page 10 names the G1.  Its last line said \"It has run on the Virtual\n"
    "//   Calculator.\"  It now says \"It has run on the Virtual Calculator and on an HP Prime G1.\", because beta 1j went\n"
    "//   onto Roger's G1 by the Prime Loader's cable on 18 Nov 2026 and ran there (prime-loader/usb/logs/\n"
    "//   PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt; prime-loader/usb/README.md, \"What ran afterwards\").  Since\n"
    "//   beta 1j one statement was added (beta 1k, the four Home settings), with the label and words on the screen.\n"
    "//   Not yet seen: a run on a G2, and whether the MicroPython simulation ran on the G1.  Only that line changed,\n"
    "//   with the label, this note, the header's status sentence and the credit for AI assistance: no statement,\n"
    "//   number or variable.  verify/verify_ErrorRate_beta_ver03.py is the check.\n"
)
STATUS_OLD = "//   in the PC harness), and nothing has run on a G1 or G2.  It was\n"
STATUS_NEW = ("//   in the PC harness), and nothing had run on a G1 or G2 then\n"
              "//   (beta 1j ran on the author's G1 on 18 Nov 2026: beta ver03,\n"
              "//   below).  It was\n")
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
TABLE = [
    ('// ERRORRATE LAB - beta ver02\n', '// ERRORRATE LAB - beta ver03\n', 1),
    ('// beta ver02 (13 Dec 2026): Round 81:', NOTE + '// beta ver02 (13 Dec 2026): Round 81:', 1),
    (STATUS_OLD, STATUS_NEW, 1),
    (CREDIT_OLD, CREDIT_NEW, 1),
    ('    "It has run on the Virtual Calculator."},\n',
     '    "It has run on the Virtual Calculator and on an HP Prime G1."},\n', 1),
]


def make(src):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in TABLE:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in beta ver02, not %d' % (old[:60], k, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


if __name__ == '__main__':
    out = make(old_source())
    path = os.path.join(ROOT, NEW)
    if '--check' in sys.argv:
        same = os.path.exists(path) and io.open(path, encoding='utf-8', newline='').read() == out
        print('the build gives %s byte for byte: %s' % (NEW, same)); sys.exit(0 if same else 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('wrote %s, %d characters (beta ver02: %d)' % (NEW, len(out), len(old_source())))
