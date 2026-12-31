#!/usr/bin/env python3
"""compare_downloads.py -- round 153 (31 Dec 2026): opens the student downloads and compares each program in them with
the repository's text.  hp-prime-kit reads the calculator files (HPKIT, or --kit PATH).
  python3 verify/round153/compare_downloads.py --kit PATH
It checks: starter pack v61 (71 programs and Sudoku), MathLabs_hpprgm.zip (12), CipherLab_hpprgm.zip (5), and the eleven
checked zips of extras/ and candidates/: the source in each file is the repository's text, character for character, and
the file has the calculator's compiled block; the Prime Loader v4i holds the same 84 files, byte for byte, as the pack
and the Math Labs' zip; the program index names the 71 programs' files of today and the twelve Math Labs; the Data
Loader page names DataLoad as programs/ does; there is one Prime Loader page.  Round 150's script, with its last checks
replaced by those of a round in which one program changed (round 146's): CICatcher's file is the one that a Virtual
Calculator wrote back after its Check in this round (checked_sha256.txt); against pack v60 (read from git) CICatcher
has a new file with the next version number, and the other 70 programs' files and Sudoku's are v60's, byte for byte; of
the pack's other files only READ_ME_FIRST.txt differs; every file of the 100 that is not CICatcher's is the one that
round 150 or round 148 recorded; and Beta Bundle 9 differs from Beta Bundle 8 (read from git) in CICatcher's file, the
Prime Loader's page, and START_HERE.html, and in nothing else.
"""
import base64, glob, hashlib, io, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
sys.path.insert(0, sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else os.environ['HPKIT'])
from hpkit import program as K
good = bad = 0
SUDOKU = os.path.basename(glob.glob('extras/sudoku/Sudoku_beta_ver*.txt')[0])[:-4]
PACK, LOADER, N, WAS = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip', 'PrimeLoader_v4i.html', 'CICatcher_beta_ver10', 'CICatcher_beta_ver09'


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
        src = os.path.join(folder if n != SUDOKU else 'extras/sudoku', n + '.txt')
        if not os.path.exists(src) or t.replace('\r\n', '\n').rstrip('\n') != text(src): wrong.append(n + ': the text')
        if not K.has_compiled_block(d, st): wrong.append(n + ': not checked')
    check('%s: %d program%s, each with the repository\'s text and checked by the calculator' % (what, want, '' if want == 1 else 's'), len(files) == want and not wrong, (len(files), wrong))


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    return None


