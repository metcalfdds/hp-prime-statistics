#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""current_check_v3.py -- (19 Dec 2026, round 92; v2 of 15 Dec 2026, round 89; v1 of 28 Nov 2026, night, round 23) IS WHAT A STUDENT GETS THE NEWEST
VERSION OF EVERY PROGRAM?

The book tells its reader that the Prime Loader page "always holds the newest version of every Statisticle, because we
rebuild the page each time a Statisticle is improved" (Roger, 28 Nov 2026, 19:48: "Should we say their loader will
always pull the most current version from GitHub?").  The page does not fetch a program when it runs: the programs are
inside the page, which is built from the starter pack, which is built from programs/.  So the sentence is true exactly
when the three agree, and this is the one command that says whether they do.  It changes nothing.

    python3 tools/current_check_v3.py            from the repository's root (HPKIT: hp-prime-kit, as the harness finds it)
    python3 tools/current_check_v3.py --root DIR  another copy of the repository (the tool's own test uses one)

What it checks, each line OK or FAIL, and exit 1 at any FAIL:
  C1  programs/ holds one file for each program, named <Name>_beta_verNN.txt (a beta version) or <Name>_verNN.txt (a
      production version), and no program has two files; the bonus the same in extras/sudoku/.
  C2  starter-pack/ holds one zip, and the front README links that zip, or (v3) the fixed address of C6,
      .../starter-pack/, and names no other pack (the front README of PR #108, 19 Dec 2026, links the address).
  C3  the pack holds every program, the app and the bonus under the names of their source files; the source inside each
      is the source file, character for character; and each was Checked (it holds a compiled block).
  C4  prime-loader/index.html sends the browser to a page that is there; that page makes no network request; its
      catalog names this pack, with this pack's SHA-256; each file inside the page is the pack's file, byte for byte;
      and each program's name on the calculator is its labeled name, with its plain name among the older names that the
      page takes away.  (v3) The page may also carry the Math Labs of math-theory-claude/ (Prime Loader v3j, 18 Dec
      2026), which are not in the pack: each such file must be the file of math-theory-claude/MathLabs_hpprgm.zip of
      that name, byte for byte, and every file of that zip must be in the page.
  C5  the page that data-loader/index.html sends to names DataLoad as the Program Catalog shows it.
  C6  (v2) starter-pack/index.html, the page at the fixed address .../starter-pack/ that the download page of
      Statisticles.com links to, sends the browser to the one pack of C2, and names no other (Roger, 15 Dec 2026, 09:55:
      "I think we need to concentrate on letting them download the programs from Statisticles.com";
      tools/make_pack_index_v1.py writes the page).
What it does not check: that the pull request was merged (the book's site shows what is on main), and that a browser
or a student did not keep an older copy of the page.
"""
import base64, glob, hashlib, io, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if '--root' in sys.argv:
    ROOT = os.path.abspath(sys.argv[sys.argv.index('--root') + 1])
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
KIT = os.environ['HPKIT'].rstrip('/')
if not os.path.isdir(os.path.join(KIT, 'hpkit')):
    sys.exit('NOT RUN: hp-prime-kit was not found at %s (set HPKIT; CLAUDE.md, "Setting up a fresh session")' % KIT)
sys.path.insert(0, KIT)
from hpkit import program as kitprog  # noqa: E402

bad = 0
LABEL = re.compile(r'^([A-Za-z][A-Za-z0-9]*?)(_beta)?_ver(\d\d)\.txt$')


def say(tag, ok, msg):
    global bad
    bad += not ok
    print('%-3s %-5s %s' % (tag, 'OK' if ok else 'FAIL', msg))


def rd(*p):
    return io.open(os.path.join(ROOT, *p), encoding='utf-8').read()


def sources(folder):
    """{labeled name: path} of a folder's programs, and what is wrong with the folder"""
    out, wrong, seen = {}, [], {}
    for p in sorted(glob.glob(os.path.join(ROOT, folder, '*.txt'))):
        f = os.path.basename(p)
        m = LABEL.match(f)
        if not m:
            if folder == 'programs':
                wrong.append(f + ': not <Name>_beta_verNN.txt or <Name>_verNN.txt')
            continue
        if m.group(1) in seen:
            wrong.append('%s and %s: two versions of one program' % (seen[m.group(1)], f))
        seen[m.group(1)] = f
        out[f[:-4]] = p
    return out, wrong


# ---------------------------------------------------------------- C1
progs, w1 = sources('programs')
bonus, w2 = sources(os.path.join('extras', 'sudoku'))
kinds = sorted(set('beta' if '_beta_ver' in n else 'production' for n in list(progs) + list(bonus)))
say('C1', not w1 and not w2 and len(progs) >= 1 and len(bonus) == 1,
    '%d programs in programs/ and %d bonus in extras/sudoku/, each one file with a label (%s)%s'
    % (len(progs), len(bonus), ' and '.join(kinds) or 'none', '' if not (w1 + w2) else ' -- ' + '; '.join((w1 + w2)[:4])))

# ---------------------------------------------------------------- C2
packs = sorted(glob.glob(os.path.join(ROOT, 'starter-pack', 'HP_Prime_Statistics_Starter_Pack_v*.zip')))
readme = rd('README.md')
link = re.findall(r'starter-pack/(HP_Prime_Statistics_Starter_Pack_v\d+\.zip)', readme)
fixed = 'https://metcalfdds.github.io/hp-prime-statistics/starter-pack/' in readme      # v3: the fixed address of C6
linked = bool(packs) and (link == [os.path.basename(packs[0])] or (fixed and not link))
say('C2', len(packs) == 1 and linked,
    'one starter pack, %s, and the front README links it%s'
    % (', '.join(os.path.basename(p) for p in packs) or 'NONE', '' if linked else ' -- the README links ' + (', '.join(link) or 'no pack, and not the fixed address')))
if not packs:
    print('\n%d failed' % bad)
    sys.exit(1)
pack_bytes = open(packs[0], 'rb').read()
z = zipfile.ZipFile(io.BytesIO(pack_bytes))
zn = z.namelist()

# ---------------------------------------------------------------- C3
MAIN, BONUS = 'Copy these into Prime/', 'Bonus (optional)/'
is_app = {}
want = set()
for name in progs:
    app = (MAIN + name + '.hpappdir/' + name + '.hpappprgm') in zn
    is_app[name] = app
    want.add(name + ('.hpappdir' if app else '.hpprgm'))
have = set(n.split('/')[1] for n in zn if n.startswith(MAIN) and len(n.split('/')) > 1 and n.split('/')[1])
have_bonus = set(n.split('/')[1] for n in zn if n.startswith(BONUS) and len(n.split('/')) > 1 and n.split('/')[1])
badp = []
if have != want:
    badp.append('the pack\'s programs are not programs/\'s: only in the pack %s; only in programs/ %s'
                % (sorted(have - want)[:4] or 'none', sorted(want - have)[:4] or 'none'))
if have_bonus != set(n + '.hpprgm' for n in bonus):
    badp.append('the pack\'s bonus is %s, and extras/sudoku/ has %s' % (sorted(have_bonus), sorted(bonus)))
for name, path in sorted(list(progs.items()) + list(bonus.items())):
    fn = (BONUS if name in bonus else MAIN) + name + (('.hpappdir/%s.hpappprgm' % name) if is_app.get(name) else '.hpprgm')
    try:
        data = z.read(fn)
        text, _, start, end = kitprog.read(data)
        if kitprog.normalize_source(text).rstrip() != kitprog.normalize_source(io.open(path, encoding='utf-8').read()).rstrip():
            badp.append(name + ': the pack holds another source than ' + os.path.relpath(path, ROOT))
        elif not kitprog.has_compiled_block(data, start):
            badp.append(name + ': not Checked (no compiled block)')
    except KeyError:
        pass                                   # named above, with the names that differ
    except Exception as e:
        badp.append('%s: %s' % (name, str(e)[:60]))
say('C3', not badp, 'the pack holds each of the %d under the name of its source file, with that source inside, character for character, and Checked%s'
    % (len(progs) + len(bonus), '' if not badp else ' -- ' + '; '.join(badp[:5])))

# ---------------------------------------------------------------- C4
badl = []
idx = rd('prime-loader', 'index.html')
m = re.search(r'location\.replace\("(PrimeLoader_v\w+\.html)"', idx)
page_name = m.group(1) if m else None
if not page_name or not os.path.exists(os.path.join(ROOT, 'prime-loader', page_name)):
    badl.append('prime-loader/index.html sends the browser to %s, which is not there' % page_name)
else:
    page = rd('prime-loader', page_name)
    if re.search(r'fetch\(|XMLHttpRequest|<script[^>]*\bsrc=', page):
        badl.append(page_name + ' makes a network request, or loads an outside script')
    mc, mp = re.search(r'^const CAT = (.*);$', page, re.M), re.search(r'^const PACK_B64 = "(.*)";$', page, re.M)
    if not (mc and mp):
        badl.append(page_name + ': its catalog or its pack was not found')
    else:
        cat = json.loads(mc.group(1))
        sha = hashlib.sha256(pack_bytes).hexdigest()[:12]
        if cat.get('pack') != os.path.basename(packs[0]) or cat.get('pack_sha256') != sha:
            badl.append('%s was built from %s (%s), and starter-pack/ holds %s (%s)' % (page_name, cat.get('pack'), cat.get('pack_sha256'), os.path.basename(packs[0]), sha))
        inner = zipfile.ZipFile(io.BytesIO(base64.b64decode(mp.group(1))))
        where = {}
        for n in zn:
            if n.endswith('/'):
                continue
            for pre in (MAIN, BONUS, 'Sample data (optional)/'):
                if n.startswith(pre):
                    where[n[len(pre):]] = n
        labs = {}                                              # v3: the Math Labs, which are not the pack's
        lz = os.path.join(ROOT, 'math-theory-claude', 'MathLabs_hpprgm.zip')
        if os.path.exists(lz):
            lzf = zipfile.ZipFile(lz)
            labs = {os.path.basename(n): lzf.read(n) for n in lzf.namelist() if not n.endswith('/')}
        differ = [n for n in inner.namelist() if n not in labs and (n not in where or inner.read(n) != z.read(where[n]))]
        differ += [n for n in inner.namelist() if n in labs and n not in where and inner.read(n) != labs[n]]
        missing = [n for n in where if n not in inner.namelist()]
        missing += [n for n in labs if n not in inner.namelist()]
        if differ or missing:
            badl.append('%s: %d of its files are not the pack\'s (%s), and %d of the pack\'s are not in it (%s)'
                        % (page_name, len(differ), ', '.join(differ[:3]) or 'none', len(missing), ', '.join(missing[:3]) or 'none'))
        entries = dict(cat.get('programs', {})); entries.update(cat.get('bonus', {}))
        plain = lambda labeled: LABEL.match(labeled + '.txt').group(1)
        labeled_of = {plain(n): n for n in list(progs) + list(bonus)}
        for k, v in sorted(entries.items()):
            if labeled_of.get(k) != v.get('calc'):
                badl.append('%s: the page calls it %s on the calculator, and its source file is %s' % (k, v.get('calc'), labeled_of.get(k)))
            elif k not in v.get('older', []):
                badl.append('%s: its plain name is not among the older names that the page takes away' % k)
        if sorted(entries) != sorted(labeled_of):
            badl.append('the page\'s programs are not programs/\'s: %s' % sorted(set(entries) ^ set(labeled_of))[:4])
say('C4', not badl, 'the Prime Loader page that the site opens (%s) carries this pack, file for file (and the Math Labs, if any, as their zip has them), makes no network request, and names every program by its label%s'
    % (page_name, '' if not badl else ' -- ' + '; '.join(badl[:4])))

# ---------------------------------------------------------------- C5
badd = []
m = re.search(r'(DataLoader_v\d+\.html)', rd('data-loader', 'index.html'))
dl_name = m.group(1) if m else None
dataload = [n for n in progs if LABEL.match(n + '.txt').group(1) == 'DataLoad']
if not dl_name or not os.path.exists(os.path.join(ROOT, 'data-loader', dl_name)):
    badd.append('data-loader/index.html sends the browser to %s, which is not there' % dl_name)
elif len(dataload) != 1 or dataload[0] not in rd('data-loader', dl_name):
    badd.append('%s does not name %s' % (dl_name, dataload[0] if dataload else 'DataLoad'))
say('C5', not badd, 'the Data Loader page that the site opens (%s) names %s, as the Program Catalog shows it%s'
    % (dl_name, dataload[0] if dataload else 'DataLoad', '' if not badd else ' -- ' + '; '.join(badd)))

# ---------------------------------------------------------------- C6
bads = []
ip = os.path.join(ROOT, 'starter-pack', 'index.html')
if not os.path.exists(ip):
    bads.append('starter-pack/index.html is not there (tools/make_pack_index_v1.py writes it)')
else:
    ix = rd('starter-pack', 'index.html')
    named = sorted(set(re.findall(r'HP_Prime_Statistics_Starter_Pack_v\d+\.zip', ix)))
    m = re.search(r'http-equiv="refresh" content="0; url=(HP_Prime_Statistics_Starter_Pack_v\d+\.zip)"', ix)
    if not m or m.group(1) != os.path.basename(packs[0]) or named != [os.path.basename(packs[0])]:
        bads.append('starter-pack/index.html sends the browser to %s and names %s, and the pack is %s'
                    % (m.group(1) if m else 'nothing', ', '.join(named) or 'no pack', os.path.basename(packs[0])))
say('C6', not bads, 'the fixed address of the starter pack (starter-pack/index.html) sends the browser to %s%s'
    % (os.path.basename(packs[0]), '' if not bads else ' -- ' + '; '.join(bads)))

print('\n%d failed' % bad)
sys.exit(1 if bad else 0)
