#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_verify_ver03.py -- writes verify/verify_ChaosLab_beta_ver03.py from beta ver02's script (round 82, read from git at
the commit that make_round83.py builds from) by exact, counted replacements: the names, check S11 (the build is round 83's),
and a new part L for what beta ver03 changed, the place of a bar's percent on the page of bars.

    python3 verify/round83/make_verify_ver03.py
"""
import io, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
sys.path.insert(0, HERE)
import make_round83 as M  # noqa: E402
s = subprocess.run(['git', 'show', '%s:verify/verify_ChaosLab_beta_ver02.py' % M.BASE], capture_output=True, text=True, check=True).stdout


def rep(old, new, n=1):
    global s
    if s.count(old) != n:
        sys.exit('STOP: found %d, expected %d: %s' % (s.count(old), n, old[:90]))
    s = s.replace(old, new)


# ---- the names ----
rep('"""verify_ChaosLab_beta_ver02.py -- checks ChaosLab beta ver02 (13 Dec 2026, round 82: the book\'s words on its screens, "probability" and\n'
    '"proportion" where they said "chance" and "share"; written from beta ver01\'s script of round 77 by\n'
    'verify/round82/make_verify_ver02.py, which changed the names and the words that the script expects on the screen), a fifth\n',
    '"""verify_ChaosLab_beta_ver03.py -- checks ChaosLab beta ver03 (13 Dec 2026, round 83: on the page of bars a bar\'s percent keeps\n'
    'clear of the black line at the corner\'s probability; written from beta ver02\'s script of round 82 by\n'
    'verify/round83/make_verify_ver03.py, with part L new; beta ver02\'s script was beta ver01\'s of round 77 with the book\'s words), a fifth\n')
rep('  D  layout, and Z the checked file, as SpatterLab\'s script.\n',
    '  L  the percent above a bar (beta ver03): for every proportion, on five rules, the ink of a bar\'s percent keeps at least 2 rows\n'
    '     clear of the black line of the corner\'s probability and ends above its own bar; the percent stands where beta ver02 put it\n'
    '     unless the bar ends 3 to 16 pixels under the line; and beta ver02, run through the same sweep, lets the line through.\n'
    '  D  layout, and Z the checked file, as SpatterLab\'s script.\n')
rep('    python3 verify/verify_ChaosLab_beta_ver02.py ', '    python3 verify/verify_ChaosLab_beta_ver03.py ', 2)
rep("PROG = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver02.txt')\nNAME = 'ChaosLab_beta_ver02'",
    "PROG = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver03.txt')\nNAME = 'ChaosLab_beta_ver03'")
rep("    zp = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver02_checked.zip')", "    zp = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver03_checked.zip')")
rep("            data = z.read('ChaosLab_beta_ver02.hpprgm')", "            data = z.read('ChaosLab_beta_ver03.hpprgm')")
rep("    check('Z1 extras/showcase/ChaosLab_beta_ver02_checked.zip holds", "    check('Z1 extras/showcase/ChaosLab_beta_ver03_checked.zip holds")
# ---- S1: the header ----
rep("the header names ChaosLab beta ver02, its date, Roger\\'s words, the sources, what changed and this script; '\n"
    "      'the opening page says \"beta ver02\"; no line names a later version',",
    "the header names ChaosLab beta ver03, its date, Roger\\'s words, the sources, what changed in beta ver02 and in '\n"
    "      'beta ver03, and this script; the opening page says \"beta ver03\"; no line names a later version',")
rep("'// CHAOSLAB - beta ver02' in SRC", "'// CHAOSLAB - beta ver03' in SRC")
rep("      and '// beta ver02 (13 Dec 2026): \"PROBABILITY\" AND \"PROPORTION\" ON THE' in SRC and '\"Well,change' in SRC\n",
    "      and '// beta ver03 (13 Dec 2026): ON THE PAGE OF BARS, A PERCENT KEEPS' in SRC\n"
    "      and '// beta ver02 (13 Dec 2026): \"PROBABILITY\" AND \"PROPORTION\" ON THE' in SRC and '\"Well,change' in SRC\n")
rep("'verify_ChaosLab_beta_ver02.py ", "'verify_ChaosLab_beta_ver03.py ")
rep("and 'TEXTOUT_P(\"beta ver02\", G1, 244, 14, 1, kgGRAY, 64);' in SRC and not re.findall(r'beta ver0[3-9]', SRC))",
    "and 'TEXTOUT_P(\"beta ver03\", G1, 244, 14, 1, kgGRAY, 64);' in SRC and not re.findall(r'beta ver0[4-9]', SRC))")
# ---- S11: the build ----
i = s.index("mk = subprocess.run([sys.executable, os.path.join('verify', 'round82', 'make_round82.py'), '--check']")
j = s.index('\n', s.index('mk.stdout[-300:] + mk.stderr[-300:])', i)) + 1
s = (s[:i] +
     "mk = subprocess.run([sys.executable, os.path.join('verify', 'round83', 'make_round83.py'), '--check'], capture_output=True, text=True)\n"
     "check('S11 the program is what verify/round83/make_round83.py builds from beta ver02 (round 82\\'s commit) by its counted replacements, byte '\n"
     "      'for byte; beta ver02 was round 82\\'s build of beta ver01, and beta ver01 the file that round 77\\'s script wrote from its template',\n"
     "      mk.returncode == 0 and 'ChaosLab_beta_ver03 SAME' in mk.stdout, mk.stdout[-300:] + mk.stderr[-300:])\n" + s[j:])
# ---- L: the percent above a bar ----
rep("# ================================================================ D. layout\n",
    io.open(os.path.join(HERE, 'part_L.py.txt'), encoding='utf-8').read() + "# ================================================================ D. layout\n")
io.open(os.path.join('verify', 'verify_ChaosLab_beta_ver03.py'), 'w', encoding='utf-8', newline='\n').write(s)
print('wrote verify/verify_ChaosLab_beta_ver03.py (%d lines)' % s.count('\n'))
