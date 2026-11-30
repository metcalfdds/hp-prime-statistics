#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r32.py -- round 32 (29 Nov 2026, night): the documents that name the newest Lessons Learned, the candidates and
the rounds, brought up to date for LRLab beta ver01, by exact replacements (each old text must stand the stated number of times,
or the run stops).  The numbers come from the round's own records: the verify script's saved output, the monkey test's, the labels
run's, the tour's captures and vc_numbers.py's output.

Changes README.md, START_HERE.md, CLAUDE.md, docs/README.md, docs/test-status.md, verify/README.md and candidates/README.md.  Run from
the repository's root, after the checks and after make_ll_v7zzk.py:   python3 verify/round32/make_docs_r32.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round32/'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for a, b, n in pairs:
        c = s.count(a)
        if c != n:
            sys.exit('STOPPED: %s: %d matches (wanted %d): %r' % (path, c, n, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('%s: %d replacements' % (path, len(pairs)))


# ---- the numbers, from the records
v = rd('verify/verify_LRLab_beta_ver01_output.txt').strip().split('\n')[-1]
m = re.match(r'(\d+) checks, 0 failed', v)
assert m, v
NCHK = int(m.group(1))
mk = rd('verify/monkey_LRLab_beta_ver01_output.txt')
assert '1000 runs' in mk and re.search(r'OK\s+1000', mk), mk
lb = rd(R + 'monkey_labels_LRLab_output.txt')
assert "{'OK': 300}" in lb and 'RESULT: PASS' in lb, lb
NCAP = len([f for f in os.listdir(R + 'vc') if f.endswith('.png')])
vn = rd(R + 'vc_numbers_output.txt').strip().split('\n')[-1]
m2 = re.match(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, (\d+) to read by eye', vn)
assert m2, vn
NREAD, NTXT, NTES, NEYE = (int(x) for x in m2.groups())
assert os.path.exists('docs/lessons-learned_v7zzk.md') and not os.path.exists('docs/lessons-learned_v7zzj.md')
LRLAB = ('**LRLab** (beta ver01, 29 November 2026): the likelihood ratio, and the first program for a second volume of the '
         'Statisticles books, which is to be about forensic statistics. A court hears two accounts of what happened, the '
         'prosecution\'s (Hp) and the defense\'s (Hd), and a forensic scientist reports how many times more likely the evidence is if '
         'Hp is true than if Hd is true: that ratio is the likelihood ratio, or LR. For a measurement (the height that an eyewitness '
         'saw), LRLab draws two normal curves, one for each account, and the LR is the ratio of their heights at the value that was '
         'seen; a finger drags the value, and a strip under the curves shows the LR at every value at once. For counted evidence (a '
         'blood group, a make of shoe, a kind of air weapon) it shows the two chances, with 1,000 squares for how common the type is. '
         'A ladder of odds shows what the LR does to the odds before the evidence, a step of the same length wherever those odds stand, '
         'and a table shows one LR against many starting odds, because the court, not the scientist, decides those odds. It has David '
         'Lucy\'s eight examples (*Introduction to Statistics for Forensic Scientists*, 2005), each worked again with every digit, and '
         'its help says where Lucy\'s printed LRs differ and why; the LR is put into words on the scale of the European Network of '
         'Forensic Science Institutes (2015). Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
         '([round 32](verify/round32/README.md)).')

edit('README.md', [
    ('docs/lessons-learned_v7zzj.md', 'docs/lessons-learned_v7zzk.md', 3),
    ('\n---\n\n## For programmers: where to find a feature',
     '\n### A candidate for the second volume (29 November 2026)\n\n'
     'A program that is written and checked, and has not yet been on a calculator in the author\'s hands, waits in '
     '[candidates/](candidates/README.md): it is not in the starter pack or on the Prime Loader page, and the book does not count it. '
     'Its checked calculator file is in a zip beside its source, for anyone who wants to try it.\n\n' + LRLAB + '\n'
     '\n---\n\n## For programmers: where to find a feature', 1),
])
edit('START_HERE.md', [('docs/lessons-learned_v7zzj.md', 'docs/lessons-learned_v7zzk.md', 2)])
edit('docs/README.md', [('lessons-learned_v7zzj.md', 'lessons-learned_v7zzk.md', 1)])
edit('CLAUDE.md', [
    ('then `docs/lessons-learned_v7zzj.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzk.md` (or the newest letter)', 1),
    ('into `programs/` before a calculator had run them (Roger: "Book and Loader now"), so the folder waits for the next one.',
     'into `programs/` before a calculator had run them (Roger: "Book and Loader now"), so the folder waited for the next one; since '
     'round 32 (29 Nov 2026, night) it holds LRLab, the first program for the second volume of the Statisticles books, on forensic '
     'statistics.', 1),
    ("round 31's (29 Nov 2026, evening: the Prime Loader v2x, whose chapter lists are read from the book's table, a Sample's hard "
     "limit of 1,500,000 characters, Lessons Learned v7zzj) is the newest of the fleet's,",
     "round 32's (29 Nov 2026, night: the candidate LRLab, the first program for the second volume, with its Virtual Calculator "
     "tour, Lessons Learned v7zzk) is the newest, round 31's (29 Nov 2026, evening: the Prime Loader v2x, whose chapter lists are "
     "read from the book's table, a Sample's hard limit of 1,500,000 characters, Lessons Learned v7zzj) the newest of the fleet's,", 1),
    ('`verify/round28/vc_numbers.py`; where a candidate draws at random', '`verify/round28/vc_numbers.py`, `verify/round32/vc_numbers.py`; '
     'where a candidate draws at random', 1),
])
edit('docs/test-status.md', [
    ('**Test status, 29 November 2026.**\n\n',
     '**Test status, 29 November 2026.**\n\n'
     '- **29 November 2026, night: round 32. A candidate for the second volume, LRLab beta ver01, and Lessons Learned v7zzk '
     '(`verify/round32/README.md`).** LRLab shows the likelihood ratio: two normal curves and the ratio of their heights at the value '
     'that was seen, with a strip of the LR at every value; counted evidence with 1,000 squares; a ladder of odds; and a table of one '
     'LR against many starting odds; with Lucy\'s eight examples, each worked again with every digit. Its verify script: %d checks, '
     '0 failed; the monkey test: 1,000 runs, 1,000 OK; its labels under random use: 300 runs, PASS. Checked on the Virtual '
     'Calculator and toured whole, %d captures, every number of %d of them beside the harness\'s (%d texts: %d found by tesseract, '
     '%d read by eye). It is a candidate in `candidates/`, so no student has it, and it has not run on a G1 or a G2.\n'
     % (NCHK, NCAP, NREAD, NTXT, NTES, NEYE), 1),
])
edit('verify/README.md', [
    ('\n\n**`round17/`** holds the build',
     '\n\n**LRLab beta ver01, a candidate for the second volume** (29 November 2026, night, round 32; `candidates/LRLab_beta_ver01.txt`; '
     '`verify/round32/`, whose README is the round\'s account): `verify_LRLab_beta_ver01.py` and its saved output, %d checks, 0 '
     'failures (S static, with the checked file in its zip and Lucy\'s printed LRs beside the exact ones; A every height, LR, crossing '
     'point, chance and text against SciPy, exact fractions and mpmath; B every key, page, tap, drag, form, menu, Cancel and refusal; '
     'D the layout, and every message box set as the calculator sets it); the monkey test, 1,000 runs, 1,000 OK '
     '(`monkey_LRLab_beta_ver01_output.txt`); and in `round32/`, its labels under random use (300 runs, PASS), the Virtual '
     'Calculator\'s tours of the first file and of the final file, `vc_numbers.py` and `vc_look.py`.'
     '\n\n**`round17/`** holds the build' % NCHK, 1),
])
edit('candidates/README.md', [
    ('**The folder is empty now.** On 29 November 2026, afternoon, round 30 took all five candidates below into `programs/` at once, '
     'each file unchanged, before a calculator had run them:',
     '**Since round 32 (29 November 2026, night) the folder holds LRLab**, the first program for the second volume of the Statisticles '
     'books, which is to be about forensic statistics (Roger: "this is beyond awesome--let\'s get started!!!!!"). Before that, on 29 '
     'November 2026, afternoon, round 30 took all five earlier candidates into `programs/` at once, each file unchanged, before a '
     'calculator had run them:', 1),
    ('| Candidate (in `programs/` since round 30) | What it does | Its notes |',
     '| Candidate | What it does | Its notes |\n| --- | --- | --- |\n'
     '| `LRLab_beta_ver01.txt` | The likelihood ratio, for the second volume: two normal curves and the ratio of their heights at the '
     'value that was seen, with a strip of the LR at every value; counted evidence with 1,000 squares; a ladder of odds before and '
     'after the evidence, and a table of one LR against many starting odds; Lucy\'s eight examples, the ENFSI scale\'s words, and '
     '`LR_VALS` in Home. Written new. | [the change note](../docs/changes/LRLab_beta_ver01_CHANGES.md), '
     '`verify/verify_LRLab_beta_ver01.py`, `verify/round32/` |\n\n'
     '| Candidate (in `programs/` since round 30) | What it does | Its notes |', 1),
])
print('numbers: %d checks; %d captures; %d read, %d texts, %d by tesseract, %d by eye' % (NCHK, NCAP, NREAD, NTXT, NTES, NEYE))
