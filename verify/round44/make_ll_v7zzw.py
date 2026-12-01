#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzw.py -- round 44 (1 Dec 2026): Lessons Learned v7zzw from v7zzv, by exact replacements (each old text must
stand exactly once, or the build stops).  What it adds: the "What changed in v7zzw" block at the top; in section 14, rules
95 (a book is cited by the year on its copyright page) and 96 (one color for each side across the programs); in section
15, the new versions of the seven candidates.  The numbers are read from the round's records.  Then it removes v7zzv (git
keeps it).
Run from the repository's root, after the checks and the tour:   python3 verify/round44/make_ll_v7zzw.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzv.md', 'docs/lessons-learned_v7zzw.md'
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def rd(p):
    return io.open(p, encoding='utf-8').read()


NV = int(re.search(r'^(\d+) checks, 0 failed', rd('verify/verify_round44_v1_output.txt'), re.M).group(1))
NI = int(re.search(r'^(\d+) checks, 0 failed', rd('verify/verify_IDLab_beta_ver02_output.txt'), re.M).group(1))

rep('*Roger Metcalf & Claude · v7zzv · 1 December 2026, round 43:',
    '*Roger Metcalf & Claude · v7zzw · 1 December 2026, round 44: the Handbook of Forensic Statistics cited by the year on its '
    'copyright page in six candidates, and one color for each side of a likelihood ratio in IDLab, two faults that the second '
    'volume\'s text found (v7zzv 1 December 2026, round 43:', 'the title line')
rep('**What changed in v7zzv** (1 Dec 2026, late morning;',
    '**What changed in v7zzw** (1 Dec 2026, afternoon; round 44, `verify/round44/README.md`: two faults that writing the '
    'second volume\'s chapters found, mended in seven candidates, each with a new version; `verify/verify_round44_v1.py`, %d '
    'checks, and `verify/verify_IDLab_beta_ver02.py`, %d checks, each 0 failed; every file Checked and toured on the Virtual '
    'Calculator):\n\n'
    '- **A book is cited by the year on its copyright page** (§14 rule 95). Six candidates (LRLab, GlassLab, NetLab, '
    'ProfileLab, TippettLab and LineupLab) cited the *Handbook of Forensic Statistics* as 2020, and five of them said so on a '
    'help page. The book\'s copyright page says "First edition published 2021" and "© 2021", Routledge\'s page says '
    '"Copyright 2021", and a library catalogue gives 2021. Every citation says 2021 now (LRLab beta ver03, the others beta '
    'ver02), and ProfileLab\'s "18 million profiles in 2020", a year that came from the wrong date of the book, says "when '
    'Weir wrote", which is what Weir\'s chapter says ("currently").\n'
    '- **One color for each side of a likelihood ratio** (§14 rule 96). LRLab, GlassLab and TippettLab draw Hp (the same '
    'source) in blue and Hd (a different source) in magenta; IDLab\'s stature page drew "if him" in magenta and "if someone '
    'else" in blue. The second volume\'s Chapter 2 (LRLab) and Chapter 5 (IDLab) put the two pages before one reader, so IDLab '
    'beta ver02 draws them the other way round, as the others do.\n'
    '- **A text-only change is checked with the old file beside the new one** (§14). `verify/verify_round44_v1.py` reads every '
    'changed line back to the old one (T1), draws every help page of both files in the harness and finds them different '
    'exactly in the changed lines, each of which fits (T3), and runs the same random keys on both files (T4); on the Virtual '
    'Calculator, tesseract found each of the 15 changed lines on a capture.\n'
    '- **A verify script that reads another program\'s file names its version** (§14 rule 51). The scripts of MetaLab and '
    'BenfordLab compare their helpers with GlassLab\'s and NetLab\'s routines, and read `candidates/GlassLab_beta_ver01.txt` '
    'and `NetLab_beta_ver01.txt`; round 44 points them at the new files, whose routines are the same. BenfordLab\'s reference '
    '(`verify/round40/benford_ref.py`) read Nelson\'s data from FitCheck beta ver02, which round 41 replaced, so BenfordLab\'s '
    'script stopped before its first check; it reads the newest FitCheck in `programs/` now (the 23 values are the same).\n\n'
    '**What changed in v7zzv** (1 Dec 2026, late morning;' % (NV, NI), 'the block of v7zzw')
