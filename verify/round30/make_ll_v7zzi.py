#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzi.py -- round 30 (29 Nov 2026): Lessons Learned v7zzi from v7zzh, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzi" block at the top; in section
14 rule 42, the author's exception of round 30; in section 15 the current set of 29 November, afternoon, and the five
advanced programs in programs/; in section 16 the cable's deletes before a Sample (74 - c) and the groups.  Then it
removes v7zzh (git keeps it).

Run from the repository's root:   python3 verify/round30/make_ll_v7zzi.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = 'docs/lessons-learned_v7zzh.md', 'docs/lessons-learned_v7zzi.md'
s = io.open(os.path.join(ROOT, OLD), encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zzh · 29 November 2026, round 29: four programs\' message boxes in five lines, a line of 225 '
    'pixels, and every box of the fleet read at its widest (v7zzg 29 November 2026',
    '*Roger Metcalf & Claude · v7zzi · 29 November 2026, round 30: the five advanced programs in programs/, 36 in all, and what '
    'moving a file takes with it (v7zzh 29 November 2026, round 29: four programs\' message boxes in five lines, a line of 225 '
    'pixels, and every box of the fleet read at its widest; v7zzg 29 November 2026', 'the title')

BLOCK = '''**What changed in v7zzi** (29 Nov 2026, afternoon; round 30, `verify/round30/README.md`: the five candidates, OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, taken into `programs/`, each file unchanged):

- **Five programs join the fleet before a calculator has run them** (§14 rule 42, §15). Rule 42 takes a candidate in when the author has run it on a calculator. On 29 Nov 2026, asking for the book's Draft 140, the author chose to take all five in at once, with the book ("Book and Loader now"), each marked as not yet run on a G1 or a G2. So `programs/` holds 36 programs; starter pack v32 carries them with the checked files that the Virtual Calculator wrote back in rounds 24 to 28, and the Prime Loader v2w deals them into Advanced 2 and Advanced 3, which hold 7 and 8 programs now (850,583 and 897,755 characters by the cable, under the 1,300,000 that a group may have; Advanced 1 is still EpiStats alone, and the chapter groups are as they were).
- **A file that moves takes its paths with it** (§14 rule 51). The five verify scripts read their source and their checked zip from `candidates/`, and three of them check that the program is what its build writes, by running an earlier round's build, which reads another candidate's source from `candidates/` too (RegressLab's reads BayesLab's helpers; SampleLab's reads RegressLab's; DescribeLab's reads SampleLab's). After the move, three of the five scripts stopped, two with "No such file" and one with a check that failed, until the paths followed the files (`verify/round30/make_round30.py`, step 3b). Before a file moves, search the repository for its path, and run every script that the search finds.
- **A test that counts the fleet must run when the fleet changes** (§16). The cable's own test, `prime-loader/usb/tests/test_usb_core_v3d.js`, counts every program's characters and reports, and round 29 did not run it, so its A18 still counted round 23's 31 programs: 4,439 characters fewer than round 29 left them. With the 36, four of its checks counted wrong numbers (A14, A18, F1 and F2) and every check of the cable's behaviour passed, the five new programs' messages among them; it counts the new numbers now (`verify/round30/make_usbtest_r30.py`; 95 PASS). One count moved because of round 29, not round 30: AgreeLab beta ver02, 131,397 characters, needs 257 reports of a G2 without compression, where beta ver01, 130,106 characters, fitted in 255.
- **The starter pack's tool counted by hand** (`tools/make_starter_pack_v8.py`). v7's instructions told a student that the bonus is "not one of the 31", a number typed into the tool; v8 counts the programs it packs, and its page names the next pack's number.
- **The cable's deletes before a Sample of c programs are 74 − c** (§16; 64 − c in v7zzh): each of the five has one older name, its plain name, beside its labeled one.

'''
rep('**What changed in v7zzh** (29 Nov 2026, late morning;', BLOCK + '**What changed in v7zzh** (29 Nov 2026, late morning;', 'the What changed block')

