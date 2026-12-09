#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_round72.py -- round 72 (8 Dec 2026, night): all 28 candidates go into programs/, each file unchanged.

Roger, 8 Dec 2026, 23:05, of the 28 candidates: "OH I think I want them all to go in", and at 23:07: "We still just
working on a draft remember, nothings published yet".  The book is a draft and nothing has gone to students; programs/
is the working set that the starter pack and the Prime Loader are built from, and the GitHub site shows it.  Only six
of the 28 had run on his G1 when this round was made (How_to_run_these_six.txt, 8 Dec 2026), so this is the author's
exception to Lessons Learned rule 42, as round 30 was.

What this script does, run from the repository's top folder (the model is verify/round30/make_round30.py):

  1. git mv candidates/<Name>_beta_verNN.txt programs/, for each of the 28.  Each file goes byte for byte: the script
     stops if one differs from the copy in the commit it starts from.
  2. git mv candidates/<Name>_beta_verNN_checked.zip verify/round72/checked/.  Each zip holds the program's checked
     file, which the Virtual Calculator wrote back after one Check and before anything was run, in the program's own
     round.  programs/ holds program sources only.
  3. Points every script that reads one of these 28 files by its present name at the new places, by exact
     replacements counted in each file: os.path.join('candidates', '<file>') becomes os.path.join('programs', ...)
     for a source and os.path.join('verify', 'round72', 'checked', ...) for a checked zip, and the words
     "candidates/<file>" in a check's text say the new place.  A path after a colon (git show <commit>:candidates/...)
     names the file in an old commit and is left alone, and so is every name of an older version, which those scripts
     already read from git.  A script that only wrote the documents of its own round (make_ll_*.py, make_docs_*.py)
     is left alone too: those documents are written, and a path in them records where the file stood then.
  4. With --checked FOLDER: writes the checked files that starter pack v35's second pass reads: starter pack v34's own
     files (its 36 programs, the app's folder and the bonus, every one a checked file, none changed since v34) and the
     28 out of their zips.  FOLDER is outside the repository.

    python3 verify/round72/make_round72.py [--checked FOLDER]
"""
import glob, io, os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
CHK = os.path.join('verify', 'round72', 'checked')
PACK34 = os.path.join('starter-pack', 'HP_Prime_Statistics_Starter_Pack_v34.zip')

# the 28, by the name and label that each had in candidates/ on 8 Dec 2026 (after round 70)
TWENTY_EIGHT = [
    ('LRLab', 3), ('ProfileLab', 2), ('GlassLab', 2), ('TippettLab', 3), ('LineupLab', 2), ('NetLab', 2),
    ('BenfordLab', 1), ('MetaLab', 1), ('IDLab', 2), ('FDAES', 1),
    ('TankLab', 1), ('DiceLab', 2), ('CoinLab', 2), ('MontyLab', 1), ('FishLab', 3), ('CorrLab', 2),
    ('ConfoundLab', 1), ('RTMLab', 1), ('MeasureLab', 1), ('SeriesLab', 1), ('DesignChooser', 1), ('RateLab', 1),
    ('HotSpotLab', 1), ('NetworkLab', 1), ('RRLab', 1), ('GraphLab', 1), ('CheckLab', 1),
    ('FinanceLab', 10),
]
assert len(TWENTY_EIGHT) == 28 and len({n for n, _ in TWENTY_EIGHT}) == 28


def git(*a):
    r = subprocess.run(['git'] + list(a), capture_output=True)
    if r.returncode:
        sys.exit('make_round72: git %s: %s' % (' '.join(a), r.stderr.decode('utf-8', 'replace')))
    return r.stdout


argv = sys.argv[1:]
FOLDER = argv[argv.index('--checked') + 1] if '--checked' in argv else None

# ---- 1 and 2: the moves ----
os.makedirs(CHK, exist_ok=True)
for n, v in TWENTY_EIGHT:
    f = '%s_beta_ver%02d' % (n, v)
    src, zp, dst = 'candidates/%s.txt' % f, 'candidates/%s_checked.zip' % f, 'programs/%s.txt' % f
    if os.path.exists(src):
        before = git('show', 'HEAD:' + src)
        git('mv', src, dst)
        if open(dst, 'rb').read() != before:
            sys.exit('make_round72: %s is not byte for byte the candidate' % dst)
    elif not os.path.exists(dst):
        sys.exit('make_round72: neither %s nor %s is there' % (src, dst))
    if os.path.exists(zp):
        git('mv', zp, os.path.join(CHK, os.path.basename(zp)))
    elif not os.path.exists(os.path.join(CHK, os.path.basename(zp))):
        sys.exit('make_round72: %s has no checked zip' % f)
left = sorted(glob.glob('candidates/*.txt') + glob.glob('candidates/*.zip'))
if left:
    sys.exit('make_round72: candidates/ still holds %s' % left)
print('moved 28 sources into programs/ and 28 checked zips into %s' % CHK)

# ---- 3: the scripts that read the 28 by their present names ----
files = [f'{n}_beta_ver{v:02d}' for n, v in TWENTY_EIGHT]
scripts = sorted(set(glob.glob('verify/**/*.py', recursive=True) + glob.glob('tools/*.py')))
changed = 0
for p in scripts:
    if os.path.abspath(p) == os.path.abspath(__file__):
        continue
    # a script that only wrote the documents of its own round (make_ll_*, make_docs_*) keeps its words: those
    # documents are written, and a path in them is a record of where the file stood then
    if os.path.basename(p).startswith(('make_ll_', 'make_docs_')):
        continue
    s = io.open(p, encoding='utf-8', newline='').read()
    t = s
    for f in files:
        t = t.replace("'candidates', '%s.txt'" % f, "'programs', '%s.txt'" % f)
        t = t.replace("'candidates', '%s_checked.zip'" % f, "'verify', 'round72', 'checked', '%s_checked.zip'" % f)
        t = t.replace('"candidates", "%s.txt"' % f, '"programs", "%s.txt"' % f)
        t = re.sub(r'(?<![:\w/])candidates/%s_checked\.zip' % re.escape(f), 'verify/round72/checked/%s_checked.zip' % f, t)
        t = re.sub(r'(?<![:\w/])candidates/%s\.txt' % re.escape(f), 'programs/%s.txt' % f, t)
    if t != s:
        io.open(p, 'w', encoding='utf-8', newline='').write(t)
        changed += 1
print('pointed %d scripts at programs/ and %s' % (changed, CHK))

# ---- 4: the checked files for the starter pack's second pass ----
if FOLDER:
    if os.path.abspath(FOLDER).startswith(ROOT + os.sep):
        sys.exit('make_round72: the checked files go outside the repository')
    if os.path.exists(FOLDER):
        shutil.rmtree(FOLDER)
    os.makedirs(FOLDER)
    z = zipfile.ZipFile(PACK34)
    n34 = 0
    for info in z.infolist():
        name = info.filename
        if info.is_dir() or not name.endswith(('.hpprgm', '.hpapp', '.hpappprgm', '.hpappnote')):
            continue
        for top in ('Copy these into Prime/', 'Bonus (optional)/'):
            if name.startswith(top):
                out = os.path.join(FOLDER, *name[len(top):].split('/'))
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'wb').write(z.read(info))
                n34 += 1
    for f in files:
        zz = zipfile.ZipFile(os.path.join(CHK, '%s_checked.zip' % f))
        inside = [x for x in zz.namelist() if x.endswith('.hpprgm')]
        if inside != ['%s.hpprgm' % f]:
            sys.exit('make_round72: %s_checked.zip holds %s' % (f, inside))
        open(os.path.join(FOLDER, '%s.hpprgm' % f), 'wb').write(zz.read(inside[0]))
    print('checked files in %s: %d from %s and the 28 from their zips' % (FOLDER, n34, os.path.basename(PACK34)))
