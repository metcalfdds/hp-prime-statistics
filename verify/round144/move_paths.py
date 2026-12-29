#!/usr/bin/env python3
"""move_paths.py -- round 144 (28 Dec 2026, night): DisparityLab went back from programs/ to candidates/, and the two
notes that named its place say so, changed by exact replacement (each old text must stand exactly as often as this
script says, or nothing is written).

The move itself was done with git (git mv), byte for byte, back to where the files were before round 143:
    programs/DisparityLab_beta_ver03.txt                         ->  candidates/DisparityLab_beta_ver03.txt
    verify/round143/checked/DisparityLab_beta_ver03_checked.zip  ->  candidates/DisparityLab_beta_ver03_checked.zip

What had to change:
  - docs/programmer-notes/DisparityLab.md named the file in programs/ and said that round 143 had taken the program
    in.  It names candidates/ again and tells both rounds.
  - docs/changes/DisparityLab_beta_ver03_CHANGES.md has a paragraph of round 143, "taken into programs/".  A paragraph
    of round 144 goes after it.
No script had to change: DisparityLab's verify script, its saved test and its build script look in both folders.
Round 143's own scripts and records (verify/round143/) keep the paths of the hour they were written; three of them
(compare_downloads.py, opening_check.py and make_docs.py) expect DisparityLab in programs/ and no longer pass as they
stand, which is the case for every round's scripts once a later round has moved on.

    python3 verify/round144/move_paths.py [--dry]      (--dry: look for every old text, write nothing)
A change that is already in its file (the new text stands and the old one is gone) is counted as done.
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
DRY = '--dry' in sys.argv
P143 = ('**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now '
        '`programs/DisparityLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/DisparityLab_beta_ver03_checked.zip`. '
        'Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 6. It has not run on a real Prime. The next '
        'paragraph, and every place of this note that names `candidates/`, says how things stood before that round '
        '([round 143](../../verify/round143/README.md)).\n')
P144 = ('**28 December 2026, late night (round 144): back in `candidates/`.** Roger held DisparityLab back ("Hold DisparityLab back", and, after '
        'round 143 had been merged with it, "Take DisparityLab out"; his words to his main Claude chat, as notes in the BUS relay them). The '
        'reason that those notes give is that the page on the four-fifths rule still has to be checked against the EEOC\'s final rule. The '
        'program is the same file, byte for byte, in `candidates/DisparityLab_beta_ver03.txt` again, with its checked file beside it in '
        '`candidates/DisparityLab_beta_ver03_checked.zip`. It was in the public downloads from 21:46 on 28 December until round 144 was '
        'merged, as part of starter pack v56 and the Prime Loader v4a. Starter pack v57 and the Prime Loader v4b do not carry it, and the '
        'paragraph above is no longer how things stand ([round 144](../../verify/round144/README.md)).\n')
N = 'docs/programmer-notes/DisparityLab.md'
EDITS = [
    (N, '`programs/DisparityLab_beta_ver03.txt`. PPL only.', '`candidates/DisparityLab_beta_ver03.txt`. PPL only.', 1),
    (N, 'It is a program of Volume III, written on 25 December 2026 from one line of a plan by Gemini, and taken into `programs/` on 28 December '
        '2026 (round 143; Roger: "Put them all in please").',
     'It is a candidate for Volume III, written on 25 December 2026 from one line of a plan by Gemini. Round 143 took it into `programs/` on 28 '
     'December 2026, and round 144 put it back in `candidates/` the same night (Roger: "Take DisparityLab out"), until its page on the '
     'four-fifths rule has been checked against the EEOC\'s final rule.', 1),
    ('docs/changes/DisparityLab_beta_ver03_CHANGES.md', P143, P143 + '\n' + P144, 1),
]
done = {}
already = 0
for path, old, new, n in EDITS:
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    crlf = '\r\n' in done[path]
    s = done[path].replace('\r\n', '\n')
    c = s.count(old) - (s.count(new) if old in new else 0)      # an old text that is part of its new text is not counted there
    if c == 0 and s.count(new) == n:
        already += 1
        continue
    if c != n:
        sys.exit('move_paths: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
if DRY:
    sys.exit('move_paths --dry: every old text was found, or its new text stands (%d changes in %d files, %d of them already made); nothing written' % (len(EDITS), len(done), already))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('move_paths: %d changes in %d files, %d of them made now and %d already there' % (len(EDITS), len(done), len(EDITS) - already, already))
