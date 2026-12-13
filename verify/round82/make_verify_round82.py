#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_verify_round82.py -- writes verify/verify_round82_v1.py from round 81's check, verify/verify_round81_v1.py, by
exact, counted replacements: the tables are make_round82.py's, the folder is extras/showcase/, the gate's records are
in verify/round82/, and the names are checked over programs/ and extras/showcase/ together.  Nothing else changes, so
the two showcase programs are checked as the 48 programs of round 81 were: T1 the build, T2 the files' checks, T3 the
room, T4 the same random keys on the old file and on the new one.

    python3 verify/round82/make_verify_round82.py
"""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
s = io.open(os.path.join('verify', 'verify_round81_v1.py'), encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    if s.count(old) != n:
        sys.exit('STOP: found %d, expected %d: %s' % (s.count(old), n, old[:90]))
    s = s.replace(old, new)


# ---- the head ----
i = s.index('"""verify_round81_v1.py'); j = s.index('"""\n', i + 3) + 4
s = s[:i] + '''"""verify_round82_v1.py -- round 82 (13 Dec 2026): "probability" and "proportion" on the screens of two showcase
programs, ChaosLab and LorenzLab, as round 81 gave them to 48 programs of the main set.

Written from round 81's check, verify/verify_round81_v1.py, by verify/round82/make_verify_round82.py (exact, counted
replacements): the tables are verify/round82/make_round82.py's, and the folder is extras/showcase/.  Each program's
arithmetic and behaviour are checked by its own script (verify_ChaosLab_beta_ver02.py, verify_LorenzLab_beta_ver02.py);
this script checks that only words changed.

  T1  THE BUILD.  Each new file is make_round82.make() of its file on main, character for character.  Read back (each
      new text as the old one, the header's new entry taken out), the new file is the old file, character for
      character.  Every line that differs has the same code once the text inside its quotation marks is blanked, or is
      a comment of the header.
  T2  THE FILES' CHECKS.  The gate's records (verify/round82/) say PASS with the kit's lint at 0 errors;
      tools/case_scan_v3.py says of each new file what it says of the old one; tools/fleet_names_v2.py finds nothing
      in programs/ and extras/showcase/ together; tools/screen_text_v1.py passes; and no text on a screen of the new
      files, or of any file of extras/showcase/, says "chance", "chances", "share" or "shares".
  T3  THE ROOM.  Each new line, with its numbers at their widest, is inside the room that its place has (the build's
      FIT table, at the glyph widths of verify/round11/glyph_widths_vc.json).
  T4  THE SAME KEYS.  The monkey of tools/monkey_v1b.py runs each seed on the old file and on the new one: every text
      drawn, every menu and form, every row of soft keys, the returned line and the Home variable at the end must be
      the same in both, once the new file's words are read back as the old ones.

    python3 verify/verify_round82_v1.py [--seeds N] [--only NAME[,NAME...]]       (N 40 by default)
"""
''' + s[j:]
rep("sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round81')); sys.setrecursionlimit(20000)",
    "sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(HERE, 'round81')); sys.path.insert(0, os.path.join(HERE, 'round82'))\n"
    "sys.setrecursionlimit(20000)")
rep("import make_round81 as B  # noqa: E402", "import make_round82 as B  # noqa: E402\nSHOW = os.path.join('extras', 'showcase')")
# ---- the folder ----
rep("os.path.exists(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'))", "os.path.exists(os.path.join(SHOW, B.PROGRAMS[n][1] + '.txt'))")
rep("is no longer in programs/ (a later version", "is no longer in extras/showcase/ (a later version")
rep("NEW = {n: io.open(os.path.join('programs', B.PROGRAMS[n][1] + '.txt')", "NEW = {n: io.open(os.path.join(SHOW, B.PROGRAMS[n][1] + '.txt')")
rep("TMP = tempfile.mkdtemp(prefix='r81_')", "TMP = tempfile.mkdtemp(prefix='r82_')")
rep("'%s: programs/%s.txt is make_round81.make() of %s on main (%s)'", "'%s: extras/showcase/%s.txt is make_round82.make() of %s on main (%s)'")
rep("os.path.join(HERE, 'round81', 'gates', 'gate_%s.txt' % f)", "os.path.join(HERE, 'round82', 'gate_%s.txt' % f)")
rep("os.path.join(TOOLS, 'case_scan_v3.py'), os.path.join('programs', f + '.txt')]", "os.path.join(TOOLS, 'case_scan_v3.py'), os.path.join(SHOW, f + '.txt')]")
rep("    os.path.join('programs', x) for x in os.listdir('programs') if x.endswith('.txt')), capture_output=True, text=True)",
    "    os.path.join(d, x) for d in ('programs', SHOW) for x in os.listdir(d) if x.endswith('.txt')), capture_output=True, text=True)")
rep("'tools/fleet_names_v2.py over programs/: %s'", "'tools/fleet_names_v2.py over programs/ and extras/showcase/: %s'")
rep("                    + [os.path.join('programs', B.PROGRAMS[n][1] + '.txt') for n in NAMES], capture_output=True, text=True)",
    "                    + [os.path.join(SHOW, B.PROGRAMS[n][1] + '.txt') for n in NAMES], capture_output=True, text=True)")
rep("    for x in sorted(os.listdir('programs')):", "    for x in sorted(os.listdir(SHOW)):")
rep("words_left(nm, io.open(os.path.join('programs', x), encoding='utf-8').read())", "words_left(nm, io.open(os.path.join(SHOW, x), encoding='utf-8').read())")
rep("    check(not rest, 'programs/, all %d files: no text on a screen says \"chance\" or \"share\" but the %d texts of the KEEP table'\n"
    "          % (len([x for x in os.listdir('programs') if x.endswith('.txt')]), nk), rest[:6])",
    "    check(not rest, 'extras/showcase/, all %d programs: no text on a screen says \"chance\" or \"share\" (%d texts kept)'\n"
    "          % (len([x for x in os.listdir(SHOW) if x.endswith('.txt')]), nk), rest[:6])")
rep("p2 = os.path.join('programs', B.PROGRAMS[n][1] + '.txt')", "p2 = os.path.join(SHOW, B.PROGRAMS[n][1] + '.txt')")
rep("recp = os.path.join(HERE, 'round81', 'verify_record.json')", "recp = os.path.join(HERE, 'round82', 'verify_record.json')")
left = [l for l in s.split('\n') if "'programs'" in l and 'for d in' not in l]
if left:
    sys.exit('STOP: a line still names programs/: %s' % left[:2])
io.open(os.path.join('verify', 'verify_round82_v1.py'), 'w', encoding='utf-8', newline='\n').write(s)
print('wrote verify/verify_round82_v1.py (%d lines)' % s.count('\n'))
