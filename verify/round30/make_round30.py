#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round30.py -- round 30 (29 Nov 2026): the five candidates go into programs/, each file unchanged.

Roger, 29 Nov 2026, 13:17, asking for Draft 140 of the book: "now with the new program additions, do an extremely
thorough sweep again", and his answer to the question of when the five go to students: "Book and Loader now
(Recommended)".  So the book counts 36 Statisticles, and in the same round the five go into the starter pack and the
Prime Loader, each marked as not yet run on a G1 or a G2.  (The rule until now, Lessons Learned rule 42, took a
candidate in once the author had run it on a calculator; this round is the author's exception to it.)

What this script does, run from the repository's top folder:

  1. git mv candidates/<Name>_beta_ver01.txt programs/, for OCLab, BayesLab, RegressLab, SampleLab and DescribeLab.
     Each file goes byte for byte: the script stops if one differs from the copy in the commit it starts from.
  2. git mv candidates/<Name>_beta_ver01_checked.zip verify/round30/checked/.  Each zip holds the program's checked
     file, which the Virtual Calculator wrote back after one Check and before anything was run (rounds 24 to 28).
     The repository keeps calculator files inside zips only, and programs/ holds program sources only.
  3. Points each program's verify script, verify/verify_<Name>_beta_ver01.py, at the two new places by exact
     replacements: its PROG, the zip, and the words of the check that reads the zip.  No check changes.  And the
     builds of rounds 26 to 28 that three of those scripts run (make_regresslab.py, make_samplelab.py and
     make_describelab.py, each of which reads an earlier program's source) read and write programs/.
  4. With --checked FOLDER: writes the checked files that starter pack v32's second pass reads (--checked FOLDER):
     starter pack v31's own files (its 30 programs, the app's folder and the bonus, every one of them a checked file,
     and every one of them unchanged since v31) and the five out of their zips.  FOLDER is outside the repository.

    python3 verify/round30/make_round30.py [--checked FOLDER]
"""
import io, os, shutil, subprocess, sys, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
FIVE = ['OCLab', 'BayesLab', 'RegressLab', 'SampleLab', 'DescribeLab']
CHK = os.path.join('verify', 'round30', 'checked')
PACK31 = os.path.join('starter-pack', 'HP_Prime_Statistics_Starter_Pack_v31.zip')


def git(*a):
    r = subprocess.run(['git'] + list(a), capture_output=True)
    if r.returncode:
        sys.exit('make_round30: git %s: %s' % (' '.join(a), r.stderr.decode('utf-8', 'replace')))
    return r.stdout


def rep(s, a, b, where):
    c = s.count(a)
    if c != 1:
        sys.exit('make_round30: %s: the old text stands %d times, not once: %r' % (where, c, a[:90]))
    return s.replace(a, b)


argv = sys.argv[1:]
FOLDER = None
if '--checked' in argv:
    FOLDER = argv[argv.index('--checked') + 1]

# ---- 1 and 2: the moves ----
os.makedirs(CHK, exist_ok=True)
for n in FIVE:
    src, zp = 'candidates/%s_beta_ver01.txt' % n, 'candidates/%s_beta_ver01_checked.zip' % n
    dst = 'programs/%s_beta_ver01.txt' % n
    if os.path.exists(src):
        before = git('show', 'HEAD:' + src)
        git('mv', src, dst)
        if open(dst, 'rb').read() != before:
            sys.exit('make_round30: %s is not byte for byte the candidate' % dst)
    elif not os.path.exists(dst):
        sys.exit('make_round30: neither %s nor %s is there' % (src, dst))
    if os.path.exists(zp):
        git('mv', zp, os.path.join(CHK, os.path.basename(zp)))
    print('%-12s programs/%s_beta_ver01.txt (%d bytes), %s/%s_beta_ver01_checked.zip'
          % (n, n, os.path.getsize(dst), CHK, n))

# ---- 3: each verify script finds its files in their new places ----
for n in FIVE:
    p = os.path.join('verify', 'verify_%s_beta_ver01.py' % n)
    s = io.open(p, encoding='utf-8', newline='').read()
    if "os.path.join('verify', 'round30', 'checked'" in s:
        continue                                            # already pointed there
    s = rep(s, "PROG = os.path.join('candidates', '%s_beta_ver01.txt')" % n,
            "PROG = os.path.join('programs', '%s_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)" % n,
            p + ', PROG')
    s = rep(s, "zipfile.ZipFile(os.path.join('candidates', '%s_beta_ver01_checked.zip'))" % n,
            "zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', '%s_beta_ver01_checked.zip'))" % n, p + ', the zip')
    s = rep(s, 'the checked file in the zip beside the source, candidates/%s_beta_ver01_checked.zip (' % n,
            'the checked file in its zip, verify/round30/checked/%s_beta_ver01_checked.zip (beside the source in '
            'candidates/ until round 30; ' % n, p + ', the words of the check')
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('pointed', p, 'at programs/ and', CHK)

# ---- 3b: the three builds that those verify scripts run (RegressLab's, SampleLab's and DescribeLab's: each check
# that the program is what its build writes) read an earlier program's source from candidates/ and write their own
# there; they read and write programs/ now.  Only the two paths of each change.
for path, mine, theirs in (('verify/round26/make_regresslab.py', 'RegressLab', 'BayesLab'),
                           ('verify/round27/make_samplelab.py', 'SampleLab', 'RegressLab'),
                           ('verify/round28/make_describelab.py', 'DescribeLab', 'SampleLab')):
    s = io.open(path, encoding='utf-8', newline='').read()
    for n in (mine, theirs):
        old = "os.path.join(ROOT, 'candidates', '%s_beta_ver01.txt')" % n
        if old in s:
            s = rep(s, old, "os.path.join(ROOT, 'programs', '%s_beta_ver01.txt')" % n, '%s, the path of %s' % (path, n))
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('pointed', path, 'at programs/')

# ---- 4: the checked files for the starter pack's second pass ----
if FOLDER:
    if os.path.abspath(FOLDER).startswith(ROOT + os.sep):
        sys.exit('make_round30: the checked files go outside the repository')
    if os.path.exists(FOLDER):
        shutil.rmtree(FOLDER)
    os.makedirs(FOLDER)
    z = zipfile.ZipFile(PACK31)
    n31 = 0
    for info in z.infolist():
        name = info.filename
        if info.is_dir() or not name.endswith(('.hpprgm', '.hpapp', '.hpappprgm', '.hpappnote')):
            continue
        for top in ('Copy these into Prime/', 'Bonus (optional)/'):
            if name.startswith(top):
                out = os.path.join(FOLDER, *name[len(top):].split('/'))
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'wb').write(z.read(info))
                n31 += 1
    for n in FIVE:
        zz = zipfile.ZipFile(os.path.join(CHK, '%s_beta_ver01_checked.zip' % n))
        open(os.path.join(FOLDER, '%s_beta_ver01.hpprgm' % n), 'wb').write(zz.read('%s_beta_ver01.hpprgm' % n))
    print('checked files in %s: %d from %s and the five from their zips' % (FOLDER, n31, os.path.basename(PACK31)))
