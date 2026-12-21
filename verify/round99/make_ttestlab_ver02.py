#!/usr/bin/env python3
"""verify/round99/make_ttestlab_ver02.py -- round 99 (20 Dec 2026): TTestLab beta ver02 from beta ver01.

ESC GOES BACK ONE STEP.  The main menu's "Choose the test" leads to a second menu, "Which test?", then (for two means)
the flowchart, a data form and the tails menus.  Esc in any of them ended the program with "TTestLab: cancelled", so a
student who opened "Which test?" to look and pressed Esc lost the program (the usability check on the Virtual
Calculator, 20 Dec 2026, found it in TTestLabG first).  They are now asked inside the main menu's loop: Esc in any of
them comes back to the main menu, and Esc there still ends the program, as in the rest of the book's programs.
TTestLabG beta ver02, the general version, is built from this file by tools/make_tlg1_v8.py.

Exact replacements, each found exactly as often as the table says, and nothing else: the banner, a new entry at the head
of the version notes, and three places in TTESTLAB().
Run from the repository's root:  python3 verify/round99/make_ttestlab_ver02.py [--check]
"""
import io, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def old_source(rel):
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read()
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is neither in programs/ nor in git' % rel)


def make(src, table, label):
    crlf = '\r\n' in src
    s = src.replace('\r\n', '\n')
    for old, new, n in table:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in %s, not %d' % (old[:60], k, label, n))
        s = s.replace(old, new)
    return s.replace('\n', '\r\n') if crlf else s


def main(old_rel, new_rel, table, label):
    out = make(old_source(old_rel), table, label)
    path = os.path.join(ROOT, new_rel)
    if '--check' in sys.argv:
        # line endings do not count: git may check text files out with CRLF (core.autocrlf) and keep them with LF
        same = os.path.exists(path) and \
            io.open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n') == out.replace('\r\n', '\n')
        print('the build gives %s byte for byte, line endings aside: %s' % (new_rel, same)); sys.exit(0 if same else 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
    print('wrote %s, %d characters (%s: %d)' % (new_rel, len(out), label, len(old_source(old_rel))))


OLD, NEW = 'programs/TTestLab_beta_ver01.txt', 'programs/TTestLab_beta_ver02.txt'
NOTE = (
    "// beta ver02 (20 Dec 2026): Round 99: ESC GOES BACK ONE STEP.  Esc in the second menu, \"Which test?\", in the\n"
    "//   flowchart, in a data form or in the tails menus ended the program (\"TTestLab: cancelled\"); a student who\n"
    "//   opened \"Which test?\" to look lost the program (the usability check on the Virtual Calculator, 20 Dec\n"
    "//   2026).  They are now asked inside the main menu's loop, so Esc in any of them comes back to the main menu;\n"
    "//   Esc there still ends the program.  Three places in TTESTLAB(); no other statement, number or word on the\n"
    "//   screen changed.  TTestLabG beta ver02 is built from this version by tools/make_tlg1_v8.py.\n"
    "//   verify/verify_TTestLab_beta_ver02.py is the check.\n"
)
TABLE = [
    ('// TTESTLAB - beta ver01\n', '// TTESTLAB - beta ver02\n', 1),
    ('// beta ver01 (28 Nov 2026): Round 23:', NOTE + '// beta ver01 (28 Nov 2026): Round 23:', 1),
    (' LOCAL ms, mt, mx;\n', ' LOCAL ms, mt, mx, mgo;\n', 1),
    ('  ms := 0;\n  CHOOSE(ms,"TTestLab: tests in 5 steps",',
     '  ms := 0; mt := 0; mgo := 0;\n  CHOOSE(ms,"TTestLab: tests in 5 steps",', 1),
    (' UNTIL ms <> 6 AND (ms <> 5 OR mx > 0);\n'
     ' IF ms == 0 THEN RETURN "TTestLab: cancelled"; END;\n'
     ' IF ms == 1 THEN\n'
     '  mt := tt_Pick();\n'
     '  IF mt == 0 THEN RETURN "TTestLab: cancelled"; END;\n'
     '  ttTY := mt;\n'
     '  IF tt_AskData() == 0 THEN RETURN "TTestLab: cancelled"; END;\n'
     '  IF tt_AskTails() == 0 THEN RETURN "TTestLab: cancelled"; END;\n'
     ' END;\n',
     '  // beta ver02: the test, its numbers and its tails are asked inside\n'
     '  // this loop, so that Esc in any of them comes back to this menu (it\n'
     '  // ended the program); Esc in this menu still ends it\n'
     '  IF ms == 1 THEN\n'
     '   mt := tt_Pick();\n'
     '   IF mt > 0 THEN\n'
     '    ttTY := mt;\n'
     '    IF tt_AskData() > 0 THEN\n'
     '     IF tt_AskTails() > 0 THEN mgo := 1; END;\n'
     '    END;\n'
     '   END;\n'
     '  END;\n'
     ' UNTIL ms == 0 OR (ms >= 2 AND ms <= 4) OR (ms == 5 AND mx > 0) OR mgo == 1;\n'
     ' IF ms == 0 THEN RETURN "TTestLab: cancelled"; END;\n', 1),
]

if __name__ == '__main__':
    main(OLD, NEW, TABLE, 'TTestLab beta ver01')