#!/usr/bin/env python3
"""make_jurylab_ver03.py -- JuryLab beta ver03 from beta ver02: the repair of the stop, "in the group" for typed numbers, and the new
version number (25 December 2026).

Beta ver02 is written again by verify/jurylab_ver02/make_jurylab.py, from its template and its words, and eleven places are changed,
each of which must stand in it exactly once.  Never edit the program by hand.

    python3 verify/jurylab_ver03/make_jurylab_ver03.py            writes candidates/JuryLab_beta_ver03.txt
    python3 verify/jurylab_ver03/make_jurylab_ver03.py --check    says whether the file is what this script writes"""
import importlib.util, io, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); V2 = os.path.join(REPO, 'verify', 'jurylab_ver02')
sys.path.insert(0, V2); spec = importlib.util.spec_from_file_location('make_jurylab_two', os.path.join(V2, 'make_jurylab.py')); TWO = importlib.util.module_from_spec(spec); spec.loader.exec_module(TWO); sys.path.remove(V2)
OUT = os.path.join(REPO, 'candidates', 'JuryLab_beta_ver03.txt')
if not os.path.exists(OUT): OUT = os.path.join(HERE, 'JuryLab_beta_ver03.txt')      # it lies here since beta ver04 took its place in candidates/
CHANGES = [
    # ---- the repair: ROUND takes at most 12 decimals on the Prime, and 13 or more is "Invalid input", which ends the program
    ('  IF rdD >= 0 THEN RETURN ROUND(rdV, rdD); END;\n',
     '  IF rdD >= 0 THEN RETURN ROUND(rdV, MIN(12, rdD)); END;    // 12 is the most that ROUND takes\n'),
    # ---- typed numbers have no name for the group, and the pages said "33.33% the group"
    ('// The percents side by side.\njbRates()\n',
     '// The group after a number.  Typed numbers have no name for it, and\n// then it reads "33.33% in the group".\njbGrp(gpS)\nBEGIN\n'
     '  RETURN IFTE(jbGr(gpS) == "the group", "in ", "") + jbGr(gpS);\nEND;\n\n// The percents side by side.\njbRates()\n'),
    ('+ "% " + jbGr(1) + ". The pool: " +', '+ "% " + jbGrp(1) + ". The pool: " +'),
    ('+ " " + jbGr(3) + ". The jury: " +', '+ " " + jbGrp(3) + ". The jury: " +'),
    ('+ jbF(jbPa(jbSt), 0) + " " + jbGr(jbSt) + ", or " +', '+ jbF(jbPa(jbSt), 0) + " " + jbGrp(jbSt) + ", or " +'),
    ('+ "% " + jbGr(1) + ".", "Each deal strikes "', '+ "% " + jbGrp(1) + ".", "Each deal strikes "'),
    # ---- the version number, in the header, on the opening page and in Help 10
    ('// JURYLAB - beta ver02\n', '// JURYLAB - beta ver03\n'),
    ('TEXTOUT_P("beta ver02", G1,', 'TEXTOUT_P("beta ver03", G1,'),
    ('JuryLab beta ver02, December', 'JuryLab beta ver03, December'),
    # ---- the header: what has run, and what changed
    ('//   Beta ver02 has run in PC simulation only.  The Virtual Calculator\n//   and physical G1/G2 and iOS testing remain open.  See the change\n'
     '//   note: docs/changes/JuryLab_beta_ver02_CHANGES.md.\n',
     '//   Beta ver03 has run on the Virtual Calculator (25 December 2026).\n//   Physical G1/G2 and iOS testing remain open.  See the change\n'
     '//   note: docs/changes/JuryLab_beta_ver03_CHANGES.md.\n'),
    ("// beta ver02 (25 Dec 2026): ChatGPT's wording for the screens, Help, the\n",
     '// beta ver03 (25 Dec 2026): a very small probability no longer stops\n//   the program.  jbRd asked ROUND for 13 decimals or more when a\n'
     '//   probability was below 0.00000000001, and the Prime takes 12.\n//   With typed numbers the pages say "33.33% in the group".\n'
     "// beta ver02 (25 Dec 2026): ChatGPT's wording for the screens, Help, the\n"),
]


def build():
    s = TWO.build()
    for old, new in CHANGES:
        if s.count(old) != 1: sys.exit('%d places read %r' % (s.count(old), old[:60]))
        s = s.replace(old, new)
    return s


if __name__ == '__main__':
    s = build()
    if '--check' in sys.argv:
        ok = os.path.exists(OUT) and io.open(OUT, encoding='utf-8').read() == s; print('the file is what this script writes' if ok else 'THE FILE DIFFERS'); sys.exit(not ok)
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(s); print('wrote', os.path.relpath(OUT, REPO), len(s), 'characters,', s.count('\n'), 'lines')
