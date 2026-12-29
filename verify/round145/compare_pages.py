#!/usr/bin/env python3
"""compare_pages.py -- round 145 (29 Dec 2026): the new pages are the pages of the last commit with the icon, and nothing else.
  python3 verify/round145/compare_pages.py [commit]      (d2ceb45f: main before this round)
The Prime Loader v4c against v4b: the same page text outside the icon lines, the version note and the names of the pages;
the same catalog; the same 85 embedded files, byte for byte.  The Data Loader v16 against v15: the same page outside the
icon lines.  The four pages that tools and builds write, and the three fixed addresses: the same outside the icon lines
and the names of the tools and pages.  And no program, candidate or starter pack changed."""
import base64, io, json, os, re, subprocess, sys, zipfile
os.chdir(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
BASE = sys.argv[1] if len(sys.argv) > 1 else 'd2ceb45f'
good = bad = 0


def check(what, ok, more=''):
    global good, bad
    good += bool(ok); bad += not ok
    print('%s %s%s' % ('PASS' if ok else 'FAIL', what, '' if ok else '  ' + str(more)[:400]))


def old(p):
    return subprocess.run(['git', 'show', BASE + ':' + p], capture_output=True, check=True).stdout


def new(p):
    return open(p, 'rb').read()


ICON = re.compile(r'<link rel="(?:apple-touch-)?icon"[^\n]*\n')
NAMES = [('PrimeLoader_v4c', 'PrimeLoader_v4b'), ('build_loader_v4c', 'build_loader_v4b'), ('DataLoader_v16', 'DataLoader_v15'), ('build_page_v16', 'build_page_v15'),
         ('make_pack_index_v2', 'make_pack_index_v1'), ('make_site_pages_v2', 'make_site_pages_v1')]


def plain(b):
    s = ICON.sub('', b.decode('utf-8'))
    for a, c in NAMES:
        s = s.replace(a, c)
    return s


def loader(b):
    s = b.decode('utf-8')
    cat = re.search(r'^const CAT = (\{.*\});?$', s, re.M)
    pack = max(re.finditer(r'"([A-Za-z0-9+/=]{100000,})"', s), key=lambda m: len(m.group(1)))
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(pack.group(1))))
    return json.loads(cat.group(1)), {n: z.read(n) for n in z.namelist()}, plain((s[:cat.start(1)] + s[cat.end(1):]).replace(pack.group(1), '').encode('utf-8'))


a, b = loader(old('prime-loader/PrimeLoader_v4b.html')), loader(new('prime-loader/PrimeLoader_v4c.html'))
check('Prime Loader: the catalog names 71 programs, and it is v4b\'s but for the page\'s own version', len(b[0]['programs']) == 71 and a[0].pop('loader') == 'v4b' and b[0].pop('loader') == 'v4c' and a[0] == b[0])
check('Prime Loader: the %d embedded files are v4b\'s, byte for byte' % len(b[1]), len(b[1]) == 85 and a[1] == b[1], [n for n in set(a[1]) | set(b[1]) if a[1].get(n) != b[1].get(n)])
note = re.compile(r"/\* PrimeLoader v4c \(29 Dec 2026\).*?are v4b's\.\n   (?=PrimeLoader v4b \()", re.S)
check('Prime Loader: the rest of the page is v4b\'s but for the icon lines, the version note and the address of the Data Loader', len(note.findall(b[2])) == 1 and note.sub('/* ', b[2]) == a[2])
for o, n in [('data-loader/DataLoader_v15.html', 'data-loader/DataLoader_v16.html'), ('prime-loader/index.html',) * 2, ('data-loader/index.html',) * 2, ('starter-pack/index.html',) * 2,
             ('math-labs/index.html',) * 2, ('program-index/index.html',) * 2]:
    x, y = plain(old(o)), plain(new(n))
    if n.startswith('program-index'):   # its last note names the Loader's version
        y = y.replace('the Prime Loader v4c', 'the Prime Loader v4b').replace('Prime Loader v4c', 'Prime Loader v4b').replace('v4c', 'v4b')
    check('%s: the same page but for the icon lines and the names of pages and tools' % n, x == y, [(p, q) for p, q in zip(x.split('\n'), y.split('\n')) if p != q][:1])
ch = [l.split('\t')[-1] for l in subprocess.run(['git', 'diff', '--name-status', BASE, '--', 'programs', 'candidates', 'extras', 'starter-pack'], capture_output=True, text=True).stdout.splitlines()]
ch = [c for c in ch if not c.endswith('README.md') and c != 'starter-pack/index.html']
check('no program, candidate, bonus or starter pack changed', not ch, ch)
print('\n%d PASS, %d FAIL' % (good, bad))
sys.exit(bool(bad))
