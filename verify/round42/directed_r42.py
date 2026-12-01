# -*- coding: utf-8 -*-
"""directed_r42.py -- round 42's directed monkey runs for MetaLab beta ver01: each session starts ON one of the pages that
random keys seldom find, then takes the monkey's random keys, taps, drags, menu picks and typed values
(tools/monkey_directed_v1.py).  Round 16's directed_r16.py was the model.

Why: tools/monkey_reach_v1.py counted how often the plain monkey test's sessions found the pages by themselves.  Of the
first 300 (verify/round42/reach_MetaLab_output.txt): the seven pages of One study in 0 to 2 each (a menu, a second menu
and a form deep), the student's own studies in 30, the funnel plot in 136 and the table in 144.  So the plain test says
little about One study.  Each set below stands on one of its pages, with the form's first answers, and a set for each of
the student's lists reads the monkey's random lists in D1 and D2 (--missed-ok: most of them are rightly refused, and the
tally says how many runs stood on the page).

Run from the repository's root (needs hp-prime-kit at HPKIT); RUNS sessions a set, written as they end, so a stopped job
resumes.  It writes directed/<set>.jsonl and directed_r42_output.txt (one line a set).

    python3 verify/round42/directed_r42.py [RUNS=100] [FIRST:LAST]

FIRST:LAST runs only those sets (Python's slice of SETS), so that two processes can share the sets; a set that is already
complete is only counted again.  directed_r42_output.txt is written by a run of all the sets.
"""
import collections
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
K6 = (293, 228)
E = ('key', 'Enter')
MENU = ('tap',) + K6
A = ('input', 'ACCEPT')


def c(n):
    return ('choose', n)


# (set, base, lead, the text that shows the page, extra options): the opening page's key, Menu, then the item
SETS = [
    ('MetaLab_one_means', 4201, [E, MENU, c(6), c(1), A], 'One study: two means', []),
    ('MetaLab_one_t', 4202, [E, MENU, c(6), c(2), A], 'One study: a t', []),
    ('MetaLab_one_p', 4203, [E, MENU, c(6), c(3), A], 'One study: a p-value', []),
    ('MetaLab_one_table', 4204, [E, MENU, c(6), c(4), A], 'One study: a 2 x 2 table', []),
    ('MetaLab_one_r', 4205, [E, MENU, c(6), c(5), A], 'One study: a correlation', []),
    ('MetaLab_one_dci', 4206, [E, MENU, c(6), c(6), A], 'One study: a difference and its CI', []),
    ('MetaLab_one_rci', 4207, [E, MENU, c(6), c(7), A], 'One study: a ratio and its CI', []),
    ('MetaLab_one_forms', 4208, [E, MENU, c(6)], 'One study: ', ['--missed-ok']),
    ('MetaLab_my_counts', 4211, [E, MENU, c(3)], 'My counts \\(D1 to D4\\), ', ['--missed-ok']),
    ('MetaLab_my_effects', 4212, [E, MENU, c(5)], 'My effects \\(D1, D2\\), ', ['--missed-ok']),
]

os.makedirs(os.path.join(HERE, 'directed'), exist_ok=True)
lines = []
PART = sys.argv[2] if len(sys.argv) > 2 else None
CHOSEN = SETS[slice(*[int(x) if x else None for x in PART.split(':')])] if PART else SETS
for name, base, lead, reach, extra in CHOSEN:
    out = os.path.join('verify', 'round42', 'directed', name + '.jsonl')
    r = subprocess.run([sys.executable, 'tools/monkey_directed_v1.py', 'candidates/MetaLab_beta_ver01.txt', 'MetaLab()', str(base),
                        '0', str(RUNS), out, '--lists', '--lead', repr(lead), '--reach', reach] + extra,
                       capture_output=True, text=True)
    tail = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()]
    v = collections.Counter()
    on = n = 0
    for ln in open(out):
        d = json.loads(ln)
        n += 1
        v[d['verdict']] += 1
        on += 1 if d['reached'] else 0
    line = '%-22s %d runs: %s; on the page in %d%s' % (name, n, dict(v), on, '  (--missed-ok)' if '--missed-ok' in extra else '')
    lines.append(line)
    print(line, flush=True)
    for l in tail[:-1][:20]:
        lines.append('    ' + l[:300])
        print('    ' + l[:300], flush=True)
if not PART:
    io.open(os.path.join(HERE, 'directed_r42_output.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
