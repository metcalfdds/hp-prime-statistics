# gather.py REPO OUT: for each Volume IV program, the facts a programmer's write-up needs, from the repository only
import json, os, re, subprocess, sys, glob
REPO, OUT = sys.argv[1], sys.argv[2]
def git(*a): return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True).stdout.decode('utf-8', 'replace')
D = json.load(open(REPO + '/verify/standard/results.json', encoding='utf-8'))
V4 = {'programs': ['BayesLab', 'BiNorm3D', 'BurrLab', 'EpiStats', 'OCLab', 'RegressLab', 'StudRange', 'TrendTest']}
res = {}
for x in D:
    if x['group'] == 'programs' and x['name'] not in V4['programs']: continue
    n = x['name']; f = x['file']; t = open(os.path.join(REPO, f), encoding='utf-8').read(); L = t.split('\n')
    base = re.sub(r'(_beta_ver\d+|_v\d+[\w.]*|_template_v\d+)$', '', os.path.basename(f)[:-4])
    # every commit that touched a file of this name, oldest first
    log = [l for l in git('log', '--all', '--format=%ad|%h|%s', '--date=format:%Y-%m-%d %H:%M', '--', '*%s*' % base).split('\n') if l]
    days = sorted(set(l[:10] for l in log))
    notes = sorted(glob.glob(REPO + '/docs/changes/%s_*' % base) + glob.glob(os.path.dirname(os.path.join(REPO, f)) + '/%s_*CHANGES.md' % base))
    tests = sorted(set(glob.glob(REPO + '/verify/standard/tests/test_%s*.py' % base) + glob.glob(REPO + '/verify/round*/test/test_%s*.py' % base)
                   + glob.glob(REPO + '/verify/verify_%s_*.py' % base) + glob.glob(os.path.dirname(os.path.join(REPO, f)) + '/verify_%s*.py' % base)
                   + glob.glob(os.path.dirname(os.path.join(REPO, f)) + '/tests/*%s*' % base)))
    res[n] = dict(group=x['group'], file=f, version=x['version'], lines=len(L), chars=len(t), python='#PYTHON' in t or 'PYTHON(' in t,
                  routines=len(re.findall(r'(?m)^(?:EXPORT\s+)?\w+\s*\([^)]*\)\s*(?://[^\n]*)?\nBEGIN', t)), exports=re.findall(r'(?m)^EXPORT\s+(\w+)\s*\(', t)[:8],
                  first=log[-1] if log else None, last=log[0] if log else None, commits=len(log), days=len(days), day_list=days,
                  notes=[os.path.basename(p) for p in notes], tests=[os.path.relpath(p, REPO).replace('\\', '/') for p in tests],
                  virtual=x['virtual'], prime=x['prime'], choices=x['choices'], limits=x['limits'], fixed=x['fixed'], open=x['open'], points=x['points'])
json.dump(res, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for g in sorted(set(r['group'] for r in res.values())):
    for n, r in res.items():
        if r['group'] == g: print('%-22s %-24s %6d lines %7d chars  commits %3d on %2d days  first %s  notes %2d tests %2d' % (g, n, r['lines'], r['chars'], r['commits'], r['days'], (r['first'] or '')[:16], len(r['notes']), len(r['tests'])))
