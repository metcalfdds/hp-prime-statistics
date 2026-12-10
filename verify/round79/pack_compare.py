#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 79 (9 Dec 2026): starter pack v37 beside v36, file for file.

Round 79 changed one program, FinanceLab (beta ver10 to beta ver11), so every file of v37 but FinanceLab's and the two
instruction files must be v36's, byte for byte.  v36 is read from git (c25b30e, the commit before this round), v37 from
starter-pack/.

Run from the repository's top folder:  python3 verify/round79/pack_compare.py
"""
import io, os, subprocess, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip'
old = zipfile.ZipFile(io.BytesIO(subprocess.check_output(['git', 'show', 'c25b30e:' + OLD])))
new = zipfile.ZipFile(NEW)
on = {i.filename: old.read(i) for i in old.infolist() if not i.is_dir()}
nn = {i.filename: new.read(i) for i in new.infolist() if not i.is_dir()}
fin10, fin11 = 'Copy these into Prime/FinanceLab_beta_ver10.hpprgm', 'Copy these into Prime/FinanceLab_beta_ver11.hpprgm'
same = sorted(n for n in on if n in nn and on[n] == nn[n])
differ = sorted(n for n in on if n in nn and on[n] != nn[n])
gone = sorted(set(on) - set(nn)); came = sorted(set(nn) - set(on))
print('v36: %d files; v37: %d files; the same, byte for byte: %d' % (len(on), len(nn), len(same)))
print('different: %s' % differ)
print('only in v36: %s; only in v37: %s' % (gone, came))
ok = gone == [fin10] and came == [fin11] and set(differ) <= {'READ_ME_FIRST.txt'} and len(same) == len(on) - 1 - len(differ)
print('RESULT: %s' % ('every file of v37 but FinanceLab and the instructions is v36\'s' if ok else 'NOT AS EXPECTED'))
sys.exit(0 if ok else 1)
