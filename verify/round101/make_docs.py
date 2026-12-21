#!/usr/bin/env python3
"""make_docs.py -- round 101 (21 Dec 2026): the notes and READMEs of the ten programs of pull request #120 no longer
say that their versions are not yet Checked on the Virtual Calculator, and the two READMEs no longer say that the zips
and the Loader hold the earlier files.  Exact replacements, each old text found exactly once.
Run from the repository's top folder:  python3 verify/round101/make_docs.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)

NOTE_OLD = 'Not yet Checked on the\nVirtual Calculator in this version.\n'
NOTE_NEW = ('Checked on the\nVirtual Calculator in this version ("No errors in the program"), and run\n'
            'there through every screen whose words changed, with no line cut off\n'
            '(December 21, 2026; verify/round101 in the repository).\n')
NOTES = ['math-theory-claude/%s_Claude_notes.txt' % n for n in
         ('EuclidLab', 'FirstDigitLab', 'LogicLab', 'PerfectNumberLab', 'PiDigitsLab', 'PrimeRaceLab')] + \
        ['cipherlab/CipherLab%d_Claude_notes.txt' % k for k in (1, 2, 4, 5)]

EDITS = [(p, NOTE_OLD, NOTE_NEW) for p in NOTES] + [
    ('math-theory-claude/README.md',
     'These versions have not yet\nbeen Checked on the Virtual Calculator, and `MathLabs_hpprgm.zip` and the\n'
     'Loader still hold the earlier files until they are.',
     'The same day each was\nChecked on the Virtual Calculator ("No errors in the program") and run there\n'
     'through every screen whose words changed, with no line cut off\n'
     '(`verify/round101/`);\n'
     '`MathLabs_hpprgm.zip` holds the checked files, and the Prime Loader v3r\ncarries them.'),
    ('cipherlab/README.md',
     'These versions have not yet\nbeen Checked on the Virtual Calculator, and `CipherLab_hpprgm.zip` still holds\n'
     'the 20 December files until they are.',
     'The same day each was\nChecked on the Virtual Calculator ("No errors in the program") and run there\n'
     'through every screen whose words changed, with no line cut off\n'
     '(`verify/round101/`), and\n'
     '`CipherLab_hpprgm.zip` holds the checked files (Part 3 is the 20 December\nfile, unchanged).'),
]

for path, old, new in EDITS:
    raw = io.open(path, encoding='utf-8', newline='').read()
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    c = s.count(old)
    if c != 1:
        sys.exit('make_docs: %s: the old text stands %d times, not once: %r' % (path, c, old[:80]))
    s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
    print('changed', path)