R95 = ('95. **Cite a book by the year on its copyright page** (v7zzw). A reprint\'s date, a library\'s date of receipt and the '
       'date that a draft of a chapter carried are not the book\'s year: read the copyright page, check it against the '
       'publisher\'s page or a library\'s catalogue, and cite that year everywhere, in the help pages as in the comments. A count '
       'or a date that a program dates by the book ("in 2020") is dated by what the source says ("when Weir wrote").\n')
R96 = ('96. **One color for each side of a likelihood ratio, in every program** (v7zzw). Hp (the prosecution\'s side; the same '
       'source; "if him") is blue, and Hd (the defense\'s side; a different source; "someone else") is magenta, as LRLab, '
       'GlassLab, TippettLab and IDLab draw them; a book that leads a reader from one program to the next must not swap them.\n')
i = s.index('94. **Hold a test value as the decimal that the calculator holds** (v7zzv).')
j = s.index('\n', i) + 1
if s.count('94. **Hold a test value as the decimal that the calculator holds** (v7zzv).') != 1:
    sys.exit('BUILD STOPPED: rule 94')
s = s[:j] + R95 + R96 + s[j:]
rep('**A ninth candidate, not one of the 36** (round 43, v7zzv, 1 Dec 2026): **IDLab** beta ver01 (`candidates/IDLab_beta_ver01.txt`)',
    '**A ninth candidate, not one of the 36** (round 43, v7zzv, 1 Dec 2026; beta ver02 since round 44, v7zzw, with its stature '
    'page in LRLab\'s colors for Hp and Hd): **IDLab** beta ver02 (`candidates/IDLab_beta_ver02.txt`)', 'IDLab in section 15')
for nm, rd_, vz, d, old in (('NetLab', '38', 'v7zzq', '30 Nov 2026', 'ver01'), ('LineupLab', '37', 'v7zzp', '30 Nov 2026', 'ver01'),
                            ('TippettLab', '36', 'v7zzo', '30 Nov 2026', 'ver01'), ('GlassLab', '35', 'v7zzn', '30 Nov 2026', 'ver01'),
                            ('ProfileLab', '33', 'v7zzl', '30 Nov 2026', 'ver01')):
    a = '(round %s, %s, %s): **%s** beta ver01 (`candidates/%s_beta_ver01.txt`)' % (rd_, vz, d, nm, nm)
    b = ('(round %s, %s, %s; beta ver02 since round 44, v7zzw, with the *Handbook of Forensic Statistics* cited as 2021): '
         '**%s** beta ver02 (`candidates/%s_beta_ver02.txt`)' % (rd_, vz, d, nm, nm))
    rep(a, b, '%s in section 15' % nm)
rep('(round 32, v7zzk, 29 Nov 2026, night; beta ver02 since round 34, v7zzm, 30 Nov 2026, with its numbers written with no more '
    'digits than the calculator\'s 12 keep, and its LR worked out to all its digits far out in both tails)',
    '(round 32, v7zzk, 29 Nov 2026, night; beta ver02 since round 34, v7zzm, 30 Nov 2026, with its numbers written with no more '
    'digits than the calculator\'s 12 keep, and its LR worked out to all its digits far out in both tails; beta ver03 since '
    'round 44, v7zzw, 1 Dec 2026, with the *Handbook of Forensic Statistics* cited as 2021)', 'LRLab in section 15')
io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
os.remove(OLD)
print('%s written, %d characters; %s removed' % (NEW, len(s), OLD))
