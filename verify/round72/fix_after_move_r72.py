#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fix_after_move_r72.py -- round 72: what the first run of rerun_verify_r72.py found after the move, and the mends, by
exact replacements counted in each file.

1. THE PROGRAM IS NOW ONE OF "THE OTHERS".  The verify scripts of 17 of the 28 compare the program's names with every
   word of the other programs: glob('programs/*.txt') and the other candidates.  Written when the program stood in
   candidates/, they did not leave it out of programs/*.txt, and after the move each found its own names in its own file
   (BenfordLab's S8: "none of BenfordLab's routines ... is spelled like any word of the other 64 programs" failed, with
   every name in BenfordLab_beta_ver01.txt).  Each of the three places that reads programs/*.txt now leaves out the
   program's own file (PROG), as the place that reads candidates/ always did.
2. PATHS BUILT FROM A NAME.  verify_round44_v1.py and verify_round68_caps_v1.py build a program's path from a variable
   (os.path.join('candidates', path)), which make_round72.py's replacements, written for paths that name the file,
   did not reach.  They read programs/ and verify/round72/checked/ now.  A path for an older version (round 68's
   oldfile(), which looks in candidates/ and then in git) is left alone.
3. A VERSION THAT IS GONE.  verify_round44_v1.py checks seven programs, one of them TippettLab beta ver02, which round
   68 replaced with beta ver03 (whose check is verify_round68_caps_v1.py): it could not run since round 68.  It now
   checks the programs whose round-44 file is in programs/ and says which one it leaves out, and why.
4. WORDS IN COMMENTS AND IN QUOTED TEXT: see step 4 below.
5. AN OLDER VERSION OF ANOTHER PROGRAM, and 6. ROUND 44'S BUILD: see below.  Each of these could not run since round 68.

    python3 verify/round72/fix_after_move_r72.py
"""
import io, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


EDITED = set()


def edit(p, reps):
    EDITED.add(p)
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b, n in reps:
        if s.count(b) >= n and (a in b or s.count(a) == 0):     # made already: run again, the script changes nothing
            continue
        c = s.count(a)
        if c != n:
            sys.exit('fix_after_move_r72: %s: the old text stands %d times, not %d: %r' % (p, c, n, a[:90]))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


OTHERS = ['BenfordLab_beta_ver01', 'MetaLab_beta_ver01', 'IDLab_beta_ver02', 'TankLab_beta_ver01', 'MontyLab_beta_ver01',
          'ConfoundLab_beta_ver01', 'RTMLab_beta_ver01', 'MeasureLab_beta_ver01', 'SeriesLab_beta_ver01',
          'DesignChooser_beta_ver01', 'RateLab_beta_ver01', 'HotSpotLab_beta_ver01', 'NetworkLab_beta_ver01',
          'RRLab_beta_ver01', 'GraphLab_beta_ver01', 'CheckLab_beta_ver01', 'FinanceLab_beta_ver10']
for f in OTHERS:
    edit('verify/verify_%s.py' % f, [
        ("glob.glob('programs/*.txt')",
         "[p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]", 3)])

edit('verify/verify_round68_caps_v1.py', [
    ("os.path.join('candidates', path)", "os.path.join('programs', path)", 4),
    ("os.path.join('candidates', new)", "os.path.join('programs', new)", 3),
    ("zp = os.path.join('candidates', stem + '_checked.zip')", "zp = os.path.join('verify', 'round72', 'checked', stem + '_checked.zip')", 1),
])
edit('verify/verify_round44_v1.py', [
    ("os.path.join('candidates', B.PROGRAMS[n][1] + '.txt')", "os.path.join('programs', B.PROGRAMS[n][1] + '.txt')", 4),
    ("os.path.join('candidates', f + '.txt')", "os.path.join('programs', f + '.txt')", 1),
    ("NAMES = [n for n in B.PROGRAMS if not ONLY or n == ONLY]\n",
     "NAMES = [n for n in B.PROGRAMS if not ONLY or n == ONLY]\n"
     "# round 72: a program whose round-44 version is no longer the newest (TippettLab beta ver02, which round 68 replaced\n"
     "# with beta ver03, checked by verify_round68_caps_v1.py) is left out, because its file is in git only\n"
     "GONE = [n for n in NAMES if not os.path.exists(os.path.join('programs', B.PROGRAMS[n][1] + '.txt'))]\n"
     "NAMES = [n for n in NAMES if n not in GONE]\n"
     "for n in GONE:\n"
     "    print('NOTE %s: %s.txt is no longer in programs/ (a later version replaced it), so it is not checked here' % (n, B.PROGRAMS[n][1]))\n", 1),
])
# 4. WORDS IN COMMENTS AND IN QUOTED TEXT.  Each of the 17 compares the program's names with every word of the other
#    programs, comments and quoted text too.  Programs written after a script last ran name the program in those places:
#    DiceLab beta ver02 names BenfordLab's routine bjUpper in two comments, as the model for its tail sums; the other
#    five games name TankLab in their headers ("The second game, after TankLab"); DesignChooser's pages say "Try:
#    ConfoundLab, RTMLab."; SeriesLab's says "(RTMLab)".  A comment or a quoted text is no name in the calculator's pool
#    of routine names, so each of the 17 now reads the other programs' code without their comments and quoted text.
PLAIN = "set(re.findall(r'\\b[A-Za-z_][A-Za-z0-9_]*\\b', io.open(p_, encoding='utf-8', errors='ignore').read()))"
NOCOM = "set(re.findall(r'\\b[A-Za-z_][A-Za-z0-9_]*\\b', re.sub(r'//[^\\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))"
CODE = ("set(re.findall(r'\\b[A-Za-z_][A-Za-z0-9_]*\\b', re.sub(r'\"[^\"\\n]*\"', '', re.sub(r'//[^\\n]*', '', "
        "io.open(p_, encoding='utf-8', errors='ignore').read()))))")
for f in OTHERS:
    t = io.open('verify/verify_%s.py' % f, encoding='utf-8', newline='').read()
    if t.count(CODE) == 1:
        continue
    a = PLAIN if t.count(PLAIN) == 1 else NOCOM
    edit('verify/verify_%s.py' % f, [(a, CODE, 1)])

# 5. AN OLDER VERSION OF ANOTHER PROGRAM.  MontyLab's script compares its helpers with CoinLab beta ver01's, and the eleven
#    research methods scripts compare theirs with FishLab beta ver02's.  Round 68 replaced both files with newer versions
#    (CoinLab beta ver02, FishLab beta ver03), so these scripts could not run since round 68.  They read the older file
#    from git now, as it stood in commit 6e43596, the last before round 68's build removed it.
OLD = '6e4359648907c3ae22f3616347ef9bf452c21d65'
edit('verify/verify_MontyLab_beta_ver01.py', [
    ("io.open(os.path.join('candidates', 'CoinLab_beta_ver01.txt'), encoding='utf-8').read()",
     "subprocess.run(['git', 'show', '" + OLD + ":candidates/CoinLab_beta_ver01.txt'], capture_output=True).stdout.decode('utf-8')", 1)])
for f in ['ConfoundLab', 'RTMLab', 'MeasureLab', 'SeriesLab', 'DesignChooser', 'RateLab', 'HotSpotLab', 'NetworkLab', 'RRLab',
          'GraphLab', 'CheckLab']:
    edit('verify/verify_%s_beta_ver01.py' % f, [
        ("io.open(os.path.join('candidates', 'FishLab_beta_ver02.txt'), encoding='utf-8').read()",
         "subprocess.run(['git', 'show', '" + OLD + ":candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')", 1)])

# 6. ROUND 44'S BUILD, CHECKED.  make_round44.py --check (IDLab's S8 runs it) compared what it builds with candidates/.
#    It reads programs/ now, and for TippettLab beta ver02, which round 68 replaced, the file as commit 6e43596 held it.
edit('verify/round44/make_round44.py', [
    ("        p = os.path.join(ROOT, 'candidates', new + '.txt')\n        if check:\n            same = os.path.exists(p) and io.open(p, encoding='utf-8', newline='').read() == s\n",
     "        p = os.path.join(ROOT, 'candidates', new + '.txt')\n        if check:\n"
     "            # round 72: the files are in programs/; one that a later version replaced is read from git (commit 6e43596)\n"
     "            q = os.path.join(ROOT, 'programs', new + '.txt')\n"
     "            now = io.open(q, encoding='utf-8', newline='').read() if os.path.exists(q) else subprocess.run(\n"
     "                ['git', 'show', '" + OLD + ":candidates/%s.txt' % new], cwd=ROOT, capture_output=True).stdout.decode('utf-8')\n"
     "            same = now == s\n", 1)])

print('fix_after_move_r72: %d scripts mended (or found mended already)' % len(EDITED))
