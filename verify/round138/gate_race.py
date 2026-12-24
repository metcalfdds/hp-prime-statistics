#!/usr/bin/env python3
"""gate_race.py -- round 138 (23 Dec 2026): the gate, tools/ppl_gate_v1e.py, with two runs at the same time.

What was wrong: every run of the gate wrote one and the same file, ppl_gate_empty.json in the temp folder, before
step 2.  A checker (ppl_check_v5.py) that read the file in the moment another run had emptied it to write it again
stopped with an error, the gate found no error code in that output, and it printed "tally: clean".  A hard error
could have been passed that way.  It was seen once, in this round's static checks, twelve gates at a time.

What this script checks:
  1. the gate as main held it (commit 5a741b1): a checker that stops with an error reads as "clean";
  2. the mended gate: the same checker run is "DID NOT RUN", and no tally;
  3. the mended gate, 24 runs of one program, 12 at a time: every run prints the tally a run by itself prints,
     and no file of the gate's is left in the temp folder.
    python3 verify/round138/gate_race.py          (about half a minute)
"""
import concurrent.futures as cf, glob, os, re, subprocess, sys, tempfile, types
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
OLD = '5a741b1f5cacf587a3ee9d90c218579fe39b59d6'
PROG = os.path.abspath(sorted(glob.glob('programs/AgreeLab_beta_ver*.txt'))[-1])
good = bad = 0


def check(what, ok, more=''):
    global good, bad
    good += ok; bad += not ok
    print('%s %s%s' % ('PASS' if ok else 'FAIL', what, '' if ok else ' ' + str(more)[:300]))


def module(src, name):
    m = types.ModuleType(name); m.__file__ = os.path.abspath('tools/ppl_gate_v1e.py')
    exec(compile(src, m.__file__, 'exec'), m.__dict__)
    return m


old = module(subprocess.run(['git', 'show', OLD + ':tools/ppl_gate_v1e.py'], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n'), 'gate_old')
new = module(open('tools/ppl_gate_v1e.py', encoding='utf-8').read(), 'gate_new')
checker, names = os.path.abspath('tools/ppl_check_v5.py'), os.path.abspath('tools/HP_Prime_Builtin_Names.txt')
fd, empty = tempfile.mkstemp(suffix='.json'); os.close(fd)          # an empty file: what a checker reads in the bad moment
whole = tempfile.mkstemp(suffix='.json'); os.write(whole[0], b'[]'); os.close(whole[0]); whole = whole[1]
c_old, hard_old = old.tally(PROG, checker, empty + ',' + names)
check('1. the gate of main (5a741b1), its checker stopped by an empty list file: the tally reads as clean (%r)' % (c_old,), c_old == {} and hard_old == [], (c_old, hard_old))
c_new, hard_new, stopped = new.tally(PROG, checker, empty + ',' + names)
check('2. the mended gate, the same run: no tally, and "DID NOT RUN" with the checker\'s last line (%s)' % stopped, c_new is None and hard_new is None and bool(stopped) and 'JSONDecodeError' in stopped, (c_new, stopped))
c_ok, hard_ok, stopped_ok = new.tally(PROG, checker, whole + ',' + names)
check('   and with a whole list file it counts as before: %s' % (', '.join('%d %s' % (v, k) for k, v in sorted(c_ok.items())) or 'clean'),
      stopped_ok is None and (c_ok, hard_ok) == old.tally(PROG, checker, whole + ',' + names), (c_ok, stopped_ok))
os.remove(empty); os.remove(whole)


def one(i):
    r = subprocess.run([sys.executable, 'tools/ppl_gate_v1e.py', PROG], capture_output=True, text=True, encoding='utf-8', errors='replace')
    t = re.search(r'2\. ppl_check_v5[^\n]*', r.stdout)
    return t[0] if t else '?'


alone = one(0)
before = set(glob.glob(os.path.join(tempfile.gettempdir(), 'ppl_gate_empty*')))
with cf.ThreadPoolExecutor(12) as ex:
    got = list(ex.map(one, range(24)))
left = set(glob.glob(os.path.join(tempfile.gettempdir(), 'ppl_gate_empty*'))) - before
check('3. 24 runs of %s, 12 at a time: each prints what a run by itself prints (%s)' % (os.path.basename(PROG), alone[3:]), 'tally:' in alone and set(got) == {alone}, sorted(set(got)))
check('   and no file of the gate is left in the temp folder', not left, sorted(os.path.basename(p) for p in left))
print('%d PASS, %d FAIL' % (good, bad)); sys.exit(bad > 0)
