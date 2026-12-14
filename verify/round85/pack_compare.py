#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 85 (14 Dec 2026): starter pack v39 beside v38, file for file.

Round 85 gave one program, the app CentralLimit, its next version (beta ver03), so v39 must hold: the app's folder
under its new name in place of the old one; new instructions (READ_ME_FIRST.txt names the new version); and every other
file of v38 (63 programs, the bonus and the sample data), byte for byte.  v38 is read from git (the newest commit that
holds it), v39 from starter-pack/.

Run from the repository's top folder:  python3 verify/round85/pack_compare.py
"""
import io, os, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip'
commits = subprocess.run(['git', 'log', '--format=%H', '--', OLD], capture_output=True, text=True).stdout.split()
data = None
for c in commits + [c + '^' for c in commits]:
    r = subprocess.run(['git', 'show', '%s:%s' % (c, OLD)], capture_output=True)
    if r.returncode == 0:
        data = r.stdout
        break
assert data, 'v38 not found in git'
old = zipfile.ZipFile(io.BytesIO(data))
new = zipfile.ZipFile(NEW)
on = {i.filename: old.read(i) for i in old.infolist() if not i.is_dir()}
nn = {i.filename: new.read(i) for i in new.infolist() if not i.is_dir()}
F = 'Copy these into Prime/'
exp_gone = {k for k in on if k.startswith(F + 'CentralLimit_beta_ver02.hpappdir/')}
exp_came = {k for k in nn if k.startswith(F + 'CentralLimit_beta_ver03.hpappdir/')}
gone, came = set(on) - set(nn), set(nn) - set(on)
same = [k for k in set(on) & set(nn) if on[k] == nn[k]]
diff = sorted(k for k in set(on) & set(nn) if on[k] != nn[k])
fails = 0


def check(name, ok, detail=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '   ' + str(detail)[:500]))
    fails += 0 if ok else 1


check('the files that left are the old app\'s three (%d)' % len(gone), gone == exp_gone and len(gone) == 3, sorted(gone))
check('the files that came are the new app\'s three (%d)' % len(came), came == exp_came and len(came) == 3, sorted(came))
check('the files that changed under the same name are the instructions only: %s' % diff, diff == ['READ_ME_FIRST.txt'], diff)
check('every other file is v38\'s, byte for byte (%d files)' % len(same), len(same) == len(set(on) & set(nn)) - len(diff))
print('\n%s v38: %d files; v39: %d files; %d the same, %d changed, %d left, %d came' % (
    'OK' if not fails else 'FAILED', len(on), len(nn), len(same), len(diff), len(gone), len(came)))
sys.exit(1 if fails else 0)
