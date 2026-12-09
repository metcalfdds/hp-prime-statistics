#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_compare.py -- round 76 (9 Dec 2026): starter pack v36 beside v35, file for file.

Round 76 changed two sentences of the pack's instructions and no program, so every file of v36 but READ_ME_FIRST.txt
must be v35's, byte for byte.  v35 is read from git (the commit before this round), v36 from starter-pack/.

Run from the repository's top folder:  python3 verify/round76/pack_compare.py
"""
import hashlib, io, os, subprocess, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
OLD = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip'
NEW = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip'
REV = sys.argv[1] if len(sys.argv) > 1 else '7aad547'
old = zipfile.ZipFile(io.BytesIO(subprocess.check_output(['git', 'show', '%s:%s' % (REV, OLD)])))
new = zipfile.ZipFile(NEW)
on = {i.filename: i for i in old.infolist() if not i.is_dir()}
nn = {i.filename: i for i in new.infolist() if not i.is_dir()}
same, differ = 0, []
for f in sorted(set(on) | set(nn)):
    if f not in on or f not in nn:
        differ.append(f + (' (only in v35)' if f in on else ' (only in v36)'))
    elif hashlib.sha256(old.read(f)).digest() != hashlib.sha256(new.read(f)).digest():
        differ.append(f)
    else:
        same += 1
print('v35 (git %s): %d files; v36: %d files; the same byte for byte: %d; different: %s' % (REV, len(on), len(nn), same, differ))
readme = [f for f in differ if f.endswith('READ_ME_FIRST.txt')]
if differ != readme or len(readme) != 1:
    sys.exit('FAIL: a file other than READ_ME_FIRST.txt differs')
a = old.read(readme[0]).decode('utf-8').splitlines()
b = new.read(readme[0]).decode('utf-8').splitlines()
import difflib
for l in difflib.unified_diff(a, b, 'v35', 'v36', lineterm='', n=0):
    print(l)
print('PASS: only READ_ME_FIRST.txt differs')
