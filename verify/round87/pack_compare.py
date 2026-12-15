#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 87 (14 Dec 2026): starter pack v41 beside v40, file for file.

Round 87 gave one program, TestChooser, its next version (beta ver02), so v41 must hold: the program's checked file
under its new name in place of the old one; new instructions (READ_ME_FIRST.txt names the new version); and every other
file of v40 (62 programs, the app, the bonus and the sample data), byte for byte.  v40 is read from git (the newest
commit that holds it), v41 from starter-pack/.

Run from the repository's top folder:  python3 verify/round87/pack_compare.py
"""
import io, os, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip'
commits = subprocess.run(['git', 'log', '--format=%H', '--', OLD], capture_output=True, text=True).stdout.split()
data = None
for c in commits + [c + '^' for c in commits]:
    r = subprocess.run(['git', 'show', '%s:%s' % (c, OLD)], capture_output=True)
    if r.returncode == 0:
        data = r.stdout
        break
assert data, 'v40 not found in git'
old = zipfile.ZipFile(io.BytesIO(data))
new = zipfile.ZipFile(NEW)
on = {i.filename: old.read(i) for i in old.infolist() if not i.is_dir()}
nn = {i.filename: new.read(i) for i in new.infolist() if not i.is_dir()}
F = 'Copy these into Prime/'
exp_gone = {F + 'TestChooser_beta_ver01.hpprgm'}
exp_came = {F + 'TestChooser_beta_ver02.hpprgm'}
gone, came = set(on) - set(nn), set(nn) - set(on)
same = [k for k in set(on) & set(nn) if on[k] == nn[k]]
diff = sorted(k for k in set(on) & set(nn) if on[k] != nn[k])
fails = 0


def check(name, ok, detail=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '   ' + str(detail)[:500]))
    fails += 0 if ok else 1


check('the file that left is TestChooser beta ver01\'s (%d)' % len(gone), gone == exp_gone, sorted(gone))
check('the file that came is TestChooser beta ver02\'s (%d)' % len(came), came == exp_came, sorted(came))
check('the files that changed under the same name are the instructions only: %s' % diff, diff == ['READ_ME_FIRST.txt'], diff)
check('every other file is v40\'s, byte for byte (%d files)' % len(same), len(same) == len(set(on) & set(nn)) - len(diff))
print('\n%s v40: %d files; v41: %d files; %d the same, %d changed, %d left, %d came' % (
    'OK' if not fails else 'FAILED', len(on), len(nn), len(same), len(diff), len(gone), len(came)))
sys.exit(1 if fails else 0)
