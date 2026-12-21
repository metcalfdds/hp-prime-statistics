#!/usr/bin/env python3
"""catalog_diff_v3o.py -- round 98 (20 Dec 2026): what the Prime Loader v3o's page changes from v3n's.

Reads CAT, the catalog, from both built pages (v3n's from git once it is gone), and prints every key whose value
differs; then the page's other lines, compared after the catalog's line is set aside.  What should differ: the Math
Labs (BenfordLab_Claude out, FirstDigitLab_Claude in, with its older names), labs_checked, renamed and loader; and in
the rest of the page, the template's two comments and the embedded Math Labs zip.
  python3 verify/round98/catalog_diff_v3o.py
"""
import base64, difflib, io, json, os, re, subprocess, zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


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


a, b = page('PrimeLoader_v3n.html'), page('PrimeLoader_v3o.html')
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
lab = cb['labs']['FirstDigitLab_Claude']
print('FirstDigitLab_Claude: version %s; older %s; olderfiles %s; oldercable %s; %s bytes; checked %s'
      % (lab['version'], lab['older'], lab['olderfiles'], lab['oldercable'], format(lab['bytes'], ','), cb['labs_checked']['FirstDigitLab_Claude']))
print('the other labs as before: %s' % all(ca['labs'][k] == cb['labs'][k] for k in cb['labs'] if k != 'FirstDigitLab_Claude'))
print('renamed: %s' % json.dumps(cb['renamed']))


def embedded(s):
    m = re.search(r'^const PACK_B64 = "([A-Za-z0-9+/=]*)";', s, re.M)
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(m.group(1))))
    return {i.filename: z.read(i.filename) for i in z.infolist()}, m.group(0)


ea, pa = embedded(a)
eb, pb = embedded(b)
print('embedded files: %d in v3n, %d in v3o; only in v3n: %s; only in v3o: %s; changed: %s'
      % (len(ea), len(eb), sorted(set(ea) - set(eb)), sorted(set(eb) - set(ea)), sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])))
labzip = zipfile.ZipFile(os.path.join(ROOT, 'math-theory-claude', 'MathLabs_hpprgm.zip'))
print('each embedded Math Lab is the Math Labs zip\'s, byte for byte: %s'
      % all(eb.get(n) == labzip.read(n) for n in labzip.namelist()))
ra, rb = a.replace(la, '').replace(pa, '').split('\n'), b.replace(lb, '').replace(pb, '').split('\n')
print('other lines of the page that differ, the catalog and the embedded zip set aside (cut to 150 characters):')
for d in difflib.unified_diff(ra, rb, 'v3n', 'v3o', n=0, lineterm=''):
    if not d.startswith(('---', '+++', '@@')):
        print('  ' + d[:150])
