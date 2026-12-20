#!/usr/bin/env python3
"""verify/round95/make_drugsamplab_ver02.py -- round 95 (20 Dec 2026): DrugSampLab beta ver02 from ExhibitLab beta ver01.

THE NAME.  Roger decided that the drug-sampling program is called DrugSampLab (recorded in the BUS, the Statisticles AI
Workflow & Handoff Plan, by the Arbiter on 20 Dec 2026; Roger to Claude the same day: "do the DrugSampLab rename now").
The program was SeizureLab until beta 1d (4 Nov 2026) and ExhibitLab from then to beta ver01.  The version number goes
on from ExhibitLab's, as it went on from SeizureLab's at beta 1d, so the file is programs/DrugSampLab_beta_ver02.txt.

Exact replacements, each found exactly as often as the table says, and nothing else: the banner; the Launch line; the
credit for AI assistance (its months, as in round 93); a new entry at the head of the version notes; the line that
says the program was written new; the title page's frame; the eight help pages' headers; the EXPORT; the menu's title;
and the line returned to Home.  The menu's title becomes "DrugSampLab N=100, c=0.95": a CHOOSE title shows 31
characters (tools/prime_facts_v1.py, fact 4), and the old form, "ExhibitLab (N = 1,000, c = 0.95)", already lost its
end once N had four digits; with the longer name, c = 0.95 would have shown as "c = 0.9".  The new form is 28
characters at N = 10,000, the most the set-up form allows.  The Home exports keep their names (EX_N to EX_TLB) and
the routines their sz_ names, so nothing that reads them changes.
Run from the repository's root:  python3 verify/round95/make_drugsamplab_ver02.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'programs/ExhibitLab_beta_ver01.txt', 'programs/DrugSampLab_beta_ver02.txt'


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
    "// beta ver02 (20 Dec 2026): Round 95: THE NAME.  ExhibitLab is now DrugSampLab (Roger's decision, recorded in the\n"
    "//   BUS on 20 Dec 2026; Roger: \"do the DrugSampLab rename now\").  It was SeizureLab until beta 1d (4 Nov 2026) and\n"
    "//   ExhibitLab from then to beta ver01, and its version number goes on from theirs.  What changed: the name in the\n"
    "//   Program Catalog, on the title page, in the eight help pages' headers and in the line returned to Home, and the\n"
    "//   name to type, DrugSampLab().  The menu's title is now \"DrugSampLab N=100, c=0.95\": a CHOOSE title shows 31\n"
    "//   characters, and the old form, \"ExhibitLab (N = 1,000, c = 0.95)\", lost its end once N had four digits (with\n"
    "//   the longer name, c = 0.95 would have shown as c = 0.9).  The Home exports keep their names, EX_N to EX_TLB,\n"
    "//   and the routines their sz_ names, so nothing that reads them changes.  No statement, number or variable\n"
    "//   changed.  verify/verify_DrugSampLab_beta_ver02.py is the check.\n"
)
TABLE = [
    ('// EXHIBITLAB - beta ver01  (28 Nov 2026)\n', '// DRUGSAMPLAB - beta ver02  (20 Dec 2026)\n', 1),
    ('// Launch: ExhibitLab() from the Program Catalog', '// Launch: DrugSampLab() from the Program Catalog', 1),
    ('// source-checking were done with Claude Opus 5.5 (Anthropic), October 2026.\n',
     '// source-checking were done with Claude Opus 5.5 (Anthropic), October to\n// December 2026.\n', 1),
    ('// beta ver01 (28 Nov 2026): Round 23:', NOTE + '// beta ver01 (28 Nov 2026): Round 23:', 1),
    ('//   to see what each one computes; ExhibitLab was then written new in PPL,\n',
     '//   to see what each one computes; this program was then written new in PPL,\n', 1),
    ('sz_Frame("ExhibitLab: how many units to test?");', 'sz_Frame("DrugSampLab: how many units to test?");', 1),
    ('sz_HelpPg("ExhibitLab help ', 'sz_HelpPg("DrugSampLab help ', 8),
    ('EXPORT ExhibitLab()', 'EXPORT DrugSampLab()', 1),
    ('CHOOSE(mnI, "ExhibitLab (N = " + sz_Cm(sz_I(szN)) + ", c = " + sz_G(szC, 2) + ")", {',
     'CHOOSE(mnI, "DrugSampLab N=" + sz_Cm(sz_I(szN)) + ", c=" + sz_G(szC, 2), {', 1),
    ('mnS := "ExhibitLab: N = "', 'mnS := "DrugSampLab: N = "', 1),
]


def make(src):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in TABLE:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in ExhibitLab beta ver01, not %d' % (old[:60], k, n))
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
    print('wrote %s, %d characters (ExhibitLab beta ver01: %d)' % (NEW, len(out), len(old_source())))
