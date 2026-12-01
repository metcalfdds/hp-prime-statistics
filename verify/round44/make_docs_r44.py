#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r44.py -- round 44 (1 Dec 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md,
docs/test-status.md and candidates/README.md, from the round's records, by exact replacements (each old text must stand
exactly the number of times given, or the run stops).  Round 43's make_docs_r43.py was the model.
Run from the repository's root, after make_notes_r44.py and make_ll_v7zzw.py:   python3 verify/round44/make_docs_r44.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'verify', 'round44'))
import make_round44 as B  # noqa: E402


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for p in pairs:
        old, new = p[0], p[1]
        k = p[2] if len(p) > 2 else 1
        if s.count(old) != k:
            sys.exit('STOP: %s: %d matches (wanted %d): %r' % (path, s.count(old), k, old[:90]))
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


V = rd('verify/verify_round44_v1_output.txt')
NV = int(re.search(r'^(\d+) checks, 0 failed', V, re.M).group(1))
NI = int(re.search(r'^(\d+) checks, 0 failed', rd('verify/verify_IDLab_beta_ver02_output.txt'), re.M).group(1))
NCAP = len([f for f in os.listdir('verify/round44/vc') if f.endswith('.png')])

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzv.md')
    if k:
        edit(f, [('lessons-learned_v7zzv.md', 'lessons-learned_v7zzw.md', k)])

# ---------------------------------------------------------------- the front README: each program's line
FR = [('**LRLab** (beta ver02, 30 November 2026)', '**LRLab** (beta ver03, 1 December 2026: beta ver02 of 30 November with the '
       '*Handbook of Forensic Statistics* cited by its year, 2021, [round 44](verify/round44/README.md))')]
for nm in ('ProfileLab', 'GlassLab', 'TippettLab', 'LineupLab', 'NetLab'):
    FR.append(('**%s** (beta ver01, 30 November 2026)' % nm, '**%s** (beta ver02, 1 December 2026: beta ver01 of 30 November '
               'with the *Handbook of Forensic Statistics* cited by its year, 2021, [round 44](verify/round44/README.md))' % nm))
FR.append(('**IDLab** (beta ver01, 1 December 2026)', '**IDLab** (beta ver02, 1 December 2026: beta ver01 with the stature page\'s '
           'two curves in LRLab\'s colors, blue for Hp and magenta for Hd, [round 44](verify/round44/README.md))'))
edit('README.md', FR)

# ---------------------------------------------------------------- candidates/README.md
CR = []
for name, (old, new, reps, ent) in B.PROGRAMS.items():
    CR.append(('| `%s.txt` |' % old, '| `%s.txt` |' % new))
    if name == 'LRLab':
        # LRLab's row already names two change notes (beta ver02's and beta ver01's)
        CR.append(('([beta ver01\'s](../docs/changes/LRLab_beta_ver01_CHANGES.md)), `verify/verify_LRLab_beta_ver02.py`, ',
                   '([beta ver01\'s](../docs/changes/LRLab_beta_ver01_CHANGES.md), [round 44\'s](../docs/changes/%s_CHANGES.md)), '
                   '`verify/verify_LRLab_beta_ver02.py`, ' % new))
        continue
    CR.append(('| [the change note](../docs/changes/%s_CHANGES.md), `verify/verify_%s.py`, ' % (old, old),
        '| [the change note](../docs/changes/%s_CHANGES.md) and [round 44\'s](../docs/changes/%s_CHANGES.md), `verify/verify_%s.py`, '
        % (old, new, old)))
CR.append(('A candidate is a whole program with everything a program of the fleet has:',
           '**Round 44 (1 December 2026, afternoon)** gave seven candidates a new version, two faults that writing the second '
           'volume\'s text found: LRLab (beta ver03), GlassLab, NetLab, ProfileLab, TippettLab and LineupLab (each beta ver02) '
           'cite the *Handbook of Forensic Statistics* by the year on its copyright page, 2021, where they said 2020, and IDLab '
           '(beta ver02) draws its stature page\'s curve for "if him" in blue and the one for "if someone else" in magenta, the '
           'colors of Hp and Hd in LRLab, GlassLab and TippettLab ([round 44](../verify/round44/README.md)).\n\n'
           'A candidate is a whole program with everything a program of the fleet has:'))
edit('candidates/README.md', CR)