rep('in `candidates/`, with its checked file in a zip beside its source, and it goes into `programs/` (and so into the pack, '
    'the Loader and the book\'s count) in a round of its own, when the author has run it on a calculator and says so. '
    '`candidates/README.md` has the steps. The name check takes that folder too.',
    'in `candidates/`, with its checked file in a zip beside its source, and it goes into `programs/` (and so into the pack, '
    'the Loader and the book\'s count) in a round of its own, when the author has run it on a calculator and says so. '
    '`candidates/README.md` has the steps. The name check takes that folder too. (v7zzi: round 30 took the first five in '
    'before a calculator had run them, by the author\'s choice, and the pack, the Loader and the book say so; a candidate\'s '
    'checked zip goes into its round\'s folder, `verify/round30/checked/`, because `programs/` holds sources only.)',
    'rule 42')

# rule 51 goes after the last rule of section 14
i = s.index('## 15 · Current fleet')
last = s.rfind('\n50. ', 0, i)
assert last > 0, 'rule 50'
end50 = s.index('\n', last + 1)
while s[end50 + 1:end50 + 2] not in ('\n', '#', ''):       # rule 50 may run over several lines
    end50 = s.index('\n', end50 + 1)
s = (s[:end50 + 1] + '51. **A file that moves takes its paths with it** (v7zzi). Before a file moves (a candidate into '
     '`programs/`, a document into `docs/`), search the repository for its path and run every script that the search finds: '
     'a verify script reads its program, and a build may read another program\'s source. Round 30\'s first move broke three '
     'of five verify scripts.\n' + s[end50 + 1:])

rep('**One current set, 29 November 2026** (round 29: AgreeLab, BiNorm3D, DNAMixLR and PowerViz beta ver02,',
    '**One current set, 29 November 2026, afternoon** (round 30: OCLab, BayesLab, RegressLab, SampleLab and DescribeLab beta '
    'ver01, the five advanced programs of rounds 24 to 28, taken into `programs/` unchanged; nothing else changed). Before that, '
    '**one current set, 29 November 2026** (round 29: AgreeLab, BiNorm3D, DNAMixLR and PowerViz beta ver02,', 'section 15, the current set')

rep('**Candidates** (v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, 29 Nov 2026; v7zzf, round 27; v7zzg, round 28): '
    '**OCLab beta ver01** stands in `candidates/`, not in the table below:',
    '**The five advanced programs of rounds 24 to 28** (candidates in v7zzc, round 24, 28 Nov 2026; v7zzd, round 25; v7zze, round 26, '
    '29 Nov 2026; v7zzf, round 27; v7zzg, round 28; in `programs/` since round 30, v7zzi, 29 Nov 2026, and not yet run on a G1 or a G2): '
    '**OCLab beta ver01**:', 'section 15, the five')
rep('**BayesLab beta ver01** stands beside it:', '**BayesLab beta ver01**:', 'section 15, BayesLab')
rep('The five candidates wait for the round that takes them into `programs/`.',
    'Round 30 took all five into `programs/`, and so into starter pack v32, the Prime Loader v2w (Advanced 2 and 3) and the '
    'book\'s count, 36 *Statisticles*; on a calculator they are `OCLab_beta_ver01` and so on, as every program is.', 'section 15, the end of the five')

rep('- **The cable takes off (64 − c) names before a Sample of c programs** (v7zzh; it was 60 − c from v7zzb, when every program had one older '
    'name, and four programs have two since round 29), 0.3 s apart: about 18 s for a Sample of four, where it was 8 s before v7zzb.',
    '- **The cable takes off (74 − c) names before a Sample of c programs** (v7zzi; 64 − c in v7zzh, when four programs had two older names '
    'and the rest one, and 60 − c from v7zzb; round 30\'s five programs have one older name each), 0.3 s apart: about 21 s for a Sample of '
    'four, where it was 8 s before v7zzb.', 'section 16, the deletes')

io.open(os.path.join(ROOT, NEW), 'w', encoding='utf-8', newline='\n').write(s)
if os.path.exists(os.path.join(ROOT, OLD)):
    os.remove(os.path.join(ROOT, OLD))
print('wrote', NEW, len(s.split('\n')), 'lines; removed', OLD)
