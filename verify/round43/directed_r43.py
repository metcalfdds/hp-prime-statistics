# -*- coding: utf-8 -*-
"""directed_r43.py -- round 43's directed monkey runs for IDLab beta ver01: each session starts ON one of the pages that
random keys seldom find, then takes the monkey's random keys, taps, drags, menu picks and typed values
(tools/monkey_directed_v1.py).  Round 42's directed_r42.py was the model.

Why: tools/monkey_reach_v1.py counted how often the plain monkey test's sessions found the pages by themselves
(verify/round43/reach_IDLab_output.txt).  Each set below stands on one of the pages with what-ifs (stature, teeth,
fracture, the prior) or on the student's LRs in D1, which reads the monkey's random lists in D1 (--missed-ok: most of
them are rightly refused, and the tally says how many runs stood on the page).

Run from the repository's root (needs hp-prime-kit at HPKIT); RUNS sessions a set, written as they end, so a stopped job
resumes.  It writes directed/<set>.jsonl and directed_r43_output.txt (one line a set).

    python3 verify/round43/directed_r43.py [RUNS=100] [FIRST:LAST]

FIRST:LAST runs only those sets (Python's slice of SETS), so that two processes can share the sets; a set that is already
complete is only counted again.  directed_r43_output.txt is written by a run of all the sets.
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


# (set, base, lead, the text that shows the page, extra options): the opening page's key, then the way to the page
D = ('key', 'Down')
K2, K3 = ('tap', 80, 228), ('tap', 133, 228)
SETS = [
    ('IDLab_stature', 4301, [E, D, D, K2], "Stature: the femur's length", []),
    ('IDLab_teeth', 4302, [E, D, D, D, K2], 'Teeth: the upper jaw, tooth by tooth', []),
    ('IDLab_fracture', 4303, [E, D, D, D, D, K2], 'Fracture: how common is a healed leg fracture\\?', []),
    ('IDLab_prior', 4304, [E, K3], 'The prior and the posterior', []),
    ('IDLab_mine', 4305, [E, MENU, c(2)], 'My LRs in D1: ', ['--missed-ok']),
    ('IDLab_help', 4306, [E, MENU, c(5)], 'IDLab help', []),
]

os.makedirs(os.path.join(HERE, 'directed'), exist_ok=True)
lines = []
PART = sys.argv[2] if len(sys.argv) > 2 else None
CHOSEN = SETS[slice(*[int(x) if x else None for x in PART.split(':')])] if PART else SETS
for name, base, lead, reach, extra in CHOSEN:
    out = os.path.join('verify', 'round43', 'directed', name + '.jsonl')
    r = subprocess.run([sys.executable, 'tools/monkey_directed_v1.py', 'candidates/IDLab_beta_ver01.txt', 'IDLab()', str(base),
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
    line = '%-16s %d runs: %s; on the page in %d%s' % (name, n, dict(v), on, '  (--missed-ok)' if '--missed-ok' in extra else '')
    lines.append(line)
    print(line, flush=True)
    for l in tail[:-1][:20]:
        lines.append('    ' + l[:300])
        print('    ' + l[:300], flush=True)
if not PART:
    io.open(os.path.join(HERE, 'directed_r43_output.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
