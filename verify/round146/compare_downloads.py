#!/usr/bin/env python3
"""compare_downloads.py -- round 146 (29 Dec 2026): opens the student downloads and compares each program in them with
the repository's text.  hp-prime-kit reads the calculator files (HPKIT, or --kit PATH).
  python3 verify/round146/compare_downloads.py --kit PATH
It checks: starter pack v58 (71 programs and Sudoku), MathLabs_hpprgm.zip (12), CipherLab_hpprgm.zip (5) and the nine
checked zips of extras/games and extras/showcase: the source in each file is the repository's .txt, character for
character, and the file has the calculator's compiled block; the Prime Loader v4d holds the same 84 files, byte for
byte, as the pack and the Math Labs' zip; the eleven Math Labs of round 133 have their new versions in the zip; the
program index names the 71 programs' files of today and the twelve Math Labs; the Data Loader page names DataLoad as
programs/ does.  Round 144's script, with its last checks replaced by four of round 146: one Prime Loader page; Norm3's
file is the one that a Virtual Calculator wrote back after its Check in this round (checked_sha256.txt); against pack
v57 (read from git) Norm3 has a new file with the next version number, and the other 70 programs' files and Sudoku's
are v57's, byte for byte; and of the pack's other files only READ_ME_FIRST.txt differs.
"""
import base64, glob, io, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
sys.path.insert(0, sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else os.environ['HPKIT'])
from hpkit import program as K
good = bad = 0
SUDOKU = os.path.basename(glob.glob('extras/sudoku/Sudoku_beta_ver*.txt')[0])[:-4]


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


pack = programs('starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip')
maths = programs('math-theory-claude/MathLabs_hpprgm.zip')
cipher = programs('cipherlab/CipherLab_hpprgm.zip')
compare('starter pack v58', pack, 'programs', 72)
compare('MathLabs_hpprgm.zip', maths, 'math-theory-claude', 12)
compare('CipherLab_hpprgm.zip', cipher, 'cipherlab', 5)
now = {os.path.basename(p)[:-4] for p in glob.glob('programs/*.txt')}
check('starter pack v58 has every program of programs/ (%d) and no other' % len(now), len(now) == 71 and set(pack) - {SUDOKU} == now and SUDOKU in pack, set(pack) ^ now)
check('one starter pack in the folder', [os.path.basename(p) for p in glob.glob('starter-pack/*.zip')] == ['HP_Prime_Statistics_Starter_Pack_v58.zip'], glob.glob('starter-pack/*.zip'))
page = io.open('prime-loader/PrimeLoader_v4d.html', encoding='utf-8').read()
inside = {}
for b in re.findall(r'UEsDB[A-Za-z0-9+/=]{1000,}', page):
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(b)))
    inside.update({os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')})
want = dict(pack); want.update(maths)
check('the Prime Loader v4d holds the same %d files, byte for byte' % len(want), inside == want, (len(inside), sorted(n for n in set(inside) | set(want) if inside.get(n) != want.get(n))))
ver = lambda s: re.search(r'^// Version (\d+\.\d+)\b', s, re.M).group(1)
LABS = sorted(n for n in maths if n != 'PvsNPLab_Claude')
got = {n: ver(K.read(maths[n])[0]) for n in LABS}
src = {n: ver(text('math-theory-claude/%s.txt' % n)) for n in LABS}
check('the eleven Math Labs of round 133 have their new versions in the zip: ' + ', '.join('%s %s' % (n, src[n]) for n in LABS), len(LABS) == 11 and got == src, got)
extras = sorted(p for p in glob.glob('extras/games/*.txt') + glob.glob('extras/showcase/*.txt') if re.fullmatch(r'[A-Za-z]+_beta_ver\d+\.txt', os.path.basename(p)))
for p in extras:
    n = os.path.basename(p)[:-4]; zp = p[:-4] + '_checked.zip'
    if not os.path.exists(zp):
        check(n + '_checked.zip is there', False); continue
    compare(os.path.basename(zp), programs(zp), os.path.dirname(p), 1)
old = sorted(os.path.basename(p) for p in glob.glob('extras/games/*_checked.zip') + glob.glob('extras/showcase/*_checked.zip') if p[:-12] + '.txt' not in extras)
check('the nine extras: no checked zip of an older version beside them', len(extras) == 9 and not old, old)
idx = io.open('program-index/index.html', encoding='utf-8').read()
check('the program index links to the 71 programs\' files of today', set(re.findall(r'blob/main/programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) == now, set(re.findall(r'programs/([A-Za-z0-9]+_beta_ver\d+)\.txt', idx)) ^ now)
labs = io.open('math-labs/index.html', encoding='utf-8').read()
check('the Math Labs page has the twelve', set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) == set(maths), set(re.findall(r'math-theory-claude/([A-Za-z]+_Claude)\.txt', labs)) ^ set(maths))
dl = sorted(os.path.basename(p) for p in glob.glob('data-loader/DataLoader_v*.html'))
dname = [n for n in now if n.startswith('DataLoad_')]
names = set(re.findall(r'DataLoad_beta_ver\d+', io.open('data-loader/' + dl[-1], encoding='utf-8').read())) if dl else set()
check('one Data Loader page, and it names %s' % dname[0], len(dl) == 1 and names == set(dname) and dl[0] in io.open('data-loader/index.html', encoding='utf-8').read(), (dl, names))
# round 146: Norm3 has a new version; nothing else in the pack changed
import hashlib
check('one Prime Loader page in the folder, the one its index.html opens', [os.path.basename(p) for p in glob.glob('prime-loader/PrimeLoader_v*.html')] == ['PrimeLoader_v4d.html']
      and 'PrimeLoader_v4d.html' in io.open('prime-loader/index.html', encoding='utf-8').read(), glob.glob('prime-loader/PrimeLoader_v*.html'))
N = 'Norm3_beta_ver09'
sha = dict(reversed(l.split('  ')) for l in io.open('verify/round146/checked_sha256.txt', encoding='utf-8').read().split('\n') if l)
check('Norm3\'s file in the pack is the file a Virtual Calculator wrote back after its Check in round 146 (checked_sha256.txt)',
      list(sha) == [N + '.hpprgm'] and sha[N + '.hpprgm'] == hashlib.sha256(pack.get(N, b'')).hexdigest(), sha)


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    return None


v57 = from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip')
if v57 is None:
    check('pack v57 can be read from git', False)
else:
    z = zipfile.ZipFile(io.BytesIO(v57)); old = {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}
    kept = [n for n in pack if old.get(n) == pack[n]]
    check('against pack v57: Norm3 beta ver09 is in the place of beta ver08, and the other 70 programs\' files and Sudoku\'s are v57\'s, byte for byte',
          len(old) == len(pack) == 72 and len(kept) == 71 and SUDOKU in kept and set(pack) - set(old) == {N} and set(old) - set(pack) == {'Norm3_beta_ver08'}, (len(old), len(kept), sorted(set(pack) ^ set(old))))
    zn = zipfile.ZipFile('starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip')
    other = lambda zz: {os.path.basename(n): zz.read(n) for n in zz.namelist() if not n.endswith('.hpprgm') and not n.endswith('/')}
    a, b = other(z), other(zn)
    diff = sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))
    check('against pack v57: of the files that are not programs (%s) only READ_ME_FIRST.txt differs' % ', '.join(sorted(b)), diff == ['READ_ME_FIRST.txt'], diff)
print('%d PASS, %d FAIL' % (good, bad)); sys.exit(bad > 0)
