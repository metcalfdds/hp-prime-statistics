#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_verify_ver02.py -- writes verify/verify_ChaosLab_beta_ver02.py and verify/verify_LorenzLab_beta_ver02.py from beta
ver01's scripts (rounds 77 and 78, read from git at the commit that make_round82.py builds from) by exact, counted replacements:
the names; each text of the screen that round 82 changed, wherever the script expects it or quotes it; and check S11, which now
asks whether the program is make_round82.py's build of beta ver01.  The arithmetic and behaviour checks are untouched, so each
script checks on beta ver02 what it checked on beta ver01, with the new words expected on the screen.

    python3 verify/round82/make_verify_ver02.py
"""
import io, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
sys.path.insert(0, HERE)
import make_round82 as M  # noqa: E402


def derive(name, round_no, ordinal, special):
    low = name.upper()
    s = subprocess.run(['git', 'show', '%s:verify/verify_%s_beta_ver01.py' % (M.BASE, name)], capture_output=True, text=True, check=True).stdout

    def rep(old, new, n=1):
        nonlocal s
        if s.count(old) != n:
            sys.exit('STOP: %s: found %d, expected %d: %s' % (name, s.count(old), n, old[:90]))
        s = s.replace(old, new)

    # ---- the names ----
    rep('"""verify_%s_beta_ver01.py -- checks %s beta ver01 (9 Dec 2026, round %d), a %s showcase program for the'
        % (name, name, round_no, ordinal),
        '"""verify_%s_beta_ver02.py -- checks %s beta ver02 (13 Dec 2026, round 82: the book\'s words on its screens, "probability" and\n'
        '"proportion" where they said "chance" and "share"; written from beta ver01\'s script of round %d by\n'
        'verify/round82/make_verify_ver02.py, which changed the names and the words that the script expects on the screen), a %s\n'
        'showcase program for the' % (name, name, round_no, ordinal))
    rep('    python3 verify/verify_%s_beta_ver01.py ' % name, '    python3 verify/verify_%s_beta_ver02.py ' % name, 2)
    rep("PROG = os.path.join('extras', 'showcase', '%s_beta_ver01.txt')\nNAME = '%s_beta_ver01'" % (name, name),
        "PROG = os.path.join('extras', 'showcase', '%s_beta_ver02.txt')\nNAME = '%s_beta_ver02'" % (name, name))
    rep("    zp = os.path.join('extras', 'showcase', '%s_beta_ver01_checked.zip')" % name, "    zp = os.path.join('extras', 'showcase', '%s_beta_ver02_checked.zip')" % name)
    rep("            data = z.read('%s_beta_ver01.hpprgm')" % name, "            data = z.read('%s_beta_ver02.hpprgm')" % name)
    rep("    check('Z1 extras/showcase/%s_beta_ver01_checked.zip holds" % name, "    check('Z1 extras/showcase/%s_beta_ver02_checked.zip holds" % name)
    # ---- S1: the header ----
    rep("the header names %s beta ver01, its date, Roger\\'s words, the sources and this script; the '\n"
        "      'opening page says \"beta ver01\"; no line names a later version'," % name,
        "the header names %s beta ver02, its date, Roger\\'s words, the sources, what changed and this script; '\n"
        "      'the opening page says \"beta ver02\"; no line names a later version'," % name)
    rep("'// %s - beta ver01' in SRC" % low, "'// %s - beta ver02' in SRC" % low)
    rep("      and '// beta ver01 (9 Dec 2026): first version.' in SRC and",
        "      and '// beta ver02 (13 Dec 2026): \"PROBABILITY\" AND \"PROPORTION\" ON THE' in SRC and '\"Well,change' in SRC\n"
        "      and '// beta ver01 (9 Dec 2026): first version.' in SRC and")
    rep("'verify_%s_beta_ver01.py " % name, "'verify_%s_beta_ver02.py " % name)
    rep("and 'TEXTOUT_P(\"beta ver01\", G1, 244, 14, 1, %sGRAY, 64);' in SRC and not re.findall(r'beta ver0[2-9]', SRC))" % special['prefix'],
        "and 'TEXTOUT_P(\"beta ver02\", G1, 244, 14, 1, %sGRAY, 64);' in SRC and not re.findall(r'beta ver0[3-9]', SRC))" % special['prefix'])
    # ---- S11: the build ----
    i = s.index("mk = subprocess.run([sys.executable, os.path.join('verify', 'round%d', '%s'), '--check']" % (round_no, special['maker']))
    j = s.index('\n', s.index('mk.stdout[-300:] + mk.stderr[-300:])', i)) + 1
    s = (s[:i] +
         "mk = subprocess.run([sys.executable, os.path.join('verify', 'round82', 'make_round82.py'), '--check'], capture_output=True, text=True)\n"
         "check('S11 the program is what verify/round82/make_round82.py builds from beta ver01 on main by its counted replacements, byte for byte, '\n"
         "      'with every new line measured in the room of its place; and beta ver01 on main is the file that round %d\\'s script wrote from its '\n"
         "      'template (its own script checked that there)',\n"
         "      mk.returncode == 0 and '%s_beta_ver02 SAME' in mk.stdout, mk.stdout[-300:] + mk.stderr[-300:])\n" % (round_no, name) + s[j:])
    # ---- the texts that changed, wherever the script expects or quotes one ----
    counts = []
    for a, b, n in M.PROGRAMS[name][3]:
        if not (a.startswith('"') and a.endswith('"')):
            continue
        ia, ib = a[1:-1], b[1:-1]
        c = 0
        for esc in (lambda t: t, lambda t: t.replace("'", "\\'")):
            if esc(ia) in s and (esc(ia) != ia or "'" not in ia):
                c += s.count(esc(ia)); s = s.replace(esc(ia), esc(ib))
        counts.append((c, ia))
    for old, new, n in special['texts']:
        rep(old, new, n)
    io.open(os.path.join('verify', 'verify_%s_beta_ver02.py' % name), 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote verify/verify_%s_beta_ver02.py (%d lines)' % (name, s.count('\n')))
    print('  changed texts of the screen found in the script: %s' % '; '.join('%d x "%s"' % (c, t[:34]) for c, t in counts if c))
    # what is left: a string of the script that still says one of the two words is listed, to be read
    left = [(k + 1, l.strip()[:150]) for k, l in enumerate(s.split('\n')) if re.search(r'\bchances?\b|\bshares?\b', l, re.I)
            and re.search(r'''['"][^'"]*\b(chances?|shares?)\b''', l, re.I)]
    for k, l in left:
        print('  still says one of the two words, line %d: %s' % (k, l))


derive('ChaosLab', 77, 'fifth', {'prefix': 'kg', 'maker': 'make_chaoslab.py', 'texts': [
    # the soft key and the menu's item (their replacements in the build are not whole quoted texts)
    ("['Step', '+1,000', 'Rule', 'Shares', 'Help', 'Menu']", "['Step', '+1,000', 'Rule', 'Bars', 'Help', 'Menu']", 1),
    ("cs_[0] == ['Clear the points', 'Chances: load corner A', 'Colors: all points blue',", "cs_[0] == ['Clear the points', 'Probabilities: load corner A', 'Colors: all points blue',", 1),
    ("and cs_[2][1] == 'Chances: make them equal' and", "and cs_[2][1] == 'Probabilities: make equal' and", 1),
    ("Esc changes nothing; \"Chances: load corner A\" starts afresh, the band says \"%s\", and the item '\n"
     "      'then reads \"Chances: make them equal\";",
     "Esc changes nothing; \"Probabilities: load corner A\" starts afresh, the band says \"%s\", and the item '\n"
     "      'then reads \"Probabilities: make equal\";", 1),
    # pieces of changed lines that the script expects
    ("'Chance and the long run'", "'Probability and the long run'", 2),
    ("labels_ == sorted(['Step', '+1,000', 'Rule', 'Shares', 'Game', 'Help', 'Menu'])", "labels_ == sorted(['Step', '+1,000', 'Rule', 'Bars', 'Game', 'Help', 'Menu'])", 1),
    ("'The chances are 0.01, 0.85, 0.07 and 0.07.' in alltext", "'The probabilities are 0.01, 0.85, 0.07 and 0.07.' in alltext", 1),
]})
derive('LorenzLab', 78, 'sixth', {'prefix': 'zx', 'maker': 'make_lorenzlab.py', 'texts': [
    ("'A forecast is a chance'", "'A forecast is a probability'", 1),
]})
