#!/usr/bin/env python3
"""compare_pages.py -- round 151 (30 Dec 2026): the new pages are the pages of the last commit with the disclaimer, and nothing else (round 145's
script with the names and the text of this round).   python3 verify/round151/compare_pages.py [commit]      (9b0cb464: main before this round)"""
import base64, io, json, os, re, subprocess, sys, zipfile
os.chdir(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
BASE = sys.argv[1] if len(sys.argv) > 1 else '9b0cb464'
good = bad = 0


def check(what, ok, more=''):
    global good, bad
    good += bool(ok); bad += not ok
    print('%s %s%s' % ('PASS' if ok else 'FAIL', what, '' if ok else '  ' + str(more)[:400]))


def old(p):
    return subprocess.run(['git', 'show', BASE + ':' + p], capture_output=True, check=True).stdout


def new(p):
    return open(p, 'rb').read()


NOTE = re.compile(r'\s*<p[^>]*>This page, our books, and our <i>Statisticles</i> are independent works\.[^\n]*?</p>')
NAMES = [('PrimeLoader_v4g', 'PrimeLoader_v4f'), ('build_loader_v4g', 'build_loader_v4f'), ('DataLoader_v19', 'DataLoader_v18'), ('build_page_v19', 'build_page_v18'), ('make_site_pages_v5', 'make_site_pages_v4')]


def plain(b):
    s = NOTE.sub('', b.decode('utf-8'))
    for a, c in NAMES:
        s = s.replace(a, c)
    return re.sub(r'\s+(?=</footer>)', '', s)


def loader(b):
    s = b.decode('utf-8')
    cat = re.search(r'^const CAT = (\{.*\});?$', s, re.M)
    pack = max(re.finditer(r'"([A-Za-z0-9+/=]{100000,})"', s), key=lambda m: len(m.group(1)))
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(pack.group(1))))
    return json.loads(cat.group(1)), {n: z.read(n) for n in z.namelist()}, plain((s[:cat.start(1)] + s[cat.end(1):]).replace(pack.group(1), '').encode('utf-8'))


a, b = loader(old('prime-loader/PrimeLoader_v4f.html')), loader(new('prime-loader/PrimeLoader_v4g.html'))
check('Prime Loader: the catalog names 71 programs, and it is v4f\'s but for the page\'s own version', len(b[0]['programs']) == 71 and a[0].pop('loader') == 'v4f' and b[0].pop('loader') == 'v4g' and a[0] == b[0])
check('Prime Loader: the %d embedded files are v4f\'s, byte for byte' % len(b[1]), len(b[1]) == 85 and a[1] == b[1], [n for n in set(a[1]) | set(b[1]) if a[1].get(n) != b[1].get(n)])
note = re.compile(r"/\* PrimeLoader v4g \(30 Dec 2026\): v4f's page with a disclaimer at its foot \(round 151\)\.  Nothing the page does changed\.\n   (?=PrimeLoader v4f \()")
check('Prime Loader: the rest of the page is v4f\'s but for the disclaimer, the version note, and the address of the Data Loader', len(note.findall(b[2])) == 1 and note.sub('/* ', b[2]) == a[2])
for o, n in [('data-loader/DataLoader_v18.html', 'data-loader/DataLoader_v19.html'), ('prime-loader/index.html',) * 2, ('data-loader/index.html',) * 2, ('math-labs/index.html',) * 2, ('program-index/index.html',) * 2]:
    x, y = plain(old(o)), plain(new(n))
    if n.startswith('program-index'): y = y.replace('Prime Loader v4g', 'Prime Loader v4f').replace('v4g', 'v4f')
    check('%s: the same page but for the disclaimer and the names of pages and tools' % n, x == y, [(p, q) for p, q in zip(x.split('\n'), y.split('\n')) if p != q][:1])
ch = [l.split('\t')[-1] for l in subprocess.run(['git', 'diff', '--name-status', BASE, '--', 'programs', 'candidates', 'extras', 'starter-pack'], capture_output=True, text=True).stdout.splitlines()]
check('no program, candidate, bonus, or starter pack changed', not ch, ch)
print('\n%d PASS, %d FAIL' % (good, bad))
sys.exit(bool(bad))