pack = programs(PACK)
maths = programs('math-theory-claude/MathLabs_hpprgm.zip')
cipher = programs('cipherlab/CipherLab_hpprgm.zip')
compare('starter pack v61', pack, 'programs', 72)
compare('MathLabs_hpprgm.zip', maths, 'math-theory-claude', 12)
compare('CipherLab_hpprgm.zip', cipher, 'cipherlab', 5)
now = {os.path.basename(p)[:-4] for p in glob.glob('programs/*.txt')}
check('starter pack v61 has every program of programs/ (%d) and no other' % len(now), len(now) == 71 and set(pack) - {SUDOKU} == now and SUDOKU in pack, set(pack) ^ now)
check('one starter pack in the folder', [os.path.basename(p) for p in glob.glob('starter-pack/*.zip')] == [os.path.basename(PACK)], glob.glob('starter-pack/*.zip'))
page = io.open('prime-loader/' + LOADER, encoding='utf-8').read()
inside = {}
for b in re.findall(r'UEsDB[A-Za-z0-9+/=]{1000,}', page):
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(b)))
    inside.update({os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')})
want = dict(pack); want.update(maths)
check('the Prime Loader v4i holds the same %d files, byte for byte' % len(want), inside == want, (len(inside), sorted(n for n in set(inside) | set(want) if inside.get(n) != want.get(n))))
extras = sorted(p.replace(os.sep, '/') for f in ('extras/games', 'extras/showcase', 'extras/retro', 'candidates') for p in glob.glob(f + '/*.txt') if re.fullmatch(r'[A-Za-z]+_beta_ver\d+\.txt', os.path.basename(p)))
for p in extras:
    n = os.path.basename(p)[:-4]; zp = p[:-4] + '_checked.zip'
    if not os.path.exists(zp):
        check(n + '_checked.zip is there', False); continue
    compare(os.path.basename(zp), programs(zp), os.path.dirname(p), 1)
old = sorted(os.path.basename(p) for p in glob.glob('extras/*/*_checked.zip') + glob.glob('candidates/*_checked.zip') if p.replace(os.sep, '/')[:-12] + '.txt' not in extras)
check('the eleven others: no checked zip of an older version beside them', len(extras) == 11 and not old, old)
idx = io.open('program-index/index.html', encoding='utf-8').read()
check('the program index links to the 71 programs\' files of today', set(re.findall(r'blob/main/programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) == now, set(re.findall(r'programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) ^ now)
labs = io.open('math-labs/index.html', encoding='utf-8').read()
check('the Math Labs page has the twelve', set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) == set(maths), set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) ^ set(maths))
dl = sorted(os.path.basename(p) for p in glob.glob('data-loader/DataLoader_v*.html'))
dname = [n for n in now if n.startswith('DataLoad_')]
names = set(re.findall(r'DataLoad_beta_ver\d+', io.open('data-loader/' + dl[-1], encoding='utf-8').read())) if dl else set()
check('one Data Loader page, and it names %s' % dname[0], len(dl) == 1 and names == set(dname) and dl[0] in io.open('data-loader/index.html', encoding='utf-8').read(), (dl, names))
check('one Prime Loader page in the folder, the one its index.html opens', [os.path.basename(p) for p in glob.glob('prime-loader/PrimeLoader_v*.html')] == [LOADER]
      and LOADER in io.open('prime-loader/index.html', encoding='utf-8').read(), glob.glob('prime-loader/PrimeLoader_v*.html'))

# round 153: CICatcher has a new version; nothing else in the downloads changed
lines = lambda p: dict(reversed(l.split('  ')) for l in io.open(p, encoding='utf-8').read().replace('\r\n', '\n').split('\n') if l)
sha = lines('verify/round153/checked_sha256.txt')
check('CICatcher\'s file in the pack is the file that a Virtual Calculator wrote back after its Check in round 153 (checked_sha256.txt)',
      list(sha) == [N + '.hpprgm'] and sha[N + '.hpprgm'] == hashlib.sha256(pack.get(N, b'')).hexdigest(), sha)
every = dict(pack); every.update(maths); every.update(cipher)
for p in extras: every.update(programs(p[:-4] + '_checked.zip'))
rec = lines('verify/round150/checked_sha256.txt'); sha8 = lines('verify/round148/checked_sha256.txt')
for n in ('CollatzLab_Claude', 'SpatterLab_beta_ver05', 'TrussLab_beta_ver05'): rec[n + '.hpprgm'] = sha8[n + '.hpprgm']        # the three that round 150 did not change
off = sorted(n for n, d in every.items() if n != N and rec.get(n + '.hpprgm') != hashlib.sha256(d).hexdigest())
check('each of the other %d files is the one that a Virtual Calculator wrote back after its Check in round 150, or in round 148 for the three that round 150 did not change' % (len(every) - 1),
      len(every) == 100 and N in every and not off, (len(every), off))
v60 = from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip')
if v60 is None:
    check('pack v60 can be read from git', False)
else:
    z = zipfile.ZipFile(io.BytesIO(v60)); was = {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}
    kept = [n for n in pack if was.get(n) == pack[n]]
    check('against pack v60: CICatcher beta ver10 is in the place of beta ver09, and the other 70 programs\' files and Sudoku\'s are v60\'s, byte for byte',
          len(was) == len(pack) == 72 and len(kept) == 71 and SUDOKU in kept and set(pack) - set(was) == {N} and set(was) - set(pack) == {WAS}, (len(was), len(kept), sorted(set(pack) ^ set(was))))
    zn = zipfile.ZipFile(PACK)
    other = lambda zz: {os.path.basename(n): zz.read(n) for n in zz.namelist() if not n.endswith('.hpprgm') and not n.endswith('/')}
    a, b = other(z), other(zn)
    diff = sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))
    check('against pack v60: of the files that are not programs (%s) only READ_ME_FIRST.txt differs' % ', '.join(sorted(b)), diff == ['READ_ME_FIRST.txt'], diff)
b8 = from_git('beta-bundle/Statisticles_Beta_Bundle_8.zip'); b9 = glob.glob('beta-bundle/*.zip')
if b8 is None or [os.path.basename(p) for p in b9] != ['Statisticles_Beta_Bundle_9.zip']:
    check('Beta Bundle 8 can be read from git, and Beta Bundle 9 is the one bundle in the folder', False, b9)
else:
    files = lambda zz: {n: zz.read(n) for n in zz.namelist() if not n.endswith('/')}
    a, b = files(zipfile.ZipFile(io.BytesIO(b8))), files(zipfile.ZipFile(b9[0]))
    diff = sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))
    check('against Beta Bundle 8: of the %d files of Beta Bundle 9, CICatcher\'s (beta ver10 in the place of beta ver09), the Prime Loader\'s page, and START_HERE.html differ, and no other' % len(b),
          diff == ['HP Prime/Copy these into Prime/%s.hpprgm' % WAS, 'HP Prime/Copy these into Prime/%s.hpprgm' % N, 'HP Prime/Prime Loader.html', 'START_HERE.html']
          and b['HP Prime/Copy these into Prime/%s.hpprgm' % N] == pack[N] and b['HP Prime/Prime Loader.html'] == io.open('prime-loader/' + LOADER, 'rb').read().replace(b'\r\n', b'\n'), diff)        # a copy on Windows may have CR LF; git keeps LF
print('%d PASS, %d FAIL' % (good, bad)); sys.exit(bad > 0)
