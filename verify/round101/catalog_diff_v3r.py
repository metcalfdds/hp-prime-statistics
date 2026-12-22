#!/usr/bin/env python3
"""catalog_diff_v3r.py -- round 101 (21 Dec 2026): what the Prime Loader v3r's page changes from v3q's.

Reads CAT, the catalog, from both built pages (v3q's from git once it is gone), and prints every key whose value
differs; then the embedded files, and the page's other lines, compared after the catalog's line and the embedded zip
are set aside.  What should differ: the six Math Labs of round 101 (their versions, sizes and places in their files),
and loader; in the embedded files, those six labs' files only; in the rest of the page, the template's version note.
  python3 verify/round101/catalog_diff_v3r.py
"""
import base64, difflib, io, json, os, re, subprocess, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SIX = ['EuclidLab_Claude', 'FirstDigitLab_Claude', 'LogicLab_Claude', 'PerfectNumberLab_Claude', 'PiDigitsLab_Claude',
       'PrimeRaceLab_Claude']


def page(name):
    p = os.path.join(ROOT, 'prime-loader', name)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    rel = 'prime-loader/' + name
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8').replace('\r\n', '\n')
    raise SystemExit('no %s' % rel)


def cat(s):
    m = re.search(r'^const CAT = (\{.*\});\s*$', s, re.M)
    return json.loads(m.group(1)), m.group(0)


a, b = page('PrimeLoader_v3q.html'), page('PrimeLoader_v3r.html')
ca, la = cat(a)
cb, lb = cat(b)
print('catalog keys that differ:')
for k in sorted(set(ca) | set(cb)):
    if ca.get(k) != cb.get(k):
        if isinstance(ca.get(k), dict) and isinstance(cb.get(k), dict):
            sub = sorted(x for x in set(ca[k]) | set(cb[k]) if ca[k].get(x) != cb[k].get(x))
            print('  %s: %s' % (k, ', '.join(sub)))
        else:
            print('  %s: %r -> %r' % (k, ca.get(k), cb.get(k)))
for n in sorted(cb['labs']):
    la_, lb_ = ca['labs'].get(n, {}), cb['labs'][n]
    keys = sorted(x for x in set(la_) | set(lb_) if la_.get(x) != lb_.get(x))
    print('  %-24s version %s -> %s; %s -> %s bytes; checked %s; keys that differ: %s'
          % (n, la_.get('version'), lb_['version'], format(la_.get('bytes', 0), ','), format(lb_['bytes'], ','),
             cb['labs_checked'][n], ', '.join(keys) or 'none'))
print('only the six labs of round 101 differ: %s' % (sorted(n for n in cb['labs'] if ca['labs'].get(n) != cb['labs'][n]) == SIX))


def embedded(s):
    m = re.search(r'^const PACK_B64 = "([A-Za-z0-9+/=]*)";', s, re.M)
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(m.group(1))))
    return {i.filename: z.read(i.filename) for i in z.infolist()}, m.group(0)


ea, pa = embedded(a)
eb, pb = embedded(b)
changed = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
print('embedded files: %d in v3q, %d in v3r; only in v3q: %s; only in v3r: %s; changed: %s'
      % (len(ea), len(eb), sorted(set(ea) - set(eb)), sorted(set(eb) - set(ea)), changed))
labzip = zipfile.ZipFile(os.path.join(ROOT, 'math-theory-claude', 'MathLabs_hpprgm.zip'))
print('each embedded Math Lab is the Math Labs zip\'s, byte for byte: %s'
      % all(eb.get(n) == labzip.read(n) for n in labzip.namelist()))
ra, rb = a.replace(la, '').replace(pa, '').split('\n'), b.replace(lb, '').replace(pb, '').split('\n')
print('other lines of the page that differ, the catalog and the embedded zip set aside (cut to 150 characters):')
for d in difflib.unified_diff(ra, rb, 'v3q', 'v3r', n=0, lineterm=''):
    if not d.startswith(('---', '+++', '@@')):
        print('  ' + d[:150])
