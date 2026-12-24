#!/usr/bin/env python3
"""gate_fleet.py -- round 138 (23 Dec 2026): every program file of the repository through the mended gate, many at a
time, and through the gate as main held it (commit 5a741b1), one at a time; then what differs between the two.

The gate needs the hp-prime-kit zip, which is never in the repository.  So this script takes a folder that holds
a copy of tools/ with the kit beside it, as the gate looks for it, and puts both gates there:
    python3 verify/round138/gate_fleet.py FOLDER [--workers=12] > verify/round138/gate_fleet_output.txt
(about six minutes).  It copies tools/ppl_gate_v1e.py to FOLDER/tools/ and writes main's gate there as
ppl_gate_main.py.  Exit 1 when a verdict differs, a tool did not run, or a tally differs in a file that is not one
of the three whose checker stopped under main's gate on Windows.
"""
import concurrent.futures as cf, glob, os, re, shutil, subprocess, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD = '5a741b1f5cacf587a3ee9d90c218579fe39b59d6'
KNOWN = {'BayesTree', 'Norm3', 'NormExplorer'}        # their checker stopped at a character the console lacks
args = [a for a in sys.argv[1:] if not a.startswith('--')]
if len(args) != 1 or not os.path.isdir(os.path.join(args[0], 'tools')):
    sys.exit(__doc__)
G = os.path.abspath(args[0])
WORKERS = int(([a.split('=')[1] for a in sys.argv[1:] if a.startswith('--workers=')] or ['12'])[0])
shutil.copy(os.path.join(ROOT, 'tools', 'ppl_gate_v1e.py'), os.path.join(G, 'tools', 'ppl_gate_v1e.py'))
main_gate = subprocess.run(['git', 'show', OLD + ':tools/ppl_gate_v1e.py'], cwd=ROOT, capture_output=True).stdout
if not main_gate:
    sys.exit('gate_fleet: commit %s is not in this clone' % OLD[:7])
open(os.path.join(G, 'tools', 'ppl_gate_main.py'), 'wb').write(main_gate)
g = lambda p: glob.glob(os.path.join(ROOT, p))
named = lambda fs, rx: [f for f in fs if re.fullmatch(rx, os.path.basename(f))]
FILES = sorted(g('programs/*.txt') + g('extras/sudoku/Sudoku_beta_ver*.txt') + g('math-theory-claude/*_Claude.txt')
               + named(g('extras/games/*.txt') + g('extras/showcase/*.txt'), r'[A-Za-z]+_beta_ver\d+\.txt')
               + g('extras/number-theory-chatgpt/*_ChatGPT.txt') + g('templates/*.txt')
               + named(g('cipherlab/*.txt'), r'CipherLab\d_Claude\.txt'), key=lambda f: os.path.basename(f))


def run(job):
    f, tool = job
    r = subprocess.run([sys.executable, 'tools/' + tool, f], cwd=G, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=900)
    keep = [l for l in r.stdout.split('\n') if re.match(r'(\d\. |RESULT|   hard)', l)]       # not the lines of detail
    return [re.sub(r'(\.\.[\\/])+ppl_gate_v1c_\w+[\\/]', '', l) for l in keep]


with cf.ThreadPoolExecutor(WORKERS) as ex:
    new = list(ex.map(run, [(f, 'ppl_gate_v1e.py') for f in FILES]))
old = [run((f, 'ppl_gate_main.py')) for f in FILES]
verdict = lambda L: ([l for l in L if l.startswith('RESULT')] or ['?'])[-1]
names = [os.path.basename(f) for f in FILES]
differ = [n for n, a, b in zip(names, new, old) if a != b]
bad_verdict = [n for n, a, b in zip(names, new, old) if verdict(a) != verdict(b)]
not_run = [n for n, a in zip(names, new) if any('DID NOT RUN' in l for l in a)]
unknown = [n for n in differ if re.sub(r'(_beta_ver\d+)?\.txt$', '', n) not in KNOWN]
passed = lambda R: sum(verdict(L) == 'RESULT: PASS' for L in R)
print('The gate on every program file of the repository (%d files), 23 Dec 2026, round 138.' % len(FILES))
print('First the mended gate, %d runs at a time; then the gate as main held it (commit %s), one run at a time.' % (WORKERS, OLD[:7]))
print('Each file\'s numbered lines, the hard-error line and the RESULT line are kept; the lines of detail under them are left out.')
print('Mended gate: %d PASS, %d "look at the lines above".  Gate of main: %d PASS, %d.' % (passed(new), len(new) - passed(new), passed(old), len(old) - passed(old)))
print('Files whose lines differ between the two: ' + (', '.join(differ) or 'none'))
for n, a, b in zip(names, new, old):
    if a != b:
        for x, y in zip(a, b):
            if x != y:
                print('    %s\n        mended:  %s\n        of main: %s' % (n, x.strip(), y.strip()))
print('Verdicts that differ: %s.  Tools that did not run under the mended gate: %s.' % (', '.join(bad_verdict) or 'none', ', '.join(not_run) or 'none'))
for title, R in (('THE MENDED GATE, %d AT A TIME' % WORKERS, new), ('THE GATE OF MAIN (%s), ONE AT A TIME' % OLD[:7], old)):
    print('\n===== %s =====' % title)
    for n, L in zip(names, R):
        print('\n' + n); print('\n'.join(L))
sys.exit(1 if bad_verdict or not_run or unknown else 0)
