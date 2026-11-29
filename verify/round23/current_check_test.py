#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""current_check_test.py -- round 23 (28 Nov 2026, night): tools/current_check_v1.py used rightly and wrongly.

The check says whether what a student gets (the starter pack, the Prime Loader page, the Data Loader page) is the newest
version of every program in programs/.  A check that only ever passes proves little, so this test copies the parts of
the repository that the check reads into a scratch folder, breaks the copy in one way at a time, and looks for the FAIL
in the check that should see it (and for OK in the others it names).  Nothing in the repository is changed.

    python3 verify/round23/current_check_test.py        (HPKIT: hp-prime-kit, default /tmp/kit/hp-prime-kit-HEAD)
"""
import io, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOL = os.path.join(REPO, 'tools', 'current_check_v1.py')
bad = 0


def say(ok, msg):
    global bad
    bad += not ok
    print(('PASS  ' if ok else 'FAIL  ') + msg)


def fresh():
    d = tempfile.mkdtemp(prefix='current_check_')
    for sub in ('programs', os.path.join('extras', 'sudoku'), 'starter-pack', 'prime-loader', 'data-loader'):
        os.makedirs(os.path.join(d, sub))
    for f in os.listdir(os.path.join(REPO, 'programs')):
        if f.endswith('.txt'):
            shutil.copy2(os.path.join(REPO, 'programs', f), os.path.join(d, 'programs', f))
    for f in os.listdir(os.path.join(REPO, 'extras', 'sudoku')):
        if re.match(r'^Sudoku.*_ver\d\d\.txt$', f):
            shutil.copy2(os.path.join(REPO, 'extras', 'sudoku', f), os.path.join(d, 'extras', 'sudoku', f))
    for f in os.listdir(os.path.join(REPO, 'starter-pack')):
        if f.endswith('.zip'):
            shutil.copy2(os.path.join(REPO, 'starter-pack', f), os.path.join(d, 'starter-pack', f))
    shutil.copy2(os.path.join(REPO, 'README.md'), os.path.join(d, 'README.md'))
    for sub, pat in (('prime-loader', r'^(index|PrimeLoader_v\w+)\.html$'), ('data-loader', r'^(index|DataLoader_v\d+)\.html$')):
        for f in os.listdir(os.path.join(REPO, sub)):
            if re.match(pat, f):
                shutil.copy2(os.path.join(REPO, sub, f), os.path.join(d, sub, f))
    return d


def run(d):
    r = subprocess.run([sys.executable, TOOL, '--root', d], capture_output=True, text=True)
    res = dict(re.findall(r'^(C\d)\s+(OK|FAIL)\b', r.stdout, re.M))
    return res, r.returncode, r.stdout


def edit(path, a, b, count=1):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) >= 1, (path, a[:40])
    io.open(path, 'w', encoding='utf-8', newline='').write(s.replace(a, b, count))


def case(name, breaker, want_fail, want_ok=()):
    d = fresh()
    try:
        breaker(d)
        res, code, out = run(d)
        ok = all(res.get(c) == 'FAIL' for c in want_fail) and all(res.get(c) == 'OK' for c in want_ok) and (code == 1) == bool(want_fail)
        say(ok, '%s -> %s%s' % (name, ', '.join('%s %s' % (c, res.get(c)) for c in sorted(res)), '' if ok else '\n' + out))
    finally:
        shutil.rmtree(d, ignore_errors=True)


P = lambda d, *p: os.path.join(d, *p)
page = [f for f in os.listdir(os.path.join(REPO, 'prime-loader')) if re.match(r'^PrimeLoader_v\w+\.html$', f)]
dlpage = [f for f in os.listdir(os.path.join(REPO, 'data-loader')) if re.match(r'^DataLoader_v\d+\.html$', f)]
pack = [f for f in os.listdir(os.path.join(REPO, 'starter-pack')) if f.endswith('.zip')]
assert len(page) == 1 and len(dlpage) == 1 and len(pack) == 1, (page, dlpage, pack)

case('T0  the copy as it is: every check passes', lambda d: None, (), ('C1', 'C2', 'C3', 'C4', 'C5'))
case('T1  one letter of a program changed after the pack was built (AnovaLab): the pack holds another source',
     lambda d: edit(P(d, 'programs', 'AnovaLab_beta_ver01.txt'), 'EXPORT AnovaLab()', 'EXPORT AnovaLab()  // changed'), ('C3',), ('C1', 'C2', 'C5'))
case('T2  a program given its next label and nothing rebuilt (AnovaLab_beta_ver02): the pack and the page still hold ver01',
     lambda d: os.rename(P(d, 'programs', 'AnovaLab_beta_ver01.txt'), P(d, 'programs', 'AnovaLab_beta_ver02.txt')), ('C3', 'C4'), ('C1', 'C2'))
case('T3  two versions of one program in programs/ (the old file was not taken out)',
     lambda d: shutil.copy2(P(d, 'programs', 'AnovaLab_beta_ver01.txt'), P(d, 'programs', 'AnovaLab_beta_ver02.txt')), ('C1',), ('C2',))
case('T4  a file with no label in programs/ (an alpha name)',
     lambda d: shutil.copy2(P(d, 'programs', 'Norm3_beta_ver01.txt'), P(d, 'programs', 'Norm3.txt')), ('C1',), ('C2', 'C5'))
case('T5  the front README links another pack than the one in starter-pack/',
     lambda d: edit(P(d, 'README.md'), 'starter-pack/' + pack[0], 'starter-pack/HP_Prime_Statistics_Starter_Pack_v28.zip', 99), ('C2',), ('C1', 'C3', 'C4', 'C5'))
case('T6  prime-loader/index.html sends the browser to a page that is not there',
     lambda d: os.remove(P(d, 'prime-loader', page[0])), ('C4',), ('C1', 'C2', 'C3', 'C5'))
case('T7  the Prime Loader page was built from another pack (its recorded SHA-256 is not this pack\'s)',
     lambda d: edit(P(d, 'prime-loader', page[0]), '"pack_sha256": "', '"pack_sha256": "0', 1), ('C4',), ('C1', 'C2', 'C3', 'C5'))
case('T8  the Prime Loader page fetches something when it runs',
     lambda d: edit(P(d, 'prime-loader', page[0]), '</body>', '<script>fetch("https://example.org/x")</script></body>', 1), ('C4',), ('C1', 'C2', 'C3', 'C5'))
case('T9  the Data Loader page names DataLoad without its label',
     lambda d: edit(P(d, 'data-loader', dlpage[0]), 'DataLoad_beta_ver01', 'DataLoad', 9999), ('C5',), ('C1', 'C2', 'C3', 'C4'))
case('T10 a production name, <Name>_ver01.txt, is a name C1 takes (and the pack, which holds the beta name, is then behind)',
     lambda d: os.rename(P(d, 'programs', 'Norm3_beta_ver01.txt'), P(d, 'programs', 'Norm3_ver01.txt')), ('C3', 'C4'), ('C1', 'C2'))
print('\n%d of the test\'s cases failed' % bad)
sys.exit(1 if bad else 0)
