#!/usr/bin/env python3
"""random_use.py -- round 141 (25 Dec 2026): random use of all 65 programs, the new file and the file it replaces.

tools/monkey_v1b.py (through verify/round95/monkey_win.py, which lets it run on Windows too) plays 60 sessions of 120
keys and taps on each file, seed 141, lists on, 30 s a session at most.  The old file is read from git (the commit
that built.json's "old" paths belong to) into a folder of its own.  A program passes when its new file and its old
file end their 60 sessions the same way, line for line: this round changed a first screen and nothing a key does,
so the same keys must lead to the same ends.

    python3 verify/round141/random_use.py OLDFOLDER [--workers=10] [names] > verify/round141/random_use_output.txt
(HPKIT must name the hp-prime-kit; about 20 minutes with 10 at a time.)  Exit 1 when a program's two files differ.
"""
import concurrent.futures as cf, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
BASE = '05e9281'; SEED = '141'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
OLD = os.path.abspath(args[0]); ONLY = args[1:]
WORKERS = int(([a.split('=')[1] for a in sys.argv if a.startswith('--workers=')] or ['10'])[0])
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
os.makedirs(os.path.join(OLD, 'programs'), exist_ok=True)


def old_file(name):
    p = os.path.join(OLD, B[name]['old'])
    if not os.path.exists(p):
        t = subprocess.run(['git', 'show', '%s:%s' % (BASE, B[name]['old'])], cwd=REPO, capture_output=True, check=True).stdout
        open(p, 'wb').write(t)
    return p


def entry(path):
    t = open(path, encoding='utf-8').read(); stem = os.path.basename(path)[:-4]
    names = re.findall(r'^EXPORT\s+(\w+)\s*\(\s*\)\s*(?://[^\n]*)?\n\s*BEGIN', t, re.M)
    base = re.sub(r'_beta_ver\d+$', '', stem)
    for n in names:
        if n.lower() == base.lower(): return n
    for n in names:
        if base.lower().startswith(n.lower()) or n.lower().startswith(base.lower()[:6]): return n
    return names[-1] if names else None


def run(job):
    name, side = job
    f = os.path.join(REPO, B[name]['file']) if side == 'new' else old_file(name)
    e = entry(f); call = 'Norm3(100,15,115)' if name == 'Norm3' else (e + '()' if e else None)
    if not call: return name, side, 'no entry routine found'
    cmd = [sys.executable, '-u', os.path.join(REPO, 'verify', 'round95', 'monkey_win.py'), f, call,
           '--runs', '60', '--seed', SEED, '--lists', '--seconds', '30']
    try:
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=3000)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = 'DID NOT END in 50 minutes'
    return name, side, out


def same(text):
    """What a run said, without the file's name, the seconds it took and the folder it lay in."""
    L = [re.sub(r', \d+ s$', '', l.rstrip()) for l in text.strip().split('\n')]
    L = [re.sub(r'\S*_beta_ver\d+\.txt\s*', '', l) for l in L]
    return [l.replace(OLD, '').replace(REPO, '') for l in L]


names = [n for n in sorted(B) if not ONLY or n in ONLY]
jobs = [(n, s) for n in names for s in ('new', 'old')]; got = {}
with cf.ThreadPoolExecutor(WORKERS) as ex:
    for n, s, out in ex.map(run, jobs): got[n, s] = out
print('Random use of the %d programs of round 141 (tools/monkey_v1b.py through verify/round95/monkey_win.py):' % len(names))
print('60 sessions of 120 keys and taps for each program, seed %s, lists on, 30 s a session at most; 25 Dec 2026.' % SEED)
print('For each program the new file, and under it the file it replaces.\n')
bad = 0; allok = 0
for n in names:
    a, b = same(got[n, 'new']), same(got[n, 'old'])
    print('%s  (new)' % os.path.basename(B[n]['file']))
    for l in a: print('  ' + l.strip() if l.strip() else '')
    print('%s  (old)' % os.path.basename(B[n]['old']))
    if a == b: print('  -> the same, line for line')
    else:
        bad += 1; print('  -> DIFFERENT:')
        for l in b: print('  ' + l.strip())
    if a == b and any(re.fullmatch(r'\s*OK\s+60', l) for l in a): allok += 1
    print()
print('%d of %d programs: the new file and the old one end their 60 sessions the same way.' % (len(names) - bad, len(names)))
print('%d of them end all 60 sessions; in the others each stop is listed above with its reason.' % allok)
sys.exit(1 if bad else 0)
