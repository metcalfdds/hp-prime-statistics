#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round83.py -- round 83 (13 Dec 2026): ChaosLab beta ver03.  On the page of bars, a bar's percent keeps clear of
the black line at the corner's probability.

Seen on the Virtual Calculator in round 82 (verify/round82/vc/chaos_bars.png): the third bar stood at 31.5%, a little
under its black line at 33.3%, and the line ran through "31.5%".  The page draws a bar's percent 13 pixels above the
top of the bar and draws the black line afterwards, 2 pixels thick, at the corner's probability.  On that capture a
percent drawn at y has its ink in the 8 rows y to y + 7, so the line meets the percent when the bar ends 6 to 14
pixels under the line, and touches it at 5 and at 15.  The code of the page was beta ver01's, line for line.

The mend: when a bar ends 3 to 16 pixels under its black line, the percent stands above the line (its ink ends 3
rows above the line) instead of above the bar.  In every other case it stands where it stood.  Two more locals in
kgShares, three statements, and nothing else: no word, no number and no key changed.

The program is built from beta ver02 as round 82's first commit has it (BASE) by exact, counted replacements, written
as extras/showcase/ChaosLab_beta_ver03.txt, and beta ver02's file is removed (git keeps it).

    python3 verify/round83/make_round83.py            (build)
    python3 verify/round83/make_round83.py --check    (build in memory and compare with extras/showcase/)
"""
import io, os, subprocess, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
BASE = os.environ.get('R83_BASE', '3caa252')       # round 82, part 1: ChaosLab beta ver02
OLD, NEW = 'ChaosLab_beta_ver02', 'ChaosLab_beta_ver03'
SHOW = 'extras/showcase'


def old_source():
    s = subprocess.run(['git', 'show', BASE + ':%s/%s.txt' % (SHOW, OLD)], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    assert s, OLD
    return s


ENTRY = ''.join(('// ' if i == 0 else '//   ') + l + '\n' for i, l in enumerate(textwrap.wrap(
    'beta ver03 (13 Dec 2026): ON THE PAGE OF BARS, A PERCENT KEEPS CLEAR OF THE BLACK LINE.  A bar\'s percent stood above the top of its bar, and the black '
    'line at the corner\'s probability was drawn after it, so when a bar ended 6 to 14 pixels under its line, the line ran through the percent (seen on the '
    'Virtual Calculator in round 82: "31.5%" under the line at 33.3%).  Now, when a bar ends 3 to 16 pixels under its line, the percent stands above the '
    'line.  No word, no number and no key changed.', 64)))

LABEL_OLD = '      TEXTOUT_P(kgF(100 * shV, 1) + "%", G1, ROUND(shX + 0.5 * shW, 0) - 17, shY - 13, 1, kgBLK, 36);\n'
LABEL_NEW = ('      // The percent stands above its bar.  When the bar ends 3 to 16\n'
             '      // pixels under the black line of the corner\'s probability, the\n'
             '      // percent stands above that line, so that the line does not run\n'
             '      // through it (beta ver03).\n'
             '      shP := 190 - ROUND(150 * kgPr(shK) / shT, 0);\n'
             '      shL := shY;\n'
             '      IF shY > shP + 2 AND shY < shP + 17 THEN shL := shP + 2; END;\n'
             '      TEXTOUT_P(kgF(100 * shV, 1) + "%", G1, ROUND(shX + 0.5 * shW, 0) - 17, shL - 13, 1, kgBLK, 36);\n')
REPS = [
    ('// CHAOSLAB - beta ver02\n', '// CHAOSLAB - beta ver03\n', 1),
    ('//   verify_ChaosLab_beta_ver02.py checks', '//   verify_ChaosLab_beta_ver03.py checks', 2),
    ('TEXTOUT_P("beta ver02", G1, 244, 14, 1, kgGRAY, 64);', 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, kgGRAY, 64);', 1),
    ('  LOCAL shY, shV;\n', '  LOCAL shY, shV, shP, shL;\n', 1),
    (LABEL_OLD, LABEL_NEW, 1),
]


def make(s):
    for a, b, n in REPS:
        c = s.count(a)
        if c != n:
            raise SystemExit('BUILD STOPPED: %d matches (wanted %d): %r' % (c, n, a[:80]))
        s = s.replace(a, b)
    head = s.index('\nEXPORT ')
    i = s.rindex('\n// beta ver', 0, head)
    j = s.index('// ====', i)                      # the entry goes after the last one, before the header's closing line
    return s[:j] + ENTRY + s[j:]


if __name__ == '__main__':
    s = make(old_source())
    p = os.path.join(ROOT, SHOW, NEW + '.txt')
    if '--check' in sys.argv:
        same = os.path.exists(p) and io.open(p, encoding='utf-8', newline='').read() == s
        print('%s %s' % (NEW, 'SAME' if same else 'DIFFERS'))
        sys.exit(0 if same else 1)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    o = os.path.join(ROOT, SHOW, OLD + '.txt')
    if os.path.exists(o):
        os.remove(o)
    print('%s written, %d lines, %d replacements and the header\'s entry of %d lines; %s removed' % (NEW, s.count('\n'), len(REPS), ENTRY.count('\n'), OLD))
