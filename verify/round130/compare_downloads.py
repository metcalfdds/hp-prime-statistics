#!/usr/bin/env python3
"""compare_downloads.py -- round 130 (23 Dec 2026): opens the five student downloads and compares each program in them with
the repository's text.  hp-prime-kit reads the calculator files (HPKIT, or --kit PATH).
  python3 verify/round130/compare_downloads.py --kit PATH
It checks: starter pack v49 (64 programs and Sudoku), MathLabs_hpprgm.zip (12), CipherLab_hpprgm.zip (5): the source in
each file is the repository's .txt, character for character, and the file has the calculator's compiled block; the Prime
Loader v3t holds the same 77 files, byte for byte, as the pack and the Math Labs' zip; the program index names the 64
programs' files of today and the twelve Math Labs.
"""
import base64, glob, hashlib, io, json, os, re, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
sys.path.insert(0, sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else os.environ['HPKIT'])
from hpkit import program as K
good = bad = 0


def check(what, ok, more=''):
    global good, bad
    good += ok; bad += not ok
    print('%s %s%s' % ('PASS' if ok else 'FAIL', what, '' if ok else ' ' + str(more)[:300]))


def text(p):
    return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n').rstrip('\n')


def programs(path):
    z = zipfile.ZipFile(path); assert z.testzip() is None
    return {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}


def compare(what, files, folder, want):
    wrong = []
    for n, d in sorted(files.items()):
        t, _, st, _ = K.read(d)
        src = os.path.join(folder if n != 'Sudoku_beta_ver02' else 'extras/sudoku', n + '.txt')
        if not os.path.exists(src) or t.replace('\r\n', '\n').rstrip('\n') != text(src): wrong.append(n + ': the text')
        if not K.has_compiled_block(d, st): wrong.append(n + ': not checked')
    check('%s: %d programs, each with the repository\'s text and checked by the calculator' % (what, want), len(files) == want and not wrong, (len(files), wrong))


pack = programs('starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip')
maths = programs('math-theory-claude/MathLabs_hpprgm.zip')
cipher = programs('cipherlab/CipherLab_hpprgm.zip')
compare('starter pack v49', pack, 'programs', 65)
compare('MathLabs_hpprgm.zip', maths, 'math-theory-claude', 12)
compare('CipherLab_hpprgm.zip', cipher, 'cipherlab', 5)
now = {os.path.basename(p)[:-4] for p in glob.glob('programs/*.txt')}
check('starter pack v49 has every program of programs/ and no other', set(pack) - {'Sudoku_beta_ver02'} == now, set(pack) ^ now)
page = io.open('prime-loader/PrimeLoader_v3t.html', encoding='utf-8').read()
inside = {}
for b in re.findall(r'UEsDB[A-Za-z0-9+/=]{1000,}', page):
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(b)))
    inside.update({os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')})
want = dict(pack); want.update(maths)
check('the Prime Loader v3t holds the same %d files, byte for byte' % len(want), inside == want, (len(inside), sorted(n for n in set(inside) | set(want) if inside.get(n) != want.get(n))))
LABS = {'FirstDigitLab_Claude': '1.04', 'LogicLab_Claude': '1.04', 'PiDigitsLab_Claude': '1.03', 'PvsNPLab_Claude': '1.02', 'TwinPrimeLab_Claude': '1.04'}
got = {n: re.search(r'^// Version (\d+\.\d+)\b', K.read(maths[n])[0], re.M).group(1) for n in LABS}
check('the five Math Labs of round 127 have their new versions in the zip: ' + ', '.join('%s %s' % k for k in LABS.items()), got == LABS, got)
idx = io.open('program-index/index.html', encoding='utf-8').read()
check('the program index links to the 64 programs\' files of today', set(re.findall(r'programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) == now, set(re.findall(r'programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) ^ now)
labs = io.open('math-labs/index.html', encoding='utf-8').read()
check('the Math Labs page has the twelve', set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) == set(maths), set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) ^ set(maths))
print('%d PASS, %d FAIL' % (good, bad)); sys.exit(bad > 0)
