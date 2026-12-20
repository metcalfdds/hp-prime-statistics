#!/usr/bin/env python3
"""verify/round96/make_dataload_ver02.py -- round 96 (20 Dec 2026): DataLoad beta ver02 from beta ver01.

ONE NAME ON A HELP PAGE.  Help page 4, "Then run", lists the programs that read what DataLoad loads, and its line for
D1 named ExhibitLab.  ExhibitLab is DrugSampLab from round 95 (Roger's decision, recorded in the BUS, the Statisticles
AI Workflow & Handoff Plan, on 20 Dec 2026), so the line now reads "FitCheck, DrugSampLab".  (The note of beta 1d calls
it the third help page; beta 1i made help four pages, and the page that names the programs became the fourth.)

Exact replacements, each found exactly as often as the table says, and nothing else: the banner; the credit for AI
assistance (its months, as in rounds 93 and 95); a new entry at the head of the version notes; and the help line.
Run from the repository's root:  python3 verify/round96/make_dataload_ver02.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'programs/DataLoad_beta_ver01.txt', 'programs/DataLoad_beta_ver02.txt'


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
    "// beta ver02 (20 Dec 2026): Round 96: ONE NAME ON A HELP PAGE.  Help page 4, \"Then run\", named ExhibitLab among the\n"
    "//   programs that read D1, and ExhibitLab is now DrugSampLab (round 95; Roger's decision, recorded in the BUS on\n"
    "//   20 Dec 2026).  The line now reads \"FitCheck, DrugSampLab\".  No other statement, number or word on the screen\n"
    "//   changed.  (The note of beta 1d below calls it the third help page; beta 1i made help four pages, and the page\n"
    "//   that names the programs became the fourth.)  verify/verify_DataLoad_beta_ver02.py is the check.\n"
)
TABLE = [
    ('// DATALOAD - beta ver01\n', '// DATALOAD - beta ver02\n', 1),
    ('// source-checking were done with Claude (Anthropic); beta 1i with\n// Claude Opus 5.5, November 2026.\n',
     '// source-checking were done with Claude (Anthropic); beta 1i and ver02\n'
     '// with Claude Opus 5.5, November and December 2026.\n', 1),
    ('// beta ver01 (28 Nov 2026): Round 23:', NOTE + '// beta ver01 (28 Nov 2026): Round 23:', 1),
    (' TEXTOUT_P("FitCheck, ExhibitLab", G1, 8, 99, 1, ddCOL(3));',
     ' TEXTOUT_P("FitCheck, DrugSampLab", G1, 8, 99, 1, ddCOL(3));', 1),
]


def make(src):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in TABLE:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in DataLoad beta ver01, not %d' % (old[:60], k, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


if __name__ == '__main__':
    out = make(old_source())
    path = os.path.join(ROOT, NEW)
    if '--check' in sys.argv:
        # line endings do not count: git may check text files out with CRLF (core.autocrlf) and keep them with LF
        same = os.path.exists(path) and \
            io.open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n') == out.replace('\r\n', '\n')
        print('the build gives %s byte for byte, line endings aside: %s' % (NEW, same)); sys.exit(0 if same else 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('wrote %s, %d characters (DataLoad beta ver01: %d)' % (NEW, len(out), len(old_source())))
