#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_showcase_readme.py -- round 76 (9 Dec 2026): the READ_ME_FIRST.txt inside the checked zips of the showcase programs
said "tap <Name>, then Run", and a tap on a program's name opens the program's text instead of running the program.

For each checked zip of extras/showcase/ that holds a READ_ME_FIRST.txt, this script writes the zip again with that one
sentence changed, and with the .hpprgm inside it byte for byte the file that was there (its SHA-256 is compared before the
new zip replaces the old one).  MandelLab's zip holds no READ_ME_FIRST.txt and is left as it is.

Run from the repository's top folder:  python3 verify/round76/make_showcase_readme.py
"""
import glob, hashlib, io, os, sys, zipfile
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
done = 0
for zp in sorted(glob.glob('extras/showcase/*_checked.zip')):
    with zipfile.ZipFile(zp) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    if 'READ_ME_FIRST.txt' not in data:
        print('%s: no READ_ME_FIRST.txt, left as it is' % zp)
        continue
    name = os.path.basename(zp)[:-len('_checked.zip')]
    txt = data['READ_ME_FIRST.txt'].decode('utf-8')
    old = 'Shift, 1 opens the Program Catalog; tap %s, then Run.' % name
    new = ('Shift, 1 opens the Program Catalog; move the highlight to %s with the up and\n'
           'down arrow keys, then tap Run.  Do not tap the program\'s name, because a tap opens the program\'s text instead of\n'
           'running the program; if that happens, press Esc, then tap Run.' % name)
    if txt.count(new) == 1 and txt.count(old) == 0:
        print('%s: already says it' % zp)
        continue
    if txt.count(old) != 1:
        raise SystemExit('%s: the old sentence stands %d times' % (zp, txt.count(old)))
    nl = '\r\n' if '\r\n' in txt else '\n'
    data2 = dict(data)
    data2['READ_ME_FIRST.txt'] = txt.replace(old, new.replace('\n', nl)).encode('utf-8')
    tmp = zp + '.new'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for i in infos:
            ni = zipfile.ZipInfo(i.filename, date_time=i.date_time)
            ni.compress_type = zipfile.ZIP_DEFLATED
            ni.external_attr = i.external_attr
            z.writestr(ni, data2[i.filename])
    with zipfile.ZipFile(tmp) as z:
        for i in infos:
            got = z.read(i.filename)
            if i.filename != 'READ_ME_FIRST.txt' and hashlib.sha256(got).hexdigest() != hashlib.sha256(data[i.filename]).hexdigest():
                os.remove(tmp)
                raise SystemExit('%s: %s is not the file that was there' % (zp, i.filename))
    os.replace(tmp, zp)
    hp = [f for f in data if f.endswith('.hpprgm')][0]
    print('%s: READ_ME_FIRST.txt changed; %s the same, SHA-256 %s' % (zp, hp, hashlib.sha256(data[hp]).hexdigest()[:16]))
    done += 1
print('make_showcase_readme: %d zips written' % done)
