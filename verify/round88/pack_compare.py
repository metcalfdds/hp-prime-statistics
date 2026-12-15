#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 88 (15 Dec 2026), from round 87's: starter pack v42 beside v41, file for file.

Round 88 made CentralLimit an ordinary program (beta ver05), so v42 must hold: its checked program file,
CentralLimit_beta_ver05.hpprgm, in place of the app's three files in the folder CentralLimit_beta_ver04.hpappdir; new
instructions (READ_ME_FIRST.txt names the new version, and no longer has the line for an app); and every other file of
v41 (63 programs, the bonus and the sample data), byte for byte.  v41 is read from git (the newest commit that holds
it), v42 from starter-pack/.

Run from the repository's top folder:  python3 verify/round88/pack_compare.py
"""
import io, os, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v41.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v42.zip'
commits = subprocess.run(['git', 'log', '--format=%H', '--', OLD], capture_output=True, text=True).stdout.split()
data = None
for c in commits + [c + '^' for c in commits]:
    r = subprocess.run(['git', 'show', '%s:%s' % (c, OLD)], capture_output=True)
    if r.returncode == 0:
        data = r.stdout
        break
assert data, 'v41 not found in git'
old = zipfile.ZipFile(io.BytesIO(data))
new = zipfile.ZipFile(NEW)
on = {i.filename: old.read(i) for i in old.infolist() if not i.is_dir()}
nn = {i.filename: new.read(i) for i in new.infolist() if not i.is_dir()}
F = 'Copy these into Prime/'
APPDIR = F + 'CentralLimit_beta_ver04.hpappdir/'
exp_gone = {APPDIR + 'CentralLimit_beta_ver04' + x for x in ('.hpapp', '.hpappnote', '.hpappprgm')}
exp_came = {F + 'CentralLimit_beta_ver05.hpprgm'}
gone, came = set(on) - set(nn), set(nn) - set(on)
same = [k for k in set(on) & set(nn) if on[k] == nn[k]]
diff = sorted(k for k in set(on) & set(nn) if on[k] != nn[k])
fails = 0


def check(name, ok, detail=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '   ' + str(detail)[:500]))
    fails += 0 if ok else 1


check('the files that left are the app\'s three, in CentralLimit_beta_ver04.hpappdir (%d)' % len(gone), gone == exp_gone, sorted(gone))
check('the file that came is the program CentralLimit beta ver05 (%d)' % len(came), came == exp_came, sorted(came))
check('the files that changed under the same name are the instructions only: %s' % diff, diff == ['READ_ME_FIRST.txt'], diff)
check('every other file is v41\'s, byte for byte (%d files)' % len(same), len(same) == len(set(on) & set(nn)) - len(diff))
print('\n%s v41: %d files; v42: %d files; %d the same, %d changed, %d left, %d came' % (
    'OK' if not fails else 'FAILED', len(on), len(nn), len(same), len(diff), len(gone), len(came)))
sys.exit(1 if fails else 0)
