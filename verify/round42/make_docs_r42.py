#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r42.py -- round 42 (1 Dec 2026): the front README, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md,
docs/test-status.md and candidates/README.md, from the round's records, by exact replacements (each old text must stand
exactly once, or the run stops).  Round 40's make_docs_r40.py was the model.
Run from the repository's root, after make_ll_v7zzu.py:   python3 verify/round42/make_docs_r42.py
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


NCHK = int(grab(r'^(\d+) checks, 0 failed', rd('verify/verify_MetaLab_beta_ver01_output.txt'))[0])
MO = rd('verify/monkey_MetaLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'MetaLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round42/monkey_labels_MetaLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'MetaLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round42/vc') if f.endswith('.png')])
DIR = [l for l in rd('verify/round42/directed_r42_output.txt').splitlines() if l.startswith('MetaLab_')]
NDSET = len(DIR)
NDRUN = sum(int(grab(r'(\d+) runs:', l)[0]) for l in DIR)
assert NDSET == 10 and all("{'OK': 100}" in l for l in DIR), DIR
assert 'So all 427 texts are on the captures: 424 found by tesseract and 3 read by eye.' in rd('verify/round42/vc_numbers_output.txt')

for f in ('README.md', 'START_HERE.md', 'docs/README.md', 'CLAUDE.md'):
    k = rd(f).count('lessons-learned_v7zzt.md')
    if k == 0 and rd(f).count('lessons-learned_v7zzu.md') > 0:
        continue                                     # a run that stopped later had changed the links already
    edit(f, [('lessons-learned_v7zzt.md', 'lessons-learned_v7zzu.md', k)])

BEN = rd('README.md')
i = BEN.index('**BenfordLab** (beta ver01, 30 November 2026):')
j = BEN.index('\n', i)
if '**MetaLab** (beta ver01' not in BEN:
    edit('README.md', [
        (BEN[i:j],
         BEN[i:j] + '\n\n'
         '**MetaLab** (beta ver01, 1 December 2026): meta-analysis, an eighth program for the second volume, beyond the plan. '
         'When several studies have asked the same question, each gives its own answer, and a meta-analysis combines them into '
         'one, giving each study a weight that grows with how precise its answer is. MetaLab draws a forest plot of the studies, '
         'each with its effect and its 95% confidence interval, and the combined effect of the fixed-effect and the '
         'random-effects models, with the 95% prediction interval, Q, I² and τ²; a tap picks a study and Drop leaves it '
         'out and combines the others again; and it has a funnel plot with Egger\'s test, a table of every study, and One study, '
         'which works out an effect size from what a paper reports. Two sets of studies come with it, the 13 trials of the BCG '
         'vaccine against tuberculosis and the 8 randomized trials of cognitive-behavioral therapy with young offenders, and it '
         'reads the student\'s own studies from D1 to D6. Checked and run on the Virtual Calculator; **not yet run on a G1 or a '
         'G2** ([round 42](verify/round42/README.md)).'),
    ])

edit('CLAUDE.md', [
    ('and since round 40 (30 Nov 2026, night) BenfordLab, a seventh, beyond the plan.',
     'since round 40 (30 Nov 2026, night) BenfordLab, a seventh, beyond the plan, and since round 42 (1 Dec 2026, morning) '
     'MetaLab, an eighth.'),
    ('round 41\'s (1 Dec 2026, morning: FitCheck beta ver03, a lineup of 20 plots on its normality pages, with `lineup_sim.py`, '
     'which tries the lineup\'s design with an automatic viewer, a Virtual Calculator tour that found the data\'s plot in each '
     'capture by its points, starter pack v34, the Prime Loader v2z and Lessons Learned v7zzt) is the newest, and the newest of '
     'the fleet\'s,',
     'round 42\'s (1 Dec 2026, morning: the candidate MetaLab, an eighth program for the second volume, with its Virtual '
     'Calculator tour, `diagnostics/MlSeedC_beta1.txt` and `MlSeedM_beta1.txt`, which put studies into D1 to D6, '
     '`diagnostics/MlGlyph_beta1.txt`, which measured the width of τ, and Lessons Learned v7zzu) is the newest, round 41\'s '
     '(1 Dec 2026, morning: FitCheck beta ver03, a lineup of 20 plots on its normality pages, with `lineup_sim.py`, which tries '
     'the lineup\'s design with an automatic viewer, a Virtual Calculator tour that found the data\'s plot in each capture by '
     'its points, starter pack v34, the Prime Loader v2z and Lessons Learned v7zzt) the newest of the fleet\'s,'),
    ('`verify/round38/vc_numbers.py`, `verify/round40/vc_numbers.py`;',
     '`verify/round38/vc_numbers.py`, `verify/round40/vc_numbers.py`, `verify/round42/vc_numbers.py`;'),
    ('- A number a student can type is refused with a sentence before it is used when the program cannot draw it:',
     '- **A refusal names the one rule broken, and reads alone** (1 Dec 2026, round 42; Lessons Learned v7zzu rules 85 and '
     '88). A message box on the Virtual Calculator shows the Program Catalog behind it, not the program\'s page (MetaLab, '
     'BenfordLab and RegressLab alike), so its sentence names the study or the field it is about and what was not done; and '
     'where a list or a form can break several rules, the program finds the one that was broken and gives that rule\'s '
     'sentence, which stays within the box\'s five lines where one sentence for every rule did not (MetaLab\'s first file: '
     'seven lines).\n'
     '- A number a student can type is refused with a sentence before it is used when the program cannot draw it:'),
])

