#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r43.py -- round 43 (1 Dec 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md,
docs/test-status.md and candidates/README.md, from the round's records, by exact replacements (each old text must stand
exactly once, or the run stops).  Round 42's make_docs_r42.py was the model.
Run from the repository's root, after make_ll_v7zzv.py:   python3 verify/round43/make_docs_r43.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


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


def grab(pat, text):
    m = re.search(pat, text, re.M)
    if not m:
        sys.exit('STOP: no %r' % pat)
    return m.groups()


def n(x):
    return '{:,}'.format(x)


NCHK = int(grab(r'^(\d+) checks, 0 failed', rd('verify/verify_IDLab_beta_ver01_output.txt'))[0])
MO = rd('verify/monkey_IDLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'IDLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round43/monkey_labels_IDLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'IDLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round43/vc') if f.endswith('.png')])
DIR = [l for l in rd('verify/round43/directed_r43_output.txt').splitlines() if l.startswith('IDLab_')]
NDSET = len(DIR)
NDRUN = sum(int(grab(r'(\d+) runs:', l)[0]) for l in DIR)
assert NDSET == 6 and all("{'OK': 100}" in l for l in DIR), DIR
NTXT = int(grab(r'^(\d+) texts found on the captures, 0 not found', rd('verify/round43/vc_numbers_output.txt'))[0])

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzu.md')
    if k == 0 and rd(f).count('lessons-learned_v7zzv.md') > 0:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzu.md', 'lessons-learned_v7zzv.md', k)])

FR = rd('README.md')
i = FR.index('**MetaLab** (beta ver01, 1 December 2026):')
j = FR.index('\n', i)
if '**IDLab** (beta ver01' not in FR:
    edit('README.md', [
        (FR[i:j],
         FR[i:j] + '\n\n'
         '**IDLab** (beta ver01, 1 December 2026): the statistics of a positive identification, a ninth program for the second '
         'volume, beyond the plan. When a skeleton is found and a missing person\'s records fit it, each piece of evidence that '
         'agrees has a likelihood ratio (LR), and the LR of independent pieces together is the product of their LRs. IDLab shows '
         'this with the case of Steadman, Adams and Konigsberg (2006): a chart of the LRs of sex, age, stature, the teeth and a '
         'healed leg fracture on a scale of powers of ten, with their product (3.16 million) and the chance that the skeleton is '
         'the missing man if he is 1 of N people (98.7% for the 40,479 adults reported missing in October 1999); a tap picks a '
         'piece and Drop leaves it out; Detail shows how each LR was found, with what-ifs for the femur, the teeth and the '
         'fracture sample; Prior draws the chance against N; and it multiplies the student\'s own LRs from D1. Checked and run on '
         'the Virtual Calculator; **not yet run on a G1 or a G2** ([round 43](verify/round43/README.md)).'),
    ])

edit('README.md', [('### Candidates for the second volume (29 and 30 November 2026)',
                    '### Candidates for the second volume (29 November to 1 December 2026)')])

edit('CLAUDE.md', [
    ('and since round 42 (1 Dec 2026, morning) MetaLab, an eighth.',
     'since round 42 (1 Dec 2026, morning) MetaLab, an eighth, and since round 43 (1 Dec 2026, late morning) IDLab, a ninth.'),
    ('round 42\'s (1 Dec 2026, morning: the candidate MetaLab',
     'round 43\'s (1 Dec 2026, late morning: the candidate IDLab, a ninth program for the second volume, from the case of '
     'Steadman, Adams and Konigsberg (2006), with its Virtual Calculator tour, `diagnostics/IdSeedA_beta1.txt` and '
     '`IdSeedZ_beta1.txt`, which put LRs into D1, and Lessons Learned v7zzv) is the newest, round 42\'s (1 Dec 2026, morning: '
     'the candidate MetaLab'),
    ('Lessons Learned v7zzu) is the newest, round 41\'s', 'Lessons Learned v7zzu) the one before it, round 41\'s'),
    ('`verify/round42/vc_numbers.py`;', '`verify/round42/vc_numbers.py`, `verify/round43/vc_numbers.py`;'),
    ('- A number a student can type is refused with a sentence before it is used when the program cannot draw it:',
     '- **The soft keys are drawn after the page** (1 Dec 2026, round 43; Lessons Learned v7zzv rule 89). `DRAWMENU` draws on '
     'the screen, and a `BLIT_P` of the whole page afterwards paints over it: IDLab\'s first draft did so, which the harness '
     'did not show and `tools/page_render_v1.py` did. Call `DRAWMENU` after the page\'s last `BLIT_P`, and check the order in '
     'the verify script.\n'
     '- A number a student can type is refused with a sentence before it is used when the program cannot draw it:'),
])

