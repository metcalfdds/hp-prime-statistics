#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r32b.py -- round 32, second part (29 Nov 2026, night): the front documents brought up to date for LRLab's
final file, by exact replacements (each old text must stand exactly once, or the run stops).  make_docs_r32.py wrote them
for the file Checked at 19:35; this one writes them for the file Checked at 20:21, which has help page 6, "Two scales of
words" (Roger, 29 Nov 2026, 20:11: "note them both and say here's a difference to be aware of").  The numbers come from
the round's own records, as make_docs_r32.py's did: the verify script's saved output, the tour's captures and
vc_numbers.py's output.

Changes README.md, docs/test-status.md, verify/README.md and candidates/README.md.  Run from the repository's root, after
the checks:   python3 verify/round32/make_docs_r32b.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round32/'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for a, b in pairs:
        c = s.count(a)
        if c != 1:
            sys.exit('STOPPED: %s: %d matches (wanted 1): %r' % (path, c, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('%s: %d replacements' % (path, len(pairs)))


# ---- the numbers, from the records
v = rd('verify/verify_LRLab_beta_ver01_output.txt').strip().split('\n')[-1]
m = re.match(r'(\d+) checks, 0 failed', v)
assert m, v
NCHK = int(m.group(1))
NCAP = len([f for f in os.listdir(R + 'vc') if f.endswith('.png')])
vn = rd(R + 'vc_numbers_output.txt').strip().split('\n')[-1]
m2 = re.match(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', vn)
assert m2, vn
NREAD, NTXT, NTES, NEYE = (int(x) for x in m2.groups())
src = rd('candidates/LRLab_beta_ver01.txt')
assert 'LRLab help 6/8: Two scales of words' in src and 'Here is a difference to be aware of.' in src


def n(x):
    return '{:,}'.format(x)


edit('README.md', [
    ('the LR is put into words on the scale of the European Network of Forensic Science Institutes (2015).',
     'the LR is put into words on the scale of the European Network of Forensic Science Institutes (ENFSI, 2015) as '
     'Aitken and Taroni give it, and a help page names the difference from DNAMixLR, which follows the ENFSI '
     'guideline\'s own table, so that an LR between 1 and 2 (Lucy\'s eyewitness, 1.947) is weak support for Hp in LRLab '
     'and about equal support for Hp and Hd in DNAMixLR.'),
])
edit('docs/test-status.md', [
    ('with Lucy\'s eight examples, each worked again with every digit. Its verify script: 52 checks, 0 failed;',
     'with Lucy\'s eight examples, each worked again with every digit, and a help page that names how DNAMixLR\'s words '
     'for an LR differ from LRLab\'s. Its verify script: %d checks, 0 failed;' % NCHK),
    ('toured whole, 83 captures, every number of 75 of them beside the harness\'s (912 texts: 858 found by tesseract, '
     '54 read by eye).',
     'toured whole, %d captures, every number of %d of them beside the harness\'s (%s texts: %s found by tesseract, '
     '%d read by eye).' % (NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])
edit('verify/README.md', [
    ('`verify_LRLab_beta_ver01.py` and its saved output, 52 checks, 0 failures',
     '`verify_LRLab_beta_ver01.py` and its saved output, %d checks, 0 failures' % NCHK),
    ('the Virtual Calculator\'s tours of the first file and of the final file, `vc_numbers.py` and `vc_look.py`.',
     'the Virtual Calculator\'s tours of the first file, the second file and the final file, `vc_numbers.py` and '
     '`vc_look.py`.'),
])
edit('candidates/README.md', [
    ('Lucy\'s eight examples, the ENFSI scale\'s words, and `LR_VALS` in Home. Written new.',
     'Lucy\'s eight examples, the ENFSI scale\'s words with a help page on how DNAMixLR\'s words differ, and `LR_VALS` '
     'in Home. Written new.'),
])
print('numbers: %d checks; %d captures; %d read, %d texts, %d by tesseract, %d by eye' % (NCHK, NCAP, NREAD, NTXT, NTES, NEYE))
