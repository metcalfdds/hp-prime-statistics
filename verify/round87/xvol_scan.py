#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xvol_scan.py -- round 87 (14 Dec 2026): which programs of the later volumes does a program of Volume I name on its
screens?

Why: TestChooser beta ver01 sent a student to TTestLab, which went to Volume III when the book's Volume I became the
A-to-Z edition (Draft 201), and the Prime Loader v3h puts Volume I on a real calculator in three Samples that do not
carry it.  TestChooser beta ver02 names TTestLabG there.  This scan reads every quoted text of the code (comments left
out) of each program of Volume I, as the Loader's build lists the volumes (VOLUMES in prime-loader/build_loader_v3h.py),
and lists each text that names a program of Volume II, III or IV as a whole word.  A credit ("StudRange's engine") is
listed too; what to do with each is a decision, not a fault.

Run from the repository's top folder:  python3 verify/round87/xvol_scan.py > verify/round87/xvol_scan_output.txt
"""
import glob
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
src = open('prime-loader/build_loader_v3h.py', encoding='utf-8').read()
a = src.index('\nVOLUMES = [')
b = src.index('\n]\n', a) + 3
ns = {}
exec(src[a:b], ns)
vol_of = {n: v for v, _, ps in ns['VOLUMES'] for n in ps}
later = sorted(n for n, v in vol_of.items() if v != 'I')


def quoted(path):
    """(line number, text) for each quoted text of the code, a // comment outside quotes left out"""
    out = []
    for ln, line in enumerate(open(path, encoding='utf-8'), 1):
        inq, cut = False, None
        for i, ch in enumerate(line):
            if ch == '"':
                inq = not inq
            elif not inq and line.startswith('//', i):
                cut = i
                break
        code = line if cut is None else line[:cut]
        out += [(ln, m.group(1)) for m in re.finditer(r'"([^"]*)"', code)]
    return out


print('Programs of Volume I that name programs of the later volumes on their screens (%d programs of Volume I, %d of '
      'the later volumes)' % (sum(1 for v in vol_of.values() if v == 'I'), len(later)))
found = {}
for n in sorted(n for n, v in vol_of.items() if v == 'I'):
    files = sorted(glob.glob('programs/%s_beta_ver*.txt' % n))
    assert len(files) == 1, (n, files)
    for ln, text in quoted(files[0]):
        for m in later:
            if re.search(r'(?<![A-Za-z])' + m + r'(?![A-Za-z])', text):
                found.setdefault(os.path.basename(files[0]), []).append((ln, m, vol_of[m], text))
for f in sorted(found):
    print('\n' + f)
    for ln, m, v, text in found[f]:
        print('  line %4d  %-10s (Volume %-3s)  "%s"' % (ln, m, v, text))
print('\n%d programs of Volume I name a program of a later volume; %d texts in all' %
      (len(found), sum(len(x) for x in found.values())))
