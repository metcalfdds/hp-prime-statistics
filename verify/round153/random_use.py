#!/usr/bin/env python3
"""random_use.py -- round 153 (31 Dec 2026; round 150's script on this round's one program): random use of CICatcher, the new file and the file it replaces.

tools/monkey_v1b.py (through verify/round95/monkey_win.py) plays 20 sessions of 120 keys and taps on each file, seed 153, lists on, 20 s a
session at most.  OLDFOLDER holds the repository's program folders as main held them when the round began (git archive 299cedd).  A program
passes when its new file and its old file end their 20 sessions the same way, line for line: the round changed words on the
screens, and nothing that a key does.

    python3 verify/round153/random_use.py OLDFOLDER [--workers=2] [names] > verify/round153/random_use_output.txt
(HPKIT must name the hp-prime-kit.)  Exit 1 when a program's two files differ.
"""
import concurrent.futures as cf, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
SEED = '153'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
OLD = os.path.abspath(args[0]); ONLY = args[1:]
SECONDS = ([a.split('=')[1] for a in sys.argv if a.startswith('--seconds=')] or ['20'])[0]          # the time a session may take
WORKERS = int(([a.split('=')[1] for a in sys.argv if a.startswith('--workers=')] or ['2'])[0])
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))


def old_file(name): return os.path.join(OLD, B[name]['old'])


def entry(path):
    t = open(path, encoding='utf-8').read(); stem = os.path.basename(path)[:-4]
    names = re.findall(r'^EXPORT\s+(\w+)\s*\(\s*\)\s*(?://[^\n]*)?\n\s*BEGIN', t, re.M)
    base = re.sub(r'_beta_ver\d+$|_Claude$', '', stem)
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
           '--runs', '20', '--seed', SEED, '--lists', '--seconds', SECONDS]
    try:
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=9000)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = 'DID NOT END in 50 minutes'
    return name, side, out


def same(text):
    """What a run said, without the file's name, the seconds it took and the folder it lay in."""
    L = [re.sub(r', \d+ s$', '', l.rstrip()) for l in text.strip().split('\n')]
    L = [re.sub(r'\S*(_beta_ver\d+|_Claude)\.txt\s*', '', l) for l in L]
    L = [re.sub(r':\d+: ', ':N: ', l) for l in L]                  # the number of a line of code moved with the note at the head
    return [l.replace(OLD, '').replace(REPO, '') for l in L]


names = [n for n in sorted(B) if not ONLY or n in ONLY]
jobs = [(n, s) for n in names for s in ('new', 'old')]; got = {}
with cf.ThreadPoolExecutor(WORKERS) as ex:
    for n, s, out in ex.map(run, jobs): got[n, s] = out
print('Random use of the %d program of round 153 (tools/monkey_v1b.py through verify/round95/monkey_win.py):' % len(names))
print('20 sessions of 120 keys and taps for each program, seed %s, lists on, %s s a session at most; 31 Dec 2026.' % (SEED, SECONDS))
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
    if a == b and any(re.fullmatch(r'\s*OK\s+20', l) for l in a): allok += 1
    print()
print('%d of %d programs: the new file and the old one end their 20 sessions the same way.' % (len(names) - bad, len(names)))
print('%d of them end all 20 sessions; in the others each stop is listed above with its reason.' % allok)
sys.exit(1 if bad else 0)
