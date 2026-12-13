#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 81 (13 Dec 2026): starter pack v38 beside v37, file for file.

Round 81 gave 48 programs a new version, so v38 must hold: the 47 new .hpprgm files under their new names and the
app CentralLimit under its new name, in place of the 48 old ones; new instructions; and every other file of v37
(the 16 programs that did not change, the bonus and the sample data), byte for byte.  v37 is read from git (823b8f3,
the commit of main that the round began from), v38 from starter-pack/.

Run from the repository's top folder:  python3 verify/round81/pack_compare.py
"""
import io, os, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(REPO, 'tools'))
import make_round81 as B
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip'
old = zipfile.ZipFile(io.BytesIO(subprocess.check_output(['git', 'show', '823b8f3:' + OLD])))
new = zipfile.ZipFile(NEW)
on = {i.filename: old.read(i) for i in old.infolist() if not i.is_dir()}
nn = {i.filename: new.read(i) for i in new.infolist() if not i.is_dir()}
F = 'Copy these into Prime/'
exp_gone, exp_came = set(), set()
for name, t in B.PROGRAMS.items():
    o, n = t[0], t[1]
    if name == 'CentralLimit':
        exp_gone |= {k for k in on if k.startswith(F + o + '.hpappdir/')}
        exp_came |= {k for k in nn if k.startswith(F + n + '.hpappdir/')}
    else:
        exp_gone.add(F + o + '.hpprgm'); exp_came.add(F + n + '.hpprgm')
same = sorted(k for k in on if k in nn and on[k] == nn[k])
differ = sorted(k for k in on if k in nn and on[k] != nn[k])
gone = set(on) - set(nn); came = set(nn) - set(on)
print('v37: %d files; v38: %d files; the same, byte for byte: %d' % (len(on), len(nn), len(same)))
print('different under the same name: %s' % differ)
print('only in v37: %d files (%d programs and the %d files of the app); only in v38: %d files (%d programs and the %d files of the app)'
      % (len(gone), len([k for k in gone if k.endswith('.hpprgm')]), len([k for k in gone if '.hpappdir/' in k]),
         len(came), len([k for k in came if k.endswith('.hpprgm')]), len([k for k in came if '.hpappdir/' in k])))
# the app's files that are not its program: the same bytes under the new folder's name?
app_o = {os.path.basename(k).replace(B.PROGRAMS['CentralLimit'][0], '@'): on[k] for k in gone if '.hpappdir/' in k}
app_n = {os.path.basename(k).replace(B.PROGRAMS['CentralLimit'][1], '@'): nn[k] for k in came if '.hpappdir/' in k}
for k in sorted(app_o):
    print('  the app\'s file %s: %s' % (k.replace('@', '<name>'), 'the same bytes as in v37' if app_n.get(k) == app_o[k] else 'different from v37\'s (%d and %d bytes)' % (len(app_o[k]), len(app_n.get(k, b'')))))
ok = (gone == exp_gone and came == exp_came and set(differ) <= {'READ_ME_FIRST.txt'} and len(same) == len(on) - len(gone) - len(differ)
      and len([k for k in came if k.endswith('.hpprgm')]) == 47 and len(on) == len(nn))
print('RESULT: %s' % ('every file of v38 but the 48 new versions and the instructions is v37\'s' if ok else 'NOT AS EXPECTED'))
if not ok:
    print('  gone but not expected: %s' % sorted(gone - exp_gone)); print('  expected gone, still there: %s' % sorted(exp_gone - gone))
    print('  came but not expected: %s' % sorted(came - exp_came)); print('  expected, not there: %s' % sorted(exp_came - came))
sys.exit(0 if ok else 1)
