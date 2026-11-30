#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""returned_sweep.py -- round 38: does what each program returns fit the Program Catalog's box?

NetLab beta ver01's first file returned a line that the Virtual Calculator set in six lines of the Program Catalog's
box, of which the box shows five, so that its last words, "see NW_VALS", were lost (verify/round38/vc_first_file/vc/
quit_returned.png).  The candidates' verify scripts had counted 26 characters a line and had left out the program's
name, which the box sets first, with its label (round 23).  tools/msgbox_fit_v1.py's returned_lines() now sets the
box as the twelve returned boxes of the tours showed it (the name, a space and the text in quotation marks, wrapped at
179 pixels of the 14-pixel font).

This sweep runs every program of programs/, the bonus and every candidate in the PC harness: once with Esc at the first
wait (the line a student gets who leaves at once), and RUNS times under the monkey (tools/monkey_v1b.py: random keys,
taps, menu picks and typed values, seeds 5000 and up), and sets every different text it returned as the box does.  It
prints one line a program: how many different texts, the most lines any of them takes, and each text that takes more
than five lines or leaves a sign (< or >) alone at the end of a line.  A program whose longest return the monkey does
not reach is not shown safe by this; its verify script lays out its longest return.

    python3 verify/round38/returned_sweep.py [RUNS] [NAME ...]        (RUNS 100 by default; GaltonBoard gets RUNS/5)
"""
import glob, os, re, signal, sys, random, time, warnings, io
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS); sys.setrecursionlimit(20000)
os.chdir(TOOLS)
args = sys.argv[1:]
RUNS = int(args[0]) if args and args[0].isdigit() else 100
only = [a for a in args if not a.isdigit()]
sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
from msgbox_fit_v1 import returned_lines  # noqa: E402
import ppl_run_v3e as R  # noqa: E402

CALL = {'Norm3': 'Norm3(0,1,1.96)', 'DataLoad': 'DATALOAD()', 'NormExplorer': 'NormExp()', 'PowerViz': 'POWERVIZ()',
        'TTestLab': 'TTESTLAB()', 'TTestLabG': 'TTESTLABG()'}


def entry(path, plain):
    """the program's entry point: CALL's, or its EXPORT routine of no parameters named like the program"""
    if plain in CALL: return CALL[plain]
    src = io.open(path, encoding='utf-8').read()
    m = re.search(r'^EXPORT\s+(%s)\s*\(\s*\)' % re.escape(plain), src, re.M | re.I)
    return (m.group(1) if m else plain) + '()'


def run_full(path, call, seed, events=150, seconds=30):
    """one monkey session (monkey_v1b.one_run's, with lists and matrices), giving back the whole returned text"""
    rng = random.Random(seed)
    app, kind = M.random_lists(rng)
    h = M.Monkey(path, rng, app, events)
    for k in range(10):
        h.globals_.setdefault('M%d' % k, R.interp.Matrix([[0.0]]))
    m1, mkind = M.random_matrix(seed)
    if m1 is not None: h.globals_['M1'] = m1
    signal.signal(signal.SIGALRM, M._alarm); signal.alarm(seconds)
    try:
        h.execute(call)
        return h.result
    except BaseException:
        return None
    finally:
        signal.alarm(0)


def quick(path, call):
    """Esc at the first wait"""
    try:
        h = R.Harness(path, idle_key=4, home_minus=True, seed=1)
        return h.execute(call)
    except BaseException:
        return None


files = sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt'))) + sorted(glob.glob(os.path.join(ROOT, 'extras', 'sudoku', 'Sudoku_beta_ver*.txt')))[-1:] \
    + sorted(glob.glob(os.path.join(ROOT, 'candidates', '*.txt')))
t0 = time.time(); bad_all = []
for p in files:
    name = os.path.basename(p)[:-4]
    plain = name.split('_beta_')[0]
    if only and plain not in only: continue
    call = entry(p, plain)
    rets = set()
    r = quick(p, call)
    if isinstance(r, str): rets.add(r)
    runs = RUNS if plain != 'GaltonBoard' else max(5, RUNS // 5)
    for k in range(runs):
        r = run_full(p, call, 5000 + k)
        if isinstance(r, str): rets.add(r)
    most, bad = 0, []
    for r in sorted(rets):
        ls = returned_lines(name, r)
        most = max(most, len(ls))
        if len(ls) > 5 or any(l[-1:] in '<>' for l in ls): bad.append((len(ls), r))
    folder = os.path.basename(os.path.dirname(p))
    print('%-11s %-26s %4d texts, at most %d lines%s' % (folder, name, len(rets), most, '' if not bad else '   OVER: %d' % len(bad)), flush=True)
    for n_, r in bad[:4]:
        print('      %d lines: %s' % (n_, r), flush=True)
    bad_all += [(name, n_, r) for n_, r in bad]
print('%d programs, %d texts that take more than five lines or leave a sign at the end of a line  (%.0f s)' % (
    len([f for f in files if not only or os.path.basename(f).split('_beta_')[0] in only]), len(bad_all), time.time() - t0))