edit('verify/README.md', [
    ('**MetaLab beta ver01, an eighth candidate for the second volume** (1 December 2026, morning, round 42;',
     '**IDLab beta ver01, a ninth candidate for the second volume** (1 December 2026, late morning, round 43; '
     '`candidates/IDLab_beta_ver01.txt`; `verify/round43/`, whose README is the round\'s account): '
     '`verify_IDLab_beta_ver01.py` and its saved output, %d checks, 0 failures (S, the source, with '
     '`tools/case_scan_v3.py --strict`, the fleet\'s names, every name of IDLab\'s against every word of the other programs, '
     'the build, the helpers that are MetaLab\'s, the tables of Steadman, Adams and Konigsberg (2006), and every claim of the '
     'help pages against `round43/source_numbers.json`; A, the arithmetic against `round43/idlab_ref.py` (mpmath) and the '
     'paper\'s printed numbers, and a model of the calculator\'s 12 digits; B, every key, tap, page, refusal and menu; D, the '
     'layout; Z, the checked file); the monkey test, %s runs, %s OK (`monkey_IDLab_beta_ver01_output.txt`); and in `round43/`, '
     'its labels under random use (%d runs, PASS), %s directed runs that start on the pages with what-ifs, on the student\'s '
     'LRs and on the help pages (%d sets, every run OK), `make_idseed.py`, which writes two diagnostics, and the Virtual '
     'Calculator\'s tour with `vc_numbers.py`.\n\n'
     '**MetaLab beta ver01, an eighth candidate for the second volume** (1 December 2026, morning, round 42;'
     % (NCHK, n(NMON), n(NMON), NLAB, n(NDRUN), NDSET)),
])

edit('docs/test-status.md', [
    ('- **1 December 2026, morning: round 42.',
     '- **1 December 2026, late morning: round 43. A ninth candidate for the second volume, IDLab beta ver01, and Lessons '
     'Learned v7zzv (`verify/round43/README.md`).** IDLab shows the likelihood ratios of a positive identification from the '
     'case of Steadman, Adams and Konigsberg (2006), their product and the chance that the skeleton is the missing man for N '
     'people. Its verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under random use: %d runs, '
     'PASS; %s directed runs on the pages with what-ifs, the student\'s LRs and the help pages, all OK. The renderer found the '
     'soft keys painted over by the page, and the reference found a sentence about the stature LR wrong; each was fixed '
     'before the file went to the calculator. The final file\'s tour (%d captures) showed every number right: %d texts beside '
     'the exact numbers, all found by tesseract. **Not yet run on a G1 or a G2.**\n'
     '- **1 December 2026, morning: round 42.' % (NCHK, n(NMON), n(NMON), NLAB, n(NDRUN), NCAP, NTXT)),
])

edit('candidates/README.md', [
    ('and since round 42 (1 December 2026, morning) MetaLab**, an eighth (Roger: "your ideas for new programs are great—go!").',
     'since round 42 (1 December 2026, morning) MetaLab**, an eighth (Roger: "your ideas for new programs are great—go!"), '
     '**and since round 43 (1 December 2026, late morning) IDLab**, a ninth, from the paper that Roger sent for it.'),
    ('studies in D1 to D6; thirteen help pages, and `ML_VALS` in Home. Written new. | [the change '
     'note](../docs/changes/MetaLab_beta_ver01_CHANGES.md), `verify/verify_MetaLab_beta_ver01.py`, `verify/round42/` |',
     'studies in D1 to D6; thirteen help pages, and `ML_VALS` in Home. Written new. | [the change '
     'note](../docs/changes/MetaLab_beta_ver01_CHANGES.md), `verify/verify_MetaLab_beta_ver01.py`, `verify/round42/` |\n'
     '| `IDLab_beta_ver01.txt` | Positive identification: a chart of the likelihood ratios of five pieces of evidence (sex, age, '
     'stature, teeth and a healed leg fracture) from the case of Steadman, Adams and Konigsberg (2006), on a scale of powers of '
     'ten, with their product and the chance that the skeleton is the missing man if he is 1 of N people; a tap picks a piece '
     'and Drop leaves it out; Detail shows how each LR was found, with what-ifs; Prior draws the chance against N; My LRs in D1; '
     'twelve help pages, and `ID_VALS` in Home. Written new. | [the change note](../docs/changes/IDLab_beta_ver01_CHANGES.md), '
     '`verify/verify_IDLab_beta_ver01.py`, `verify/round43/` |'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d; %d directed in %d sets; %d captures, %d texts'
      % (NCHK, NMON, TMON, NLAB, NDRUN, NDSET, NCAP, NTXT))