# ---------------------------------------------------------------- verify/README.md
edit('verify/README.md', [
    ('**IDLab beta ver01, a ninth candidate for the second volume** (1 December 2026, late morning, round 43;',
     '**Round 44: the Handbook\'s year in six candidates, and IDLab\'s two colors** (1 December 2026, afternoon; '
     '`verify/round44/`, whose README is the round\'s account): `verify_round44_v1.py` and its saved output, %d checks, 0 '
     'failures (T1 the build of each file from its file on main, every changed line read back; T2 the gate, `case_scan_v3.py '
     '--strict`, the fleet\'s names, the screen text, and no citation of the Handbook as 2020; T3 Help drawn in the harness in '
     'the old file and the new one, the texts differing exactly in the changed lines, each of which fits; T4 the same random '
     'keys on the old file and the new one); `verify_IDLab_beta_ver02.py`, beta ver01\'s script on IDLab beta ver02 with two '
     'checks more for the colors, %d checks, 0 failures; a monkey test of 1,000 runs for each of the seven files; and in '
     '`round44/`, the build, the gate\'s records, the Check log and the Virtual Calculator\'s tour (%d captures). The scripts '
     'of the versions before (`verify_LRLab_beta_ver02.py` and the others) name files that are no longer in `candidates/`: '
     'each runs again with its file taken from git (`git show d40fb24:candidates/<file> > verify/<file>`).\n\n'
     '**IDLab beta ver01, a ninth candidate for the second volume** (1 December 2026, late morning, round 43;' % (NV, NI, NCAP)),
])

# ---------------------------------------------------------------- docs/test-status.md
edit('docs/test-status.md', [
    ('- **1 December 2026, late morning: round 43.',
     '- **1 December 2026, afternoon: round 44. Seven candidates get a new version (`verify/round44/README.md`).** LRLab (beta '
     'ver03), GlassLab, NetLab, ProfileLab, TippettLab and LineupLab (beta ver02) cite the *Handbook of Forensic Statistics* '
     'as 2021, the year on its copyright page, where they said 2020; IDLab (beta ver02) draws "if him" in blue and "if '
     'someone else" in magenta, LRLab\'s colors for Hp and Hd. `verify/verify_round44_v1.py`: %d checks, 0 failed; '
     '`verify/verify_IDLab_beta_ver02.py`: %d checks, 0 failed; the monkey test: 1,000 runs of each, all OK. Each file was '
     'Checked on the Virtual Calculator and toured (%d captures). **Not yet run on a G1 or a G2.**\n'
     '- **1 December 2026, late morning: round 43.' % (NV, NI, NCAP)),
])

# ---------------------------------------------------------------- CLAUDE.md
edit('CLAUDE.md', [
    ("round 43's (1 Dec 2026, late morning: the candidate IDLab,",
     "round 44's (1 Dec 2026, afternoon: the Handbook of Forensic Statistics cited as 2021, the year on its copyright page, in "
     "LRLab beta ver03 and GlassLab, NetLab, ProfileLab, TippettLab and LineupLab beta ver02, and IDLab beta ver02 with its "
     "stature page in LRLab's colors for Hp and Hd; `verify/verify_round44_v1.py`, `verify_IDLab_beta_ver02.py` and Lessons "
     "Learned v7zzw) is the newest, round 43's (1 Dec 2026, late morning: the candidate IDLab,"),
    ("and Lessons Learned v7zzv) is the newest, round 42's", "and Lessons Learned v7zzv) the one before it, round 42's"),
    ('- **The soft keys are drawn after the page**',
     '- **Blue is Hp, magenta is Hd** (1 Dec 2026, round 44; Lessons Learned v7zzw rule 96). Where a page draws the two sides '
     'of a likelihood ratio, the prosecution\'s side (Hp; the same source; "if him") is blue and the defense\'s side (Hd; a '
     'different source; "someone else") is magenta, as LRLab, GlassLab, TippettLab and, since its beta ver02, IDLab draw them, '
     'because the second volume\'s chapters lead a student from one program to the next.\n'
     '- **A book is cited by the year on its copyright page** (1 Dec 2026, round 44; Lessons Learned v7zzw rule 95). Read the '
     'copyright page, and check it against the publisher\'s page or a library\'s catalogue: the *Handbook of Forensic '
     'Statistics* is 2021, and six candidates had cited it as 2020.\n'
     '- **The soft keys are drawn after the page**'),
])
print('docs: %d checks of the round, %d of IDLab, %d captures' % (NV, NI, NCAP))
