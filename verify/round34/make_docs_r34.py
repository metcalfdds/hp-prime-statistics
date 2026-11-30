#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r34.py -- round 34 (30 Nov 2026): the front documents for the candidate LRLab beta ver02 and Lessons Learned
v7zzm, by exact replacements (each old text must stand the number of times given, or the run stops).  The numbers come
from the round's own records: the verify script's saved output, the monkey test's, the labels' run, the tour's captures
and vc_numbers.py's output.

Changes README.md, CLAUDE.md, START_HERE.md, docs/README.md, verify/README.md, docs/test-status.md and
candidates/README.md.  Run from the repository's root, after the checks and after make_ll_v7zzm.py:
    python3 verify/round34/make_docs_r34.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def edit(path, pairs):
    s = rd(path)
    for item in pairs:
        a, b = item[0], item[1]
        want = item[2] if len(item) > 2 else 1
        c = s.count(a)
        if c != want:
            sys.exit('STOPPED: %s: %d matches (wanted %d): %r' % (path, c, want, a[:90]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


def grab(pat, text):
    m = re.search(pat, text)
    if not m: sys.exit('STOPPED: no %r' % pat)
    return m.groups()


def n(x):
    return '{:,}'.format(x)


NCHK = int(grab(r'(\d+) checks, 0 failed', rd('verify/verify_LRLab_beta_ver02_output.txt').strip().split('\n')[-1])[0])
MO = rd('verify/monkey_LRLab_beta_ver02_output.txt')
NMON, TMON = (int(x) for x in grab(r'LRLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round34/monkey_labels_LRLab_output.txt')
NLAB = int(grab(r'LRLab_beta_ver02: (\d+) runs', LB)[0])
assert 'RESULT: PASS' in LB
NCAP = len([f for f in os.listdir('verify/round34/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round34/vc_numbers_output.txt').strip().split('\n')[-1]))

for f, k in (('README.md', 3), ('START_HERE.md', 2), ('docs/README.md', 1), ('CLAUDE.md', 1)):
    edit(f, [('lessons-learned_v7zzl.md', 'lessons-learned_v7zzm.md', k)])

edit('README.md', [
    ('**LRLab** (beta ver01, 29 November 2026): the likelihood ratio,', '**LRLab** (beta ver02, 30 November 2026): the likelihood ratio,'),
    ('Lucy\'s eyewitness, 1.947) is weak support for Hp in LRLab and about equal support for Hp and Hd in DNAMixLR. Checked and run on '
     'the Virtual Calculator; **not yet run on a G1 or a G2** ([round 32](verify/round32/README.md)).',
     'Lucy\'s eyewitness, 1.947) is weak support for Hp in LRLab and about equal support for Hp and Hd in DNAMixLR. Beta ver02 writes '
     'its numbers with no more digits than the calculator\'s 12 keep (an LR in full only below 10,000), and works out the LR to all '
     'its digits when the value seen is far out in both curves\' tails, where beta ver01\'s fourth digit could be wrong; a model of '
     'the calculator\'s 12 digits found both. Checked and run on the Virtual Calculator; **not yet run on a G1 or a G2** '
     '([round 32](verify/round32/README.md), [round 34](verify/round34/README.md)).'),
])

edit('CLAUDE.md', [
    ('round 33\'s (30 Nov 2026, just after midnight: the candidate ProfileLab, the second program for the second volume, with its '
     'Virtual Calculator tour and a model of the calculator\'s 12 digits, Lessons Learned v7zzl) is the newest, round 32\'s',
     'round 34\'s (30 Nov 2026, night: the candidate LRLab beta ver02, with the fixes that a model of the calculator\'s 12 digits '
     'found in beta ver01, and its Virtual Calculator tour, Lessons Learned v7zzm) is the newest, round 33\'s (30 Nov 2026, just after '
     'midnight: the candidate ProfileLab, the second program for the second volume, with its Virtual Calculator tour and a model of '
     'the calculator\'s 12 digits, Lessons Learned v7zzl) the one before it, round 32\'s'),
    ('`verify/round32/vc_numbers.py`, `verify/round33/vc_numbers.py`;', '`verify/round32/vc_numbers.py`, `verify/round33/vc_numbers.py`, '
     '`verify/round34/vc_numbers.py`;'),
    ('LRLab beta ver01 writes an LR in full up to 9,999,999,999 and has the same fault (`verify/round33/digits12_lrlab.py`).',
     'LRLab beta ver01 wrote an LR in full up to 9,999,999,999 and had the same fault (`verify/round33/digits12_lrlab.py`); LRLab '
     'beta ver02 (round 34) writes an LR in full only below 10,000, writes a number known through its logarithm with at most six '
     'significant digits below 1E10, five below 1E100 and four beyond, because the error that 12 digits leave in a logarithm grows '
     'with it, and works out each z to about 24 digits (`lrZ2`: Dekker\'s product in decimal) where a small difference of two large '
     'z\'s far out in both tails had lost the LR\'s fourth digit (`verify/round34/lr12_model.py`, `digits12_lrlab_limits.py`; Lessons '
     'Learned v7zzm §11, rules 60 to 63). A rewrite that looks more stable is tried in the model before it is kept.'),
])

edit('verify/README.md', [
    ('**ProfileLab beta ver01, a second candidate for the second volume** (30 November 2026, round 33;',
     '**LRLab beta ver02** (30 November 2026, night, round 34; `candidates/LRLab_beta_ver02.txt`; `verify/round34/`, whose README is '
     'the round\'s account): `verify_LRLab_beta_ver02.py` and its saved output, %d checks, 0 failures (beta ver01\'s checks with the '
     'new limits, and S12, A9 and A10, a model of the calculator\'s 12 digits, A11, the new helpers, and B27 to B29, the screens that '
     'beta ver02 changed); the monkey test, %s runs, %s OK (`monkey_LRLab_beta_ver02_output.txt`); and in `round34/`, its labels under '
     'random use (%d runs, PASS), the model (`lr12_model.py`, `digits12_lrlab_limits.py` and its output), the Virtual Calculator\'s '
     'tour of the final file, `vc_numbers.py` and `vc_look.py`.\n\n'
     '**ProfileLab beta ver01, a second candidate for the second volume** (30 November 2026, round 33;' % (NCHK, n(NMON), n(NMON), NLAB)),
])

edit('docs/test-status.md', [
    ('- **30 November 2026, just after midnight: round 33. A second candidate for the second volume, ProfileLab beta ver01,',
     '- **30 November 2026, night: round 34. LRLab beta ver02, and Lessons Learned v7zzm (`verify/round34/README.md`).** A model of '
     'the calculator\'s 12 digits found that LRLab beta ver01 wrote LRs of 8 to 10 digits with another last digit than the exact LR\'s, '
     'that far out in both tails even its fourth digit could be wrong, that its page of every number wrote six digits that the '
     'calculator does not keep, and that two SDs which differ only in their last digits put the points where the LR is 1 out of place. '
     'Beta ver02 writes an LR in full only below 10,000, a number known through its logarithm with fewer digits as the logarithm grows, '
     'and works out each z to about 24 digits; nothing that a student sees has moved. Its verify script: %d checks, 0 failed; the '
     'monkey test: %s runs, %s OK; its labels under random use: %d runs, PASS. On the Virtual Calculator the final file was Checked and '
     'toured whole, %d captures, every number of %d of them beside the harness\'s (%s texts: %s found by tesseract, %d read by eye), '
     'far out in both tails too. **Not yet run on a G1 or a G2.**\n'
     '- **30 November 2026, just after midnight: round 33. A second candidate for the second volume, ProfileLab beta ver01,'
     % (NCHK, n(NMON), n(NMON), NLAB, NCAP, NREAD, n(NTXT), n(NTES), NEYE)),
])

edit('candidates/README.md', [
    ('| `LRLab_beta_ver01.txt` | The likelihood ratio, for the second volume:', '| `LRLab_beta_ver02.txt` | The likelihood ratio, for the second volume:'),
    ('and `LR_VALS` in Home. Written new. | [the change note](../docs/changes/LRLab_beta_ver01_CHANGES.md), `verify/verify_LRLab_beta_ver01.py`, '
     '`verify/round32/` |',
     'and `LR_VALS` in Home. Numbers written with no more digits than the calculator\'s 12 keep (beta ver02). Written new. | '
     '[the change notes](../docs/changes/LRLab_beta_ver02_CHANGES.md) ([beta ver01\'s](../docs/changes/LRLab_beta_ver01_CHANGES.md)), '
     '`verify/verify_LRLab_beta_ver02.py`, `verify/round34/`, `verify/round32/` |'),
])
print('numbers: %d checks; monkey %d in %d s; labels %d; %d captures; %d read, %d texts, %d by tesseract, %d by eye'
      % (NCHK, NMON, TMON, NLAB, NCAP, NREAD, NTXT, NTES, NEYE))
