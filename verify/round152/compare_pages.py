#!/usr/bin/env python3
"""compare_pages.py -- round 152 (31 Dec 2026): the new pages are the pages of main with the bigger Back and Home buttons, and nothing else (round
151's script with the names and the text of this round).   python3 verify/round152/compare_pages.py [commit]      (8b66c7be: main before this round)"""
import base64, io, json, os, re, subprocess, sys, zipfile
os.chdir(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
BASE = sys.argv[1] if len(sys.argv) > 1 else '8b66c7be'
good = bad = 0


def check(what, ok, more=''):
    global good, bad
    good += bool(ok); bad += not ok
    print('%s %s%s' % ('PASS' if ok else 'FAIL', what, '' if ok else '  ' + str(more)[:400]))


def old(p):
    return subprocess.run(['git', 'show', BASE + ':' + p], capture_output=True, check=True).stdout


def new(p):
    return open(p, 'rb').read()


NOTE = re.compile(r'<!-- Back and Home, the two buttons[\s\S]*?</script>')
NAMES = [('PrimeLoader_v4h', 'PrimeLoader_v4g'), ('build_loader_v4h', 'build_loader_v4g'), ('DataLoader_v20', 'DataLoader_v19'), ('build_page_v20', 'build_page_v19'), ('make_site_pages_v6', 'make_site_pages_v5')]


def plain(b):
    s = NOTE.sub('@@BUTTONS@@', b.decode('utf-8'))
    for a, c in NAMES:
        s = s.replace(a, c)
    return s


def loader(b):
    s = b.decode('utf-8')
    cat = re.search(r'^const CAT = (\{.*\});?$', s, re.M)
    pack = max(re.finditer(r'"([A-Za-z0-9+/=]{100000,})"', s), key=lambda m: len(m.group(1)))
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(pack.group(1))))
    return json.loads(cat.group(1)), {n: z.read(n) for n in z.namelist()}, plain((s[:cat.start(1)] + s[cat.end(1):]).replace(pack.group(1), '').encode('utf-8'))


a, b = loader(old('prime-loader/PrimeLoader_v4g.html')), loader(new('prime-loader/PrimeLoader_v4h.html'))
check('Prime Loader: the catalog names 71 programs, and it is v4g\'s but for the page\'s own version', len(b[0]['programs']) == 71 and a[0].pop('loader') == 'v4g' and b[0].pop('loader') == 'v4h' and a[0] == b[0])
check('Prime Loader: the %d embedded files are v4g\'s, byte for byte' % len(b[1]), len(b[1]) == 85 and a[1] == b[1], [n for n in set(a[1]) | set(b[1]) if a[1].get(n) != b[1].get(n)])
note = re.compile(r"/\* PrimeLoader v4h \(31 Dec 2026\): v4g's page with bigger and brighter Back and Home buttons \(round 152\)\.  Nothing else changed\.\n   (?=PrimeLoader v4g \()")
check('Prime Loader: the rest of the page is v4g\'s but for the buttons, the version note, and the address of the Data Loader', len(note.findall(b[2])) == 1 and note.sub('/* ', b[2]) == a[2])
for o, n in [('data-loader/DataLoader_v19.html', 'data-loader/DataLoader_v20.html'), ('prime-loader/index.html',) * 2, ('data-loader/index.html',) * 2, ('math-labs/index.html',) * 2, ('program-index/index.html',) * 2]:
    x, y = plain(old(o)), plain(new(n))
    if n.startswith('program-index'): y = y.replace('v4h', 'v4g')
    check('%s: the same page but for the buttons and the names of pages and tools' % n, x == y, [(p, q) for p, q in zip(x.split('\n'), y.split('\n')) if p != q][:1])
ch = [l.split('\t')[-1] for l in subprocess.run(['git', 'diff', '--name-status', BASE, '--', 'programs', 'candidates', 'extras', 'starter-pack'], capture_output=True, text=True).stdout.splitlines()]
check('no program, candidate, bonus, or starter pack changed', not ch, ch)
print('\n%d PASS, %d FAIL' % (good, bad))
sys.exit(bool(bad))
