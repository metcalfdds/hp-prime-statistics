#!/usr/bin/env python3
"""survey.py [Name ...]: round 141.  What each of the 65 programs shows on its first screens, read in the PC runner:
every text in sight with its place (x, y), its font and its width in pixels, and every warning sentence on it.
--out=NAME.json writes the list to that file beside this script; --programs=FOLDER reads the programs of another
folder (first_screens_before.json is the list of the versions that main held when the round began, commit 05e9281,
read from git into a folder; first_screens_after.json is the list of this round's files); prints one block a program."""
import glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')) + '/'
T = R + 'verify/standard/tests'
sys.path[:0] = [T, R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
import ppl
ppl.FIRST_RUN = True
from ppl import tw
from ppl2 import visible
from kit_lab import Lab, K, S
sys.path.insert(0, T)
import test_FirstRun as tf
WARN = re.compile(r'teaching|validated|casework|legal use|financial advice|not for |disclaimer|do not', re.I)
norm = lambda s: ' '.join(str(s).split())

def one(f):
    n = re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(f))
    L = Lab(f, 'EPISTATS' if n == 'EpiStats' else None, quiet=tf.QUIET.get(n, ()))
    if n == 'Norm3': L.wrap('Norm3', lambda g, *a: g(0, 0, 0))          # as the catalog's form sends it when nothing was typed
    out = dict(name=n, file=os.path.basename(f), screens=[])
    ev = []
    for step in range(3):
        try: r = L.run(ev)
        except Exception as x: out['err'] = type(x).__name__ + ' ' + str(x)[:160]; break
        if r.err: out['err'] = str(r.err)[:200]; break
        if len(r.screens) <= step: break
        why, scr = r.screens[step][0], r.screens[step][1]
        items = sorted(({'x': t[2], 'y': t[3], 'f': t[4], 'w': int(tw(str(t[1]), t[4]) + 0.999), 't': str(t[1])} for t in visible(scr) if norm(t[1])), key=lambda i: (i['y'], i['x']))
        out['screens'].append(dict(why=why[:200], items=items, warn=[i['t'] for i in items if WARN.search(i['t'])]))
        if r.ended: break
        ev = ev + [K(30)]
    return out

if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('-')]
    src = ([a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--programs=')] or [R + 'programs'])[0]      # --programs=FOLDER: the versions before the round, read from git into a folder
    files = sorted(glob.glob(os.path.join(src, '*_beta_ver??.txt')))
    if names: files = [f for f in files if re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(f)) in names]
    with ProcessPoolExecutor(12) as ex: res = list(ex.map(one, files))
    out = [a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--out=')]
    if not names and out: json.dump(res, open(os.path.join(HERE, out[0]), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    for o in res:
        print('=== %s%s' % (o['file'], '  ERR ' + o['err'] if o.get('err') else ''))
        for k, s in enumerate(o['screens']):
            print('  screen %d [%s] %d texts; warning lines: %s' % (k + 1, s['why'][:50], len(s['items']), s['warn'] or 'NONE'))
