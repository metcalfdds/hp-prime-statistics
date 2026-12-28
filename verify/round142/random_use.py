#!/usr/bin/env python3
"""random_use.py -- round 142 (28 Dec 2026): random use of the three programs, the new file and the file it replaces.

tools/monkey_v1b.py (through verify/round95/monkey_win.py, which lets it run on Windows too) plays 60 sessions of 120
keys and taps, seed 142, lists on, 30 s a session at most, on each file and for each way to start it:
    Norm3(0,0,0)                as the Program Catalog starts it        Norm3(100,15,115)          typed in Home
    EpiStats()                                                          EpiStats2x2(20,80,10,90)   typed in Home
    AnovaLab()
The old file is read from git (the commit that built.json's "old" paths belong to) into a folder of its own.  A start
passes when the new file and the old file end their 60 sessions the same way, line for line: the round changed words
and added a message box, and nothing that a key does.

    python3 verify/round142/random_use.py OLDFOLDER [--workers=10] > verify/round142/random_use_output.txt
(HPKIT must name the hp-prime-kit.)  Exit 1 when the two files of a start differ.
"""
import concurrent.futures as cf, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
BASE = '1bfcd7a'; SEED = '142'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
OLD = os.path.abspath(args[0])
WORKERS = int(([a.split('=')[1] for a in sys.argv if a.startswith('--workers=')] or ['10'])[0])
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
STARTS = [('Norm3', 'Norm3(0,0,0)'), ('Norm3', 'Norm3(100,15,115)'), ('EpiStats', 'EpiStats()'), ('EpiStats', 'EpiStats2x2(20,80,10,90)'), ('AnovaLab', 'AnovaLab()')]
os.makedirs(os.path.join(OLD, 'programs'), exist_ok=True)


def old_file(name):
    p = os.path.join(OLD, B[name]['old'])
    if not os.path.exists(p):
        t = subprocess.run(['git', 'show', '%s:%s' % (BASE, B[name]['old'])], cwd=REPO, capture_output=True, check=True).stdout
        open(p, 'wb').write(t)
    return p


def run(job):
    name, call, side = job
    f = os.path.join(REPO, B[name]['file']) if side == 'new' else old_file(name)
    cmd = [sys.executable, '-u', os.path.join(REPO, 'verify', 'round95', 'monkey_win.py'), f, call,
           '--runs', '60', '--seed', SEED, '--lists', '--seconds', '30']
    try:
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=3000)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = 'DID NOT END in 50 minutes'
    return name, call, side, out


def same(text):
    """What a run said, without the file's name, the seconds it took and the folder it lay in."""
    L = [re.sub(r', \d+ s$', '', l.rstrip()) for l in text.strip().split('\n')]
    L = [re.sub(r'\S*_beta_ver\d+\.txt\s*', '', l) for l in L]
    return [l.replace(OLD, '').replace(REPO, '') for l in L]


for n, _ in STARTS: old_file(n)
jobs = [(n, c, s) for n, c in STARTS for s in ('new', 'old')]; got = {}
with cf.ThreadPoolExecutor(WORKERS) as ex:
    for n, c, s, out in ex.map(run, jobs): got[n, c, s] = out
print('Random use of the three programs of round 142 (tools/monkey_v1b.py through verify/round95/monkey_win.py):')
print('60 sessions of 120 keys and taps for each start, seed %s, lists on, 30 s a session at most; 28 Dec 2026.' % SEED)
print('For each start the new file, and under it the file it replaces.\n')
bad = 0; allok = 0
for n, c in STARTS:
    a, b = same(got[n, c, 'new']), same(got[n, c, 'old'])
    print('%s, started as %s  (new)' % (os.path.basename(B[n]['file']), c))
    for l in a: print('  ' + l.strip() if l.strip() else '')
    print('%s  (old)' % os.path.basename(B[n]['old']))
    if a == b: print('  -> the same, line for line')
    else:
        bad += 1; print('  -> DIFFERENT:')
        for l in b: print('  ' + l.strip())
    if a == b and any(re.fullmatch(r'\s*OK\s+60', l) for l in a): allok += 1
    print()
print('%d of %d starts: the new file and the old one end their 60 sessions the same way.' % (len(STARTS) - bad, len(STARTS)))
print('%d of them end all 60 sessions; in the others each stop is listed above with its reason.' % allok)
sys.exit(1 if bad else 0)