edit('verify/README.md', [
    ('**FitCheck beta ver03, a lineup of plots** (1 December 2026, morning, round 41;',
     '**MetaLab beta ver01, an eighth candidate for the second volume** (1 December 2026, morning, round 42; '
     '`candidates/MetaLab_beta_ver01.txt`; `verify/round42/`, whose README is the round\'s account): '
     '`verify_MetaLab_beta_ver01.py` and its saved output, %d checks, 0 failures (S, the source, with '
     '`tools/case_scan_v3.py --strict`, the fleet\'s names, every name of MetaLab\'s against every word of the other programs, '
     'the helpers that are BenfordLab\'s, the p-value routine the same as TrendTest\'s, the two sets of studies the same as '
     '`round42/data_r42.json`, and every claim of the help against `round42/source_numbers.json`; A, the arithmetic against '
     '`round42/meta_ref.py` (mpmath), statsmodels and the values that Viechtbauer (2010) prints, and in `round42/meta12.py`, a '
     'model of the calculator\'s 12 digits; B, every key, tap, form, refusal and menu; D, the layout, with τ\'s widths as '
     '`round42/glyph_widths_r42.json` has them; Z, the checked file); the monkey test, %s runs, %s OK '
     '(`monkey_MetaLab_beta_ver01_output.txt`); and in `round42/`, its labels under random use (%d runs, PASS), %s directed runs '
     'that start on the pages of One study and on the student\'s lists (%d sets, every run OK), '
     '`data_r42.py`, which reads the studies from the R package metadat, `make_mlseed.py`, which writes three diagnostics, and '
     'the Virtual Calculator\'s tour with `vc_numbers.py`.\n\n'
     '**FitCheck beta ver03, a lineup of plots** (1 December 2026, morning, round 41;' % (NCHK, n(NMON), n(NMON), NLAB, n(NDRUN), NDSET)),
])

edit('docs/test-status.md', [
    ('- **1 December 2026, morning: round 41.',
     '- **1 December 2026, morning: round 42. An eighth candidate for the second volume, MetaLab beta ver01, and Lessons '
     'Learned v7zzu (`verify/round42/README.md`).** MetaLab draws a forest plot of several studies of one question, with the '
     'fixed-effect and random-effects models, Q, I² and τ², a funnel plot with Egger\'s test, a table, and an effect size '
     'from what a paper reports. Its verify script: %d checks, 0 failed; the monkey test: %s runs, %s OK; its labels under '
     'random use: %d runs, PASS; %s directed runs on the pages that random keys seldom reach, all OK. A draft on the Virtual Calculator ran a name into the table\'s next column and put "SE" under '
     'the funnel plot\'s title; the verify script then found nine more faults, most at the widest values a student can give, '
     'and each was fixed. The final file\'s tour (%d captures) showed every number right: 427 texts beside the exact numbers, '
     '424 found by tesseract and 3 read by eye. **Not yet run on a G1 or a G2.**\n'
     '- **1 December 2026, morning: round 41.' % (NCHK, n(NMON), n(NMON), NLAB, n(NDRUN), NCAP)),
])

edit('candidates/README.md', [
    ('**and since round 40 (30 November 2026, night) BenfordLab**, a seventh, beyond the plan (Roger: "Very good please now '
     'continue on" and "Keep going however you want to").',
     '**since round 40 (30 November 2026, night) BenfordLab**, a seventh, beyond the plan (Roger: "Very good please now '
     'continue on" and "Keep going however you want to"), **and since round 42 (1 December 2026, morning) MetaLab**, an '
     'eighth (Roger: "your ideas for new programs are great—go!").'),
    ('Home. Written new. | [the change note](../docs/changes/BenfordLab_beta_ver01_CHANGES.md), `verify/verify_BenfordLab_beta_ver01.py`, '
     '`verify/round40/` |',
     'Home. Written new. | [the change note](../docs/changes/BenfordLab_beta_ver01_CHANGES.md), `verify/verify_BenfordLab_beta_ver01.py`, '
     '`verify/round40/` |\n'
     '| `MetaLab_beta_ver01.txt` | Meta-analysis: a forest plot of several studies of one question, each with its effect and '
     '95% CI, the combined effect of the fixed-effect and random-effects models with the prediction interval, Q, I² and '
     'τ²; a tap picks a study and Drop leaves it out; the funnel plot with Egger\'s test; a table; One study, an effect '
     'size from what a paper reports; the 13 BCG trials, the 8 CBT trials with young offenders, and the student\'s own '
     'studies in D1 to D6; thirteen help pages, and `ML_VALS` in Home. Written new. | [the change '
     'note](../docs/changes/MetaLab_beta_ver01_CHANGES.md), `verify/verify_MetaLab_beta_ver01.py`, `verify/round42/` |'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d; %d captures' % (NCHK, NMON, TMON, NLAB, NCAP))
